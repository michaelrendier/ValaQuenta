#!/usr/bin/env python3
"""tools/doc_facts.py -- the numbers the documentation states, computed from the repository, so that no number in a README or wiki index is typed by hand.

Every fact is a result this repository's own code produced (label ``:CALCULATED``) and carries the command that reproduces it. The blocks between
``<!-- facts:begin -->`` and ``<!-- facts:end -->`` in ``README.md`` and ``wiki/00_index.md`` are written by this tool; ``tests/test_doc_facts.py`` fails when a block differs
from the facts, or when a relative link in the README, the wiki or the docs points at a file that is not there.

    python3 tools/doc_facts.py            # print the facts
    python3 tools/doc_facts.py --apply    # rewrite the fact blocks
    python3 tools/doc_facts.py --check    # exit 1 if a block or a link is stale (the tests-collected line needs pytest; ``--quick`` skips it)
    python3 tools/doc_facts.py --links    # list the relative links that do not resolve
"""
from __future__ import annotations

import glob
import importlib.util
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARENT = os.path.dirname(ROOT)
sys.path.insert(0, PARENT)
BEGIN, END = "<!-- facts:begin -->", "<!-- facts:end -->"
TARGETS = [os.path.join(ROOT, "README.md"), os.path.join(ROOT, "wiki", "00_index.md")]


_REG = []


def _reg():
    """The registry, registered once per process."""
    if not _REG:
        from ValaQuenta.engine.registry import get_registry
        reg = get_registry()
        if not reg.list_modules():                      # in a test session another test may already have registered the engines
            from ValaQuenta.__main__ import _register_all
            reg = _register_all()
        _REG.append(reg)
    return _REG[0]


def _count(pattern):
    return len(glob.glob(os.path.join(ROOT, pattern), recursive=True))


def _notebooks():
    spec = importlib.util.spec_from_file_location("vq_rn", os.path.join(ROOT, "tools", "run_notebooks.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.all_notebooks()


def _runs():
    p = os.path.join(ROOT, "docs", "NOTEBOOK_RUN.json")
    if not os.path.exists(p):
        return "none recorded"
    R = json.load(open(p, encoding="utf-8"))
    ok = sum(1 for r in R if r["status"] == "ok")
    return f"{ok} of {len(R)} ran clean ({sum(r['code_cells'] for r in R if r['status'] == 'ok')} code cells), {sum(1 for r in R if r['status'] == 'UNRUNNABLE')} unrunnable here (external data), {sum(1 for r in R if r['status'] == 'ARCHIVED')} archived (frozen retracted originals, not meant to run), {sum(1 for r in R if r['status'] == 'FAILED')} failed"


def _secs():
    lines = open(os.path.join(ROOT, "paper", "ValaQuenta_Engineering_Whitepaper_DRAFT.md"), encoding="utf-8").read().splitlines()
    return sum(1 for l in lines if re.match(r"## [0-9]+[.] ", l)), sum(1 for l in lines if re.match(r"## [0-9]+[.] Engine ", l))


def facts(quick: bool = False) -> list:
    """The facts, as (what, value, how to reproduce it). Every value is computed here; none is typed."""
    import ValaQuenta
    reg = _reg()
    mods = reg.list_modules()
    eqs = sum(len(reg.list_equations(m)) for m in mods)
    floors = {}
    for m in mods:
        fl = reg.get_module(m).confidence_floor
        floors[fl] = floors.get(fl, 0) + 1
    manifests = _count("modules/*/manifest.json")
    libs = sorted(d for d in os.listdir(os.path.join(ROOT, "modules")) if os.path.isdir(os.path.join(ROOT, "modules", d)) and d != "__pycache__" and not os.path.exists(os.path.join(ROOT, "modules", d, "manifest.json")))
    spec = importlib.util.spec_from_file_location("vq_gi", os.path.join(ROOT, "gallery", "build_index.py"))
    gi = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gi)
    gpages = sum(len(gi.read(d)[2]) for d, _, _ in gi.ENGINES)
    out = [
        ("package version", ValaQuenta.__version__, "python3 -c 'import ValaQuenta; print(ValaQuenta.__version__)'"),
        ("registered engines", str(len(mods)), "python3 -c 'from ValaQuenta.__main__ import _register_all; print(len(_register_all().list_modules()))'"),
        ("registered equations", str(eqs), "sum of len(registry.list_equations(m)) over registry.list_modules()"),
        ("confidence floors of the engines", ", ".join(f"{k} {v}" for k, v in sorted(floors.items())), "registry.get_module(m).confidence_floor over registry.list_modules()"),
        ("module directories with a manifest", str(manifests), "ls modules/*/manifest.json | wc -l"),
        ("library directories (no manifest, imported by engines)", ", ".join(f"`{x}`" for x in libs), "directories of modules/ without manifest.json"),
        ("wiki pages", str(_count("wiki/*.md")), "ls wiki/*.md | wc -l"),
        ("toolbox pages (one per engine, generated)", str(_count("wiki/toolbox/*.md") - 1), "ls wiki/toolbox/*.md | wc -l, less the index"),
        ("notebooks", f"{len(_notebooks())}; last recorded execution: {_runs()}", "python3 tools/notebook_catalog.py; python3 tools/run_notebooks.py (docs/NOTEBOOK_RUN.json)"),
        ("engine galleries (no Clay)", f"{len(gi.ENGINES)} engines, {gpages} pages", "python3 gallery/build_index.py"),
        ("Clay Millennium Problems gallery (its own gallery)", f"{_count('gallery/clay_millennium/canvas2d_*.html')} pages", "ls gallery/clay_millennium/canvas2d_*.html | wc -l"),
        ("papers", f"1 engineering paper ({_secs()[0]} numbered sections, {_secs()[1]} of them engine sections) and {_count('paper/clay/*/PAPER.md')} Clay problem papers", "grep -c '^## [0-9]' paper/*.md; grep -c '^## [0-9]*[.] Engine' paper/*.md; ls paper/clay/*/PAPER.md"),
        ("test files", str(_count("tests/test_*.py")), "ls tests/test_*.py | wc -l"),
    ]
    if not quick:
        r = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"], cwd=ROOT, capture_output=True, text=True)
        m = re.search(r"(\d+) tests? collected", r.stdout + r.stderr)
        out.append(("tests collected", m.group(1) if m else "?", "python3 -m pytest --collect-only -q"))
    return out


EBEGIN, EEND = "<!-- engine-facts:begin -->", "<!-- engine-facts:end -->"


def _paper_sections():
    """{engine name: (section number, engine number)} read from the headings of the engineering paper."""
    out = {}
    for l in open(os.path.join(ROOT, "paper", "ValaQuenta_Engineering_Whitepaper_DRAFT.md"), encoding="utf-8"):
        m = re.match(r"## (\d+)\. Engine (\d+) · `([^`]+)`", l)
        if m:
            out[m.group(3).split("/")[-1].replace(".py", "")] = (m.group(1), m.group(2))
    return out


def _gallery_dir(m):
    spec = importlib.util.spec_from_file_location("vq_gi2", os.path.join(ROOT, "gallery", "build_index.py"))
    gi = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gi)
    return {name: (d, len(gi.read(d)[2])) for d, _, name in gi.ENGINES}.get(m)


