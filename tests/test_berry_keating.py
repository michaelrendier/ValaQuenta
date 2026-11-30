"""The berry_keating engine: the computed count law and dilation spectrum, and specimen tests that pin the ACA-007 artefacts
(a harmonic-oscillator ladder given as the xp spectrum, a hyperbola called a torus, an 'open gap' that is a rounding, a status written
above the evidence). The engine had no tests before the Clean House pass of 2026-11-29."""
import math

import pytest

from ValaQuenta.engines.riemann_and_primes.berry_keating import maths as B
from ValaQuenta.engines.riemann_and_primes.berry_keating.tools import BerryKeatingModule


# ---- computed (results treatment) ------------------------------------------------------------------

def test_dilation_spectrum_spacing_is_two_pi_hbar_over_L_and_falls_with_the_box():
    sp = {L: B.dilation_spectrum(L)['mean_spacing'] for L in (10.0, 20.0, 40.0)}
    for L, v in sp.items():
        assert v == pytest.approx(2 * math.pi / L, rel=1e-12)
    assert sp[10.0] / sp[40.0] == pytest.approx(4.0, rel=1e-12)          # continuous in the limit: no fixed spacing


def test_dilation_spectrum_has_no_half_integer_ladder():
    ev = B.dilation_spectrum(20.0)['eigenvalues']
    assert min(abs(e) for e in ev) < 1e-12                               # E = 0 is in the spectrum; the ladder ħ(n + 1/2) has none


def test_cutoff_count_closed_form_equals_the_integrated_area():
    for E in (50.0, 200.0, 1000.0):
        assert B.xp_cutoff_area(E, 1.0, 2 * math.pi, n=40000) / (2 * math.pi) == pytest.approx(B.xp_cutoff_count(E), rel=2e-5)


def test_cutoff_count_minus_smooth_count_tends_to_one_eighth_from_below():
    c = B.count_comparison((50.0, 200.0, 1000.0, 3000.0))
    d = [r['cutoff_minus_smooth'] for r in c['rows']]
    assert all(a < b for a, b in zip(d, d[1:])) and all(x < 0.125 for x in d)
    assert d[-1] == pytest.approx(0.125, abs=1e-4)


def test_the_cutoff_product_is_an_input_and_the_one_eighth_follows_it():
    # Directive #5: the agreement uses lx·lp = 2πħ, a chosen cell. Change the product and the difference grows with E.
    E = 1000.0
    other = B.xp_cutoff_area(E, 1.0, 3.0, n=40000) / (2 * math.pi)
    assert abs(other - B.riemann_von_mangoldt_smooth(E)) > 10.0


def test_zero_count_is_an_integer_staircase_around_the_smooth_count():
    c = B.count_comparison((50.0, 200.0, 1000.0, 3000.0))
    assert c['n_zeros_file'] == 3066 and c['highest_zero'] < 3600
    assert all(isinstance(r['zeros'], int) and abs(r['zeros_minus_smooth']) < 1.0 for r in c['rows'])


# ---- specimen tests: the retracted artefacts stay labelled -----------------------------------------

def test_h_nn_ladder_is_labelled_retracted_and_its_spacing_is_an_input():
    for h in (0.1, 1.0, 7.0):
        r = B.h_nn_eigenvalues(h, 10)
        assert r['mean_spacing'] == pytest.approx(h) and 'ACA-007' in r['retracted']


def test_d_star_gap_is_the_rounding_and_is_labelled():
    r = B.d_star_gap_report()
    assert r['gap'] == pytest.approx(abs(B.A_PI - 0.246 * math.log(10))) and 'ACA-001' in r['retracted']


def test_xp_energy_is_an_input_and_the_surface_is_a_hyperbola():
    r = B.xp_spectrum_discrete(0.5)
    assert r['energy_E'] == pytest.approx(B.D_STAR_SPEC * 0.5) and all(abs(x * p - r['energy_E']) < 1e-12 for x, p in zip(r['x_values'], r['p_values']))
    assert 'hyperbola' in r['retracted']


def test_t_map_does_not_carry_a_resolved_status_without_a_label():
    assert 'retracted' in B.T_map_scaffold(2.0)


def test_module_registers_the_computed_equations():
    names = [e.name for e in BerryKeatingModule().formulary()]
    assert 'dilation_spectrum' in names and 'count_comparison' in names and BerryKeatingModule().version == '0.2'
    out = BerryKeatingModule().run('count_comparison', {})['result']
    assert len(out['rows']) == 4
