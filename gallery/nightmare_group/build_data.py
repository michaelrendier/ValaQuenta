#!/usr/bin/env python3
"""gallery/nightmare_group/build_data.py -- bakes ng_data.js: everything the nightmare_group pages show, computed by the Python engine (ValaQuenta.engines.number_theory_and_crypto.nightmare_group)
and, for the zeros-free parts, by its own routines. The pages recompute the same numbers in the browser and compare. Run:  python3 gallery/nightmare_group/build_data.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import data as DT
c = N.schellekens_census(); lat = set(c["lattice_entries"]); sm = N.slot_map(16)
rows = []
for r in c["rows"]:
    no = r["no"]; Nn = r["N"]; kind = "moonshine" if no == 0 else "leech" if no == 1 else "lattice" if no in lat else "sibling"
    rows.append(dict(no=no, N=Nn, label=N.label(no), r=(Nn - 24) / 24, kind=kind, comp=r["components"]))
nie = [x for x in rows if x["kind"] == "lattice"]
theta = {x["N"] - 24: dict(theta=N.theta_niemeier(x["N"] - 24, 5), chi=N.lattice_voa_character(x["N"] - 24, 4), label=x["label"]) for x in nie}
theta[0] = dict(theta=N.theta_niemeier(0, 5), chi=N.lattice_voa_character(0, 4), label="Leech")
ms = N.monster_order_from_degrees(); ss = N.supersingular_primes_by_genus(300); hg = N.heegner_j_values()
fer = {}
for n in (3, 4, 5):
    g = (n - 1) * (n - 2) // 2; rowsn = []
    for p in N.prime_sieve(130) if hasattr(N, "prime_sieve") else [q for q in range(2, 131) if all(q % d for d in range(2, int(q ** .5) + 1))]:
        if n % p == 0: continue
        aff = N.fermat_affine_count_bruteforce(p, n); rowsn.append([p, aff])
    fer[n] = dict(genus=g, counts=rowsn, exceptional=N.fermat_exceptional_primes(n)["exceptional_primes"])
cub = []
from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
for p in [q for q in range(2, 200) if all(q % d for d in range(2, int(q ** .5) + 1)) and q != 3]: cub.append([p, CM.ec_ap((0, 0, 1, 0, -7), p)])
out = dict(rows=rows, slot16={str(k): v for k, v in sm["by_residue"].items()}, gap=sm["gap"], theta=theta, jcoef=N.j_coefficients(8), kiss=N.leech_kissing_number(), degrees=[str(x) for x in DT.MONSTER_DEGREES], order=str(ms["order"]),
           factorisation={str(k): v for k, v in ms["factorisation"].items()}, primes15=ms["primes"], supersingular=ss["primes"], genus={str(k): v for k, v in ss["genus"].items()},
           heegner=[dict(D=d, j=str(hg["rows"][d]["j"])) for d in hg["discriminants"]], e_resid=float(__import__("mpmath").exp(__import__("mpmath").pi*__import__("mpmath").sqrt(163))-640320**3-744) if (__import__("mpmath").mp.__setattr__("dps",60) or True) else 0, fermat=fer, cubic=cub)
open(os.path.join(HERE, "ng_data.js"), "w", encoding="utf-8").write("window.NGDATA = " + json.dumps(out, ensure_ascii=False) + ";\n"); print("ng_data.js", os.path.getsize(os.path.join(HERE, "ng_data.js")), "bytes")
