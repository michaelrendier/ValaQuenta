#!/usr/bin/env python3
"""tools/notebook_catalog.py -- writes NOTEBOOK_CATALOG.ipynb: every notebook of the repository with its kernel, its cell counts, the synopsis it carries (its first heading and first descriptive
line) and the result of its last recorded execution (``docs/NOTEBOOK_RUN.json``, written by ``tools/run_notebooks.py``), so that the catalog states what was run and what happened.

    python3 tools/notebook_catalog.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {".venv", "node_modules", ".git", ".ipynb_checkpoints", "site-packages", "_worktrees", "build", "venv", "__pycache__"}
RUN = os.path.join(ROOT, "docs", "NOTEBOOK_RUN.json")


def synopsis(nb):
    for c in nb.get("cells", []):
        if c["cell_type"] == "markdown":
            lines = [l.strip() for l in "".join(c["source"]).splitlines() if l.strip()]
            head = next((re.sub(r"^#+\s*", "", l) for l in lines if l.startswith("#")), "")
            desc = next((re.sub(r"^[>*\s]+", "", l) for l in lines if not l.startswith("#") and not l.startswith("|") and not l.startswith("<!--")), "")
            return (f"**{head}**: {desc}" if head and desc else head or desc).replace("|", "\\|")[:200]
    return ""


def main():
    runs = {r["path"]: r for r in json.load(open(RUN, encoding="utf-8"))} if os.path.exists(RUN) else {}
    found = []
    for r, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        found += [os.path.relpath(os.path.join(r, f), ROOT) for f in sorted(files) if f.endswith(".ipynb") and f != "NOTEBOOK_CATALOG.ipynb"]
    rows, kernels = {}, {}
    for p in found:
        try:
            nb = json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
        except Exception:
            nb = {"cells": [], "metadata": {}}
        k = nb.get("metadata", {}).get("kernelspec", {}).get("name", "unknown")
        kernels[k] = kernels.get(k, 0) + 1
        code = sum(1 for c in nb["cells"] if c["cell_type"] == "code")
        rr = runs.get(p)
        status = ("ran clean" if rr["status"] == "ok" else f"FAILED ({rr['error'][:60]})") if rr else "not run"
        rows.setdefault(os.path.dirname(p) or ".", []).append((os.path.basename(p), p, k, len(nb["cells"]), code, status.replace("|", "/"), synopsis(nb)))
    ran = sum(1 for r in runs.values() if r["status"] == "ok")
    md = [f"# ValaQuenta: notebook catalog\n\n{len(found)} notebooks. Kernels: " + ", ".join(f"`{k}` × {v}" for k, v in sorted(kernels.items())) + ".\n",
          (f"Last recorded execution (`tools/run_notebooks.py`, `docs/NOTEBOOK_RUN.json`): **{ran} of {len(runs)} ran clean**, {len(runs) - ran} failed; every failure is listed in its row. `:CALCULATED`.\n" if runs else "No execution has been recorded yet (`tools/run_notebooks.py`).\n"),
          "Each row links to the notebook, names its kernel, counts its cells, gives its last recorded execution and the synopsis the notebook itself carries (its first heading and first descriptive line). Notebooks with kernel `c` run C code in cells (the Jupyter C kernel; `jupyter kernelspec list` should show `c`); `python3` notebooks need the repository's own environment. A notebook's stored outputs are what was shown when it was last run: re-run it to check them.\n"]
    for d in sorted(rows):
        md.append(f"\n## `{d}/`\n\n| notebook | kernel | cells (code) | last run | synopsis |\n|---|---|---|---|---|")
        for name, p, k, n, c, st, syn in rows[d]:
            md.append(f"| [{name}]({p}) | `{k}` | {n} ({c}) | {st} | {syn} |")
    code = ('import json, os\nroot = os.path.abspath(".")          # run this notebook from the repository root\nSKIP = {".venv", "node_modules", ".git", ".ipynb_checkpoints", "site-packages", "_worktrees", "build", "venv", "__pycache__"}\nfound = []\n'
            'for r, dirs, files in os.walk(root):\n    dirs[:] = [d for d in dirs if d not in SKIP]\n    found += [os.path.relpath(os.path.join(r, f), root) for f in files if f.endswith(".ipynb") and f != "NOTEBOOK_CATALOG.ipynb"]\n'
            f'print(len(found), "notebooks on disk;", {len(found)}, "in this catalog when it was built")\n')
    nb = {"cells": [{"cell_type": "markdown", "metadata": {}, "source": "\n".join(md).splitlines(True)}, {"cell_type": "markdown", "metadata": {}, "source": ["### Check: does the catalog still match the disk?"]},
                    {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": code.splitlines(True)}],
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
    json.dump(nb, open(os.path.join(ROOT, "NOTEBOOK_CATALOG.ipynb"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote NOTEBOOK_CATALOG.ipynb:", len(found), "notebooks")


if __name__ == "__main__":
    main()
