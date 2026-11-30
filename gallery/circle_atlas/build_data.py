#!/usr/bin/env python3
"""build_data.py -- bakes ca_data.js for the circle_atlas gallery from the Python engines (circle_atlas 0.2, pi_derivations 0.2), so every page compares its own
JavaScript with the engine. Run from the repo root with the .venv:  python3 gallery/circle_atlas/build_data.py"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.foundations.circle_atlas import maths as A
from ValaQuenta.engines.foundations.pi_derivations import maths as P

vps = []
for e in A.atlas():
    t, f = e["to"], e["from"]
    vps.append({"id": e["id"], "name": e["name"], "tier": e["tier"], "to_ok": bool(t["ok"]), "to_residual": float(t["residual"]), "to_transform": t["transform"],
                "controls": sorted(k for k in t if k.startswith("negative_control")), "from_ok": (None if f["ok"] is None else bool(f["ok"])), "from_checked": bool(f.get("checked", True)),
                "from_fibre": f["fibre"], "pi_route": e["pi_route"], "pi_kind": e.get("pi_kind"), "pi_error": e.get("pi_error"), "pi_measured": bool(e.get("pi_measured", False)), "pi_why": e.get("pi_why", "")})
grass = {N: A._rank_grassmannian(N) for N in range(3, 17)}
rng = np.random.default_rng(3); w = rng.normal(size=4); w /= np.linalg.norm(w)
z1, z2 = w[0] + 1j * w[1], w[2] + 1j * w[3]
def hopf(a, b): return [float(2 * (a * np.conj(b)).real), float(2 * (a * np.conj(b)).imag), float(abs(a) ** 2 - abs(b) ** 2)]
hop = {"w": [float(x) for x in w], "samples": [[ph, hopf(np.exp(1j * ph) * z1, np.exp(1j * ph) * z2)] for ph in (0.0, 0.7, 1.9, 3.3, 5.1)]}
ri = np.random.default_rng(10); pts = ri.normal(size=20) + 1j * ri.normal(size=20)
inv = {"points": [[float(p.real), float(p.imag)] for p in pts], "images": [[float((1 / np.conj(p)).real), float((1 / np.conj(p)).imag)] for p in pts],
       "inside_residue": P.enclosure_residue(0j), "outside_residue": P.enclosure_residue(3 + 0j), "pi_route_error": P.derive("residue_inversion")["error"]}
poly = A._from_polygon(); card = A._from_cardioid()
ph = A.entry("photon_sphere")["to"]
bao = json.load(open(os.path.join(HERE, "..", "..", "engines", "foundations", "circle_atlas", "data", "bao_camb.json")))
bao_to = A.entry("bao_ring")
data = {"viewports": vps, "grassmannian": grass, "hopf": hop, "inversion": inv, "polygon": {"constructible": [n for n in range(3, 201) if (lambda m: m & (m - 1) == 0)(A._phi(n))], "agree": bool(poly["agree_with_is_constructible"])},
        "cardioid": {"preimages": card["preimages_per_point"], "fourier_terms": card["fourier_terms"]},
        "photon": {"bcrit_measured": ph["critical_impact_parameter_measured"], "bcrit_closed": 3 * math.sqrt(3), "turning": float(ph["turning_radius_over_M_measured"]), "growth": {str(k): v for k, v in ph["growth_over_cosh_phi"].items()}},
        "bao": {**bao, "ap_ratio": bao_to["from"]["recovered_stretch"]}}
open(os.path.join(HERE, "ca_data.js"), "w", encoding="utf-8").write("// Baked by build_data.py from ValaQuenta/engines/foundations/circle_atlas (0.2) and pi_derivations (0.2). Do not edit.\nwindow.CADATA = " + json.dumps(data, default=str) + ";\n")
print("wrote ca_data.js:", len(vps), "viewports")
