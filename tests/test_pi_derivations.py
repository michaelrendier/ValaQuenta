"""The Pi Derivation Toolset: routes land, none reads math.pi, the emergent pi, the circle audit."""
import inspect
import math
import re

from ValaQuenta.engines.foundations.pi_derivations import maths as M


def test_every_route_within_tolerance():
    bad = [k for k, v in M.verify().items() if v is not True]
    assert bad == []


def test_emergent_pi_is_the_series_zero():
    d = M.emergent_pi()
    assert d["error"] < 1e-13 and d["circle_in"] == "none"


def test_u1_normalisation_is_an_identity_not_a_derivation():
    d = M.derive("u1_normalisation")
    assert d["circle_in"] == "identity" and math.isnan(d["value"])


def test_no_route_reads_math_pi():
    """Route bodies must not mention math.pi / np.pi / an imported pi constant (the comparison _REF lives outside them)."""
    for name, r in M.ROUTES.items():
        src = inspect.getsource(r["fn"])
        assert not re.search(r"math\.pi|np\.pi|numpy\.pi|\b_REF\b", src), name


def test_circle_audit_groups_every_route():
    a = M.circle_audit()
    assert sum(len(v) for v in a.values()) == len(M.ROUTES)
    assert "cos_zero" in a["none"] and "residue_square" in a["path"] and "u1_normalisation" in a["identity"]


def test_chudnovsky_digits():
    assert M.chudnovsky(60).startswith("3.14159265358979323846264338327950288419716939937510")


def test_heegner_and_ball_routes():
    assert M.derive("heegner_163")["error"] < 1e-15 and float(M.heegner_error(60)) < 1e-30
    assert M.derive("ball3_lattice")["error"] < 1e-3


def test_series_speed_tracks_decade_coordinate():
    import math
    s = M.series_speed(163)
    assert abs(s["measured_digits_per_term"] - (s["decade_coordinate_pi_sqrt_d"] - math.log10(1728))) < 0.05


# ───────── 2026-11-28 (version 0.2) ─────────

def test_every_route_has_a_kind_and_the_rule_is_mechanical():
    for k, r in M.ROUTES.items():
        d = M.derive(k)
        assert d["kind"] == M.KIND[r["circle_in"]], k
    ka = M.kind_audit()
    assert "archimedes" in ka["constructed"] and "ball_slices" in ka["constructed"] and "gauss_circle_divisors" in ka["constructed"]
    assert "cos_zero" in ka["emergent"] and "stefan_boltzmann" in ka["emergent"] and "schwarzschild_sweep_limit" in ka["emergent"]


def test_faces_are_only_those_the_paper_names():
    assert M.derive("stefan_boltzmann")["face"] == "RFN" and M.derive("archimedes")["face"] == "F" and M.derive("heegner_163")["face"] is None


def test_measured_route_is_flagged():
    assert M.derive("zero_density")["measured"] is True and M.derive("cos_zero")["measured"] is False


def test_routes_do_not_depend_on_math_pi(monkeypatch):
    """Perturbation: make math.pi and numpy.pi WRONG; a route that secretly read either would change its value."""
    import numpy as np
    names = [k for k in M.ROUTES if k not in ("u1_normalisation", "chudnovsky", "zero_density", "gregory_leibniz", "wallis", "euler_product", "basel", "stirling_ratio", "grid_circle_area", "ball3_lattice")]
    base = {k: M.ROUTES[k]["fn"]() for k in names}
    monkeypatch.setattr(math, "pi", 3.0); monkeypatch.setattr(np, "pi", 3.0)
    for k in names:
        v = M.ROUTES[k]["fn"]()
        assert abs(v - base[k]) < 1e-12 * max(1.0, abs(base[k])), k


def test_ball_slices_build_the_volume_curve_without_pi():
    V = M.ball_volumes(8)
    assert abs(V[2] - math.pi) < 1e-12 and abs(V[4] - V[2] ** 2 / 2) < 1e-12 and abs(V[6] - V[2] ** 3 / 6) < 1e-12
    assert max(range(1, 9), key=lambda n: V[n]) == 5


def test_zero_divisor_circle_uses_a_real_zero_divisor():
    r = M.zero_divisor_circle_report()
    assert r["a_squared_plus_one_norm"] < 1e-12 and (4, 15, -1) in r["partners"]


def test_inside_outside_residue():
    assert abs(M.enclosure_residue(0j) - math.pi) < 1e-6 and abs(M.enclosure_residue(3 + 0j)) < 1e-6


def test_straight_line_and_schwarzschild_sweeps():
    assert abs(M.straight_line_sweep() - math.pi) < 1e-9 and abs(M.schwarzschild_sweep_limit() - math.pi) < 1e-8


def test_zeta_even_bernoulli_two_independent_computations():
    assert abs(M.zeta_even_bernoulli(10) - math.pi) < 1e-14 and abs(M.zeta_even_bernoulli(6) - math.pi) < 1e-9


def test_non_routes_are_recorded_with_reasons():
    assert set(M.NON_ROUTES) >= {"euclidean_horizon_period", "apollonian_area", "bao_ring", "retraction"} and all(M.NON_ROUTES.values())


def test_zero_density_uses_the_bundled_zeros_not_a_fallback():
    """CI has no sibling repositories: the 3,066 zeros must come from the file beside the module (a fallback to 60 zeros misses the tolerance)."""
    z = M._zero_heights(3066)
    assert len(z) == 3066 and abs(z[0] - 14.134725141735) < 1e-9 and abs(M.zero_density() - math.pi) < 1e-5

