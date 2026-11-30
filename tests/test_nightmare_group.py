"""The nightmare_group engine: the cited tables (Schellekens' 71 entries, the 194 Monster degrees, the Thompson decompositions) against computations that do not use them, specimen tests that
perturb the cited data and must be caught (Prime Directive 5: the checks do not carry their answers), and the Fermat-side computations."""
import copy
import math

import pytest

from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import data as D
from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as M
from ValaQuenta.engines.number_theory_and_crypto.nightmare_group.tools import NightmareGroupModule


# ---- the 71 entries ------------------------------------------------------------------------------------------------------------------------

def test_the_table_has_71_entries_and_every_non_abelian_one_passes_the_dimension_and_the_strange_formula():
    c = M.schellekens_census()
    assert c['entries'] == 71 and c['non_abelian'] == 69 and c['dim_ok'] == 69 and c['strange_ok'] == 69
    assert c['dim_failures'] == [] and c['strange_failures'] == []


def test_there_are_24_lattice_entries_and_47_siblings_and_the_lattice_ones_are_the_niemeier_root_systems():
    c = M.schellekens_census()
    assert len(c['lattice_entries']) == 24 and len(c['non_lattice_entries']) == 47
    n = M.lattice_entries_against_niemeier()
    assert n['all_matched'] and n['niemeier_root_systems'] == 23


def test_specimen_a_wrong_multiplicity_or_level_in_the_table_is_caught_by_the_checks(monkeypatch):
    bad = copy.deepcopy(D.SCHELLEKENS)
    bad[2] = (2, 36, [('A', 1, 4, 11)])                                    # (A1,4)^11 instead of ^12
    bad[30] = (30, 120, [('A', 3, 2, 8)])                                  # level 2 instead of 1
    monkeypatch.setattr(D, 'SCHELLEKENS', bad)
    c = M.schellekens_census()
    assert 2 in c['dim_failures'] and 30 in c['strange_failures'] and c['dim_ok'] == 68


def test_the_entry_62_correction_is_what_the_formulas_want():
    e = M.schellekens_entry(62)
    assert M.label(62) == 'E8,2 B8,1' and e['dim_ok'] and e['strange_ok'] and e['dim'] == 384


# ---- lattices, theta, j --------------------------------------------------------------------------------------------------------------------

def test_the_leech_kissing_number_comes_out_of_the_modular_forms():
    assert M.leech_kissing_number() == 196560
    assert M.theta_niemeier(720, 3)[1] == 720 and M.theta_niemeier(0, 3)[1] == 0


def test_j_is_computed_as_e4_cubed_over_delta():
    assert M.j_coefficients(6) == [1, 0, 196884, 21493760, 864299970, 20245856256]
    assert M.delta(8) == [0, 1, -24, 252, -1472, 4830, -6048, -16744]


def test_every_lattice_entry_has_the_same_weight_two_dimension_196884_and_character_j_plus_n():
    u = M.universal_weight_two(7)
    assert u['all_equal_j_plus_N'] and u['distinct_q1'] == [196884] and len(u['q1_coefficients']) == 24


def test_the_character_of_the_e8_cubed_lattice_vertex_algebra_is_j_itself():
    e = M.e8_cubed_is_j()
    assert e['equal'] and e['three_times_dim_E8'] == 744 and e['entries_with_N_744'] == [68, 69]


# ---- the Monster ---------------------------------------------------------------------------------------------------------------------------

def test_the_monster_order_and_its_15_primes_are_the_sum_of_the_squared_degrees():
    m = M.monster_order_from_degrees()
    assert m['degrees'] == 194 and m['distinct_degrees'] == 170 and m['closed']
    assert m['order'] == 808017424794512875886459904961710757005754368000000000
    assert m['factorisation'] == {2: 46, 3: 20, 5: 9, 7: 6, 11: 2, 13: 3, 17: 1, 19: 1, 23: 1, 29: 1, 31: 1, 41: 1, 47: 1, 59: 1, 71: 1}


def test_specimen_changing_one_cited_degree_breaks_the_factorisation(monkeypatch):
    deg = list(D.MONSTER_DEGREES)
    deg[2] += 1
    monkeypatch.setattr(D, 'MONSTER_DEGREES', deg)
    assert not M.monster_order_from_degrees()['closed'] or M.monster_order_from_degrees()['primes'] != [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71]


