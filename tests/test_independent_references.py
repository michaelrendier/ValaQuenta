"""Independent-reference checks added by the falsifiability sweep (2026-12-15): engines that compute standard mathematics are tested against sympy / mpmath,
quantities that the engine does not use. A wrong engine fails these; they do not test any interpretation. Engines covered: archimedes_screw."""
import math

import mpmath
import sympy


def test_archimedes_mobius_and_mertens_against_sympy():
    from ValaQuenta.engines.riemann_and_primes.archimedes_screw import maths as A
    assert all(A.mobius(n) == sympy.mobius(n) for n in range(1, 2001))
    assert A.mertens(10000) == sum(sympy.mobius(n) for n in range(1, 10001)) == -23


def test_archimedes_psi_against_a_direct_sum_over_prime_powers():
    from ValaQuenta.engines.riemann_and_primes.archimedes_screw import maths as A
    direct = sum(math.log(p) * int(math.log(1000) / math.log(p) + 1e-12) for p in sympy.primerange(2, 1001))
    assert abs(A.chebyshev_psi_exact(1000) - direct) < 1e-9


def test_archimedes_kronecker_and_prime_factors_against_sympy():
    from ValaQuenta.engines.riemann_and_primes.archimedes_screw import maths as A
    assert all(A.kronecker(a, n) == sympy.jacobi_symbol(a, n) for n in range(3, 60, 2) for a in range(-20, 21))
    assert all(A.lpf(n) == min(sympy.factorint(n)) and A.gpf(n) == max(sympy.factorint(n)) for n in range(2, 3001))


def test_archimedes_li_dickman_and_zero_count():
    from ValaQuenta.engines.riemann_and_primes.archimedes_screw import maths as A
    assert abs(A.li(1e6) - float(mpmath.li(1e6))) < 1e-3
    assert abs(A.dickman_rho(2.0) - (1 - math.log(2))) < 1e-6
    assert abs(A.zero_height(1) - float(mpmath.zetazero(1).imag)) < 1e-5
    true = sum(1 for n in range(1, 60) if float(mpmath.zetazero(n).imag) < 100)
    assert abs(A.zero_count_smooth(100.0) - true) < 1.5


def test_a_wrong_archimedes_would_fail_this():
    """Negative control: the same comparison with the Moebius function off by a sign on n = 6 must fail, so the check above is not vacuous."""
    from ValaQuenta.engines.riemann_and_primes.archimedes_screw import maths as A
    assert A.mobius(6) == 1
    assert -A.mobius(6) != sympy.mobius(6)


# ── sigma_expansion: a closed form that can be wrong, and is, away from sigma = 1/2 ───────────────────────────────────────────────────────────────────────────────
def test_sigma_expansion_closed_form_matches_the_direct_computation_only_near_one_half():
    from ValaQuenta.engines.operators.sigma_expansion import maths as SE
    rows = SE.verify_against_actual('the cat sat on the mat and the dog barked')['rows']
    by_d = {round(abs(r['d']), 2): abs(r['residual']) for r in rows}
    assert by_d[0.05] < 1e-4 and by_d[0.1] < 1e-3          # a cubic Taylor expansion is right near sigma = 1/2 ...
    assert by_d[0.4] > 0.2 and by_d[0.45] > 0.3            # ... and wrong far from it: the engine reports its own failure
    ds = sorted(by_d)
    assert all(by_d[a] <= by_d[b] for a, b in zip(ds, ds[1:]))      # the error grows with |d|, as a truncation error does


# ── prime_gauge_field: a closed form against an independent finite-difference estimate ────────────────────────────────────────────────────────────────────────────
def test_prime_gauge_field_closed_form_against_numeric_and_a_wrong_form_fails():
    from ValaQuenta.engines.operators.prime_gauge_field import maths as PG
    v = PG.verify()
    assert v['ok'] is True and v['closed_form_vs_numeric_max_err'] < 1e-8
    s = complex(0.7, 1.3)
    assert abs(PG.curvature(s) - PG.curvature_numeric(s)) < 1e-6
    assert abs(2 * PG.curvature(s) - PG.curvature_numeric(s)) > 1e-3        # a wrong closed form (twice the right one) is detected by the same comparison


# ── jwst: the wavelength <-> radius map is a bijection on the filter range (nm) ───────────────────────────────────────────────────────────────────────────────────
def test_jwst_wavelength_radius_round_trip():
    from ValaQuenta.engines.physics.jwst import maths as J
    assert abs(J.lambda_to_r(J.LAMBDA_MIN)) < 1e-9
    for lam in (900.0, 1500.0, 2770.0, 4440.0):
        assert abs(J.r_to_lambda(J.lambda_to_r(lam)) - lam) < 1e-3
    assert J.lambda_to_r(1500.0) != J.lambda_to_r(2000.0)


# ── desitter_cavitation: the M^-4 law is the definition, not a test of nature; the check can still fail ────────────────────────────────────────────────────────────────
def test_desitter_core_curvature_scales_as_mass_to_minus_four_and_a_wrong_exponent_is_rejected():
    from ValaQuenta.engines.physics.desitter_cavitation import maths as D
    ratio = D.kretschmann_core(2e30) / D.kretschmann_core(1e30)
    assert abs(ratio - 2.0 ** -4) < 1e-12
    assert abs(ratio - 2.0 ** -3) > 0.05
    r = D.no_singularity_check()
    assert r['PASS'] is True and r['scales_as_M_minus_4'] is True and 1.0 < r['M_crossover_over_mPl'] < 1.2
    # what the sub-Planckian claim is limited to: below the crossover mass the same core curvature EXCEEDS the Planck value, and the check only sweeps masses above it
    assert D.kretschmann_ratio_planck(1e-9) > 1.0 and D.kretschmann_ratio_planck(1e12) < 1.0
    assert D.no_singularity_check(masses_kg=[1e-9, 1e12])['sub_planckian_above_crossover'] is True      # True although 1e-9 kg is super-Planckian: the property is only tested above the crossover (recorded, not fixed)