def engine_block(reg, m) -> str:
    """The header facts of one engine's wiki page, read from the registry, the paper's headings and the galleries."""
    mod = reg.get_module(m)
    n = len(reg.list_equations(m))
    parts = [f"**Version:** {mod.version} · **Confidence floor:** {mod.confidence_floor} · **Equations:** {n}"]
    sec = _paper_sections().get(m)
    if sec:
        parts.append(f"**Paper:** [section {sec[0]} of the engineering paper (engine {sec[1]})](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md)")
    g = _gallery_dir(m)
    if g:
        parts.append(f"**Gallery:** [{g[1]} interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/{g[0]}/index.html)")
    elif m == "clay_millennium":
        parts.append("**Gallery:** [the Clay Millennium Problems gallery](https://michaelrendier.github.io/ValaQuenta/gallery/clay_millennium/index.html) (a gallery of its own)")
    parts.append("**Toolbox:** [every equation with its parameters](toolbox/{tb}.md)")
    return EBEGIN + "\n" + " · ".join(parts) + " · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`\n" + EEND


def _toolbox_name(m):
    hits = glob.glob(os.path.join(ROOT, "wiki", "toolbox", f"*_{m}.md"))
    return os.path.basename(hits[0])[:-3] if hits else None


def wiki_pages(reg):
    """{engine: (path, current text, text with the engine-facts block in place)} for every registered engine."""
    out = {}
    for m in reg.list_modules():
        path = os.path.join(ROOT, "wiki", f"{m}.md")
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        tb = _toolbox_name(m)
        blk = engine_block(reg, m).replace("{tb}", tb) if tb else engine_block(reg, m).replace(" · **Toolbox:** [every equation with its parameters](toolbox/{tb}.md)", "")
        if EBEGIN in text:
            i, j = text.index(EBEGIN), text.index(EEND) + len(EEND)
            new = text[:i] + blk + text[j:]
        else:
            lines = text.split("\n")
            k = next((i for i, l in enumerate(lines) if l.startswith("# ")), 0)
            head, rest = lines[:k + 1], lines[k + 1:]
            kept, seen = [], 0
            for l in rest:                                              # drop the hand-typed version and floor lines of the header region only
                if seen < 14 and re.match(r"\*\*(Version|Confidence floor):\*\*", l.strip()):
                    seen += 1
                    continue
                if seen < 14 and l.strip():
                    seen += 1
                kept.append(l)
            new = "\n".join(head + ["", blk] + kept)
        out[m] = (path, text, new)
    return out


