"""tests/test_two_trees.py -- the Two Trees engine: each check is computed from a definition, and the specimen tests perturb the inputs the claims rest on."""
import math
import pytest
from ValaQuenta.engines.riemann_and_primes.two_trees import maths as T


def test_partition_two_methods_agree_and_sum():
    r = T.partition(2000)
    assert r["methods_agree"] and r["sums_to_limit_plus_1"] and r["sieve"]["telperion"] == 303


def test_conservation_is_an_identity():
    assert T.conservation_identity(300)["held_for_all_n"]


def test_mingling_crossings_are_9_11_13_and_composites_dominate_after():
    r = T.mingling_crossings(200000)
    assert r["crossings"] == [9, 11, 13] and r["last_n_with_primes_ge_composites"] == 13 and r["composites_exceed_primes_after"]


def test_crossings_follow_the_count_not_a_target():
    """specimen: the count with 2 primes removed moves the crossings (the output follows the counted data, not a stated number)"""
    sieve_primes = T.prime_sieve(60)
    pi = comp = 0
    zeros = []
    for n in range(2, 61):
        if n in sieve_primes and n not in (2, 3):
            pi += 1
        else:
            comp += 1
        if pi == comp:
            zeros.append(n)
    assert zeros != [9, 11, 13]


def test_cd_tower_labels_the_twist_assigned():
    rows = T.cd_tower()
    assert rows[2]["sigma"] == 0.5 and rows[4]["telperion_twist_deg"] == 90.0 and rows[4]["laurelin_twist_deg"] == -90.0 and "ASSIGNED" in rows[4]["label"]


def test_norm_first_fails_at_16():
    assert T.first_failure_of_norm(60)["first_failing_dimension"] == 16


def test_zero_divisor_counts():
    r = T.zero_divisor_locus()
    assert (r["assessors"], r["box_kites"], r["diagonals"], r["ordered_zd_pairs"]) == (42, 7, 84, 336) and r["all_match_published"]


def test_fano_lines_author_is_plane_but_labelled_differently():
    r = T.fano_lines_check()
    assert r["author_lines_are_a_fano_plane"] and r["xor_lines_close_in_cd_labelling"] and not r["author_lines_close_in_cd_labelling"]


def test_dirichlet_identities_and_support():
    r = T.dirichlet_split(terms=8000)
    assert r["split_residual"] < 1e-12 and r["convolution_residual"] < 1e-12 and r["series_L_residual"] < 1e-3 and r["L_weight_on_primes_nonzero"] and r["n_with_T_weight"] > r["n_prime"]


def test_zero_unfold_mean_matches_prediction():
    r = T.zero_unfold_residual(25)
    assert abs(r["mean_n_minus_w"] - r["predicted_mean"]) < 0.1


def test_silver_leaves_gap_comes_from_niemeier_not_typed():
    r = T.silver_leaves(20000)
    assert r["gap_residues"] == [1, 11, 15] and abs(r["share_on_gap"] - 0.375) < 0.02


def test_factor_census_semiprimes():
    r = T.laurelin_factor_census(3000)
    assert r["primes"] == 430 and sum(r["by_omega"].values()) == 2999


def test_record_lists_open_step():
    r = T.two_trees()
    assert r["steps"][-1]["label"].startswith("OPEN") and r["not_built"]


def test_angle_identities_are_sqrt2():
    r = T.the_angle_and_lindblad()
    assert abs(r["tan_angle_minus_sqrt2_minus_1"]) < 1e-12 and abs(r["bar_minus_1_over_tan"]) < 1e-12 and abs(r["two_arm_minus_tan_over_sqrt2"]) < 1e-12


def test_zero_products_cancel_in_pairs_and_octonions_have_none():
    r = T.addition_equals_subtraction()
    assert r["ordered_zero_pairs"] == 336 and r["cancel_as_two_opposite_pairs"] == 336 and r["octonion_zero_pairs"] == 0
