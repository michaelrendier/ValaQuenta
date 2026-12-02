"""tests/test_phase_operator.py -- the Phase Operator engine: each check is computed from a definition; the specimen tests perturb the inputs the claims rest on."""
import cmath
import math
import pytest
from ValaQuenta.engines.operators.phase_operator import maths as P
from ValaQuenta.engines.operators.phase_operator import PhaseOperatorModule


def test_gate_keeps_the_offset_mod_two_pi_and_loses_the_winding():
    r = P.offset_gate(5.0)
    assert r["winding"] == 1 and abs(r["principal_offset"] - (5.0 - 2 * math.pi)) < 1e-15 and r["log_roundtrip_error"] < 1e-15
    assert abs(r["modulus"] - 1) < 1e-15


def test_unwrap_recovers_below_pi_and_aliases_above():
    assert P.unwrap_path(0.5)["max_error"] < 1e-9 and P.unwrap_path(3.0)["max_error"] < 1e-9
    assert P.unwrap_path(3.3)["aliased"]


def test_characters_are_orthogonal():
    r = P.gate_characters(3, 2000)
    assert r["max_error_vs_2pi_delta"] < 1e-9 and abs(r["integral_cos_sin"]) < 1e-12


def test_disk_gate_is_minus_one_and_ball3_gate_is_a_cube_root_of_unity():
    t = P.ball_phase_table()
    assert t["disk_gate_is_minus_one_error"] < 1e-12 and t["ball3_gate_cubed_minus_one"] < 1e-12 and t["ball3_gate_is_not_one"]
    assert t["circle_gate_is_one_error"] < 1e-12 and t["two_sphere_gate_is_one_error"] < 1e-12


def test_strata_ratios_two_pi_over_n_and_the_first_two_are_pi_half():
    r = P.step_ratios()
    assert r["V2_over_V1_minus_pi_half"] < 1e-12 and r["V4_over_V2_minus_pi_half"] < 1e-12 and r["law_V_n_over_V_n_minus_2"] < 1e-9
    assert r["V8_over_V4_minus_pi2_over_12"] < 1e-12 and r["V8_over_V4_is_not_pi_half"]


def test_phi_zd_is_v24_minus_v16():
    assert abs(P.step_ratios()["phi_ZD"] - (-0.233401056049)) < 1e-9


def test_triangles():
    t = P.triangle_phase()
    assert abs(t["euclid_angle_sum_minus_pi"]) < 1e-12 and t["sphere_difference"] < 1e-9
    assert abs(t["octant_excess"] - math.pi / 2) < 1e-12 and abs(t["octant_gate"][1] + 1) < 1e-12
    assert "CITED" in t["hyperbolic_ideal"]["label"]


def test_lineage_in_log_polar_matches_the_plane_and_the_wrong_inversion_does_not():
    r = P.arena_lineage(300)
    assert max(r["gate_vs_plane"], r["arena_vs_plane"], r["inversion_vs_plane"]) < 1e-12 and r["control_wrong_inversion_differs_by"] > 1
    assert max(r["I_G_I_equals_G"], r["G_A_commute"], r["I_A_I_equals_A_inverse"], r["holomorphic_inversion_flips_gate"]) < 1e-12


def test_gate_is_arena_change_turned_by_the_quarter_turn():
    r = P.quarter_turn_lineage()
    assert r["J_A_Jinv_equals_gate_of_ln_lambda"] < 1e-12 and r["J_squared_plus_identity"] < 1e-12


def test_phase_scaling_is_t_ln_lambda():
    r = P.phase_scaling()
    assert abs(r["modulus"] - 2.5 ** 0.5) < 1e-9 and r["phase_difference"] < 1e-9 and r["arena_equals_modulus_times_gate"] < 1e-9


def test_scaling_phase_follows_t_not_a_stated_number():
    """specimen: changing t changes the phase by exactly d t ln(lambda)"""
    a, b = P.phase_scaling(t=14.0), P.phase_scaling(t=15.0)
    d = (b["phase"] - a["phase"] - math.log(2.5) + math.pi) % (2 * math.pi) - math.pi
    assert abs(d) < 1e-9


def test_critical_line_offset_identity():
    assert P.critical_line_offset(14.134725141734693)["difference"] < 1e-9 and P.critical_line_offset(40.0)["difference"] < 1e-9


def test_critical_line_zero_count_uses_n_plus_one():
    assert P.critical_line_zero_count(4)["max_error"] < 1e-9


def test_tower_e1_is_orthogonal_and_obeys_the_group_law():
    r = P.tower_gate("e1")
    assert r["orthogonality_defect"] < 1e-12 and r["operator_group_law_defect"] < 1e-12 and r["law_error"] < 1e-12


def test_tower_zero_divisor_contracts_the_kernel_by_abs_cos():
    r = P.tower_gate("zero_divisor")
    assert r["singular_values_equal_abs_cos_phi"] == 4 and r["rank_at_quarter_turn"] == 12 and r["orthogonality_defect"] > 0.05 and r["operator_group_law_defect"] > 0.05
    assert r["u_squared_plus_one"] < 1e-12 and r["element_law_error"] < 1e-12


def test_defect_law_and_skew_symmetry_in_every_direction():
    for kind in ("e1", "random", "zero_divisor"):
        r = P.tower_gate(kind, 1.2)
        assert r["law_error"] < 1e-10 and r["Lu_skew_error"] < 1e-12 and abs(r["trace_LuT_Lu"] - 16) < 1e-9


def test_sign_gate_is_orthogonal_in_every_jurisdiction():
    for kind in ("e1", "random", "zero_divisor"):
        assert P.tower_gate(kind)["sign_gate_defect"] < 1e-12


def test_hilbert_schmidt_is_blind_to_the_defect():
    for kind in ("e1", "random", "zero_divisor"):
        r = P.tower_gate(kind, 0.7, 0.5)
        assert abs(r["hilbert_schmidt"] - r["cos_phi_minus_psi"]) < 1e-12


def test_defect_follows_the_direction_not_the_phase_alone():
    """specimen: same phi, the defect is 0 for an octonion unit and large for the zero divisor"""
    assert P.tower_gate("e1", 0.7)["orthogonality_defect"] < 1e-12 < 0.05 < P.tower_gate("zero_divisor", 0.7)["orthogonality_defect"]


def test_record_has_nine_labelled_steps_and_states_what_is_not_shown():
    r = P.phase_operator()
    assert len(r["steps"]) == 9 and all("label" in s for s in r["steps"]) and r["not_shown"] and r["label"] == "THEORETICAL:CALCULATED"


def test_module_registry_contract():
    m = PhaseOperatorModule()
    assert m.name == "phase_operator" and m.confidence_floor == "THEORETICAL" and len(m.formulary()) == 14
    out = m.run("offset_gate", {"phi": 1.0})
    assert out["result"]["winding"] == 0
    assert "winding" in m.viewer_data("offset_gate", {"phi": 1.0}, "text")["text"]
