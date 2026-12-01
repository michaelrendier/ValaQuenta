#!/usr/bin/env python3
"""tools/propagate_layout.py -- carry the 2026-11-30 restructure to every repository that names ValaQuenta code.

Rewrites, in .py .md .ipynb .sh .toml .yml .rst .txt files outside ValaQuenta:
    ValaQuenta.modules.<engine>   -> ValaQuenta.engines.<category>.<engine>      ValaQuenta/modules/<engine> -> ValaQuenta/engines/<category>/<engine>
    ValaQuenta.<loose file>       -> ValaQuenta.working.engines_pending.<file>   ValaQuenta/<loose>.py       -> ValaQuenta/working/engines_pending/<loose>.py
    ValaQuenta/code/noether_engine -> ValaQuenta/working/noether_engine
    python3 tools/propagate_layout.py            # dry run
    python3 tools/propagate_layout.py --apply    # rewrite the working tree; files with uncommitted changes are skipped and listed
Skipped: ContextPlease (it archives), archives, virtualenvs, _worktrees, Build, generated sites, the Tuning-the-Engine wikis. Nothing is committed here."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import restructure as R
PLACE = os.path.dirname(R.ROOT)
SKIP = {"_worktrees", "archive", "Archive", "Build", "ContextPlease", "lambeq_env", "__pycache__", ".git", "node_modules", ".venv", "venv", "ValaQuenta", "DataSets", "bins", "PTorrent", "zips-11-21-26", "Tuning-the-Engine", "hist_wiki", "_build"}
EXT = (".py", ".md", ".ipynb", ".sh", ".toml", ".yml", ".rst", ".txt", ".html", ".js")
names = "|".join(sorted(R.NEW, key=len, reverse=True)); loose = "|".join(R.LOOSE)
P1 = re.compile(r"ValaQuenta\.modules\.(%s)\b" % names)
P2 = re.compile(r"ValaQuenta/modules/(%s)\b" % names)
P3 = re.compile(r"ValaQuenta\.(%s)\b" % loose)
P4 = re.compile(r"ValaQuenta/(%s)\.py\b" % loose)
P5 = re.compile(r"ValaQuenta/code/noether_engine")
def rewrite(s):
    s = P1.sub(lambda m: f"ValaQuenta.engines.{R.NEW[m.group(1)]}.{m.group(1)}", s)
    s = P2.sub(lambda m: f"ValaQuenta/engines/{R.NEW[m.group(1)]}/{m.group(1)}", s)
    s = P3.sub(lambda m: f"ValaQuenta.working.engines_pending.{m.group(1)}", s)
    s = P4.sub(lambda m: f"ValaQuenta/working/engines_pending/{m.group(1)}.py", s)
    return P5.sub("ValaQuenta/working/noether_engine", s)
def dirty(repo):
    r = subprocess.run(["git", "-C", repo, "status", "--porcelain"], capture_output=True, text=True).stdout
    return {l[3:].split(" -> ")[-1].strip('"') for l in r.splitlines()}
def main(apply):
    total = 0
    for repo in sorted(os.listdir(PLACE)):
        top = os.path.join(PLACE, repo)
        if repo in SKIP or not os.path.isdir(os.path.join(top, ".git")): continue
        d = dirty(top); done, skipped = [], []
        for dp, dn, fn in os.walk(top):
            dn[:] = [x for x in dn if x not in SKIP]
            for f in fn:
                if not f.endswith(EXT): continue
                p = os.path.join(dp, f)
                if os.path.getsize(p) > 8_000_000: continue
                try: s = open(p, encoding="utf-8").read()
                except (UnicodeDecodeError, OSError): continue
                t = rewrite(s)
                if t == s: continue
                rel = os.path.relpath(p, top)
                if rel in d: skipped.append(rel); continue
                done.append(rel)
                if apply: open(p, "w", encoding="utf-8").write(t)
        if done or skipped:
            print(f"{repo}: {len(done)} files{' rewritten' if apply else ''}, {len(skipped)} skipped (uncommitted changes)" + "".join(f"\n    skipped {x}" for x in skipped[:6]))
            total += len(done)
            with open(os.path.join(PLACE, "ValaQuenta", "PROPAGATION_LEDGER.md"), "a") as L:
                if apply: L.write(f"- 2026-11-30 · layout restructure · {repo}: {len(done)} files rewritten, {len(skipped)} skipped\n")
    print("total", total)
main("--apply" in sys.argv)
