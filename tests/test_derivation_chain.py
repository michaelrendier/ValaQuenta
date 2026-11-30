"""The derivation_chain engine: the computed checks, and specimen tests that pin the ACA-008 artefacts (a check that compares a number with its
conjugate, a balance that is zero because one term is defined as minus the others, a "spectrum" that is the input list, a literal verified flag,
a typed rank that PARI contradicts, a "closest hypothesis" that the printed residuals contradict). The engine had no tests before the Clean House
pass of 2026-11-29."""
import math

import pytest

from ValaQuenta.engines.riemann_and_primes.derivation_chain import maths as D
from ValaQuenta.engines.riemann_and_primes.derivation_chain.tools import DerivationChainModule
from ValaQuenta.engine.registry import weakest_tier

RETIRED = ('yang_mills_dropout', 'berry_keating_dropout', 'noether_dropout', 'navier_stokes_dropout', 'langlands_dropout', 'bsd_dropout',
           'h_rb_emergence', 'geometric_observer', 'riemann_equals_fermat')


# ---- computed (results treatment) ---------------------------------------------------------------------

def test_xi_functional_equation_is_reproduced_independently():
    r = D.functional_equation_census()
    assert r['xi_residual'] < 1e-15


def test_the_conjugate_check_holds_for_any_real_series_and_cannot_see_a_zero():
    r = D.functional_equation_census()
    assert r['conjugate_symmetry'] == 0.0                      # |D(½+it)| = |D(½−it)| for a real series: it says nothing about ζ
    assert r['truncated_euler_at_gamma1'] > 0.05 and r['zeta_abs_at_gamma1'] < 1e-6   # the 15-prime product does not see the zero


def test_functional_equations_of_zeta_and_an_elliptic_curve_have_different_centres():
    pytest.importorskip('cypari')
    p = D.functional_equation_census()['pari']
    z, e = p['zeta'], p['E_x3_minus_x']
    assert z['Lambda(s)'] == pytest.approx(z['Lambda(k-s)'], rel=1e-12) and z['centre'] == 0.5
    assert e['Lambda(s)'] == pytest.approx(e['Lambda(k-s)'], rel=1e-12) and e['centre'] == 1.0
    assert abs(e['Lambda(s)'] - e['Lambda(1-s)']) > 0.1       # Λ_E is NOT symmetric under s ↔ 1−s


def test_the_gap_is_ln10_times_the_rounding_of_d_star():
    r = D.d_star_rounding()
    assert r['identity_residual'] < 1e-15
    gaps = {row['d_star']: row['gap'] for row in r['rows']}
    assert gaps[r['d_star_taut']] == pytest.approx(0.0, abs=1e-15)
    assert gaps[0.2464] < 0 < gaps[0.2460]                      # the sign follows the typed d*
    assert (gaps[0.2460] - gaps[0.2461]) == pytest.approx(math.log(10) * 1e-4, rel=1e-9)


def test_specimen_the_yang_mills_gap_follows_the_typed_d_star(monkeypatch):
    base = D.yang_mills_dropout()['yang_mills']['mass_gap']
    monkeypatch.setattr(D, 'D_STAR', 0.2461)
    moved = D.yang_mills_dropout()['yang_mills']['mass_gap']
    assert base == pytest.approx(0.000707, abs=1e-6) and moved == pytest.approx(base - math.log(10) * 1e-4, abs=1e-8)   # Directive #5: the target is in the input


def test_scale_invariance_does_not_single_out_xp():
    r = D.scale_invariant_candidates()
    assert not r['xp_is_unique'] and r['n_invariant'] >= 5
    assert r['invariant']['(xp)^2'] and r['invariant']['sin(xp)'] and not r['invariant']['x^2'] and not r['invariant']['x + p'] and not r['invariant']['x/p']


def test_noether_balance_is_zero_for_any_pair_and_the_scan_has_no_extremum_at_half():
    r = D.noether_by_construction()
    assert r['max_balance_random'] == 0.0
    ratios = [row['ratio'] for row in r['scan']]
    assert all(a < b for a, b in zip(ratios, ratios[1:])) and not r['extremum_at_half']     # monotone in σ: the minimum is the end of the scan


def test_the_phase_wave_has_no_node_and_a_real_standing_wave_does():
    r = D.phase_wave_has_no_node()
    assert r['min_modulus_phase_wave'] > 0.999999 and r['min_modulus_real_standing_wave'] < 1e-9
    assert r['galaxy_round_trip_yr'] == 100000.0


def test_curve_ranks_from_pari_and_the_typed_rank_that_was_wrong():
    pytest.importorskip('cypari')
    rows = {r['curve']: r for r in D.bsd_curve_table()['rows']}
    assert [rows[c]['rank_lower'] for c in ('y²=x³−x', 'y²+y=x³−x', 'y²+y=x³−7x+6')] == [0, 1, 3]
    assert [rows[c]['conductor'] for c in ('y²=x³−x', 'y²+y=x³−x', 'y²+y=x³−7x+6')] == [32, 37, 5077]
    assert all(r['analytic_rank'] == r['rank_lower'] == r['rank_upper'] for r in rows.values())     # holds on these instances; not a proof
    bad = rows['y²=x³−x²−2x']
    assert bad['conductor'] == 96 and bad['rank_lower'] == 0 and bad['typed_rank'] == 1 and not bad['typed_rank_correct']


