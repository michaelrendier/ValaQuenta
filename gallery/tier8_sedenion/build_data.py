#!/usr/bin/env python3
"""build_data.py -- bakes t8_data.js for the tier8_sedenion gallery from the Python engine (0.2), so every page compares its own JavaScript with the engine.
Run:  python3 gallery/tier8_sedenion/build_data.py   (from the repo root, with the .venv)"""
import itertools
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.sedenion_algebra.tier8_sedenion import maths as T

census = T.claim_census()
rng = np.random.default_rng(7)
vectors = []
for n in (8, 16):
    for _ in range(4):
        a = rng.standard_normal(n); a /= np.linalg.norm(a)
        vectors.append({"n": n, "a": [float(x) for x in a], "sv": [float(x) for x in np.linalg.svd(T._left_matrix(a), compute_uv=False)]})
a0 = np.zeros(16); a0[1] = a0[10] = 1 / math.sqrt(2)
vectors.append({"n": 16, "a": [float(x) for x in a0], "sv": [float(x) for x in np.linalg.svd(T._left_matrix(a0), compute_uv=False)]})
partners = {}
for (i, j, s) in ((1, 10, 1), (1, 10, -1), (2, 11, 1), (3, 9, -1), (5, 12, 1), (4, 7, 1)):
    a = np.zeros(16); a[i] = 1; a[j] = s; a /= math.sqrt(2)
    found = []
    for sg in (1, -1):
        for k, l in itertools.combinations(range(16), 2):
            b = np.zeros(16); b[k] = 1; b[l] = sg; b /= math.sqrt(2)
            if np.linalg.norm(T.cd_mul(a, b)) < 1e-12:
                found.append([k, l, sg])
    partners[f"{i},{j},{s}"] = found
Ts = list(range(5, 205, 5))
n = 200 * 8; h = 200.0 / n
import mpmath as mp
f = [abs(mp.zeta(mp.mpf(1) / 2 + 1j * (i * h))) ** 2 for i in range(n + 1)]
cum = [0.0]
for i in range(n):
    cum.append(cum[-1] + float((f[i] + f[i + 1]) / 2 * h))
zeta = [[t, cum[int(t / h)] / t] for t in Ts]
data = {"census": census, "gain_vectors": vectors, "partners": partners, "zeta": zeta, "A_PI": T.A_PI, "euler_gamma": 0.5772156649015329,
        "planck": {"omega_m": 0.3111, "omega_l": 0.6889, "err": 0.0056, "hundred_theta": 1.0411},
        "desitter": [[a_, T.desitter_omega_lambda(a_)] for a_ in (1, 2, 5, 10, 100)],
        "l_A": T.acoustic_scale()}
open(os.path.join(HERE, "t8_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/sedenion_algebra/tier8_sedenion (version 0.2). Do not edit.\nwindow.T8DATA = " + json.dumps(data, default=str) + ";\n")
print("wrote t8_data.js:", len(census), "claims,", len(vectors), "gain vectors,", len(partners), "partner sets,", len(zeta), "zeta points")
