"""The oblique_gear engine: the computed results, and specimen tests that pin the ACA-009 artefacts (a SPARC "confirmation" that follows the assumed
stellar M/L, two ESTABLISHED statuses on arithmetic and on a re-shaped prediction, a near match inside the rounding of its own input). The engine had
no tests before the Clean House pass of 2026-11-29. The SPARC tests need the public SPARC tables (Lelli, McGaugh, Schombert 2016); they are skipped
when the data are not on this machine (set SPARC_DIR)."""
import math

import pytest

from ValaQuenta.engines.operators.oblique_gear import maths as M
from ValaQuenta.engines.operators.oblique_gear.tools import ObliqueGearModule

needs_sparc = pytest.mark.skipif(M._sparc_dir() is None, reason='SPARC data not found (set SPARC_DIR)')


# ---- computed (results treatment) -------------------------------------------------------------------

def test_crank_angle_is_arctan_of_the_typed_d_star_and_its_input_uncertainty_is_small():
    s = M.crank_angle_sensitivity()
    assert s['theta_working_deg'] == pytest.approx(math.degrees(math.atan(0.246)), rel=1e-12)
    assert s['theta_taut_deg'] - s['theta_working_deg'] == pytest.approx(0.016596, abs=1e-5)
    assert s['input_uncertainty_deg'] == pytest.approx(0.02701, abs=1e-4)      # half a unit of the last typed digit


def test_tangent_angle_at_r_t_by_three_routes():
    r = M.tangent_angle_check()
    assert r['max_disagreement'] < 1e-9 and r['angle_deg'] == pytest.approx(math.degrees(math.atan(1 / math.pi)), rel=1e-12)
    assert r['angle_deg'] == pytest.approx(17.65679, abs=1e-5) and r['angle_from_function_deg'] == pytest.approx(r['angle_deg'], rel=1e-12)


def test_the_two_angles_differ_by_3_836_degrees_and_the_gauge_rejects_at_142_times_the_tolerance():
    c = M.crank_vs_galaxy_tangent_check()
    assert c['difference_deg'] == pytest.approx(3.83645, abs=1e-4) and not c['matches'] and c['verdict'].startswith('DATA POINT')
    g = M.engine_gauge_check()
    assert not g['accept'] and g['ratio'] == pytest.approx(142.0, abs=0.5)


def test_the_gauge_check_accepts_inside_the_tolerance_and_rejects_outside():
    assert M.gauge_check(15.02, 15.0, 0.05)['accept'] and not M.gauge_check(15.2, 15.0, 0.05)['accept']


def test_the_near_match_to_cbrt2_is_inside_the_movement_of_x_under_the_rounding_of_d_star():
    r = M.matching_radius_sensitivity()
    assert r['x_working'] == pytest.approx(1.26011, abs=1e-5) and r['gap_inside_input_uncertainty'] is True
    assert abs(r['x_working'] - r['x_taut']) > r['nearest_gap']          # moving d* from 0.246 to Ω/ln10 moves x by more than the gap


def test_specimen_the_matching_radius_follows_the_typed_d_star(monkeypatch):
    base = M.find_matching_radius()['x_solution']
    monkeypatch.setattr(M, 'D_STAR', 0.24631)
    assert M.find_matching_radius()['x_solution'] == pytest.approx(base + M.matching_radius_sensitivity()['dx_ddstar'] * 3.1e-4, abs=2e-4)


def test_wankel_ratio_from_equal_arcs_is_checked_by_moving_the_mechanism():
    w = M.wankel_gear_kinematics()
    assert w['rotor_turns_per_shaft_turn'] == pytest.approx(1 / 3) and w['shaft_turns_per_rotor_turn'] == pytest.approx(3.0)
    assert w['contact_speed_at_ratio'] < 1e-6 and w['contact_speed_at_wrong_ratio'] > 0.1       # rolls without slipping only at 1/3
    w4 = M.wankel_gear_kinematics(4.0, 3.0)
    assert w4['rotor_turns_per_shaft_turn'] == pytest.approx(0.25) and w4['contact_speed_at_ratio'] < 1e-6


def test_helix_angle_from_lead_round_trip():
    d, beta = 100.0, 15.0
    lead = math.pi * d / math.tan(math.radians(beta))
    assert M.helix_angle_from_lead(d, lead) == pytest.approx(beta, rel=1e-12)


# ---- the Wankel waveform: geometry computed, pressure a model ----------------------------------------

def test_the_swept_area_of_a_chamber_matches_the_closed_form_3_sqrt3_R_E():
    r = M.wankel_swept_area()
    assert r['relative_difference'] < 2e-5 and r['swept'] == pytest.approx(3 * math.sqrt(3) * (1 / 7.0), rel=2e-5)


def test_the_three_chambers_always_sum_to_the_same_area():
    # an independent identity: housing area minus the (constant) rotor triangle
    assert M.wankel_swept_area()['sum_of_three_spread'] < 1e-9