def test_the_bsd_blue_values_use_fixed_invariants_and_would_change_with_the_curve():
    rows = D.bsd_dropout()['blue_at_primes']
    assert all(r['E_blue'] == pytest.approx(round(D.blue_energy(float(r['p']), 1.0 / r['p'], g2=1.0, g3=0.0), 8)) for r in rows)   # (g2, g3) = (1, 0) for every call
    assert D.blue_energy(3.0, 1 / 3.0, g2=2.0, g3=0.0) != D.blue_energy(3.0, 1 / 3.0)                                              # a different curve would give different values


def test_the_explicit_formula_agrees_with_chebyshev_psi_to_a_few_hundredths():
    r = D.explicit_formula_check()
    assert r['zeros_used'] == 3066 and r['max_abs_difference'] < 0.1


def test_a_decade_is_ln10_time_units_not_one():
    r = D.decade_in_hubble_times()
    assert r['time_for_factor_10'] == pytest.approx(math.log(10)) and not r['equals_one_hubble_time']


def test_the_tower_search_gives_no_evidence_for_ln10():
    r = D.tower_weight_null()
    assert r['family_size'] == 13 and r['closest_distance'] == pytest.approx(0.1574, abs=1e-3)
    assert r['fraction_random_targets_as_close'] > 0.3         # a random target is reached as closely in a large fraction of draws


def test_specimen_the_closest_tower_hypothesis_is_log2_and_the_text_now_says_so():
    r = D.d_star_tower_ln10()
    res = {c['hypothesis']: c['residual'] for c in r['candidates']}
    assert min(res, key=res.get) == 'log₂(dim+1)' == r['best_hypothesis']['hypothesis']
    assert 'log₂(dim+1) gives 1.987' in r['derivation'][4] and 'linear was closest' in r['derivation'][4]    # the original claim is recorded as corrected


def test_planck_checks_ratio_is_ln2_by_construction_and_constants_agree_with_codata():
    r = D.planck_checks()
    assert r['relative_difference_typed_vs_scipy'] < 1e-8
    assert r['landauer_over_planck'] == pytest.approx(math.log(2)) and r['hbar_times_ln2_over_E_planck'] != 1.0
    assert r['E_planck_J'] == pytest.approx(1.9561e9, rel=1e-4)


def test_specimen_the_observer_spectrum_is_the_list_it_is_given():
    zs = [14.134725, 21.02204, 25.010858]
    a = [r['E_obs'] for r in D.observer_spectrum(zs)]
    b = [r['E_obs'] for r in D.observer_spectrum([z + 1.0 for z in zs])]
    assert a == zs and [y - x for x, y in zip(a, b)] == pytest.approx([1.0, 1.0, 1.0])


def test_the_equidistance_statement_holds_and_the_symmetry_does_not_place_a_zero():
    r = D.geometry_definition()
    assert all(row['equidistant'] == row['Re(s)=½'] for row in r['equidistance_check'])
    rho = complex(0.7, 14.1347)                                # an off-line point: the quadruple closes under s → 1−s and s → s̄ anyway
    quad = [rho, 1 - rho, rho.conjugate(), 1 - rho.conjugate()]
    vals = [abs(D._xi(q)) for q in quad]
    assert max(vals) - min(vals) < 1e-15


# ---- specimen tests: the retracted artefacts stay labelled -----------------------------------------

@pytest.mark.parametrize('name', RETIRED)
def test_retired_results_carry_the_retraction_key(name):
    r = getattr(D, name)()
    assert 'ACA-00' in r['retracted']


def test_literal_flags_are_still_there_and_labelled():
    assert D.h_rb_emergence()['not_postulated'] is True and 'literal' in D.h_rb_emergence()['retracted']
    assert D.langlands_dropout()['gl2_case']['verified'] is True and 'literal' in D.langlands_dropout()['retracted']
    assert D.riemann_equals_fermat()['frey_smooth'] is True and 'Fermat input' in D.__doc__


def test_specimen_the_functional_equation_check_passes_for_a_conjugate_pair():
    r = D.riemann_equals_fermat()
    assert r['all_adjoint'] is True                            # it is True because |z| = |z̄|, whatever the function (see test above)


def test_the_chain_reports_claims_and_outcomes():
    c = D.full_derivation_chain()
    assert set(c['claims']) == {f'DC-{i}' for i in range(1, 15)}
    assert len(c['outcomes']) == 13 and all(k in c['outcomes'] for k in ('yang_mills_dropout', 'bsd_dropout', 'planck_ln_connection'))
    assert 'RETRACTED' in c['confidence']['tier_2_YM'] and 'RETRACTED' in c['confidence']['tier_2_N']


def test_the_bsd_row_was_corrected_and_the_typed_row_is_kept():
    r = D.bsd_dropout()
    assert r['retracted_rows'][0]['typed_rank'] == 1 and r['retracted_rows'][0]['PARI_rank'] == 0
    assert any(row['curve'] == 'y²+y=x³−x' and row['rank'] == 1 for row in r['bsd_cases'])


def test_module_registers_the_computed_equations_and_labels_the_claims():
    m = DerivationChainModule()
    names = {e.name for e in m.formulary()}
    assert m.version == '0.2' and m.confidence_floor == 'OPEN' and len(names) == 25
    for n in ('functional_equation_census', 'd_star_rounding', 'scale_invariant_candidates', 'noether_by_construction', 'bsd_curve_table', 'planck_checks'):
        assert n in names
    by = {e.name: e for e in m.formulary()}
    for n in RETIRED:
        assert weakest_tier(by[n].confidence) != 'ESTABLISHED', n          # no retired result is registered as established