def test_the_supersingular_primes_from_the_genus_of_x0_plus_equal_the_monster_primes_and_the_typed_list():
    s = M.supersingular_primes_by_genus(300)
    assert s['equals_monster_primes'] and s['equals_typed_list'] and s['count'] == 15
    assert s['genus'][37] == 1.0 and s['genus'][71] == 0.0 and s['genus'][97] == 3.0
    assert M.class_number(-71) == 7 and M.class_number(-163) == 1 and M.class_number(-23) == 3


def test_the_first_five_coefficients_of_j_are_sums_of_monster_degrees_as_thompson_found():
    m = M.mckay_thompson_check()
    assert m['all_equal'] and [r['coefficient'] for r in m['rows']][:2] == [196884, 21493760]


def test_specimen_a_wrong_decomposition_is_not_equal(monkeypatch):
    dec = copy.deepcopy(D.THOMPSON_DECOMPOSITIONS)
    dec[3] = {1: 2, 2: 2, 3: 1, 4: 2}
    monkeypatch.setattr(D, 'THOMPSON_DECOMPOSITIONS', dec)
    assert not M.mckay_thompson_check()['all_equal']


def test_196560_and_196883_use_complementary_prime_sets_and_differ_by_17_times_19():
    a = M.leech_and_monster_arithmetic()
    assert a['difference'] == 323 and a['difference_factors'] == {17: 1, 19: 1} and a['leech_uses_only_those'] and a['irrep_uses_none_of_those']


def test_the_nine_heegner_numbers_give_integer_cubic_values_of_j():
    h = M.heegner_j_values()
    assert h['is_nine'] and h['discriminants'] == [-3, -4, -7, -8, -11, -19, -43, -67, -163]
    assert h['rows'][-163]['j'] == -640320 ** 3 and h['rows'][-4]['j'] == 1728 and h['rows'][-3]['j'] == 0
    assert all(v['distance_from_integer'] < 1e-30 and v['is_cube'] for v in h['rows'].values())
    assert h['e_pi_sqrt163_minus_640320_cubed_minus_744'] == pytest.approx(-7.4992740280e-13, rel=1e-6)


def test_j_modulo_16_is_one_over_delta_and_the_old_theorem_about_c7_holds():
    t = M.j_mod16_theorem_check()
    assert t['e4_congruent_1_mod_16'] and t['j_equals_inverse_delta_mod_16'] and t['tau_odd_iff_odd_square'] and t['first_odd_index'] == 7 and t['c7_mod_16'] == 15


# ---- the Fermat reading: gap, fill, slots ---------------------------------------------------------------------------------------------------

def test_the_gap_and_the_fill_with_the_exact_control():
    g = M.gap_and_fill()
    assert g['gap'] == [1, 11, 15] and g['niemeier_count'] == 13 and g['prime_count'] == 9 and g['overlap'] == [2, 3, 5, 7, 9, 13] and g['union_is_all_16']
    assert g['primes_in_gap'] == {1: [17], 11: [11, 59], 15: [31, 47]} and not g['gap_lands_only_there']
    assert g['control_subsets'] == 15504 and g['control_cover_gap'] == 10829


def test_the_slot_map_puts_the_siblings_on_the_niemeier_gap_and_every_residue_is_reached():
    s = M.slot_map(16)
    assert s['lattice_residues'] == [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14] and s['covers_all'] and s['missing'] == []
    assert sorted(s['on_gap']) == [1, 11, 15] and all(not v['lattice'] for v in s['on_gap'].values())
    assert s['on_gap'][1]['non_lattice'] == [5, 6, 7, 8, 9, 10, 11] and s['on_gap'][11]['non_lattice'] == [56] and s['on_gap'][15]['non_lattice'] == [0, 62]
    assert len(s['half_integer_entries']) == 12


def test_specimen_the_slot_map_follows_n_so_perturbing_an_n_moves_the_entry(monkeypatch):
    bad = copy.deepcopy(D.SCHELLEKENS)
    bad[56] = (56, 288 + 24, bad[56][2])                                   # r = 11 becomes 12
    monkeypatch.setattr(D, 'SCHELLEKENS', bad)
    assert 56 not in M.slot_map(16)['by_residue'].get(11, {}).get('non_lattice', [])


