#!/usr/bin/env python3
"""tools/restructure.py -- the 2026-11-30 restructure of ValaQuenta (RESTRUCTURE_PROPOSAL.md, approved by the author): every engine under ``engines/<category>/<engine>/``, the loose
engine files under ``working/engines_pending/``, ``code/`` under ``working/``, stragglers under ``misc/``.  Runs ``git mv`` so history follows, rewrites every relative import of the moved
files from the old location to the new one, rewrites the dotted names ``ValaQuenta.modules.X`` / ``.modules.X`` and the path names ``modules/X`` in the text files of the repository, and
leaves ``modules/__init__.py`` as an alias shim (old names keep importing for one release).

    python3 tools/restructure.py            # dry run: prints the plan
    python3 tools/restructure.py --apply
"""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = {
 "foundations": ["constants", "add_scale_sign", "bracketing_firing_order", "scale", "units", "t32_nilpotency", "pi_derivations", "circle_atlas"],
 "sedenion_algebra": ["box_kite", "emerger", "hypergon_constructibility", "tier8_sedenion", "angular_rank"],
 "operators": ["h_rb_hat", "inversion", "oblique_gear", "singularity_null", "sigma_expansion", "inductive_onset_residual", "prime_gauge_field"],
 "riemann_and_primes": ["two_trees", "berry_keating", "zeta_uns_path", "spectral_primes", "aizawa_attractor", "archimedes_screw", "derivation_chain", "clay_millennium"],
 "physics": ["relativity", "lagrangian", "lagrangian_sm", "noether", "noether_information", "witches_hat", "desitter_cavitation", "sigma_cavitation", "spherical", "l_io_photon_path", "ptycho_weak_lensing", "jwst", "tier6_physics", "tier7_cosmos"],
 "number_theory_and_crypto": ["nightmare_group", "addition_matrix", "udeo_crypto", "turing_diagonal"],
 "language_and_semantics": ["hyperwebster", "translator_common", "translator_discocat", "translator_vsa", "basile"],
 "statistics_and_signal": ["bell_curve", "sonification"],
 "chemistry": ["tier9_chem"],
}
NEW = {m: c for c, ms in CATS.items() for m in ms}
LOOSE = ["bao_mass_gap", "capacitor", "corpus", "fixed_point", "galactic_cavity", "hamiltonian", "lexicon", "noether", "prime_gate", "semantic_domain", "semantic_word", "telperion", "understand", "zero_lattice"]
def dotted(m): return f"ValaQuenta.engines.{NEW[m]}.{m}"
def target(abs_name):
    """map an absolute dotted name under the old layout to the new layout"""
    p = abs_name.split(".")
    if p[:2] == ["ValaQuenta", "modules"] and len(p) > 2 and p[2] in NEW:
        return ["ValaQuenta", "engines", NEW[p[2]], p[2]] + p[3:]
    if len(p) >= 2 and p[0] == "ValaQuenta" and p[1] in LOOSE:
        return ["ValaQuenta", "working", "engines_pending", p[1]] + p[2:]
    return p
def run(*a): subprocess.run(a, cwd=ROOT, check=True)
def moves():
    mv = [(f"modules/{m}", f"engines/{c}/{m}") for m, c in NEW.items()] + [(f"{f}.py", f"working/engines_pending/{f}.py") for f in LOOSE]
    mv += [("code/noether_engine", "working/noether_engine"), ("ZeroLattice", "misc/ZeroLattice"), ("addenda", "misc/addenda"), ("experiments", "working/experiments")]
    return mv
def fix_relative(path, old_pkg, new_pkg):
    s = open(path, encoding="utf-8").read()
    def rep(m):
        dots, name, tail = m.group(2), m.group(3), m.group(4)
        base = old_pkg.split(".")
        up = base[:len(base) - (len(dots) - 1)] if len(dots) > 1 else base
        absn = ".".join(up + ([name] if name else []))
        tgt = target(absn); np = new_pkg.split(".")
        k = 0
        while k < len(np) and k < len(tgt) and np[k] == tgt[k]: k += 1
        nd = "." * (len(np) - k + 1); rest = ".".join(tgt[k:])
        return f"{m.group(1)}from {nd}{rest}{' ' if rest else ''}import{tail}" if rest else f"{m.group(1)}from {nd} import{tail}"
    s2 = re.sub(r"(?m)^(\s*)from (\.+)([\w.]*) import(.*)$", lambda m: rep(m) if m.group(2) else m.group(0), s)
    if s2 != s: open(path, "w", encoding="utf-8").write(s2)
    return s2 != s
