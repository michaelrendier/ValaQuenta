#!/usr/bin/env python3
"""build_data.py -- bakes clay_data.js for the clay_millennium gallery from the Python engine (clay_millennium, Clean House 2026-11-29) and mpmath, so every page compares
its own JavaScript with the engine. One key per problem (riemann now; the others are added as each problem is done).
Run from the repository root with the .venv:  python3 gallery/clay_millennium/build_data.py"""
import json
import math
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.modules.clay_millennium import maths as M
from ValaQuenta.modules.inductive_onset_residual import maths as IO

mp.mp.dps = 20
WHICH = sys.argv[1:] or ["riemann", "yangmills", "navierstokes"]                # python3 build_data.py [problem ...]: only those are recomputed, the others are kept
OUT = os.path.join(HERE, "clay_data.js")
data = {}
if os.path.exists(OUT):
    _r = open(OUT, encoding="utf-8").read()
    data = json.loads(_r[_r.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_r.rindex(";")])

if "riemann" in WHICH:
    # ---- Riemann ------------------------------------------------------------------------------------------------
    Z = M._zeros(300)
    SG = [round(0.025 * i, 3) for i in range(41)]
    TG = [round(0.5 + 0.5 * j, 3) for j in range(120)]                        # t = 0.5 .. 60
    grid = [[round(float(mp.log10(abs(mp.zeta(mp.mpc(s, t))))), 4) for t in TG] for s in SG]
    zt = [round(0.1 * k, 1) for k in range(1, 1001)]                           # t = 0.1 .. 100
    zval = [round(float(mp.siegelz(t)), 6) for t in zt]
    pts = [(0.5, 20.0), (0.3, 7.1), (0.8, 2.5), (1.5, 40.0)]
    zeta_pts = [[s, t, float(mp.zeta(mp.mpc(s, t)).real), float(mp.zeta(mp.mpc(s, t)).imag)] for s, t in pts]
    X0 = 10.5
    psi_n = lambda x, n: (lambda s: x - s - math.log(2 * math.pi) - 0.5 * math.log(1 - x ** -2))(
        sum(2.0 * math.sqrt(x) * (0.5 * math.cos(g * math.log(x)) + g * math.sin(g * math.log(x))) / (0.25 + g * g) for g in Z[:n]))
    data["riemann"] = {
        "zeros": Z, "sigmas": SG, "ts": TG, "grid": grid, "zt": zt, "zval": zval,
        "check": {"zeta": zeta_pts, "theta30": float(mp.siegeltheta(30)), "Z30": float(mp.siegelz(30)), "Z50": float(mp.siegelz(50)),
                  "psi_exact_10p5": IO._psi_exact(X0), "psi_20_10p5": psi_n(X0, 20), "psi_100_10p5": psi_n(X0, 100), "psi_0_10p5": psi_n(X0, 0),
                  "gue_surmise_1": 32 / math.pi ** 2 * math.exp(-4 / math.pi), "hadamard": M.rh_hadamard_heartbeat(100)["closed_form"]},
    }
if "yangmills" in WHICH:
    inst = M.ym_instanton(1.0)
    run = {str(N): M.ym_running_coupling(N) for N in (2, 3)}
    u1 = M.ym_u1_2d(1.5, L=8, sweeps=3000, therm=300)
    su2_loops = {}
    for b in (1.0, 1.5, 2.0):
        r = M.ym_su2_lattice(b, L=6, sweeps=300, therm=60, d=4, rmax=3)
        su2_loops[str(b)] = {"plaquette": r["plaquette"], "loops": {f"{k[0]},{k[1]}": v for k, v in r["loops"].items()}}
    scan = []
    for b in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0):
        r = M.ym_su2_lattice(b, L=4, sweeps=150, therm=40, d=4)
        scan.append([b, r["plaquette"][0], r["plaquette"][1]])
    su2_2d = M.ym_su2_lattice(1.0, L=8, sweeps=800, therm=100, d=2)
    data["yangmills"] = {
        "instanton": {"rho": 1.0, "action": inst["action"], "charge": inst["charge"], "density_at": [[0.3, -0.2, 0.5, 0.1, 0.25 * 192.0 / (0.3 ** 2 + 0.2 ** 2 + 0.5 ** 2 + 0.1 ** 2 + 1.0) ** 4]]},
        "running": {N: {"b0": r["b0"], "Lambda": r["Lambda"], "flow": r["flow"]} for N, r in run.items()},
        "u1": {"beta": 1.5, "plaquette_exact": u1["plaquette_exact"], "string_tension": u1["string_tension_exact"], "loops": {f"{k[0]},{k[1]}": v for k, v in u1["loops"].items()}},
        "su2_4d": su2_loops, "plaq_scan": scan,
        "su2_2d": {"beta": 1.0, "plaquette": su2_2d["plaquette"], "loops": {f"{k[0]},{k[1]}": v for k, v in su2_2d["loops"].items()}},
    }
# ---- Navier-Stokes ------------------------------------------------------------------------------------------
if "navierstokes" in WHICH:
    import numpy as np
    TG = {}
    for nu, N in ((0.02, 32), (0.01, 32), (0.005, 48)):
        r = M.ns_tg3d(nu, N=N, T=10.0, dt=0.02 if nu > 0.005 else 0.015, every=5, spec_every=100)
        TG[str(nu)] = {"N": N, "t": r["t"], "E": r["E"], "Z": r["Z"], "wmax": r["max_vorticity"], "spectra": [[t, sp] for t, sp in r["spectra"]],
                       "identity": r["energy_identity_residual"], "resolution": r["resolution_ratio"]}
    v2 = M.ns_vorticity_2d(0.002, N=64, times=(0.0, 1.0, 2.0, 4.0, 7.0, 12.0, 20.0, 40.0), dt=0.01)
    slopes = {str(nu): M.ns_burgers_slope(nu, tmax=3.0, nt=100) for nu in (0.1, 0.05, 0.02)}
    xs = [0.0, 0.5, 1.0, 2.0, 3.0, 4.5, 6.0]
    bur = {"x": xs, "cases": [[nu, t, [float(v) for v in M.ns_burgers_exact(np.array(xs), t, nu)]] for nu in (0.05, 0.02) for t in (0.5, 1.0, 1.5, 2.5)]}
    data["navierstokes"] = {
        "tg3d": TG, "vort2d": {"nu": v2["nu"], "N": v2["N"], "snapshots": {str(k): v for k, v in v2["snapshots"].items()}, "t": v2["t"], "E": v2["E"], "Z": v2["Z"]},
        "burgers_slopes": {k: {"times": v["times"], "slopes": v["slopes"], "max": v["max_slope"], "tmax": v["time_of_max_slope"]} for k, v in slopes.items()},
        "burgers_exact": bur, "scaling": M.ns_scaling(), "tg2d": M.ns_taylor_green_2d(0.1, 0.7),
    }
open(OUT, "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/modules/clay_millennium (Clean House 2026-11-29) and mpmath. Do not edit.\nwindow.CLAYDATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print("wrote clay_data.js:", {k: len(json.dumps(v)) for k, v in data.items()}, "bytes")