def test_the_extrema_of_a_chamber_are_270_degrees_apart_the_four_strokes():
    ext = [d for d, _ in M.wankel_swept_area()['extrema_deg']]
    assert len(ext) == 4 and all(b - a == pytest.approx(270.0, abs=0.5) for a, b in zip(ext, ext[1:]))


def test_the_sensor_waveform_has_period_one_shaft_revolution_and_the_compression_pressure_follows_the_ratio():
    for psi in (2.0, 3.7, 5.1):
        for phi in (0.3, 1.9, 4.4):
            assert M.wankel_port_trace(phi, psi) == pytest.approx(M.wankel_port_trace(phi + 2 * math.pi, psi), rel=1e-12)
    cr, n = 9.0, 1.3
    t2 = M._wankel_cycle(1.0, 1 / 7.0)[2] - M._wankel_cycle(1.0, 1 / 7.0)[0]
    assert M.wankel_pressure_model(t2 - 1e-6, cr, n, 3.5) == pytest.approx(cr ** n, rel=1e-3)      # end of compression: p_in·CR^n (a property of the model)


def test_one_pressure_pulse_per_shaft_revolution_per_chamber_firing_every_360_degrees():
    # a port at the firing position: the model's three chambers give a peak every 360° of shaft angle
    t2 = M._wankel_cycle(1.0, 1 / 7.0)[2] - M._wankel_cycle(1.0, 1 / 7.0)[0]
    psi = t2 + M._wankel_cycle(1.0, 1 / 7.0)[0]
    tr = [M.wankel_port_trace(2 * math.pi * i / 720, psi) for i in range(720)]
    peaks = [i for i in range(1, 719) if tr[i] > 20 and tr[i] >= tr[i - 1] and tr[i] >= tr[i + 1]]
    assert len(peaks) == 1                                                                              # one pulse in a 360° window


# ---- SPARC (data on this machine) ---------------------------------------------------------------------

@needs_sparc
def test_the_cited_sparc_number_reproduces_as_the_baryonic_fraction_n97():
    r = M.sparc_baryonic_fraction()
    assert r['N'] == 97 and r['mean'] == pytest.approx(0.24900, abs=5e-5) and r['median'] == pytest.approx(0.22361, abs=5e-5)
    assert r['p_vs_d_star'] == pytest.approx(0.794, abs=2e-3) and r['t_vs_d_star'] == pytest.approx(0.261, abs=2e-3)


@needs_sparc
def test_the_interval_is_not_specific_to_d_star():
    r = M.sparc_baryonic_fraction()
    assert r['ci95'][0] < 0.2263 < r['ci95'][1] and {'1/4', '1/phi^3', 'd*'} <= set(r['constants_inside_ci'])


@needs_sparc
def test_specimen_the_mean_fraction_follows_the_assumed_stellar_ml():
    # Directive #5: perturb the input that equals the target. The mean moves one for one with the assumed M/L and reaches 0.246 at M/L = 0.4905.
    w = M.sparc_ml_sweep()
    means = [r['mean'] for r in w['rows']]
    assert all(a < b for a, b in zip(means, means[1:])) and w['slope_mean_per_ml'] == pytest.approx(0.317, abs=0.01)
    assert w['ml_at_d_star'] == pytest.approx(0.4905, abs=0.005)
    lo, hi = M.sparc_baryonic_fraction(0.4, 0.4)['mean'], M.sparc_baryonic_fraction(0.6, 0.6)['mean']
    assert hi - lo > 0.05                                                # the "agreement" does not survive a 20% change in M/L


@needs_sparc
def test_the_fraction_depends_on_the_quality_subsample():
    assert M.sparc_baryonic_fraction(quality=2, n_min=4)['mean'] > 0.29                  # Q = 2: 0.299; the quoted 0.249 is the Q = 1 subsample


def test_sparc_functions_report_unrunnable_when_the_data_are_absent():
    r = M.sparc_baryonic_fraction(sparc_dir='/nonexistent/sparc')           # a missing directory must be reported, not raise
    assert r['status'].startswith('UNRUNNABLE') and 'N' not in r


# ---- specimen tests: the retracted statuses stay labelled -------------------------------------------

def test_the_report_carries_the_retractions_and_the_old_verdict():
    r = M.full_report()
    assert 'ACA-009' in r['black_hole_side']['retracted'] and 'ACA-009' in r['galaxy_side']['retracted']
    assert 'ESTABLISHED' not in r['black_hole_side']['status'] and 'confirmed' not in r['galaxy_side']['status'].lower()
    assert 'REFUTED' in r['cross_scale_check']['verdict_before_2026_11_29']


def test_module_registers_the_computed_equations():
    m = ObliqueGearModule()
    names = {e.name for e in m.formulary()}
    assert m.version == '0.2' and m.confidence_floor == 'OPEN' and len(names) == 14
    assert {'crank_angle_sensitivity', 'engine_gauge_check', 'wankel_gear_kinematics', 'sparc_baryonic_fraction', 'sparc_ml_sweep', 'wankel_swept_area'} <= names
