#!/usr/bin/env python3
"""build_data.py -- bakes pd_data.js for the pi_derivations gallery from the Python engines (pi_derivations 0.2, circle_atlas 0.2), so every page compares its own
JavaScript with the engine. Run from the repo root with the .venv:  python3 gallery/pi_derivations/build_data.py"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.foundations.pi_derivations import maths as P
from ValaQuenta.engines.foundations.circle_atlas import maths as A

routes = []
for k in P.ROUTES:
    d = P.derive(k)
    v = d["value"]
    routes.append({"id": k, "name": d["name"], "kind": d["kind"], "circle_in": d["circle_in"], "face": d["face"], "measured": d["measured"], "needs": d["needs"],
                   "value": (v if isinstance(v, str) else (None if v != v else float(v))), "error": None if d["error"] != d["error"] else float(d["error"])})
N = [10, 100, 1000, 10000]
series = {"gregory_leibniz": {n: P.gregory_leibniz(terms=n) for n in N}, "madhava": {n: P.madhava(terms=n) for n in (2, 4, 8, 16, 30)},
          "machin": {n: P.machin(terms=n) for n in (1, 2, 4, 8, 16)}, "wallis": {n: P.wallis(terms=n) for n in N}, "viete": {n: P.viete(factors=n) for n in (1, 2, 4, 8, 16, 32)},
          "basel": {n: P.basel(terms=n) for n in N}, "gauss_legendre": {n: P.gauss_legendre(iterations=n) for n in (1, 2, 3, 4)}}
archimedes = {n: P.archimedes(doublings=n) for n in range(0, 16)}
gauss = {M: P.gauss_circle_divisors(M) for M in (100, 1000, 10000, 100000)}
jac4 = {M: P.jacobi_four_squares(M) for M in (100, 1000, 10000)}
V = P.ball_volumes(14, 60)
zeros = P._zero_heights(400)
cs = []
for n, g in enumerate(zeros, start=1):
    lo, hi = 1.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2
        N_ = (g / mid) * (math.log(g / mid) - 1) + 7 / 8
        lo, hi = (mid, hi) if N_ > n - 0.5 else (lo, mid)
    cs.append((lo + hi) / 2)
half = cs[len(cs) // 2:]
zero_density = {"zeros": zeros, "c_estimate_half": sum(half) / len(half), "pi_estimate": sum(half) / len(half) / 2}
zeven = {n: P.zeta_even_bernoulli(n) for n in range(2, 11)}
gc = A.gasket_count(1499); sm = A.gasket_smith_chart()
sweeps = {"flat_h1e-3": P.straight_line_sweep(h=1e-3), "eps": {e: P._schwarzschild_sweep(e, 1e-3) for e in (0.004, 0.002, 0.001, 0.0005)},
          "limit_h1e-3": P.schwarzschild_sweep_limit(h=1e-3), "bcrit": 3 * math.sqrt(3)}
data = {"routes": routes, "series": series, "archimedes": archimedes, "gauss_circle": gauss, "jacobi_four": jac4, "ball_volumes": V, "zero_density": zero_density, "zeta_even": zeven,
        "stefan_boltzmann_20000": P.stefan_boltzmann(steps=20000), "hopf_h1e-3": P.hopf_fibre_period(h=1e-3), "sign_half_turn": P.sign_half_turn(), "zero_divisor_circle": P.zero_divisor_circle(),
        "sweeps": sweeps, "gasket": {"count_1499": gc["inner_circles"], "with_outer": gc["with_outer"], "cited": A.CITED_PHYSMAGIC["circles"], "sum_r2": gc["sum_r_squared"]},
        "smith": {"chain_bends": sm["chain_bends"], "direct_map_residual": sm["direct_map_residual"], "tangencies_residual": sm["tangencies_on_r1_circle_residual"]},
        "kind_counts": {k: len(v) for k, v in P.kind_audit().items()}}
open(os.path.join(HERE, "pd_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/foundations/pi_derivations (0.2) and circle_atlas (0.2). Do not edit.\nwindow.PDDATA = " + json.dumps(data, default=str) + ";\n")
print("wrote pd_data.js:", len(routes), "routes,", len(zeros), "zeros,", len(V), "ball volumes")
