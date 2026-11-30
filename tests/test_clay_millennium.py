"""clay_millennium: the Clean House pass of 2026-11-29, one problem at a time. Riemann first (ACA-012): the computed results of RiemannHypothesisProof reproduced with mpmath,
and specimen tests that pin the retracted "proof" checks (a conjugate symmetry that holds for every real Dirichlet series, a type check, a balance that does not depend on zeta).
The ledger test needs the RiemannHypothesisProof repository on this machine (set RHP_DIR)."""
import math

import pytest

from ValaQuenta.modules.clay_millennium import maths as M
from ValaQuenta.modules.clay_millennium.tools import ClayMillenniumModule


# ---- Riemann: computed ----------------------------------------------------------------------------------

def test_pi_is_the_factor_that_centres_the_functional_equation():
    r = M.rh_pi_factor_symmetry()
    assert r['pi_centres_the_symmetry'] and all(x['with_pi'] < 1e-28 for x in r['rows'])
    assert max(x['without_pi'] for x in r['rows']) > 1.0 and min(x['without_pi'] for x in r['rows']) > 1e-6


def test_hardy_phase_at_the_zeros_is_minus_one_half_not_n_pi():
    r = M.rh_zero_phase(30)
    assert r['rows'][0]['offset'] == pytest.approx(-0.550253, abs=1e-6)
    assert r['mean_offset'] == pytest.approx(-0.5, abs=0.02) and 0.1 < r['sd_offset'] < 0.3
    assert r['spacing_over_rvm_mean'] == pytest.approx(0.981, abs=0.01)


def test_the_first_failure_of_gram_law_is_at_n_126_height_282_455():
    r = M.rh_gram_points(300.0)
    assert r['first_failure']['n'] == 126 and r['first_failure']['g'] == pytest.approx(282.4547, abs=1e-3)
    assert [f['n'] for f in r['failures']] == [126, 134] and r['n_points'] == 137


def test_the_flow_of_xi_prime_over_xi_has_the_parity_and_the_sign_on_the_grid():
    r = M.rh_flow_sign()
    assert r['parity_residual'] < 1e-12 and r['violations'] == 0 and r['grid_points'] == 600
    assert r['min_u_over_sigma_minus_half'] == pytest.approx(0.0463, abs=2e-3)


def test_the_zero_circles_sum_to_the_hadamard_constant():
    r = M.rh_hadamard_heartbeat(60)
    assert r['closed_form'] == pytest.approx(0.0230957, abs=1e-7) and abs(r['difference']) < 1e-4
    assert r['first_zero_share'] == pytest.approx(0.2164, abs=1e-3)


def test_the_cayley_map_puts_the_critical_line_on_the_unit_circle():
    r = M.rh_cayley_equator(50)
    assert r['max_abs_w_minus_1_on_zeros'] < 1e-14 and r['abs_w_sigma_0p4'] > 1.0 > r['abs_w_sigma_0p6']


@pytest.mark.skipif(M._rhp_dir() is None, reason='RiemannHypothesisProof not on this machine (set RHP_DIR)')
def test_the_rhp_ledger_passes_14_of_14():
    r = M.rh_ledger()
    assert r['total'] == 14 and r['passed'] == 14


def test_the_ledger_reports_unrunnable_without_the_repository(monkeypatch):
    monkeypatch.setattr(M, '_rhp_dir', lambda: None)
    assert M.rh_ledger()['status'].startswith('UNRUNNABLE')


def test_the_riemann_record_labels_every_step_and_leaves_step_4_open():
    r = M.riemann_hypothesis()
    st = dict((k, v) for k, _, v in r['steps'])
    assert r['status'] == 'OPEN' and st['4'] == 'OPEN' and st['4prime'] == 'OPEN' and st['3'].startswith('DEFINITIONAL')
    assert 'ACA-012' in r['retracted']['aca'] and len(r['not_built']) == 8


# ---- Riemann: specimen tests (ACA-012) -----------------------------------------------------------------

def test_specimen_the_conjugate_symmetry_check_holds_for_any_real_dirichlet_series():
    # the old check compared |zeta(1/2 + i g)| with |zeta(1/2 - i g)|: equal for every series with real coefficients, so it cannot test the zeros
    import cmath
    coef = [(-1) ** n * math.cos(n) for n in range(1, 40)]
    f = lambda s: sum(c * cmath.exp(-s * math.log(n)) for n, c in enumerate(coef, start=1))
    for t in (3.0, 14.1347, 21.022):
        assert abs(abs(f(complex(0.5, t))) - abs(f(complex(0.5, -t)))) < 1e-12


def test_specimen_gamma_all_real_does_not_depend_on_the_zeros(monkeypatch):
    monkeypatch.setattr(M, 'RIEMANN_ZEROS', [1.0, 2.0, 3.0])        # not zeros of anything
    assert M.rh_proof_stone()['gamma_all_real'] is True


def test_specimen_the_noether_balance_point_does_not_depend_on_zeta():
    for base in (2.0, 3.0, 7.3, 1000.0):                              # any base: b^(1-2 sigma) = 1 only at sigma = 1/2, by the symmetrisation
        best = min((abs(base ** (1 - 2 * s) - 1), s) for s in [0.1 + 0.8 * i / 16 for i in range(17)])
        assert best[1] == pytest.approx(0.5)


def test_the_old_functions_carry_the_retraction_and_the_old_confidence():
    for fn in (M.rh_proof_stone, M.rh_proof_wiles_conjugate, M.rh_noether_balance_scan, M.rh_spectral_decomposition, M.riemann_hypothesis_before_2026_11_29):
        r = fn()
        assert r['retracted']['aca'] == 'ACA-012' and r['confidence'] in ('OPEN', 'DEFINITIONAL', 'THEORETICAL') and 'confidence_before_2026_11_29' in r
        assert fn.__doc__.startswith('[RETRACTED 2026-11-29, ACA-012')


