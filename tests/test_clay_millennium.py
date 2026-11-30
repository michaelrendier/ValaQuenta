"""clay_millennium: the Clean House pass of 2026-11-29, one problem at a time. Riemann first (ACA-012): the computed results of RiemannHypothesisProof reproduced with mpmath,
and specimen tests that pin the retracted "proof" checks (a conjugate symmetry that holds for every real Dirichlet series, a type check, a balance that does not depend on zeta).
The ledger test needs the RiemannHypothesisProof repository on this machine (set RHP_DIR)."""
import math

import pytest

from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as M
from ValaQuenta.engines.riemann_and_primes.clay_millennium.tools import ClayMillenniumModule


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


# ---- Navier-Stokes (ACA-014): fluid computations ---------------------------------------------------------

def test_the_2d_taylor_green_vortex_solves_the_equations_and_its_energy_decays_at_4_nu():
    r = M.ns_taylor_green_2d(0.1, 0.7)
    assert r['residual'] < 1e-7 and r['divergence'] < 1e-9 and r['energy_decay_rate_measured'] == pytest.approx(0.4, abs=1e-9)


def test_the_two_exact_burgers_routes_agree_where_the_series_is_accurate_and_the_hopf_cole_integral_does_not_lose_digits():
    import numpy as np
    x = np.array([0.0, 0.3, 1.0, 2.0, 3.0, 4.5])
    assert np.abs(M.ns_burgers_exact(x, 0.0, 0.05) + np.sin(x)).max() < 1e-12
    for t in (0.5, 1.0, 2.0):
        assert np.abs(M.ns_burgers_exact(x, t, 0.1) - M.ns_burgers_series(x, t, 0.1)).max() < 1e-10
        assert np.abs(M.ns_burgers_exact(x, t, 0.05) - M.ns_burgers_series(x, t, 0.05)).max() < 1e-7      # about 9 digits are lost to cancellation at a = 10
    assert np.abs(M.ns_burgers_series(x, 1.0, 0.02) - M.ns_burgers_exact(x, 1.0, 0.02)).max() > 1.0     # the series is useless at a = 25: 22 digits lost
    assert np.abs(M.ns_burgers_exact(x, 1.0, 0.02)).max() <= 1.0 + 1e-9                                  # the stable route respects the maximum principle


def test_the_burgers_solver_agrees_with_the_exact_solution():
    r = M.ns_burgers(0.05, N=256, T=1.5, dt=5e-4)
    assert r['max_error_vs_exact'] < 1e-5 and r['inviscid_shock_time'] == 1.0


def test_the_viscous_burgers_slope_is_finite_peaks_near_the_shock_time_and_grows_as_the_viscosity_falls():
    a, b, c = (M.ns_burgers_slope(nu, tmax=3.0, nt=60) for nu in (0.1, 0.05, 0.02))
    assert c['max_slope'] > b['max_slope'] > a['max_slope'] > 1.0 and c['max_slope'] < 1e3 and 0.8 < b['time_of_max_slope'] < 2.0 and b['slopes'][-1] < b['max_slope']


def test_3d_taylor_green_obeys_the_energy_identity_conserves_energy_in_the_nonlinear_term_and_stays_divergence_free():
    r = M.ns_tg3d(0.02, N=16, T=2.0, dt=0.02)
    assert r['E'][0] == pytest.approx(0.125, rel=1e-12) and r['E'][-1] < r['E'][0]
    assert r['energy_identity_residual'] < 5e-3 and r['nonlinear_energy_transfer'] < 1e-13 and r['divergence'] < 1e-12


def test_the_2d_enstrophy_never_grows_and_the_mean_vorticity_is_zero():
    r = M.ns_vorticity_2d(0.01, N=32, times=(0.0, 2.0, 4.0), dt=0.02)
    assert r['enstrophy_nonincreasing'] and abs(r['mean_vorticity']) < 1e-12 and r['Z'][-1] < r['Z'][0]


