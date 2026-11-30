#!/usr/bin/env python3
"""tools/sync_engine_tables.py -- refresh the engine tables of the README and of Ainulindale's overview page from the registry.

Two hand-kept tables list every engine with its version, number of equations and confidence floor:

* ``ValaQuenta/README.md``              ``| `name` | display | N | FLOOR | links |``
* ``Ainulindale/wiki/01_overview.md``   ``| `name` | VERSION | N | FLOOR | link |``

They drifted from the registry (Clean House 2026-11-29: about a dozen rows). The registry is the single source: this tool reads
``version``, ``len(formulary())`` and ``confidence_floor`` from each engine's registry class and rewrites ONLY those cells of rows that already exist
(no row is added or removed, no other text is touched).

    python3 tools/sync_engine_tables.py            # dry run: list the rows that would change
    python3 tools/sync_engine_tables.py --apply    # rewrite them
"""
from __future__ import annotations

import argparse
import importlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # .../ValaQuenta
PARENT = os.path.dirname(ROOT)                                              # .../ThePlace
sys.path.insert(0, PARENT)


def registry_rows():
    """Return {engine: (version, n_equations, floor)} for every engine whose manifest names a registry class."""
    out, skipped = {}, []
    sys.path.insert(0, os.path.dirname(ROOT))
    from ValaQuenta.engine.layout import engine_dirs
    for name, d in sorted(engine_dirs().items()):
        mf = os.path.join(d, "manifest.json")
        if not os.path.isfile(mf):
            continue
        try:
            entry = json.load(open(mf, encoding="utf-8"))["entry"]
            mod = importlib.import_module(f"ValaQuenta.modules.{name}")
            m = getattr(mod, entry["class"])()
            out[name] = (str(m.version), len(m.formulary()), str(m.confidence_floor))
        except Exception as e:                                              # an engine without a registry class is reported, not guessed
            skipped.append((name, type(e).__name__))
    return out, skipped


def rewrite(path, pattern, make, rows, apply):
    """Rewrite the matching rows of ``path``; ``pattern`` has groups for the cells and ``make`` rebuilds the row from the registry values."""
    text = open(path, encoding="utf-8").read()
    changes = []

    def fix(m):
        name = m.group("name")
        if name not in rows:
            return m.group(0)
        new = make(m, *rows[name])
        if new != m.group(0):
            changes.append((name, m.group(0), new))
        return new

    new_text = re.sub(pattern, fix, text, flags=re.M)
    if apply and changes:
        open(path, "w", encoding="utf-8").write(new_text)
    return changes


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    rows, skipped = registry_rows()
    targets = [
        (os.path.join(ROOT, "README.md"),
         r"^(?P<a>\| `(?P<name>[A-Za-z0-9_]+)` \| [^|]*\| )(?P<n>\d+)( \| )(?P<f>[A-Z_:]+)( \|.*)$",
         lambda m, v, n, f: f"{m.group('a')}{n} | {f} |{m.group(0).split('|', 5)[5]}"),
        (os.path.join(PARENT, "Ainulindale", "wiki", "01_overview.md"),
         r"^(?P<a>\| `(?P<name>[A-Za-z0-9_]+)` \| )(?P<v>[0-9.]+)( \| )(?P<n>\d+)( \| )(?P<f>[A-Z_:]+)( \|.*)$",
         lambda m, v, n, f: f"{m.group('a')}{v} | {n} | {f} |{m.group(0).split('|', 5)[5]}"),
    ]
    total = 0
    for path, pat, make in targets:
        if not os.path.isfile(path):
            print(f"missing: {path}")
            continue
        ch = rewrite(path, pat, make, rows, a.apply)
        total += len(ch)
        for name, old, new in ch:
            print(f"{os.path.relpath(path, PARENT)}: {name}\n    - {old}\n    + {new}")
    print(f"{'rewrote' if a.apply else 'would rewrite'} {total} row(s); engines without a registry class (not touched): "
          + (", ".join(f"{n} ({e})" for n, e in skipped) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
