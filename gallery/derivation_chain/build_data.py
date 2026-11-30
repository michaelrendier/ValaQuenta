#!/usr/bin/env python3
"""build_data.py -- bakes dc_data.js for the derivation_chain gallery from the Python engine (derivation_chain 0.2), so every page compares its own JavaScript
with the engine. Run from the repository root with the .venv:  python3 gallery/derivation_chain/build_data.py"""
import json
import math
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.riemann_and_primes.derivation_chain import maths as D
from ValaQuenta.engines.operators.h_rb_hat import maths as H

mp.mp.dps = 30
LN10 = math.log(10.0)
A_PI = D.A_PI
TAUT = A_PI / LN10

# ---- 1: the conjugate-blind check -------------------------------------------------------------------
ts = [round(0.1 * k, 1) for k in range(0, 401)]                                  # t from 0 to 40
xi_abs = [float(abs(D._xi(mp.mpc(0.5, t)))) for t in ts]
eul = [float(abs(H.euler_product(0.5, t, 15))) for t in ts]
eul_neg = [float(abs(H.euler_product(0.5, -t, 15))) for t in ts]
zeros = [float(g) for g in H.RIEMANN_ZEROS[:8]]
xipairs = []
for s in (complex(0.3, 14.0), complex(2.2, 5.0), complex(0.45, 30.0), complex(-1.3, 2.0)):
    a, b = D._xi(s), D._xi(1 - s)
    xipairs.append({"s": [s.real, s.imag], "xi": [float(a.real), float(a.imag)], "xi_1ms": [float(b.real), float(b.imag)]})
conj = {"t": ts, "xi_abs": xi_abs, "euler15": eul, "euler15_neg": eul_neg, "zeros": zeros, "xipairs": xipairs, "primes": list(H.PRIMES[:15])}

# ---- 2: the gap as a function of the typed d* ---------------------------------------------------------
ds = [0.2455 + 0.00005 * k for k in range(0, 31)]                                # 0.2455 .. 0.2470
gap = {"A_PI": A_PI, "ln10": LN10, "taut": TAUT, "working": 0.246, "d": ds, "gap": [A_PI - d * LN10 for d in ds], "GAP_working": D.GAP}

# ---- 3: the d* tower look-elsewhere count --------------------------------------------------------------
tw = D.tower_weight_null(n_random=20000, seed=3)
vals = tw["values"]
names = list(vals.keys())
best = tw["closest_distance"]
# the same count on a uniform grid of targets in [1, 4] (deterministic, so the page can reproduce it)
grid = [1.0 + 3.0 * k / 2999.0 for k in range(3000)]
fr = sum(1 for t in grid if min(abs(v - t) for v in vals.values()) <= best + 1e-12) / len(grid)
nearest = [min(abs(v - t) for v in vals.values()) for t in grid]
bins = [0] * 30
for x in nearest:
    bins[min(29, int(x / 0.02))] += 1                                            # 0 .. 0.6 in 0.02 steps
tower = {"names": names, "values": [vals[k] for k in names], "ln10": LN10, "dstar_working": D.D_STAR, "closest": tw["closest"], "closest_distance": best,
         "fraction_grid": fr, "fraction_random_python": tw["fraction_random_targets_as_close"], "hist": bins, "grid_n": len(grid),
         "engine_three": [[c["hypothesis"], c["value"], c["residual"]] for c in D.d_star_tower_ln10()["candidates"]]}

