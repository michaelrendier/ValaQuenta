"""Tests for ``ValaQuenta.engines.sedenion_algebra.tier8_sedenion`` (the D-CS sedenion engine paper), written in the Clean House pass of 2026-11-28.

The engine was written in claude.ai sessions; several of its headline claims fail when measured.  These tests pin the MEASURED outcomes, failures included
(Prime Directive 2): a claim that fails stays failing in the record, with its number.
"""
import math

import numpy as np

from ValaQuenta.engines.sedenion_algebra.tier8_sedenion import maths as T
from ValaQuenta.engines.sedenion_algebra.tier8_sedenion import Tier8SedenionModule


def test_the_module_lists_ten_equations_and_runs_the_census():
    """The registry entry carries the eight original equations and the two Clean House ones."""
    m = Tier8SedenionModule()
    names = [e.name for e in m.formulary()]
    assert len(names) == 10 and {"gnarl_exact", "claim_census"} <= set(names) and m.version == "0.2"
    assert len(m.run("claim_census", {})["result"]) == 14


def test_the_sedenion_product_is_the_cayley_dickson_table():
    """e1 e2 = e3 for the octonion part; the product is not associative on the sedenions, and (e1 + e10)(e4 + e7) = 0 is a zero divisor pair."""
    e = lambda k: T.e_k(k, 16)
    assert np.allclose(T.cd_mul(e(1), e(2)), e(3))
    a = e(1) + e(10); b = e(4) + e(7)
    assert abs(np.linalg.norm(T.cd_mul(a, b)) - 2.0) < 1e-12      # (e1+e10)(e4+e7) is NOT zero: the pair the engine first named is not a zero-divisor pair (X-75)
    for bb in (e(4) - e(15), e(5) + e(14), e(6) - e(13), e(7) + e(12)):
        assert np.linalg.norm(T.cd_mul(a, bb)) < 1e-12          # the four true partners of e1 + e10
    assert abs(np.linalg.norm(T.cd_mul(e(1), e(10))) - 1.0) < 1e-12


def test_gnarl_octonions_are_normed_and_sedenions_are_not():
    """For a unit octonion the largest and smallest gain of x -> a x are both 1.  For a unit sedenion the largest gain is above 1 and the smallest is below 1,
    so |ab| <= |a||b| is false in 𝕊 (the docstring that said otherwise is labelled Oops:)."""
    o = T.gnarl_exact(8, 60); s = T.gnarl_exact(16, 120)
    assert abs(o["max_gain"]["mean"] - 1) < 1e-9 and abs(o["min_gain"]["mean"] - 1) < 1e-9
    assert s["max_gain"]["min"] > 1.05 and s["min_gain"]["mean"] < 0.6


def test_a_zero_divisor_has_minimum_gain_zero_and_maximum_gain_root_two():
    """a = (e1 + e10)/sqrt 2: some unit b gives ab = 0 (smallest singular value 0), and the largest gain is sqrt 2."""
    a = np.zeros(16); a[1] = a[10] = 1 / math.sqrt(2)
    sv = np.linalg.svd(T._left_matrix(a), compute_uv=False)
    assert sv[-1] < 1e-12 and abs(sv[0] - math.sqrt(2)) < 1e-12


def test_gnarl_mean_is_not_A_PI_by_either_definition():
    """The claim <g> = A_PI = 0.5671: the mean maximum gain is 1.32 and the mean minimum gain 0.47; neither is A_PI."""
    g = T.gnarl_exact(16, 150)
    assert abs(g["max_gain"]["mean"] - T.A_PI) > 0.5 and abs(g["min_gain"]["mean"] - T.A_PI) > 0.05


def test_prime_hash_sigma_is_nowhere_near_one_half():
    """sigma = hash/(10^9+7) of a short operator name is of order 1e-5: the claim that sixteen operators self-organise to sigma = 1/2 FAILS."""
    r = T.sedenion_self_organisation()
    assert r["sigma_mean"] < 1e-4 and r["dimensional_distribution"]["unique_dims"] < 16 and r["zero_free_params"] is True and r["d_star"] == 0.246


def test_mean_square_of_zeta_on_the_critical_line_grows():
    """(1/T) int |zeta(1/2+it)|^2 dt is about ln(T/2pi) + 2 gamma - 1, so it increases with T (Ingham 1926) and is not the constant A_PI."""
    a, b = T.zeta_mean_square(20.0), T.zeta_mean_square(60.0)
    assert b > a + 0.3 and abs(b - T.A_PI) > 1.0


