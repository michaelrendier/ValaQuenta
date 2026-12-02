#!/usr/bin/env python3
"""build_data.py -- bakes po_data.js for the phase_operator gallery from the Python engine (phase_operator 0.1), so every page compares its own JavaScript with the engine.
Run from the repo root with the .venv:  python3 gallery/phase_operator/build_data.py"""
import cmath
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
import mpmath as mp
from ValaQuenta.engines.operators.phase_operator import maths as P
from ValaQuenta.engines.sedenion_algebra.box_kite import maths as BK

mp.mp.dps = 30
# 1 offset and gate; unwrapping
offs = [P.offset_gate(p) for p in (0.7, 5.0, -3.9, 12.5, 20.0)]
unw = {str(s): P.unwrap_path(s)["max_error"] for s in (0.5, 3.0, 3.3)}
# 2 the n-ball
ns = [0, 1, 2, 3, 4, 5, 6, 8, 16, 24]
ball = [{"n": n, "V": P.ball_volume(n), "S": P.sphere_area(n) if n else 0.0} for n in ns]
st = P.step_ratios()
# 3 triangles: the seeded spherical triangle's vertices (the engine's own seed 3)
rng = random.Random(3)
pts = [complex(rng.random(), rng.random()) for _ in range(3)]
vs = [P._unit([rng.gauss(0, 1) for _ in range(3)]) for _ in range(3)]
tri = P.triangle_phase(3)
# 4 lineage: twelve points and their images under the three maps (plane arithmetic computed here)
R = 1 / math.sqrt(2)
zr = random.Random(5)
zs = [complex(zr.gauss(0, 1.5), zr.gauss(0, 1.5)) for _ in range(12)]
lin = [{"z": [z.real, z.imag], "gate": [(cmath.exp(0.7j) * z).real, (cmath.exp(0.7j) * z).imag], "arena": [(3 * z).real, (3 * z).imag],
        "inv": [(R * R / z.conjugate()).real, (R * R / z.conjugate()).imag], "invh": [(R * R / z).real, (R * R / z).imag]} for z in zs]
# 5 complex dimension: arg V_s and ln |V_s| at several s; the critical-line identity
def V(s): return mp.pi ** (s / 2) / mp.gamma(s / 2 + 1)
cx = []
for sg, t in ((0.5, 14.134725141734693), (0.5, 40.0), (0.5, 5.0), (0.5, 1.0), (1.0, 3.0), (0.3, 10.0), (2.0, 7.5)):
    v = V(mp.mpc(sg, t)); th = mp.siegeltheta(t)
    cx.append({"sigma": sg, "t": t, "arg": float(mp.arg(v)), "lnabs": float(mp.log(abs(v))), "minus_theta_minus_atan": float(-th - mp.atan(2 * mp.mpf(t))), "theta": float(th)})
ps = P.phase_scaling()
# 6 the tower: Cayley-Dickson table, the three directions, the singular values of G(phi)
tab = [[list(BK.basis_mul(i, j)) for j in range(16)] for i in range(16)]
import numpy as np
dirs = {k: P.tower_direction(k) for k in ("e1", "random", "zero_divisor")}
phis = (0.3, 0.7, 1.2, 2.0, math.pi / 2)
tw = {}
for k, u in dirs.items():
    Lu = np.array(P._left_matrix(u)); su = np.linalg.svd(Lu, compute_uv=False)
    rows = []
    for p in phis:
        one = [1.0] + [0.0] * 15
        x = [math.cos(p) * a + math.sin(p) * b for a, b in zip(one, u)]
        G = np.array(P._left_matrix(x)); sv = np.sort(np.linalg.svd(G, compute_uv=False))[::-1]
        rows.append({"phi": p, "sv": [float(a) for a in sv], "defect": float(np.abs(G.T @ G - np.eye(16)).max())})
    tw[k] = {"u": [float(a) for a in u], "sv_u": [float(a) for a in np.sort(su)[::-1]], "rows": rows}
data = {"offsets": offs, "unwrap": unw, "ball": ball, "ratios": {"V2_V1": st["V2_over_V1_minus_pi_half"], "V4_V2": st["V4_over_V2_minus_pi_half"], "V8_V4": st["ratios"][3]["ratio"], "phi_ZD": st["phi_ZD"]},
        "tri": {"euclid_pts": [[p.real, p.imag] for p in pts], "euclid_sum": tri["euclid_angle_sum_minus_pi"] + math.pi, "verts": vs, "sphere_sum": tri["sphere_angle_sum"], "sphere_area": tri["sphere_pi_plus_area"] - math.pi,
                "octant_sum": tri["octant_angle_sum"]},
        "lineage": {"R": R, "phi": 0.7, "lam": 3.0, "pts": lin}, "complex": cx, "scaling": {"sigma": ps["s"][0], "t": ps["s"][1], "lam": ps["lambda"], "modulus": ps["modulus"], "phase": ps["phase"]},
        "table": tab, "tower": tw}
open(os.path.join(HERE, "po_data.js"), "w", encoding="utf-8").write("// Baked by build_data.py from ValaQuenta/engines/operators/phase_operator (0.1). Do not edit.\nwindow.PODATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print("wrote po_data.js:", len(ball), "balls,", len(cx), "complex dimensions,", len(tw), "tower directions")
