"""Specimen tests for ACA-025 (singularity_null, turing_diagonal)."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-025_singularity_null_turing_diagonal", "singularity_null_maths_as_found.py")


def _old():
    spec = importlib.util.spec_from_file_location("aca025_sn_old", ARCH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_the_count_was_a_string():
    r = _old().circle_null_modes()
    ans = r["zero_divisors"]["count_answer"]
    assert isinstance(ans, str) and ans.startswith("EXACTLY 1")


def test_the_computed_count_follows_the_algebra():
    from ValaQuenta.engines.operators.singularity_null import maths as S
    assert [S.zero_divisor_pair_count(d) for d in (2, 4, 8)] == [0, 0, 0]
    assert S.zero_divisor_pair_count(16) == 168
    from ValaQuenta.engines.sedenion_algebra.box_kite import maths as B
    assert len(B.zero_divisor_pairs()) > 0        # the independent box-kite engine finds zero divisors in the same algebra
    new = S.circle_null_modes()["zero_divisors"]["count_answer"]["by_dimension"]
    assert new[16] == 168 and new[8] == 0


def test_specimen_the_flt_sieve_returns_the_eratosthenes_primes():
    old = _old()
    r = old.flt_prime_extinction_sieve(100)
    import inspect
    assert "sieve_eratosthenes(N)" in inspect.getsource(old.flt_prime_extinction_sieve)
    assert r["primes_to_N"][:5] == [2, 3, 5, 7, 11] and r["prime_count"] == 25
    from ValaQuenta.engines.number_theory_and_crypto.nightmare_group import maths as N
    assert N.pythagorean_and_survival()["count"] == 26          # primes <= 200 that are a sum of two perfect powers: they would be struck out