def test_de_sitter_attractor_is_one_not_A_PI():
    """Flat Lambda-CDM with the Planck 2018 values: Omega_Lambda(a) = 0.6889 today and tends to 1."""
    assert abs(T.desitter_omega_lambda(1.0) - 0.6889) < 1e-12 and T.desitter_omega_lambda(100.0) > 0.99999


def test_A_PI_squared_is_1p9_sigma_from_planck_matter_density():
    """A_PI^2 = 0.32165 against Planck 2018 VI Omega_m = 0.3111 +- 0.0056: 1.88 sigma; with no mechanism it is a coincidence, not a result."""
    assert abs((T.A_PI ** 2 - 0.3111) / 0.0056 - 1.884) < 0.01


def test_lambert_w_one_is_A_PI():
    """W(1) = 0.5671432904...: the one claim of the six that is a computation (the Omega constant)."""
    r = T.omega_zs_6_family()
    assert r["lambert_w"]["verified"] and abs(r["lambert_w"]["W_1"] - T.A_PI) < 1e-10


def test_hermite_zeros_are_n_real_numbers_and_odd_n_has_a_zero_at_zero():
    """H_n has n real zeros; for odd n one of them is exactly 0.  The bisection used to report 0.004089 for n = 1 and 0.003165 for n = 3 (X-74)."""
    w = {r["n"]: r for r in T.hermite_timing_wheel()["wheel_data"]}
    assert all(r["correct_count"] for r in w.values())
    assert w[1]["zeros"] == [0.0] and 0.0 in w[3]["zeros"] and abs(w[2]["zeros"][1] - 1 / math.sqrt(2)) < 1e-6


def test_hermite_scaled_zeros_are_not_on_the_unit_circle():
    """The scaled zeros of H_2 are +-0.316 (real, inside the unit interval): the 'n-gon on the unit circle' reading FAILS as stated."""
    w = {r["n"]: r for r in T.hermite_timing_wheel()["wheel_data"]}
    assert max(abs(z) for z in w[2]["scaled_zeros"]) < 0.4


def test_cmb_peaks_at_n_n_plus_one_are_not_the_acoustic_scale():
    """l = n(n+1) gives 2, 6, 12, 20; Planck 2018 VI's 100 theta_* = 1.0411 puts the acoustic scale at pi/theta_* = 301.76."""
    assert [r["l_peak"] for r in T.hermite_timing_wheel()["cmb_peaks"][:4]] == [2, 6, 12, 20] and abs(T.acoustic_scale() - 301.757) < 0.01


def test_leech_roots_and_the_causal_fraction_are_arithmetic():
    """196,560 = 1104 + 97,152 + 98,304; 1104/196560 = 23/4095 exactly; the Golay code is [24, 12, 8] with 4096 codewords."""
    assert 1104 + 97152 + 98304 == 196560 and 1104 * 4095 == 23 * 196560
    g = T.causality_lattice_packing()["golay_code"]
    assert (g["n"], g["k"], g["d"], g["codewords"]) == (24, 12, 8, 4096)


def test_GAP_is_arithmetic_with_the_working_value_of_d_star():
    """GAP = A_PI - 0.246 ln 10 = 0.000707357...; with d*_taut = A_PI/ln 10 the same expression is 0 (the claim is a definition, not a measurement)."""
    assert abs(T.A_PI - T.D_STAR * math.log(10) - 0.000707357533) < 1e-9 and abs(T.A_PI - (T.A_PI / math.log(10)) * math.log(10)) < 1e-15


def test_claim_census_outcomes_are_pinned():
    """The recorded outcomes: C1, C2, C3a, C3b, C4b, C4c, C9 FAIL; C10 UNRUNNABLE; C4a, C6, C7 HOLD; C5 DEFINITIONAL; C8 UNRUNNABLE; C3c is OPEN (1.9 sigma, no mechanism)."""
    o = {r["id"]: r["outcome"] for r in T.claim_census()}
    assert [o[k] for k in ("C1", "C2", "C3a", "C3b", "C4b", "C4c")] == ["FAILS"] * 6
    assert [o[k] for k in ("C4a", "C6", "C7")] == ["HOLDS"] * 3 and o["C5"] == "DEFINITIONAL" and o["C8"] == "UNRUNNABLE" and o["C3c"].startswith("OPEN")
    assert o["C9"] == "FAILS" and o["C10"] == "UNRUNNABLE"
