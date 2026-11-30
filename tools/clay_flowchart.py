#!/usr/bin/env python3
"""tools/clay_flowchart.py -- one code flow chart per Clay problem, written next to that problem's paper (paper/clay/<problem>/<problem>_flow.svg and .png).

The chart is derived from ``engines/riemann_and_primes/clay_millennium/maths.py`` by ``tools/flowchart.py`` restricted to the public functions of one problem
(``PROBLEMS`` below); nothing is drawn by hand.

    python3 tools/clay_flowchart.py            # every problem
    python3 tools/clay_flowchart.py riemann    # one
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import flowchart as fc  # noqa: E402

MATHS = os.path.join(ROOT, "engines", "riemann_and_primes", "clay_millennium", "maths.py")
PROBLEMS = {
    "riemann": ["riemann_hypothesis", "riemann_hypothesis_before_2026_11_29", "rh_pi_factor_symmetry", "rh_zero_phase", "rh_gram_points", "rh_flow_sign", "rh_hadamard_heartbeat",
                "rh_cayley_equator", "rh_ledger", "rh_proof_stone", "rh_proof_wiles_conjugate", "rh_noether_balance_scan", "rh_spectral_decomposition"],
    "navierstokes": ["navier_stokes_existence", "navier_stokes_existence_before_2026_11_29", "ns_taylor_green_2d", "ns_burgers", "ns_burgers_exact", "ns_burgers_slope", "ns_tg3d", "ns_vorticity_2d", "ns_scaling"],
    "pnp": ["p_vs_np", "p_vs_np_before_2026_11_29", "sat_random_3sat", "sat_verify", "sat_dpll", "sat_count_models", "sat_phase_transition", "sat_walksat", "sat_landscape"],
    "hodge": ["hodge_conjecture", "hodge_conjecture_before_2026_11_29", "hodge_hypersurface", "hodge_fermat_classes", "hodge_exe", "hodge_cm_depth", "_jacobian_ring_dims"],
    "bsd": ["birch_swinnerton_dyer", "birch_swinnerton_dyer_before_2026_11_29", "ec_invariants", "ec_count_points", "ec_count_points_fast", "ec_ap", "ec_an", "ec_completed_l", "ec_root_number", "ec_analytic_rank", "ec_l_value", "ec_points", "ec_canonical_height", "ec_height_pairing", "ec_regulator", "ec_real_period", "ec_tamagawa", "ec_torsion", "ec_bsd", "ec_np_growth"],
    "poincare": ["poincare_conjecture", "poincare_conjecture_before_2026_11_29", "pc_todd_coxeter", "pc_smith_invariants", "pc_abelianization", "pc_round_sphere", "pc_ricci_flow", "_rf_rhs"],
    "yangmills": ["yang_mills_mass_gap", "yang_mills_mass_gap_before_2026_11_29", "ym_instanton", "ym_running_coupling", "ym_u1_2d", "ym_su2_lattice", "ym_strong_coupling"],
}


def main(argv):
    names = argv or list(PROBLEMS)
    for n in names:
        ch = fc.build("clay_millennium", [MATHS], only=set(PROBLEMS[n]), title=f"clay_millennium · {n}: code flow")
        out = os.path.join(ROOT, "paper", "clay", n)
        os.makedirs(out, exist_ok=True)
        svg = os.path.join(out, f"{n}_flow.svg")
        with open(svg, "w", encoding="utf-8") as fh:
            fh.write(ch.svg())
        subprocess.run(["rsvg-convert", "-o", svg[:-4] + ".png", svg], check=False)
        print("wrote", svg)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
