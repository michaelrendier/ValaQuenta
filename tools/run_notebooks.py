#!/usr/bin/env python3
"""tools/run_notebooks.py -- executes every notebook of the repository in a clean kernel (in memory, the files are not touched) and records what happened, so that the documentation
states a result and not a belief: how many notebooks ran clean, how many code cells, which notebooks failed and with what.

    python3 tools/run_notebooks.py                 # run every notebook of the repository, 3 at a time, write docs/NOTEBOOK_RUN.json
    python3 tools/run_notebooks.py notebooks/core  # a subset

Each notebook gets a 900 s timeout. The record is ``docs/NOTEBOOK_RUN.json`` (a list of {path, status, code_cells, seconds, error}); ``tools/doc_facts.py`` reads it.
"""
import concurrent.futures
import glob
import json
import os
import re
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "NOTEBOOK_RUN.json")
# A notebook that needs data this repository does not hold (a sibling repository's telescope data, a network fetch) is UNRUNNABLE here, not FAILED: the reason is recorded.
UNRUNNABLE = [r"BulletCluster/", r"published files not in the cache", r"No such file or directory: '\.\./\.\./\.\./[A-Za-z]"]


SKIP = {".venv", "node_modules", ".git", ".ipynb_checkpoints", "site-packages", "_worktrees", "build", "venv", "__pycache__"}


def all_notebooks():
    """Every notebook of the repository (the same walk as tools/notebook_catalog.py), except the catalog itself."""
    out = []
    for r, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        out += [os.path.join(r, f) for f in sorted(files) if f.endswith(".ipynb") and f != "NOTEBOOK_CATALOG.ipynb"]
    return out


def run_one(path):
    import nbformat
    from nbclient import NotebookClient
    t = time.time()
    nb = nbformat.read(path, as_version=4)
    cells = sum(1 for c in nb.cells if c.cell_type == "code")
    try:
        NotebookClient(nb, timeout=900, kernel_name="python3", resources={"metadata": {"path": os.path.dirname(path)}}).execute()
        return dict(path=os.path.relpath(path, ROOT), status="ok", code_cells=cells, seconds=round(time.time() - t, 1), error="")
    except Exception as e:                      # a failure is recorded, with its first line, not hidden
        err = (type(e).__name__ + ": " + str(e).strip().splitlines()[-1])[:300] if str(e).strip() else type(e).__name__
        plain = re.sub(r"\x1b\[[0-9;]*m", "", err)
        rel = os.path.relpath(path, ROOT)
        status = "ARCHIVED" if rel.startswith("archive" + os.sep) else ("UNRUNNABLE" if any(re.search(pat, plain) for pat in UNRUNNABLE) else "FAILED")   # archive/: a frozen retracted original, kept as written, not meant to run
        return dict(path=os.path.relpath(path, ROOT), status=status, code_cells=cells, seconds=round(time.time() - t, 1), error=plain)


def main(argv):
    roots = argv
    files = sorted(x for x in all_notebooks()) if not roots else sorted(f for r in roots for f in ([os.path.join(ROOT, r)] if r.endswith(".ipynb") else glob.glob(os.path.join(ROOT, r, "**", "*.ipynb"), recursive=True)) if ".ipynb_checkpoints" not in f)
    old = {r["path"]: r for r in json.load(open(OUT, encoding="utf-8"))} if os.path.exists(OUT) else {}      # a partial run updates its own notebooks and keeps the rest of the record
    res = []
    with concurrent.futures.ThreadPoolExecutor(3) as ex:
        futs = {ex.submit(run_one, f): f for f in files}
        for fu in concurrent.futures.as_completed(futs):
            r = fu.result()
            res.append(r)
            print(r["status"], r["path"], r["seconds"], r["error"][:100], flush=True)
            merged = dict(old)
            merged.update({x["path"]: x for x in res})
            json.dump(sorted(merged.values(), key=lambda x: x["path"]), open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    allr = list(merged.values()) if res else list(old.values())
    ok = sum(1 for r in allr if r["status"] == "ok")
    print(f"{ok} of {len(allr)} notebooks ran clean; {sum(1 for r in allr if r['status'] == 'UNRUNNABLE')} unrunnable here (external data); {sum(1 for r in allr if r['status'] == 'ARCHIVED')} archived (frozen originals); {sum(r['code_cells'] for r in allr if r['status'] == 'ok')} code cells")


if __name__ == "__main__":
    main(sys.argv[1:])
