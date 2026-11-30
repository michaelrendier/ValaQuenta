#!/usr/bin/env python3
"""build_data.py -- bakes iv_data.js for the inversion gallery from the Python engines (inversion 0.2, circle_atlas 0.2), so every page compares its own JavaScript
with the engine. Run from the repo root with the .venv:  python3 gallery/inversion/build_data.py"""
import cmath
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.operators.inversion import maths as IV
from ValaQuenta.engines.foundations.circle_atlas import maths as A

im = IV.InversionMap()
# 1: the image of the unit circle under the inversion of radius 1 about a point P (the engine's helpers: three points of the circle, inverted, then the circle through them)
imgs = []
for P in [(2.0, 0.0), (1.5, 0.3), (1.2, 0.0), (1.05, 0.0), (1.0, 0.0), (0.0, 1.0), (0.5, 0.4), (-0.7, 0.2)]:
    Pc = complex(*P); pts = [A._invert_point(np.exp(1j * t), Pc, 1.0) for t in (0.3, 2.1, 4.4)]
    cross = ((pts[1] - pts[0]).conjugate() * (pts[2] - pts[0])).imag
    if abs(cross) < 1e-9:
        d = (pts[1] - pts[0]); d = d / abs(d)
        imgs.append({"P": P, "line": True, "point": [pts[0].real, pts[0].imag], "dir": [d.real, d.imag]})
    else:
        c, r = A._circ3(*pts); imgs.append({"P": P, "line": False, "c": [c.real, c.imag], "r": float(r)})
# 2: the orbit of J_N, its order and the displacement
orbit = [[float(r), float(t)] for r, t in im.apply_n(1.3, 0.4, 4)]
fs = im.fixed_set(90)
# 3: the Cayley map z -> (z-1)/(z+1) and the quarter turn
zs = [complex(0.3, 0.5), complex(1.4, -0.8), complex(0.05, 1.2), complex(-0.6, 0.3), complex(2.5, 0.1), complex(0.0, -2.0)]
cay = [[[z.real, z.imag], [((z - 1) / (z + 1)).real, ((z - 1) / (z + 1)).imag]] for z in zs]
g0 = complex(0.4, -0.3); quarter = [[g0.real, g0.imag], [(g0 * 1j).real, (g0 * 1j).imag]]
# 4: curvature at the horizon, K = 48 M^2 / r^6 (the closed form checked by relativity.solution_checks), the horizon sphere of radius 2M
Ms = [0.5, 1.0, 2.0, 5.0, 10.0, 50.0]
kt = [[M, 48 * M ** 2 / (2 * M) ** 6, 1 / (2 * M) ** 2] for M in Ms]
data = {"images": imgs, "orbit": orbit, "order": im.order(), "fixed": {"min": fs["min_displacement"], "circle": fs["min_displacement_on_unit_circle"]}, "cayley": cay, "quarter": quarter, "K": kt}
open(os.path.join(HERE, "iv_data.js"), "w", encoding="utf-8").write("// Baked by build_data.py from ValaQuenta/engines/operators/inversion (0.2) and circle_atlas (0.2). Do not edit.\nwindow.IVDATA = " + json.dumps(data) + ";\n")
print("wrote iv_data.js:", len(imgs), "image circles,", len(orbit), "orbit points")
