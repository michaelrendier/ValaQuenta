#!/usr/bin/env python3
"""falsifiability_table.py -- the per-engine table of the falsifiability sweep (2026-12-15): ratings from docs/FALSIFIABILITY_RATINGS.json (hand-written, with evidence),
metrics computed from the code and the tests (public functions, functions with no input, narrative-report functions, tests naming the engine, tests with a control or a
negative in their name). Writes markdown to stdout. Run with the ValaQuenta .venv:  python3 tools/falsifiability_table.py [--check]

Every metric is COMPUTED by this script; every rating and note is the assistant's reading, with the evidence column saying what was run.
"""
import ast
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CTRL = re.compile(r"def test_\w*(specimen|control|perturb|null|fails|negative|wrong|follows|cannot|not_)", re.I)


def engine_metrics(d):
    pub = zero = narr = 0
    for dp, dn, fn in os.walk(d):
        dn[:] = [x for x in dn if x != "__pycache__"]
        for f in fn:
            if not f.endswith(".py"):
                continue
            try:
                t = ast.parse(open(os.path.join(dp, f), encoding="utf-8", errors="replace").read())
            except SyntaxError:
                continue
            for n in t.body:
                if isinstance(n, ast.FunctionDef) and not n.name.startswith("_"):
                    pub += 1
                    required = [a for a in n.args.args[: len(n.args.args) - len(n.args.defaults)] if a.arg not in ("self", "cls")]
                    if not required:
                        zero += 1
                    if any(getattr(getattr(dec, "func", dec), "id", "") in ("_report_with_narrative", "report_with_narrative") for dec in n.decorator_list):
                        narr += 1
    return pub, zero, narr


def test_metrics(name):
    files = [f for f in glob.glob(os.path.join(ROOT, "tests", "test_*.py")) + glob.glob(os.path.join(ROOT, "Testing", "test_*.py"))
             if re.search(r"\b%s\b" % re.escape(name), open(f, encoding="utf-8", errors="replace").read())]
    n = c = 0
    for f in files:
        src = open(f, encoding="utf-8", errors="replace").read()
        n += len(re.findall(r"^def test_", src, re.M))
        c += len(CTRL.findall(src))
    return len(files), n, c


def main():
    data = json.load(open(os.path.join(ROOT, "docs", "FALSIFIABILITY_RATINGS.json"), encoding="utf-8"))
    rows = ["| engine | grade | depth | public fns / no-input / labelled narrative | test files / tests / with a control | what was run and found | register | next |", "|---|---|---|---|---|---|---|---|"]
    missing = []
    for cat in sorted(glob.glob(os.path.join(ROOT, "engines", "*"))):
        if not os.path.isdir(cat) or cat.endswith("__pycache__"):
            continue
        for d in sorted(glob.glob(os.path.join(cat, "*"))):
            if not os.path.isdir(d) or d.endswith("__pycache__"):
                continue
            key = os.path.relpath(d, os.path.join(ROOT, "engines"))
            r = data["engines"].get(key)
            if r is None:
                missing.append(key)
                continue
            pub, zero, narr = engine_metrics(d)
            tf, tn, tc = test_metrics(os.path.basename(d))
            rows.append(f"| `{key}` | **{r['grade']}** | {r['depth']} | {pub} / {zero} / {narr} | {tf} / {tn} / {tc} | {r['evidence']} | {r['aca']} | {r['next']} |")
    if "--check" in sys.argv:
        print("engines without a rating:", missing)
        return 1 if missing else 0
    print("\n".join(rows))
    if missing:
        print("\n<!-- engines without a rating: %s -->" % missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