# ---- 4: curves, ranks, L-function centres --------------------------------------------------------------
from cypari import pari
curves = []
for label, ainv, typed in (("y²=x³−x", [0, 0, 0, -1, 0], 0), ("y²+y=x³−x", [0, 0, 1, -1, 0], 1), ("y²+y=x³−7x+6", [0, 0, 1, -7, 6], 3), ("y²=x³−x²−2x", [0, -1, 0, -2, 0], 1)):
    E = pari.ellinit(ainv)
    a1, a2, a3, a4, a6 = ainv
    rk = pari.ellrank(E); ar = pari.ellanalyticrank(E)
    xs = [-3.0 + 0.01 * k for k in range(0, 1023)]
    branches = []
    for x in xs:
        rhs = x ** 3 + a2 * x * x + a4 * x + a6
        disc = a3 * a3 + 4 * rhs
        if disc >= 0:
            y1 = (-a3 + math.sqrt(disc)) / 2; y2 = (-a3 - math.sqrt(disc)) / 2
            branches.append([x, y1, y2])
    pts = []
    try:
        gens = [E.ellgenerators()] if False else list(pari.ellrank(E)[3])
    except Exception:
        gens = []
    cand = []
    for g in gens:
        for n in range(1, 4):
            q = pari.ellmul(E, g, n)
            if len(q) == 2:
                cand.append(q)
    tors = pari.elltors(E)
    for g in (list(tors[2]) if len(tors) > 2 else []):
        for n in range(1, int(tors[0]) + 1):
            q = pari.ellmul(E, g, n)
            if len(q) == 2:
                cand.append(q)
    seen = set()
    for q in cand:
        key = (str(q[0]), str(q[1]))
        if key in seen:
            continue
        seen.add(key)
        pts.append({"x": float(q[0]), "y": float(q[1]), "xs": str(q[0]), "ys": str(q[1])})
    curves.append({"label": label, "ainvs": ainv, "conductor": int(pari.ellglobalred(E)[0]), "rank_lo": int(rk[0]), "rank_hi": int(rk[1]), "analytic_rank": int(ar[0]),
                   "typed": typed, "branches": branches, "points": pts})
Lz = pari.lfuncreate(1); LE = pari.lfuncreate(pari.ellinit([0, 0, 0, -1, 0]))
sz = [0.1 + 0.8 * k / 40 for k in range(41)]
se = [0.0 + 2.0 * k / 40 for k in range(1, 40)]
lam = {"zeta": {"s": sz, "Lambda": [float(pari.lfunlambda(Lz, pari(s))) for s in sz], "k": 1},
       "E32": {"s": se, "Lambda": [float(pari.lfunlambda(LE, pari(s))) for s in se], "k": 2}}
ranks = {"curves": curves, "lambda": lam}

# ---- 5: the ln 10 landscape (cone / terraces / spiral) ---------------------------------------------------
N = 6
land = {"A_PI": A_PI, "ln10": LN10, "taut": TAUT, "working": 0.246, "N": N, "step_per_decade": 1.0 / TAUT,
        "faces": {"Boundary": {"value": TAUT, "note": "d* = 0.24631 (the working value in the code is 0.24600)"}, "Stability": {"value": None, "note": "d*_RG: dimension 8; numeric OPEN, no closed form, no number is drawn"},
                  "Flow": {"value": TAUT, "note": "d*_taut = Omega/ln10: one step of r"}, "Translator": {"value": A_PI, "note": "d*_ln(10) = d* ln10 = Omega: the rise per step in nats"}},
        "X_star": math.exp(A_PI), "log10_Xstar": math.log10(math.exp(A_PI)), "lnXstar": A_PI}
spiral = []
for dval in (TAUT, 0.246):
    pts = []
    for k in range(0, 241):
        u = N * A_PI * k / 240.0                                                 # u = ln x in nats, 0 .. N*Omega
        pts.append([u / LN10, dval * u, u])                                      # (radius in digits, phase, height in nats)
    spiral.append({"d": dval, "pts": pts, "bearing_deg": math.degrees(math.atan(dval))})
land["spiral"] = spiral
land["gap_per_step"] = D.GAP

data = {"conj": conj, "gap": gap, "tower": tower, "ranks": ranks, "land": land}
open(os.path.join(HERE, "dc_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/riemann_and_primes/derivation_chain (0.2). Do not edit.\nwindow.DCDATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("wrote dc_data.js:", len(ts), "t-samples,", len(names), "weights,", len(curves), "curves,", sum(len(c["points"]) for c in curves), "rational points")
