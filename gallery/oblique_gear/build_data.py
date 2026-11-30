#!/usr/bin/env python3
"""build_data.py -- bakes og_data.js for the oblique_gear gallery from the Python engine (oblique_gear 0.2), so every page compares its own JavaScript
with the engine. SPARC rows need the public SPARC tables on this machine (set SPARC_DIR); the page is built without them if they are absent.
Run from the repository root with the .venv:  python3 gallery/oblique_gear/build_data.py"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.operators.oblique_gear import maths as M

R, E = 1.0, 1.0 / M.WANKEL_K
# ---- Wankel: samples of the Python functions the JavaScript must reproduce -------------------------------------
phis = [0.0, 0.3, 0.9, 1.7, 2.6, 3.4, 4.1, 5.0, 6.0, 8.0, 12.0, 17.5]
areas = [[p, k, M.wankel_chamber_area(p, R, E, k)] for p in phis for k in (0, 1, 2)]
sw = M.wankel_swept_area(R, E)
cyc = M._wankel_cycle(R, E)
us = [math.radians(d) for d in (10, 100, 200, 300, 400, 500, 535, 545, 600, 700, 800, 900, 1000, 1070)]
press = [[u, M.wankel_pressure_model(u, 9.0, 1.3, 3.5, 1.0, R, E)] for u in us]
vols = [[u, M.wankel_chamber_volume(u, 9.0, R, E)] for u in us]
ports = [[phi, psi, M.wankel_port_trace(phi, psi, 9.0, 1.3, 3.5, R, E)] for psi in (cyc[0] + (cyc[2] - cyc[0]), 2.0, 4.5) for phi in (0.2, 1.4, 2.9, 4.4, 6.0)]
speeds = {"right": M.wankel_contact_speed(1 / 3.0), "wrong": M.wankel_contact_speed(0.5), "ratio4": M.wankel_contact_speed(0.25, 4.0, 3.0)}
wankel = {"R": R, "E": E, "K": R / E, "areas": areas, "swept": sw["swept"], "closed_form": sw["closed_form"], "area_min": sw["area_min"], "area_max": sw["area_max"],
          "extrema_deg": [d for d, _ in sw["extrema_deg"]], "cycle_deg": [math.degrees(x) for x in cyc[:4]], "press": press, "vols": vols, "ports": ports, "speeds": speeds,
          "defaults": {"cr": 9.0, "n": 1.3, "rise": 3.5}}

# ---- the two angles ------------------------------------------------------------------------------------------
cs = M.crank_angle_sensitivity(); ta = M.tangent_angle_check(); ms = M.matching_radius_sensitivity(); g = M.engine_gauge_check()
angles = {"D_STAR": M.D_STAR, "D_STAR_TAUT": M.D_STAR_TAUT, "theta_working": cs["theta_working_deg"], "theta_taut": cs["theta_taut_deg"], "input_uncertainty": cs["input_uncertainty_deg"],
          "tangent_deg": ta["angle_deg"], "x_working": ms["x_working"], "x_taut": ms["x_taut"], "x_uncertainty": ms["x_uncertainty"], "nearest_gap": ms["nearest_gap"],
          "deviation": g["deviation_deg"], "ratio": g["ratio"]}

# ---- helix and lead ------------------------------------------------------------------------------------------
helix = {"samples": [[d, L, M.helix_angle_from_lead(d, L)] for d, L in ((100.0, 1000.0), (50.0, 500.0), (80.0, 250.0), (120.0, 2000.0))]}

# ---- SPARC rows (outer three points of each Rotmod file) ------------------------------------------------------
sparc = None
d = M._sparc_dir()
if d:
    qmap = {}
    lines = open(os.path.join(d, "SPARC_Lelli2016c.mrt"), encoding="utf-8").read().split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("-----")]
    for l in lines[idx[-1] + 1:]:
        if l.strip():
            w = l.split(); qmap[w[0]] = int(w[17])
    rows = []
    for name in sorted(qmap):
        try:
            a = []
            for l in open(os.path.join(d, "Rotmod_LTG", name + "_rotmod.dat"), encoding="utf-8"):
                p = l.split()
                if l.startswith("#") or len(p) < 6:
                    continue
                a.append([float(x) for x in p[:6]])
        except OSError:
            continue
        a = np.array(a)
        if len(a) < 4:
            continue
        o = a[-3:]
        rows.append({"n": name, "q": qmap[name], "pts": int(len(a)), "o": [[round(float(x), 4) for x in (r[1], r[3], r[4], r[5])] for r in o]})
    base = M.sparc_baryonic_fraction()
    sw2 = M.sparc_ml_sweep()
    q2 = M.sparc_baryonic_fraction(quality=2, n_min=4)
    sparc = {"rows": rows, "d_star": M.D_STAR, "N": base["N"], "mean": base["mean"], "sd": base["sd"], "ci95": base["ci95"], "p": base["p_vs_d_star"], "ml_at_d_star": sw2["ml_at_d_star"],
             "sweep": sw2["rows"], "q2_mean": q2["mean"], "slope": sw2["slope_mean_per_ml"]}

data = {"wankel": wankel, "angles": angles, "helix": helix, "sparc": sparc}
open(os.path.join(HERE, "og_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/operators/oblique_gear (0.2) and the public SPARC tables. Do not edit.\nwindow.OGDATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
print("wrote og_data.js: wankel samples", len(areas), "areas,", len(press), "pressures;", "SPARC rows:", len(sparc["rows"]) if sparc else "absent")
