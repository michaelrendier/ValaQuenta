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
data = {}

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
open(os.path.join(HERE, "clay_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/modules/clay_millennium (Clean House 2026-11-29) and mpmath. Do not edit.\nwindow.CLAYDATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print("wrote clay_data.js:", {k: len(json.dumps(v)) for k, v in data.items()}, "bytes")