def test_the_slot_scan_shows_16_is_not_special_every_modulus_up_to_18_is_covered():
    sc = M.slot_scan()
    assert sc['complete_for_all_moduli_up_to'] == 18 and 16 in sc['siblings_close_the_gap_at'] and sc['rows'][20]['all_missing'] == 1


# ---- the Fermat side -----------------------------------------------------------------------------------------------------------------------

def test_fermat_curves_over_finite_fields_agree_with_the_jacobi_sums_and_the_weil_bound():
    c = M.fermat_curve_counts((3, 4, 5), 120)
    assert c['all_jacobi_agree'] and c['all_within_weil']
    assert M.fermat_affine_count_bruteforce(7, 3) == round(M.fermat_affine_count_jacobi(7, 3))


def test_the_exceptional_primes_of_the_fermat_equation_are_certified_to_the_weil_threshold():
    assert M.fermat_exceptional_primes(3)['exceptional_primes'] == [2, 7, 13]
    assert M.fermat_exceptional_primes(4)['exceptional_primes'] == [3, 5, 13, 17, 41]


def test_the_fermat_cubic_is_the_conductor_27_curve_three_routes_to_a_p_agree():
    r = M.fermat_cubic_ap_check(200)
    assert r['three_routes_agree'] and r['root_number'] == 1 and r['primes_compared'] > 40


def test_the_simpsons_near_misses_have_exact_nonzero_residuals():
    n = M.fermat_near_misses()
    a, b = n['1782^12 + 1841^12 - 1922^12'], n['3987^12 + 4365^12 - 4472^12']
    assert a['nonzero'] and b['nonzero'] and 9.5 < a['digits_agree'] < 9.6 and 10.7 < b['digits_agree'] < 10.8 and b['invisible_at_10_digits'] and not a['invisible_at_10_digits']


def test_the_frey_discriminant_identity_and_the_cayley_dickson_norm():
    assert M.frey_discriminant_check(50)['identity_holds']
    c = M.cd_norm_failures(100)
    assert all(c[d]['max_deviation'] < 1e-12 for d in (2, 4, 8)) and c[16]['fraction_failing'] > 0.9


def test_the_survival_partition_is_exact_and_fermat_does_not_define_the_primes():
    p = M.pythagorean_and_survival(200, 20000)
    assert p['partition_exact'] and p['solutions_n3_c_le_100'] == 0 and p['solutions_n4_c_le_100'] == 0 and p['solutions_n2_c_le_200'] > 0
    assert p['count'] == 26 and 5 in p['primes_that_are_sums_of_two_perfect_powers_le_200'] and 3 not in p['primes_that_are_sums_of_two_perfect_powers_le_200']


def test_primes_are_equidistributed_modulo_16():
    c = M.primes_mod16_control(20000)
    assert c['max_relative_deviation'] < 0.05 and sorted(c['counts']) == [1, 3, 5, 7, 9, 11, 13, 15]


def test_the_old_fermat_sedenion_signal_is_not_significant_with_a_control_and_ten_tests():
    r = M.fermat_sedenion_locality(trials=1500)
    assert r['pairs'] == 97 and r['smallest_tail_times_tests'] > 0.05


# ---- the record and the registry ----------------------------------------------------------------------------------------------------------------

def test_the_record_labels_every_step_and_leaves_the_fermat_map_and_the_forced_monster_open():
    r = M.nightmare_group()
    st = dict((k, v) for k, _, v in r['steps'])
    assert len(r['steps']) == 9 and st['9'].startswith('OPEN') and st['2'].startswith('computed') and len(r['known_results']) == 6 and len(r['not_built']) == 5
    assert r['census']['dim_ok'] == 69 and r['monster']['closed'] and r['supersingular']['equals_monster_primes']


def test_module_registers_with_the_expected_contract():
    m = NightmareGroupModule()
    names = {e.name for e in m.formulary()}
    assert m.version == '0.1' and m.confidence_floor == 'OPEN' and len(names) == 25
    assert {'schellekens_census', 'slot_map', 'monster_order_from_degrees', 'supersingular_primes_by_genus', 'fermat_cubic_ap_check', 'heegner_j_values'} <= names