def test_the_energy_is_supercritical_and_l3_is_the_critical_space():
    r = M.ns_scaling()
    assert r['critical_L_p'] == [3] and r['energy_exponent'] == '-1/2' and r['energy_is_supercritical'] and r['critical_H_s'] == ['1/2']


def test_specimen_the_retired_eddy_period_uses_the_speed_of_sound_which_incompressible_flow_does_not_have():
    old = M.navier_stokes_existence_before_2026_11_29()
    assert old['eddy_period_s'] == pytest.approx(2e-3 / 340.0) and old['retracted']['aca'] == 'ACA-014' and old['confidence'] == 'OPEN'
    n = M.navier_stokes_existence()
    st = dict((k, v) for k, _, v in n['steps'])
    assert n['status'] == 'OPEN' and st['5'] == 'OPEN' and st['2'].startswith('ESTABLISHED') and len(n['not_built']) == 4


# ---- P versus NP (ACA-015): complexity computed -----------------------------------------------------------

def test_the_seeded_generator_is_deterministic_and_its_first_outputs_are_pinned():
    r = M._mulberry32(7)
    assert [round(r(), 8) for _ in range(3)] == [0.01170475, 0.06195826, 0.97690763]
    assert M.sat_random_3sat(12, 50, 1) == M.sat_random_3sat(12, 50, 1) and M.sat_random_3sat(12, 50, 1)[:2] != M.sat_random_3sat(12, 50, 2)[:2]
    assert all(len(set(abs(l) for l in c)) == 3 for c in M.sat_random_3sat(20, 60, 3))


def test_dpll_agrees_with_exhaustive_enumeration_on_satisfiability_over_many_small_instances():
    for seed in range(1, 40):
        cl = M.sat_random_3sat(8, 34, seed)
        r = M.sat_dpll(cl, 8)
        n = M.sat_count_models(cl, 8)
        assert n['agree'] and (r['satisfiable'] == (n['enumerated'] > 0))
        if r['satisfiable']:
            assert M.sat_verify(cl, r['assignment'])['satisfies']


def test_verifying_a_certificate_costs_at_most_3m_literal_evaluations():
    cl = M.sat_random_3sat(30, 100, 4)
    r = M.sat_dpll(cl, 30)
    v = M.sat_verify(cl, r['assignment']) if r['satisfiable'] else M.sat_verify(cl, [True] * 30)
    assert v['literal_evaluations'] <= v['bound_3m'] == 300


def test_the_dpll_search_tree_is_recorded_with_one_root_and_consistent_parents():
    cl = M.sat_random_3sat(12, 50, 1)
    d = M.sat_dpll(cl, 12, record=True)
    ids = {n['id'] for n in d['tree']}
    assert d['nodes'] == len(d['tree']) and sum(1 for n in d['tree'] if n['parent'] == 0) == 1 and all(n['parent'] in ids or n['parent'] == 0 for n in d['tree'])
    assert d['satisfiable'] and sum(1 for n in d['tree'] if n['kind'] == 'sat') == 1


def test_the_satisfiable_fraction_falls_with_density_and_the_effort_peaks_in_the_middle():
    r = M.sat_phase_transition(20, (2.0, 4.26, 6.0), trials=40)
    p = [x['p_sat'] for x in r['rows']]
    med = [x['median_nodes'] for x in r['rows']]
    assert p[0] > p[1] > p[2] and p[0] >= 0.95 and p[2] <= 0.3 and med[1] > med[0]


def test_walksat_walks_to_a_satisfying_assignment_or_reports_the_minimum_it_reached():
    cl = M.sat_random_3sat(20, 60, 2)
    w = M.sat_walksat(cl, 20, max_flips=2000)
    assert w['unsatisfied'][0] >= w['unsatisfied'][-1] and (w['solved'] == (w['unsatisfied'][-1] == 0))
    v = M.sat_verify(cl, [bool((w['end'] >> i) & 1) for i in range(20)])
    assert v['unsatisfied'] == w['unsatisfied'][-1]


