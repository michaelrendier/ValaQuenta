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
from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as M
from ValaQuenta.engines.operators.inductive_onset_residual import maths as IO

mp.mp.dps = 20
WHICH = sys.argv[1:] or ["riemann", "yangmills", "navierstokes", "pnp", "hodge", "bsd", "poincare"]                # python3 build_data.py [problem ...]: only those are recomputed, the others are kept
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
# ---- P versus NP ---------------------------------------------------------------------------------------------
if "pnp" in WHICH:
    rng = M._mulberry32(7)
    tree_cl = M.sat_random_3sat(12, 50, 1)
    td = M.sat_dpll(tree_cl, 12, record=True)
    alphas = (2.0, 2.5, 3.0, 3.5, 3.75, 4.0, 4.25, 4.5, 4.75, 5.0, 5.5, 6.0, 7.0)
    phase = {str(n): M.sat_phase_transition(n, alphas, trials=100, seed=1) for n in (20, 30, 40)}
    scaling = []
    for n in range(10, 101, 10):
        m = int(round(4.26 * n))
        nodes, opsl, sats = [], [], 0
        for k in range(40):
            r = M.sat_dpll(M.sat_random_3sat(n, m, 5000 + 100 * n + k), n, node_limit=500_000)
            nodes.append(r["nodes"]); opsl.append(r["literal_evaluations"]); sats += 1 if r["satisfiable"] else 0
        nodes.sort(); opsl.sort()
        scaling.append({"n": n, "m": m, "median": nodes[len(nodes) // 2], "mean": sum(nodes) / len(nodes), "max": nodes[-1], "median_ops": opsl[len(opsl) // 2], "mean_ops": sum(opsl) / len(opsl), "max_ops": opsl[-1], "p_sat": sats / 40})
    hy_cl = M.sat_random_3sat(4, 20, 11)
    hy_counts = [M.sat_count_models(hy_cl[:k], 4)["enumerated"] for k in range(0, 21)]
    seed_l = None
    for sd in range(1, 400):
        c = M.sat_random_3sat(10, 42, sd)
        L = M.sat_landscape(c, 10)
        if L["minimum"] == 0 and 2 <= L["global_minima"] <= 6 and L["local_minima"] >= 8:
            seed_l = sd
            break
    lc = M.sat_random_3sat(10, 42, seed_l)
    LL = M.sat_landscape(lc, 10)
    ws = M.sat_walksat(lc, 10, seed=3, max_flips=400)
    data["pnp"] = {
        "rng7": [rng() for _ in range(5)],
        "tree": {"n": 12, "m": 50, "seed": 1, "satisfiable": td["satisfiable"], "nodes": td["nodes"], "depth_check": len(td["tree"]), "assignment": td["assignment"],
                 "kinds": {k: sum(1 for x in td["tree"] if x["kind"] == k) for k in ("branch", "conflict", "sat")}},
        "dpll_check": [[20, 80, k, (lambda r: r["nodes"])(M.sat_dpll(M.sat_random_3sat(20, 80, k), 20)), M.sat_dpll(M.sat_random_3sat(20, 80, k), 20)["satisfiable"], M.sat_dpll(M.sat_random_3sat(20, 80, k), 20)["literal_evaluations"]] for k in range(1, 7)],
        "phase": {n: {"rows": v["rows"], "half": v["half_density"]} for n, v in phase.items()}, "scaling": scaling,
        "hypercube": {"n": 4, "seed": 11, "clauses": [list(c) for c in hy_cl], "counts": hy_counts},
        "landscape": {"n": 10, "m": 42, "seed": seed_l, "minimum": LL["minimum"], "global_minima": LL["global_minima"], "local_minima": LL["local_minima"],
                      "heights_first": LL["heights"][:32], "walk": {"seed": 3, "path": ws["path"], "unsat": ws["unsatisfied"], "solved": ws["solved"], "flips": ws["flips"]}},
    }
# ---- Hodge ---------------------------------------------------------------------------------------------------
if "hodge" in WHICH:
    import cmath
    hs = {f"{n},{d}": {k: v for k, v in M.hodge_hypersurface(n, d).items() if k != "label"} for n in range(1, 6) for d in range(2, 9)}
    fer2 = {str(d): {k: v for k, v in M.hodge_fermat_classes(2, d).items() if k != "label"} for d in range(3, 13)}
    fer4 = {str(d): {k: v for k, v in M.hodge_fermat_classes(4, d).items() if k != "label"} for d in (3, 4, 5)}
    taus = [("i", 0.0, 1.0), ("e^(2 pi i/3)", -0.5, math.sqrt(3) / 2), ("i sqrt 2", 0.0, math.sqrt(2)), ("(1 + i sqrt 7)/2", 0.5, math.sqrt(7) / 2), ("0.3 + 1.1 i", 0.3, 1.1),
            ("pi i / 3", 0.0, math.pi / 3), ("e^(2i)", math.cos(2.0), math.sin(2.0))]
    exe = []
    for nm, a, b in taus:
        r = M.hodge_exe(complex(a, b))
        exe.append({"name": nm, "re": a, "im": b, "cm": r["cm"], "relation": r["relation"], "discriminant": r["discriminant"], "picard": r["picard_number"]})
    depth = [{"re": a, "im": b, "depth": M.hodge_cm_depth(complex(a, b), 12)} for a, b in ((0, 1), (-0.5, math.sqrt(3) / 2), (0, math.sqrt(2)), (0.5, math.sqrt(7) / 2), (0.37, 0.91), (0.3, 1.1), (0.5, 0.5), (0.2, 0.75))]
    data["hodge"] = {"hypersurfaces": hs, "fermat2": fer2, "fermat4": fer4, "exe": exe, "depth": depth}
# ---- Birch and Swinnerton-Dyer --------------------------------------------------------------------------------
if "bsd" in WHICH:
    from fractions import Fraction
    bs = {}
    NS = {"11a3": 11, "37a1": 37, "389a1": 389, "5077a1": 5077}
    for lab, ainv in M.EC_CURVES.items():
        N = NS[lab]
        r = M.ec_bsd(lab) if lab != "5077a1" else json.load(open(os.environ["BSD5077"])) if os.environ.get("BSD5077") else M.ec_bsd(lab)
        w = r["root_number"]
        g = M.ec_np_growth(ainv, 30000, 200)
        seen, pts = set(), []
        for P in M.ec_points(ainv, 60):
            key = (P[0], min(P[1], M._frac_neg(P, ainv)[1]))
            if key not in seen:
                seen.add(key)
                pts.append([str(P[0]), str(P[1])])
        pts = pts[:40]
        sums = []
        for i in range(min(len(pts), 8)):
            for j in range(i, min(len(pts), 8)):
                A = (Fraction(pts[i][0]), Fraction(pts[i][1])); B = (Fraction(pts[j][0]), Fraction(pts[j][1]))
                S = M._frac_add(A, B, ainv)
                sums.append([i, j, None if S is None else [str(S[0]), str(S[1])]])
        bs[lab] = {"ainv": list(ainv), "N": N, "w": w, "rank": r["analytic_rank"], "leading": r["leading_coefficient"], "regulator": r["regulator"], "omega": r["real_period"], "tors": r["torsion_order"],
                   "tamagawa": r["tamagawa"], "quotient": r["quotient"], "gens": r["points"], "an": M.ec_an(ainv, 600), "ap": {str(p): M.ec_ap(ainv, p) for p in M._primes_upto(80)},
                   "Lvals": [[s_, M.ec_l_value(ainv, N, w, s_)] for s_ in (0.5, 0.8, 1.3, 1.6)], "growth": {"slope": g["slope"], "series": g["series"], "sato_tate": g["sato_tate"], "primes": g["primes"]},
                   "points": pts, "sums": sums}
    from fractions import Fraction as _F
    a37 = M.EC_CURVES["37a1"]
    bs["37a1"]["heights"] = [{"pt": [str(P[0]), str(P[1])], "h": M.ec_canonical_height(P, a37, 9)} for P in [(_F(0), _F(0)), (_F(1), _F(0)), (_F(-1), _F(0)), (_F(2), _F(2)), (_F(6), _F(14)), (_F(1, 4), _F(-3, 8))]]
    data["bsd"] = bs
# ---- Poincare ------------------------------------------------------------------------------------------------
if "poincare" in WHICH:
    def _surf(name, ng, rels):
        tc = M.pc_todd_coxeter(ng, rels, max_cosets=3000)
        ab = M.pc_abelianization(ng, rels)
        rows = []
        for r in rels:
            v = [0] * ng
            for g in r:
                v[abs(g) - 1] += 1 if g > 0 else -1
            rows.append(v)
        return {"name": name, "ngens": ng, "relators": rels, "order": tc["index"], "table": tc.get("table"), "h1": ab["factors"], "matrix": rows}
    groups = [_surf(k, ng, rels) for k, (ng, rels) in M.PC_GROUPS.items()]
    surfaces = [_surf("sphere S2", 1, [[1]]), _surf("projective plane RP2", 1, [[1, 1]]), _surf("torus T2", 2, [[1, 2, -1, -2]]), _surf("Klein bottle", 2, [[1, 2, 1, -2]]),
                _surf("genus-2 surface", 4, [[1, 2, -1, -2, 3, 4, -3, -4]])]
    neck = M.pc_ricci_flow("neck", 128, 0.03, 60, stop_phi_min=0.03)
    chk = M.pc_ricci_flow("neck", 64, 0.03, 20, stop_phi_min=0.1)
    data["poincare"] = {"groups": groups, "surfaces": surfaces,
                        "neck": {"N": 128, "x": neck["x"], "times": neck["times"], "snapshots": neck["snapshots"], "phi_min": neck["phi_min"], "R_max": neck["R_max"], "volume": neck["volume"], "t_final": neck["t_final"],
                                 "identity_error": neck["volume_identity_max_relative_error"]},
                        "check": {"N": 64, "times": chk["times"], "phi_min": chk["phi_min"], "R_max": chk["R_max"], "volume": chk["volume"], "t_final": chk["t_final"], "steps": chk["steps"]},
                        "round": [M.pc_round_sphere(1.0, t) for t in (0.0, 0.1, 0.2)]}
open(OUT, "w", encoding="utf-8").write(
    "// Baked by build_data.py from ValaQuenta/engines/riemann_and_primes/clay_millennium (Clean House 2026-11-29) and mpmath. Do not edit.\nwindow.CLAYDATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print("wrote clay_data.js:", {k: len(json.dumps(v)) for k, v in data.items()}, "bytes")
