"""inductive_onset_residual: each test compares independently computed quantities."""
import math
import os

import pytest

from ValaQuenta.engine import constants as C
from ValaQuenta.engines.operators.inductive_onset_residual import maths as m


def test_induction_rate_is_omega_over_ln10_not_the_running_value():
    r = m.induction()
    for start, rate in r['digits_per_step_measured'].items():
        assert abs(rate - C.A_PI / math.log(10)) < 1e-6, start
        assert abs(rate - C.D_STAR) > 2e-4, start


def test_delta_is_ln10_times_the_rate_difference():
    o = m.onset_residual()
    assert abs(o['delta'] - math.log(10) * (-math.log10(C.A_PI) - C.D_STAR)) < 1e-15
    assert o['agreeing_decimals'] == 3


def test_hub_weight_is_one_minus_depth_squared():
    for d in (0.0, 0.3, 0.6, 1.0):
        assert abs(m.hub_fiber(d)['fixed_point_weight'] - (1 - d * d)) < 1e-12


def test_explicit_formula_is_close_to_exact_psi():
    assert abs(m.explicit_formula(10.5, 20)['error']) < 0.5


@pytest.mark.skipif(not os.path.isdir(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "Ainulindale")),
                    reason="the census counts files in the sibling repositories (the ThePlace workspace); a clean clone of ValaQuenta alone has none")
def test_census_finds_the_running_value():
    c = m.census()
    assert c['totals']['running 0.246(0)'] > 100


def test_validate_all_pass():
    assert m.validate()['all_pass']


def test_symbols_records_every_source():
    assert {'author_2026_11_21', 'first_code_2026_04_15', 'readme_2026_04_15'} <= set(m.symbols())


def test_module_registers_and_runs(registry):
    mod = registry.get_module('inductive_onset_residual')
    assert mod.run('summary', {})['result']['all_pass']


# ---- Clean House 2026-11-29 (ACA-011): what the residual is, and what the checks were -----------------------

def test_the_error_ratio_of_the_iteration_is_omega_by_an_independent_mpmath_route():
    import mpmath as mp
    mp.mp.dps = 40
    W = mp.lambertw(1).real
    assert abs(float(W) - C.A_PI) < 1e-15 and abs(float(-mp.log10(W)) - C.A_PI / math.log(10)) < 1e-15
    x, prev, ratios = mp.mpf('0.3'), None, []
    for n in range(30):
        x = mp.exp(-x)
        e = abs(x - W)
        if prev is not None and n > 8:
            ratios.append(float(e / prev))
        prev = e
    assert all(abs(r - C.A_PI) < 1e-6 for r in ratios[-4:])


def test_specimen_delta_follows_the_typed_d_star_one_for_one():
    r = m.delta_vs_typed_d_star()
    d = r['delta']
    assert d[0.2463] == pytest.approx(1.6582e-05, rel=1e-3) and d[0.24631] < 0 < d[0.246]
    assert d[0.2455] > d[0.246] > d[0.2461] > d[0.2463] > d[0.24631] > d[0.2465]        # monotone in the typed value
    assert r['half_unit_movement'] == pytest.approx(1.1513e-3, rel=1e-3) and r['working_over_movement'] == pytest.approx(0.614, abs=2e-3)


def test_the_near_match_to_inverse_sqrt2_is_inside_the_input_uncertainty_and_common_in_its_family():
    g = m.gap_vs_inverse_sqrt2()
    assert g['relative_gap'] == pytest.approx(3.546e-4, rel=1e-3) and g['absolute_gap'] == pytest.approx(2.5075e-7, rel=1e-3)
    assert g['uncertainty_over_gap'] > 4000 and g['delta_in_family'] and 0.005 < g['null_fraction'] < 0.03


def test_the_validate_checks_are_labelled_and_four_are_not_independent():
    v = m.validate()
    assert v['all_pass'] and set(v['kinds']) == set(v['checks'])
    bad = [k for k, t in v['kinds'].items() if not t.startswith('INDEPENDENT')]
    assert len(bad) == 5 and v['n_independent'] == 5          # two definitional, two self-comparisons, one loose


def test_the_running_value_check_compares_the_file_value_with_its_own_copy():
    # D_STAR_RUN is assigned from C.D_STAR at import, so on a fresh import the two sides are the same number.
    assert m.D_STAR_RUN == C.D_STAR
    assert m.validate()['kinds']['running_value_is_the_constants_file_value'].startswith('SELF-COMPARISON')


def test_the_truncated_explicit_formula_converges_slowly_in_rms_and_not_in_the_maximum():
    r = m.explicit_formula_convergence(ns=(10, 40), n_x=20)['rows']
    assert r[1]['rms'] < r[0]['rms'] and r[1]['max'] > 0.5            # the maximum stays large near the jumps of psi


def test_the_code_zero_table_matches_mpmath_to_1e_6():
    zs = m._zeros_mpmath(20)
    assert max(abs(a - b) for a, b in zip(m.RIEMANN_ZEROS[:20], zs)) < 1e-6


def test_the_symbols_record_names_a_source_file_that_exists():
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    where = m.symbols()['first_code_2026_04_15']['where']
    assert 'does not exist' in where                                    # the old path is recorded as missing, the new one as read
    path = os.path.join(here, 'PtolemyDesktop', 'Archive', 'ainulindale_smip_core', 'smnnip_lagrangian_pure.py')
    if os.path.isdir(os.path.dirname(path)):
        assert os.path.exists(path)