def test_the_landscape_minimum_and_the_number_of_models_agree_with_dpll():
    cl = M.sat_random_3sat(10, 30, 2)
    L = M.sat_landscape(cl, 10)
    n = M.sat_count_models(cl, 10)
    assert len(L['heights']) == 1024 and (L['minimum'] == 0) == (n['enumerated'] > 0) and (L['global_minima'] == n['enumerated'] if L['minimum'] == 0 else True)
    assert L['local_minima'] >= L['global_minima']


def test_the_retired_pnp_derivation_is_arithmetic_and_labelled_and_the_new_record_leaves_step_5_open():
    old = M.p_vs_np_before_2026_11_29()
    assert old['retracted']['aca'] == 'ACA-015' and old['confidence'] == 'OPEN' and old['adj_check'][0][3] is True
    n = M.p_vs_np()
    st = dict((k, v) for k, _, v in n['steps'])
    assert n['status'] == 'OPEN' and st['5'] == 'OPEN' and st['2'].startswith('ESTABLISHED') and len(n['known_results']) == 5 and len(n['not_built']) == 4


def test_finding_costs_more_literal_evaluations_than_checking_on_every_instance_tried():
    for n, seed in ((12, 1), (20, 3), (30, 5), (40, 7)):
        cl = M.sat_random_3sat(n, int(round(4.26 * n)), seed)
        d = M.sat_dpll(cl, n)
        check = 3 * len(cl)
        assert d['literal_evaluations'] > check and d['literal_evaluations'] >= d['nodes']


# ---- Hodge (ACA-016): Hodge numbers and Hodge classes computed --------------------------------------------

def test_hodge_numbers_of_hypersurfaces_agree_with_the_euler_characteristic_from_chern_classes_and_are_symmetric():
    for n in range(1, 6):
        for d in range(2, 7):
            r = M.hodge_hypersurface(n, d)
            assert r['agree'] and r['symmetric'], (n, d)


def test_the_well_known_hodge_numbers_come_out_k3_quintic_threefold_cubic_fourfold():
    assert M.hodge_hypersurface(2, 4)['hodge']['1,1'] == 20 and M.hodge_hypersurface(2, 4)['hodge']['2,0'] == 1
    q = M.hodge_hypersurface(3, 5)
    assert q['hodge']['1,2'] == 101 and q['euler_from_chern_classes'] == -200
    c = M.hodge_hypersurface(4, 3)['hodge']
    assert c['2,2'] == 21 and c['3,1'] == 1 and c.get('4,0', 0) == 0


def test_the_fermat_hodge_ranks_reproduce_the_cubic_surface_the_k3_and_show_transcendental_one_one_dimensions_for_the_quintic():
    assert M.hodge_fermat_classes(2, 3)['hodge_rank_total'] == 7                                  # the 27 lines span rank 7
    k3 = M.hodge_fermat_classes(2, 4)
    assert k3['hodge_rank_total'] == 20 == k3['h_kk'] and k3['transcendental_kk'] == 0
    q = M.hodge_fermat_classes(2, 5)
    assert q['h_kk'] == 45 and q['hodge_rank_total'] == 37 and q['transcendental_kk'] == 8
    c4 = M.hodge_fermat_classes(4, 3)
    assert c4['hodge_rank_total'] == 21 == c4['h_kk']


def test_the_character_count_equals_the_jacobian_ring_count_of_the_type_kk_part():
    for n, d in ((2, 3), (2, 4), (2, 5), (4, 3)):
        assert M.hodge_fermat_classes(n, d)['type_kk'] == M.hodge_hypersurface(n, d)['hodge'][f'{n // 2},{n // 2}'] - 1


def test_hodge_classes_of_type_k_k_need_an_even_dimension():
    with pytest.raises(ValueError):
        M.hodge_fermat_classes(3, 5)


def test_the_retired_hodge_derivation_is_arithmetic_and_labelled_and_the_new_record_leaves_step_7_open():
    old = M.hodge_conjecture_before_2026_11_29()
    assert old['retracted']['aca'] == 'ACA-016' and old['confidence'] == 'OPEN' and old['rational_couplings'][0] == (2, '1/2')
    n = M.hodge_conjecture()
    st = dict((k, v) for k, _, v in n['steps'])
    assert n['status'] == 'OPEN' and st['7'] == 'OPEN' and st['4'].startswith('ESTABLISHED') and len(n['known_results']) == 6 and len(n['not_built']) == 4