def index_status(reg):
    """wiki/00_index.md with the Status cell of every engine row set to the engine's registry confidence floor: (path, current text, text)."""
    path = os.path.join(ROOT, "wiki", "00_index.md")
    text = open(path, encoding="utf-8").read()
    out = []
    for line in text.split("\n"):
        m = re.match(r"(\| \[([a-z0-9_]+)\.md\]\([a-z0-9_]+\.md\) \| [^|]*\| )([^|]*)(\|.*)", line)
        if m and m.group(2) in reg.list_modules():
            line = m.group(1) + reg.get_module(m.group(2)).confidence_floor + " " + m.group(4)
        out.append(line)
    return path, text, "\n".join(out)


def block(rows) -> str:
    lines = [BEGIN, "", "Computed from the repository by `tools/doc_facts.py` (every value is `:CALCULATED`; the command that reproduces it is in the last column; `tests/test_doc_facts.py` fails when this block drifts).", "",
             "| fact | value | reproduce |", "|---|---|---|"]
    lines += [f"| {a} | {b} | `{c}` |" for a, b, c in rows]
    lines += ["", END]
    return "\n".join(lines)


def current(path):
    s = open(path, encoding="utf-8").read()
    if BEGIN not in s:
        return None
    return s[s.index(BEGIN):s.index(END) + len(END)]


def apply(rows):
    b = block(rows)
    for p in TARGETS:
        s = open(p, encoding="utf-8").read()
        if BEGIN in s:
            i, j = s.index(BEGIN), s.index(END) + len(END)
            s = s[:i] + b + s[j:]
            open(p, "w", encoding="utf-8").write(s)
            print("updated", os.path.relpath(p, ROOT))
        else:
            print("no fact block in", os.path.relpath(p, ROOT), "(add the markers first)")
    n = 0
    for m, (path, old, new) in wiki_pages(_reg()).items():
        if old != new:
            open(path, "w", encoding="utf-8").write(new)
            n += 1
    print("engine wiki pages updated:", n)
    path, old, new = index_status(_reg())
    if old != new:
        open(path, "w", encoding="utf-8").write(new)
        print("wiki/00_index.md: engine status cells set to the registry floors")


def broken_links():
    """Relative links of README.md, wiki/*.md and docs/*.rst whose target is not a file or directory of the repository."""
    bad = []
    files = [os.path.join(ROOT, "README.md")] + glob.glob(os.path.join(ROOT, "wiki", "*.md")) + glob.glob(os.path.join(ROOT, "wiki", "toolbox", "*.md")) + glob.glob(os.path.join(ROOT, "INSTALL.md"))
    for f in files:
        base = os.path.dirname(f)
        in_code = False
        for n, line in enumerate(open(f, encoding="utf-8"), 1):
            if line.lstrip().startswith("```"):
                in_code = not in_code
            if in_code:
                continue
            for target in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"`[^`]*`", "", line)):               # links inside inline code are code, not links
                if re.match(r"[a-z]+:|#|mailto:", target):
                    continue
                t = target.split("#")[0]
                if t and not os.path.exists(os.path.normpath(os.path.join(base, t))):
                    bad.append((os.path.relpath(f, ROOT), n, target))
    return bad


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    rows = facts(quick)
    if "--links" in sys.argv:
        for b in broken_links():
            print("broken link:", b)
        sys.exit(0)
    if "--apply" in sys.argv:
        apply(rows)
    elif "--check" in sys.argv:
        b = block(rows)
        stale = [os.path.relpath(p, ROOT) for p in TARGETS if current(p) != b]
        stale += [os.path.relpath(path, ROOT) for m, (path, old, new) in wiki_pages(_reg()).items() if old != new]
        links = broken_links()
        ip, io, inew = index_status(_reg())
        if io != inew:
            stale.append("wiki/00_index.md (engine status cells)")
        for s in stale:
            print("stale fact block:", s)
        for l in links:
            print("broken link:", l)
        sys.exit(1 if stale or links else 0)
    else:
        for a, b, c in rows:
            print(f"{a}: {b}   [{c}]")