def test_module_registers_the_rh_equations():
    m = ClayMillenniumModule()
    names = {e.name for e in m.formulary()}
    assert {'rh_pi_factor_symmetry', 'rh_zero_phase', 'rh_gram_points', 'rh_flow_sign', 'rh_hadamard_heartbeat', 'rh_cayley_equator', 'rh_ledger'} <= names


def test_the_number_of_gram_points_equals_floor_of_theta_over_pi_plus_one():
    import mpmath as mp
    mp.mp.dps = 20
    assert M.rh_gram_points(300.0)['n_points'] == int(mp.floor(mp.siegeltheta(300) / mp.pi)) + 1     # an independent count: theta is increasing


# ---- Yang-Mills (ACA-013): gauge theory computed ----------------------------------------------------------

def test_the_bpst_instanton_field_strength_from_the_potential_is_self_dual_with_action_8_pi_squared_and_charge_1():
    r = M.ym_instanton(1.3)
    assert r['field_strength_residual'] < 1e-8 and r['self_duality_residual'] < 1e-12
    assert r['action'] == pytest.approx(8 * math.pi ** 2, rel=1e-9) and r['charge'] == pytest.approx(1.0, abs=1e-12)


def test_the_one_loop_coupling_runs_down_with_the_scale_and_lambda_is_invariant():
    for N in (2, 3):
        r = M.ym_running_coupling(N)
        assert r['b0'] == pytest.approx(11 * N / (48 * math.pi ** 2), rel=1e-12)
        g = [x[1] for x in r['flow']]
        assert all(a > b for a, b in zip(g, g[1:])) and r['lambda_invariance_residual'] < 1e-12 and r['beta_function_residual'] < 1e-8


def test_2d_u1_wilson_loops_equal_the_exact_bessel_ratio_to_the_area():
    r = M.ym_u1_2d(1.5, L=8, sweeps=900, therm=200)
    assert r['plaquette_exact'] == pytest.approx(0.5961332, abs=1e-6) and r['string_tension_exact'] == pytest.approx(0.5172911, abs=1e-6)
    for k in ((1, 1), (1, 2), (2, 2), (2, 3)):
        v = r['loops'][k]
        assert abs(v['measured'] - v['exact']) < 4 * v['error'] + 0.004, k


def test_the_su2_lattice_code_reproduces_the_exact_2d_plaquette_i2_over_i1():
    from scipy.special import iv
    r = M.ym_su2_lattice(1.0, L=8, sweeps=400, therm=80, d=2)
    ex = float(iv(2, 1.0) / iv(1, 1.0))
    assert abs(r['plaquette'][0] - ex) < 4 * r['plaquette'][1] + 0.004
    assert abs(r['loops'][(1, 2)][0] - ex ** 2) < 4 * r['loops'][(1, 2)][1] + 0.006


def test_the_4d_su2_loops_fall_with_area_and_the_plaquette_is_below_the_leading_strong_coupling_term():
    r = M.ym_su2_lattice(1.5, L=4, sweeps=120, therm=30, d=4)
    w = {k: v[0] for k, v in r['loops'].items()}
    assert w[(1, 1)] > w[(1, 2)] > w[(2, 2)] > 0 and r['plaquette'][0] < M.ym_strong_coupling(1.5)['plaquette']
    assert r['creutz_ratio_2_2'] > 0.5 and 0.2 < r['acceptance'] < 0.9


def test_specimen_a_metropolis_that_changes_both_parities_at_once_misses_the_exact_u1_plaquette():
    # the bug found in the first version of ym_u1_2d: the proposal was applied to every link when evaluating the local action, so the neighbours
    # of the other parity changed in the same plaquette. The exact result catches it: 0.504 against 0.596.
    import numpy as np
    rng = np.random.default_rng(2); L = 8; beta = 1.5
    th = rng.uniform(-np.pi, np.pi, size=(2, L, L)); par = np.add.outer(np.arange(L), np.arange(L)) % 2
    plaq = lambda t: t[0] + np.roll(t[1], -1, axis=0) - np.roll(t[0], -1, axis=1) - t[1]
    def la(t, mu, new):
        t2 = t.copy(); t2[mu] = new; P = plaq(t2)
        return np.cos(P) + np.cos(np.roll(P, 1, axis=1 if mu == 0 else 0))
    vals = []
    for sw in range(1200):
        for mu in (0, 1):
            for pr in (0, 1):
                prop = th[mu] + rng.uniform(-1, 1, size=(L, L))                       # the buggy form: every link proposed
                acc = (np.log(rng.uniform(size=(L, L))) < beta * (la(th, mu, prop) - la(th, mu, th[mu]))) & (par == pr)
                th[mu] = np.where(acc, prop, th[mu])
        if sw > 200:
            vals.append(np.cos(plaq(th)).mean())
    assert abs(np.mean(vals) - M._bessel_ratio(beta)) > 0.05


def test_the_retired_yang_mills_derivation_is_arithmetic_and_labelled():
    r = M.yang_mills_mass_gap_before_2026_11_29()
    assert r['G_min'] == pytest.approx(1 / 29) and r['retracted']['aca'] == 'ACA-013' and r['confidence'] == 'OPEN'
    n = M.yang_mills_mass_gap()
    st = dict((k, v) for k, _, v in n['steps'])
    assert n['status'] == 'OPEN' and st['4'] == 'OPEN' and st['5'].startswith('OPEN') and len(n['not_built']) == 4