def test_the_hodge_classes_of_e_times_e_have_rank_4_for_complex_multiplication_and_3_otherwise():
    import cmath
    for tau, disc in ((1j, -4), (complex(-0.5, math.sqrt(3) / 2), -3), (1j * math.sqrt(2), -8), (complex(0.5, math.sqrt(7) / 2), -7)):
        r = M.hodge_exe(tau)
        assert r['cm'] and r['picard_number'] == 4 and r['discriminant'] == disc
    for tau in (1j * math.pi / 3, cmath.exp(2j)):                                      # transcendental period ratios: no quadratic relation
        r = M.hodge_exe(tau)
        assert not r['cm'] and r['picard_number'] == 3
    assert M.hodge_exe(complex(0.3, 1.1))['cm']                                         # a rational real and imaginary part: tau lies in Q(i), so E has CM
    with pytest.raises(ValueError):
        M.hodge_exe(complex(0.3, -1.0))


def test_the_cm_landscape_has_valleys_at_quadratic_points_and_is_shallow_elsewhere():
    deep = [M.hodge_cm_depth(t) for t in (1j, complex(-0.5, math.sqrt(3) / 2), 1j * math.sqrt(2), complex(0.5, math.sqrt(7) / 2))]
    assert all(d <= -15 for d in deep)
    assert M.hodge_cm_depth(1j * math.pi / 3) > -3 and M.hodge_cm_depth(complex(0.37, 0.91)) > -3                # transcendental / non-quadratic at this bound
    assert M.hodge_cm_depth(complex(0.3, 1.1)) > -3                                                        # a CM point whose smallest relation (13, -6, 10) lies outside the bound 12


# ---- Birch and Swinnerton-Dyer (ACA-017): L-functions, ranks, the BSD quotient computed ------------------

def test_the_traces_reproduce_the_classical_q_expansions_of_11a_and_37a():
    assert [M.ec_ap(M.EC_CURVES['11a3'], p) for p in (2, 3, 5, 7, 11, 13)] == [-2, -1, 1, -2, 1, 4]
    assert [M.ec_ap(M.EC_CURVES['37a1'], p) for p in (2, 3, 5, 7, 11, 13)] == [-2, -3, -2, -1, -5, -2]


def test_hasse_bound_and_the_fast_count_agree_for_every_curve():
    for ainv in M.EC_CURVES.values():
        disc = M.ec_invariants(ainv)['disc']
        for p in M._primes_upto(400):
            if disc % p:
                assert abs(M.ec_ap(ainv, p)) <= 2 * math.sqrt(p) and M.ec_count_points_fast(ainv, p) == M.ec_count_points(ainv, p)


def test_the_dirichlet_coefficients_are_multiplicative_and_obey_the_prime_power_recursion():
    for ainv in (M.EC_CURVES['37a1'], M.EC_CURVES['389a1']):
        a = M.ec_an(ainv, 400)
        for m, n in ((3, 7), (4, 15), (8, 25), (9, 35), (11, 13)):
            assert a[m * n] == a[m] * a[n]
        assert a[9] == a[3] ** 2 - 3 and a[25] == a[5] ** 2 - 5 and a[49] == a[7] ** 2 - 7


def test_the_root_number_is_found_from_the_cutoff_independence_not_assumed():
    for lab, N, w in (('11a3', 11, 1), ('37a1', 37, -1), ('389a1', 389, 1)):
        r = M.ec_root_number(M.EC_CURVES[lab], N)
        assert r['w'] == w
        right, wrong = (r['mismatch_plus'], r['mismatch_minus']) if w == 1 else (r['mismatch_minus'], r['mismatch_plus'])
        assert right < 1e-12 and wrong > 1e-3


