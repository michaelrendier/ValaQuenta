"""The inversion engine (I|O): what J_N computes, and specimen tests that pin the ACA-006 artefacts (a retracted derivation, an identity written as a finding,
a 'fixed point' that moves, a classifier with unreachable labels, a 'gradient flow' that is a recursion). The engine had no tests before the Clean House pass of 2026-11-29."""
import cmath
import math

import pytest

from ValaQuenta.engine import constants as C
from ValaQuenta.engines.operators.inversion import maths as M


def J(z):
    return 1j / z.conjugate()


def test_J_is_i_over_conjugate_and_has_order_four():
    im = M.InversionMap()
    r, t = im.apply(2.0, 0.3)
    assert abs(cmath.rect(r, t) - J(cmath.rect(2.0, 0.3))) < 1e-12
    for z in (1.3 * cmath.exp(0.4j), 0.37 * cmath.exp(2.1j)):
        assert abs(J(J(z)) + z) < 1e-12 and abs(J(J(J(J(z)))) - z) < 1e-12          # J∘J = −z, J⁴ = identity
    assert im.order() == 4


def test_J_is_not_an_involution_and_r_closes_only():
    ok, r2, t2 = M.InversionMap().is_involution(2.0, 0.3)
    assert ok and abs(r2 - 2.0) < 1e-12 and abs((t2 - 0.3) - math.pi) < 1e-12       # r closes; theta has moved by pi, so J∘J is not the identity


def test_J_has_no_fixed_point_and_the_unit_circle_is_invariant_not_fixed():
    f = M.InversionMap().fixed_set(180)
    assert f["fixed_points"] == 0 and f["min_displacement"] > 1.4 and abs(f["min_displacement_on_unit_circle"] - math.sqrt(2)) < 1e-9 and f["unit_circle_invariant"]


def test_specimen_the_listed_fixed_points_all_move():
    """ACA-006: `fixed_points_on_unit_circle` lists points of the unit circle as fixed points; J moves every one of them by sqrt(2)."""
    for r, th in M.InversionMap().fixed_points_on_unit_circle():
        z = cmath.rect(r, th)
        assert abs(J(z) - z) > 1.4


def test_the_pointwise_fixed_circle_belongs_to_the_inversion_without_the_quarter_turn():
    for th in (0.0, 0.7, 2.0, 4.0):
        z = cmath.exp(1j * th)
        assert abs(1 / z.conjugate() - z) < 1e-12 and abs(J(z) - z) > 1.4


def test_specimen_derive_horizon_rotation_follows_its_input():
    """ACA-006 (T1): phi = 2 pi / n with n the REQUIRED order; perturbed, the output follows n one for one. Hurwitz's theorem (four normed division algebras) is not the order of this map."""
    d4, d3, d5 = (M.derive_horizon_rotation(n_division_algebras=n) for n in (4, 3, 5))
    assert abs(d4["phi_derived"] * 4 - 2 * d4["pi_basel"]) < 1e-12 and abs(d3["phi_derived"] * 3 - 2 * d3["pi_basel"]) < 1e-12 and abs(d5["phi_derived"] * 5 - 2 * d5["pi_basel"]) < 1e-12
    assert d4["matches"] and not d3["matches"]                    # the 'match' is only the comparison with C.PI/2
    assert d4["comparison_is_independent"] is False and "RETRACTED" in d4["confidence"]


def test_specimen_the_comparison_in_derive_horizon_rotation_is_built_from_the_same_pi():
    d = M.derive_horizon_rotation()
    assert d["phi_assumed"] == C.PI / 2.0 and abs(d["residual"]) < 1e-3          # |2 pi_Basel/4 − math.pi/2|: the Basel truncation error, nothing else


def test_specimen_phi_crossing_step_is_an_identity_for_any_H(monkeypatch):
    """ACA-006 (T2): hbar_NN is defined as H_NN / 2pi, so H/4 = (pi/2) hbar for every H_NN."""
    monkeypatch.setattr(C, "H_NN", 0.37); monkeypatch.setattr(C, "HBAR_NN", 0.37 / C.TAU)
    d = M.RecursionAttractor().phi_crossing_step()
    assert d["match"] and "IDENTITY" in d["status"]


def test_d_star_gap_is_the_rounding_of_d_star():
    g = M.RecursionAttractor().d_star_gap()
    assert abs(g["gap"] - 0.000707357) < 1e-8 and "rounding" in g["status"]
    assert abs(g["gap"] - math.log(10) * abs(C.A_PI / math.log(10) - 0.246)) < 1e-12


def test_recursion_converges_to_phi_from_any_positive_start():
    for r0 in (1e-6, 0.3, 1.0, 5.0, 1e4):
        assert abs(M.RecursionAttractor().iterate(r0, 200)[-1] - C.PHI) < 1e-12
    assert abs(C.PHI - (1 + 1 / C.PHI)) < 1e-12


def test_specimen_the_gradient_flow_is_the_recursion():
    """ACA-006: no gradient, no potential, no Noether action: GradientFlow.step is r -> 1 + 1/r."""
    f = M.GradientFlow()
    for r in (0.2, 1.0, 3.0):
        assert f.step(r) == 1.0 + 1.0 / r
    assert f.flow(1.0)["trajectory"][:6] == M.RecursionAttractor().iterate(1.0, 5)


def test_coordinate_regime_reaches_every_label_and_the_original_does_not():
    im = M.InversionMap(); grid = [10 ** (k / 40.0) for k in range(-200, 100)]
    new = {im.coordinate_regime(r) for r in grid + [1.0]}
    old = {im.coordinate_regime_original(r) for r in grid + [1.0]}
    assert len(new) == 8 and len(old) == 6                          # the original cannot reach "BK domain interior" or "d* zone"
    assert "BK domain interior" not in old and "d* zone" not in old


def test_four_horizons_are_claims_not_results():
    for h in M.InversionMap().four_horizons():
        assert "CLAIM" in h["status"] or h["status"] == "THEORETICAL"
    assert "false for J_N as defined" in M.InversionMap().four_horizons()[3]["status"]


def test_engine_is_registered_and_floor_is_theoretical():
    from ValaQuenta.engines.operators.inversion.tools import InversionModule
    m = InversionModule()
    assert m.confidence_floor == "THEORETICAL" and m.version == "0.2"
    names = {e.name for e in m.formulary()}
    assert {"inversion_map", "derive_horizon_rotation", "involution_check", "gradient_flow", "phi_crossing_step", "d_star_gap", "four_horizons"} <= names


def test_critical_line_reflection_is_the_pure_inversion_not_J_N():
    r = M.critical_line_reflection()
    assert r['reflection_vs_inversion_residual'] < 1e-12                      # two independent routes agree
    assert r['line_points_distance_from_unit_circle'] < 1e-12                 # Re s = 1/2 maps to |z| = 1
    assert r['off_line_min_distance_from_unit_circle'] > 0                    # every point off the line is strictly off the circle (the distance shrinks like 1/|t| as |t| grows: 8.4e-5 at |t| = 77)
    assert r['J_N_min_displacement_on_the_line_images'] > 1.4                 # the quarter turn moves every one of them (≈ √2)
    assert 'Riemann hypothesis' in r['note']
