#!/usr/bin/env python3
"""build_data.py -- bakes rel_data.js for the relativity gallery from the Python engine (relativity 0.2), so every page compares its own
JavaScript with the engine's numbers.  Run:  python3 gallery/relativity/build_data.py   (from the repo root, with the .venv)"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.physics.relativity import curved as Cv
from ValaQuenta.engines.physics.relativity import maths as R
from ValaQuenta.engines.physics.relativity import minkowski as Mk

spaces = {k: {"legal": sorted(v["legal"]), "illegal": sorted(v["illegal"]), "points": v["points"], "invariant": v["invariant"], "status": v["status"]}
          for k, v in R.SPACES.items()}
crossing = R.crossing_table()
boosts = [[b1, b2, Mk.thomas_wigner(b1, b2)["cos_theta_measured"], Mk.thomas_wigner(b1, b2)["angle_deg"], Mk.velocity_addition(b1, b2)]
          for b1, b2 in ((0.5, 0.5), (0.8, 0.3), (0.9, 0.9), (0.3, 0.6))]
orbit = [[p, e, Cv.orbit_precession_numeric(p, e)["advance"]] for p, e in ((100.0, 0.2), (200.0, 0.5), (60.0, 0.1))]
light = [[b, Cv.light_deflection_numeric(b)["deflection"]] for b in (50.0, 200.0, 1000.0)]
pul = Cv.BINARY_PULSAR_REFERENCE
Pb = pul["WNT2010"]["Pb_days"] * 86400.0
pulsar = {"Pb_s": Pb, "m1": pul["WNT2010"]["m1"], "m2": pul["WNT2010"]["m2"], "e0": pul["WNT2010"]["e"],
          "curve": [[e, Cv.binary_pulsar_pdot(Pb, e, pul["WNT2010"]["m1"], pul["WNT2010"]["m2"])["Pbdot"]] for e in (0.0, 0.2, 0.4, 0.6171334, 0.8)],
          "reference": pul}
data = {"spaces": spaces, "crossing": crossing, "boosts": boosts, "orbit": orbit, "light": light, "pulsar": pulsar,
        "const": {"G": R.G, "C": R.C, "GM_SUN": R.GM_SUN, "ARCSEC": R.ARCSEC},
        "mercury_arcsec_per_century": Cv.mercury_arcsec_per_century(), "solar_limb_arcsec": Cv.solar_deflection_arcsec()}
open(os.path.join(HERE, "rel_data.js"), "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/physics/relativity (version 0.2). Do not edit.\nwindow.RELDATA = " + json.dumps(data, indent=1) + ";\n")
print("wrote rel_data.js:", len(crossing), "operations,", len(boosts), "boost pairs,", len(orbit), "orbits,", len(light), "rays")