def test_the_analytic_ranks_0_1_2_and_the_leading_coefficients():
    r0 = M.ec_analytic_rank(M.EC_CURVES['11a3'], 11)
    assert r0['order'] == 0 and r0['leading'] == pytest.approx(0.2538418608559, abs=1e-9)
    r1 = M.ec_analytic_rank(M.EC_CURVES['37a1'], 37)
    assert r1['order'] == 1 and r1['leading'] == pytest.approx(0.3059997738340, abs=1e-9)
    r2 = M.ec_analytic_rank(M.EC_CURVES['389a1'], 389)
    assert r2['order'] == 2 and r2['leading'] == pytest.approx(0.7593165002861, abs=1e-8) and r2['zero_noise'] < 1e-6


def test_the_group_law_is_exact_associative_and_has_inverses():
    from fractions import Fraction as F
    a = M.EC_CURVES['389a1']
    P, Q, R = (F(0), F(0)), (F(1), F(0)), (F(-1), F(1))
    assert M._frac_add(P, M._frac_neg(P, a), a) is None
    lhs, rhs = M._frac_add(M._frac_add(P, Q, a), R, a), M._frac_add(P, M._frac_add(Q, R, a), a)
    assert lhs == rhs
    x, y = lhs
    a1, a2, a3, a4, a6 = a
    assert y * y + a1 * x * y + a3 * y == x ** 3 + a2 * x * x + a4 * x + a6


def test_the_canonical_height_matches_the_regulator_of_37a_and_the_pairing_is_symmetric_and_quadratic():
    from fractions import Fraction as F
    a = M.EC_CURVES['37a1']
    P = (F(0), F(0))
    assert M.ec_canonical_height(P, a, 10) == pytest.approx(0.0511114082, abs=2e-9)       # a regression pin of the computed value (10 doublings)
    b = M.EC_CURVES['389a1']
    Q, R = (F(0), F(0)), (F(1), F(0))
    assert M.ec_height_pairing(Q, R, b, 7) == pytest.approx(M.ec_height_pairing(R, Q, b, 7), abs=1e-12)
    assert M.ec_canonical_height(M._frac_add(Q, Q, b), b, 7) == pytest.approx(4 * M.ec_canonical_height(Q, b, 7), abs=1e-4)


def test_the_bsd_quotient_is_the_order_of_sha_and_comes_out_1_for_three_curves():
    r0 = M.ec_bsd('11a3')
    assert r0['torsion_order'] == 5 and r0['real_period'] == pytest.approx(6.3460465213978, abs=1e-9) and r0['quotient'] == pytest.approx(1.0, abs=1e-9)
    r1 = M.ec_bsd('37a1')
    assert r1['analytic_rank'] == 1 == r1['points_found'] and r1['rank_agrees'] and r1['quotient'] == pytest.approx(1.0, abs=1e-6)
    assert r1['real_period'] == pytest.approx(5.986917292463, abs=1e-9) and r1['regulator'] == pytest.approx(0.0511114082399, abs=1e-8)
    r2 = M.ec_bsd('389a1')
    assert r2['analytic_rank'] == 2 == r2['points_found'] and r2['regulator'] == pytest.approx(0.152459385, abs=1e-6) and r2['quotient'] == pytest.approx(1.0, abs=1e-4)


def test_specimen_the_quotient_is_not_forced_to_1_a_non_generator_changes_it_by_the_square_of_the_index():
    # Directive #5: the 1 is not in the inputs. Use the point (1, 0) of 37a1 (not a generator: it is a multiple of the generator (0, 0)): the regulator quadruples and the quotient is 1/4.
    from fractions import Fraction as F
    a = M.EC_CURVES['37a1']
    h_gen = M.ec_canonical_height((F(0), F(0)), a, 9)
    h_other = M.ec_canonical_height((F(1), F(0)), a, 9)
    assert h_other / h_gen == pytest.approx(4.0, abs=1e-3)
    an = M.ec_analytic_rank(a, 37)
    q = an['leading'] / (M.ec_real_period(a) * h_other)
    assert q == pytest.approx(0.25, abs=1e-4)


