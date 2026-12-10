#!/usr/bin/env python3
"""build_data.py -- bakes uns_data.js for the UNS gallery from the Python engine (uns 0.1), so the page compares its own JavaScript with the engine.
Run from the repo root with the .venv:  python3 gallery/uns/build_data.py"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.foundations.uns import maths as U


def fin(v):
    v = float(v)
    return v if math.isfinite(v) else None


cs = U.crossing_native()
crossings = [{"a": c["a"], "b": c["b"], "x": c["x"], "y": c["y"], "u": fin(c["u"]), "theta": c["theta"], "phi": c["phi"], "rho": c["rho"]} for c in cs]
samples = []
placed = U.place_flat_curves(n=2400)
for name, f in U.FUNCTIONS:
    pts = []
    for seg in placed[name]:
        for k in range(0, len(seg["x"]), max(1, len(seg["x"]) // 12)):
            pts.append({"x": float(seg["x"][k]), "y": float(seg["y"][k]), "u": fin(seg["u"][k]), "theta": float(seg["theta"][k]), "rho": float(seg["rho"][k])})
    samples.append({"name": name, "pts": pts[:40], "segments": len(placed[name])})
inv = U.base_invariance(n=300)
data = {"window": list(U.WINDOW), "crossings": crossings, "samples": samples,
        "shells10": U.shells(U.Arena(10.0, 1.0)), "shells2": U.shells(U.Arena(2.0, math.pi), 0, 3),
        "roundtrip": U.roundtrip_error(), "hyper": {str(k): v for k, v in U.hyperspherical_roundtrip().items()},
        "invariance": inv["largest_difference"], "n_crossings": len(crossings)}
open(os.path.join(HERE, "uns_data.js"), "w", encoding="utf-8").write("// Baked by build_data.py from ValaQuenta/engines/foundations/uns (0.1). Do not edit.\nwindow.UNSDATA = " + json.dumps(data) + ";\n")
print("wrote uns_data.js:", len(crossings), "crossings,", len(samples), "curves")
