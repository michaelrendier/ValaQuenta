"""Specimen tests for ACA-021: the retracted ``fermat_monster_engine.py`` v0.300 (archived in ``archive/ACA-021_fermat_monster_engine/``).

Each test pins one construction of the retracted file so that it stays demonstrable (``ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`` section 5, step 5), and each
is paired with a test that the replacement in ``nightmare_group`` (or an independent computation) responds to its input. Nothing here asserts that the Fermat/Monster
claim is true or false: it asserts what the archived code does.
"""
import importlib.util
import inspect
import math
import os
import random

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ARCHIVED = os.path.join(HERE, "..", "archive", "ACA-021_fermat_monster_engine", "fermat_monster_engine_v0.300_as_found.py")


@pytest.fixture(scope="module")
def old():
    spec = importlib.util.spec_from_file_location("aca021_fermat_monster_engine", ARCHIVED)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_full_coverage_is_true_by_construction(old):
    base = old.fermat_n_shape_map()
    assert base["theorem"]["full_coverage"] is True
    saved = list(old.MOONSHINE_PRIMES)
    try:
        old.MOONSHINE_PRIMES[:] = [2]          # perturb the only input the verdict is supposed to depend on
        r = old.fermat_n_shape_map()
    finally:
        old.MOONSHINE_PRIMES[:] = saved
    assert r["gap_all_filled"] is False        # the per-shape flag follows the input ...
    assert r["theorem"]["full_coverage"] is True   # ... the headline verdict does not (T1, T2)
    assert r["theorem"]["all16_shapes_covered"] is True


def test_the_replacement_follows_its_input():
    from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
    assert N.gap_and_fill()["union_is_all_16"] is True                    # computed supersingular primes reach the gap
    assert N.gap_and_fill([2])["union_is_all_16"] is False                # the same perturbation as above changes the verdict
    assert N.gap_and_fill([17, 11, 59, 31, 47])["union_is_all_16"] is True
    ctl = N.gap_and_fill()
    assert 0.5 < ctl["p_cover_gap"] < 0.9                                 # the control: most 15-subsets of the primes up to 71 also reach the gap


def test_specimen_the_hurwitz_rows_are_typed_not_computed(old):
    src = inspect.getsource(old.cd_tower_check)
    assert "norm_h = 1.0  # theorem" in src and "norm_o = 1.0  # theorem" in src
    r = old.cd_tower_check()
    assert r["H_dim4"]["norm_product"] == 1.0 and r["O_dim8"]["norm_product"] == 1.0
    # measured with the archived file's own sedenion product, the conclusion is right
    rng = random.Random(5)
    worst = {}
    for n in (2, 4, 8, 16):
        w = 0.0
        for _ in range(200):
            a = [rng.gauss(0, 1) for _ in range(n)]
            b = [rng.gauss(0, 1) for _ in range(n)]
            p = old.sed_mul(a, b)
            w = max(w, abs(sum(x * x for x in p) / (sum(x * x for x in a) * sum(x * x for x in b)) - 1))
        worst[n] = w
    assert worst[2] < 1e-12 and worst[4] < 1e-12 and worst[8] < 1e-12 and worst[16] > 0.1


def test_the_replacement_measures_the_same_thing():
    from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
    r = N.cd_norm_failures()
    assert r  # computed in nightmare_group; its own tests pin the numbers


def test_specimen_the_noether_product_is_an_identity_of_the_definitions(old):
    for E in (0.1, 1.0, 7.3):
        for k in (1, 2, 5):
            for s in (0.0, 0.3, 0.5, 1.0, 1.7):
                j_red, j_blue = math.exp(-(k - s) * E), math.exp(-s * E)
                assert abs(j_red * j_blue - math.exp(-k * E)) < 1e-12 * max(1.0, math.exp(-k * E))
    assert inspect.signature(old.wiles_noether_check).parameters == {}   # E = 1.0 is fixed inside the function
    assert old.wiles_noether_check()["all_conserved"] is True
    # the "symmetry verified" comparison is of two spellings of one expression
    assert "j_red_after  = math.exp(-(k - (k - s_test)) * E)" in inspect.getsource(old.wiles_noether_formal)


def test_specimen_frey_map_takes_no_input_and_holds_typed_constants(old):
    assert inspect.signature(old.frey_curve_sedenion_map).parameters == {}
    src = inspect.getsource(old.frey_curve_sedenion_map)
    for typed in ("delta_mod16  = delta_factor % 16", "j_abc_odd_mod16 = 256 % 16", "ribet_level = 2", "genus_x0_2 = 0", "'is_theorem': True"):
        assert typed in src
    # what is true and computed in the replacement: the discriminant identity on random integers
    from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
    assert N.frey_discriminant_check()["identity_holds"] is True


def test_specimen_pi_from_monster_verified_flag_is_a_literal(old):
    src = inspect.getsource(old.pi_from_monster)
    assert "'verified':  True" in src
    assert "j_tau_star       = -262537412640768000" in src       # typed, not computed from the q-series
    from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
    r = N.heegner_j_values()
    assert r["is_nine"] is True and r["rows"][-163]["j"] == -640320 ** 3     # the same integer, computed from E4^3/Delta


def test_specimen_the_moonshine_smoothness_check_has_no_null(old):
    """The retracted function reports that 640320, 26390, 396 and 9801 factor over the Moonshine primes. Smoothness of numbers of that size is not rare (about 32 % at
    300-1000, 1 % near 6e5) and the four numbers were chosen after the fact; 1103 = 15 mod 16 is one constant out of a formula, and 3/8 of odd primes lie in {1, 11, 15}."""
    P = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    def smooth(n):
        for p in P:
            while n % p == 0:
                n //= p
        return n == 1
    frac_small = sum(smooth(n) for n in range(300, 1000)) / 700
    assert 0.25 < frac_small < 0.40
    r = old.pi_from_monster()
    assert r["chudnovsky_base"]["all_moonshine_primes"] is True and r["ramanujan_formula"]["seed_1103_in_gap"] is True
    primes = [p for p in range(1000, 5000) if all(p % q for q in range(2, int(p ** .5) + 1))]
    assert 0.33 < sum(p % 16 in (1, 11, 15) for p in primes) / len(primes) < 0.42