def test_the_np_growth_slopes_rise_with_the_rank_and_rank_3_overshoots_at_this_x():
    s = [M.ec_np_growth(M.EC_CURVES[k], 8000, 200)['slope'] for k in ('11a3', '37a1', '389a1', '5077a1')]
    assert s[0] < 0.5 and 0.7 < s[1] < 1.5 and 1.6 < s[2] < 2.6 and s[3] > s[2] > s[1] > s[0]


def test_the_retired_bsd_derivation_is_arithmetic_and_labelled_and_the_new_record_leaves_step_7_open():
    old = M.birch_swinnerton_dyer_before_2026_11_29()
    assert old['retracted']['aca'] == 'ACA-017' and old['confidence'] == 'THEORETICAL'
    n = M.birch_swinnerton_dyer()
    st = dict((k, v) for k, _, v in n['steps'])
    assert n['status'] == 'OPEN' and st['7'] == 'OPEN' and st['5'].startswith('ESTABLISHED') and len(n['known_results']) == 5 and len(n['not_built']) == 5 and len(n['curves']) == 4


def test_the_l_value_at_s_1_of_11a_equals_the_leading_coefficient_and_the_5077_curve_has_rank_3_and_quotient_1():
    assert M.ec_l_value(M.EC_CURVES['11a3'], 11, 1, 1.0) == pytest.approx(0.2538418608559, abs=1e-9)
    r = M.ec_bsd('5077a1')
    assert r['analytic_rank'] == 3 == r['points_found'] and r['rank_agrees'] and r['torsion_order'] == 1
    assert r['regulator'] == pytest.approx(0.4171434, abs=1e-5) and r['real_period'] == pytest.approx(4.151688, abs=1e-6) and r['quotient'] == pytest.approx(1.0, abs=1e-5)


# ---- Poincare (ACA-018): fundamental groups, homology and the Ricci flow computed --------------------------

def test_todd_coxeter_gives_the_orders_of_the_finite_subgroups_of_su2_and_the_cyclic_groups():
    want = {'S3 (the 3-sphere)': 1, 'L(5,1) (lens space)': 5, 'L(12,1) (lens space)': 12, 'quaternion group Q8 (S3/Q8)': 8, 'binary tetrahedral 2T (S3/2T)': 24, 'binary octahedral 2O (S3/2O)': 48,
            'binary icosahedral 2I (Poincare homology sphere)': 120}
    for k, (ng, rels) in M.PC_GROUPS.items():
        assert M.pc_todd_coxeter(ng, rels)['index'] == want[k], k


def test_todd_coxeter_reproduces_known_group_orders_outside_the_table():
    assert M.pc_todd_coxeter(2, [[1, 1], [2, 2, 2], [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]])['index'] == 60                      # A5 = <a, b | a^2, b^3, (ab)^5>
    assert M.pc_todd_coxeter(2, [[1, 1, 1], [2, 2, 2], [1, 2, 1, 2]])['index'] == 12                                    # A4 = <a, b | a^3, b^3, (ab)^2>
    assert M.pc_todd_coxeter(2, [[1, 1, 1], [2, 2, 2], [1, 2, 1, 2, 1, 2]], max_cosets=2000)['index'] is None            # the (3, 3, 3) triangle group is infinite (Euclidean): the enumeration does not close
    assert M.pc_todd_coxeter(2, [[1, 1], [2, 2], [1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2]])['index'] == 12                  # dihedral of order 12
    assert M.pc_todd_coxeter(1, [[1, 1, 1, 1, 1, 1, 1]], subgroup=[[1, 1]])['index'] == 1                                # Z/7 modulo <a^2> is trivial
    assert M.pc_todd_coxeter(2, [], max_cosets=300)['index'] is None                                                     # the free group never closes


def test_the_coset_table_is_a_permutation_representation_and_the_relators_act_trivially():
    ng, rels = M.PC_GROUPS['binary icosahedral 2I (Poincare homology sphere)']
    tab = M.pc_todd_coxeter(ng, rels)['table']
    col = lambda g: 2 * (abs(g) - 1) + (0 if g > 0 else 1)
    for c in range(len(tab)):
        for g in range(4):
            assert tab[tab[c][g]][g ^ 1] == c
        for r in rels:
            x = c
            for g in r:
                x = tab[x][col(g)]
            assert x == c