def main(apply):
    mv = moves()
    for a, b in mv: print(("mv " if os.path.exists(os.path.join(ROOT, a)) else "MISSING ") + a, "->", b)
    if not apply: return
    # 1. relative imports of the files that move (computed against the OLD location, written after the move)
    jobs = []
    for a, b in mv:
        src = os.path.join(ROOT, a)
        files = [src] if os.path.isfile(src) else [os.path.join(d, f) for d, _, fs in os.walk(src) for f in fs if f.endswith(".py")]
        for f in files:
            rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
            old_pkg = "ValaQuenta." + ".".join(rel.split("/")[:-1]) if "/" in rel else "ValaQuenta"
            newrel = b + rel[len(a):]
            new_pkg = "ValaQuenta." + ".".join(newrel.split("/")[:-1]) if "/" in newrel else "ValaQuenta"
            jobs.append((rel, newrel, old_pkg.rstrip("."), new_pkg.rstrip(".")))
    for c in list(CATS) + []: os.makedirs(os.path.join(ROOT, "engines", c), exist_ok=True)
    for d in ("working/engines_pending", "misc"): os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    for a, b in mv:
        if os.path.exists(os.path.join(ROOT, a)): run("git", "mv", a, b)
    n = 0
    for rel, newrel, op, np_ in jobs:
        if fix_relative(os.path.join(ROOT, newrel), op, np_): n += 1
    print("relative imports rewritten in", n, "files")
    for d in ["engines"] + [f"engines/{c}" for c in CATS] + ["working", "working/engines_pending", "misc"]:
        p = os.path.join(ROOT, d, "__init__.py")
        if not os.path.exists(p): open(p, "w").write('"""%s: see RESTRUCTURE_PROPOSAL.md."""\n' % d)
    # 2. dotted and path names in text files
    pat_d = re.compile(r"((?:ValaQuenta)?(?:\.\.+|\.)?)modules\.(%s)\b" % "|".join(sorted(NEW, key=len, reverse=True)))
    pat_p = re.compile(r"(?<![\w.])((?:ValaQuenta/)?)modules/(%s)\b" % "|".join(sorted(NEW, key=len, reverse=True)))
    pat_l = re.compile(r"ValaQuenta\.(%s)\b" % "|".join(LOOSE))
    skip = ("/archive/", "/.git/", "/build/", "/docs/_build/", "/.venv/", "/__pycache__/", "/valaquenta.egg-info/", "/thumbs/")
    ext = (".py", ".md", ".rst", ".ipynb", ".json", ".toml", ".yml", ".yaml", ".txt", ".sh", ".cfg", ".html")
    changed = 0
    for d, dirs, fs in os.walk(ROOT):
        if any(x in d + "/" for x in skip): continue
        for f in fs:
            p = os.path.join(d, f)
            if not f.endswith(ext) or f in ("restructure.py", "RESTRUCTURE_PROPOSAL.md", "RESTRUCTURE_CHANGELOG.md", "NOTEBOOK_RUN.json") or os.path.getsize(p) > 5_000_000: continue
            try: s = open(p, encoding="utf-8").read()
            except UnicodeDecodeError: continue
            t = pat_d.sub(lambda m: f"{m.group(1)}engines.{NEW[m.group(2)]}.{m.group(2)}", s)
            t = pat_p.sub(lambda m: f"{m.group(1)}engines/{NEW[m.group(2)]}/{m.group(2)}", t)
            t = pat_l.sub(lambda m: f"ValaQuenta.working.engines_pending.{m.group(1)}", t)
            if t != s: open(p, "w", encoding="utf-8").write(t); changed += 1
    print("text files rewritten:", changed)
if __name__ == "__main__": main("--apply" in sys.argv)