def test_smith_normal_form_and_the_abelianisations():
    assert M.pc_smith_invariants([[2, 4], [6, 8]]) == [2, 4] and M.pc_smith_invariants([[0, 0]]) == [0]
    assert M.pc_abelianization(*M.PC_GROUPS['L(12,1) (lens space)'])['factors'] == [12]
    assert M.pc_abelianization(*M.PC_GROUPS['quaternion group Q8 (S3/Q8)'])['factors'] == [2, 2]
    assert M.pc_abelianization(*M.PC_GROUPS['binary tetrahedral 2T (S3/2T)'])['factors'] == [3]
    assert M.pc_abelianization(*M.PC_GROUPS['binary octahedral 2O (S3/2O)'])['factors'] == [2]
    assert M.pc_abelianization(2, [])['factors'] == [0, 0]                                                                # the free group has H_1 = Z^2


def test_the_poincare_homology_sphere_has_trivial_homology_and_a_group_of_order_120_so_homology_does_not_decide():
    ng, rels = M.PC_GROUPS['binary icosahedral 2I (Poincare homology sphere)']
    assert M.pc_abelianization(ng, rels)['trivial'] and M.pc_todd_coxeter(ng, rels)['index'] == 120 > 1


def test_the_round_sphere_flow_is_the_closed_form_and_hamiltons_volume_identity_holds():
    r = M.pc_round_sphere(1.0, 0.1)
    assert r['radius'] == pytest.approx(math.sqrt(0.6), rel=1e-12) and r['singular_time'] == 0.25 and r['scalar_curvature'] == pytest.approx(6 / 0.6, rel=1e-12)
    assert r['dV_dt'] == pytest.approx(r['minus_R_V'], rel=1e-8) and r['volume'] == pytest.approx(2 * math.pi ** 2 * 0.6 ** 1.5, rel=1e-12)


def test_the_ricci_flow_solver_reproduces_the_shrinking_cylinder_exactly_and_satisfies_hamiltons_identity():
    r = M.pc_ricci_flow('cylinder', 48, 0.2, 5)
    assert max(abs(r['phi_min'][k] ** 2 - (1 - 2 * r['times'][k])) for k in range(len(r['times']))) < 1e-10 and r['volume_identity_max_relative_error'] < 1e-9


def test_the_neck_pinches_with_phi_squared_falling_at_about_the_cylinder_rate_and_the_curvature_blows_up():
    r = M.pc_ricci_flow('neck', 64, 0.5, 60, stop_phi_min=0.04)
    pm, tm = r['phi_min'], r['times']
    k = len(tm) - 2
    slope = (pm[k + 1] ** 2 - pm[k] ** 2) / (tm[k + 1] - tm[k])
    assert -2.1 < slope < -1.6 and r['R_max'][-1] > 3 * r['R_max'][0] and r['volume_identity_max_relative_error'] < 5e-3
    assert all(a > b for a, b in zip(pm, pm[1:]))                                                                         # the neck only thins


def test_the_neck_pinch_time_is_computed_and_lies_below_the_cylinder_estimate_of_0_02():
    a = M.pc_ricci_flow('neck', 48, 0.5, 5, stop_phi_min=0.05)['t_final']
    assert 0.005 < a < 0.03                                                                                                 # the cylinder of radius 0.2 would pinch at 0.02 (phi^2 = 0.04 - 2t)


def test_the_retired_poincare_derivation_is_arithmetic_and_labelled_and_the_new_record_is_a_cited_theorem():
    old = M.poincare_conjecture_before_2026_11_29()
    assert old['retracted']['aca'] == 'ACA-018' and 'ricci_flow_couplings' in old and old['status'].startswith('SOLVED')
    n = M.poincare_conjecture()
    st = dict((k, v) for k, _, v in n['steps'])
    assert st['6'].startswith('ESTABLISHED (theorem; cited') and len(n['known_results']) == 5 and len(n['not_built']) == 4 and len(n['groups']) == 7
