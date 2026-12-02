"""The scalar output of H_hat_RB as a function of sigma, F = ma in the blue term, the real-axis lift, and the irrational constants as axes  (Cody 2026-12-02).

Every test names what it returns if the hypothesis is false.  The module under test is ValaQuenta/engines/operators/h_rb_hat (maths.py, sigma16.py) and the two files added with this test (scale_table.py, irrational_constants.py).

    PYTHONPATH=/home/rendier/Projects/ThePlace ValaQuenta/.venv/bin/python -m pytest Testing/test_h_rb_hat_scale.py -p no:cacheprovider -s
"""
import math

import mpmath as mp
import numpy as np

from ValaQuenta.engines.operators.h_rb_hat import maths as M
from ValaQuenta.engines.operators.h_rb_hat import scale_table as T
from ValaQuenta.engines.operators.h_rb_hat import irrational_constants as IC
from ValaQuenta.engines.operators.h_rb_hat import sigma16 as S

SIGMAS = [i / 4 for i in range(0, 41)]
E_RB = 3061 / 1200


def test_S1_the_scalar_output_is_a_constant_times_the_prime_sum():
    """sigma_rb_evaluate at (x, p, g2, g3) = (1, 1, 1, 0) returns total_red + total_blue = (x p + p^2/2 + wp(x)) * sum_p p^(-sigma) = (3061/1200) * P_N(sigma): the whole sigma-dependence is the prime sum.
    IF FALSE: the module output would not be proportional to the prime sum."""
    assert abs(M.red_energy(1, 1) + M.blue_energy(1, 1) - E_RB) < 1e-14
    for s in SIGMAS:
        r = M.sigma_rb_evaluate(s, 1.0, 1.0, n_primes=20); out = r["total_red"] + r["total_blue"]
        assert abs(out - E_RB * sum(float(p) ** (-s) for p in T.PR[:20])) < 1e-12 * max(1, out)
        assert abs(out - E_RB * r["total_G"]) < 1e-12 * max(1, out)


def test_S2_the_module_balance_does_not_depend_on_sigma_so_sigma_one_half_is_not_special_in_the_scalar_evaluation():
    """ANOMALY CHASED.  maths.sigma_rb_evaluate reports balance = total_red - total_blue and a flag on_critical_line = |balance| < 1e-6, and the docstring says the balance is 'zero on critical line'.
    But balance / total_G = E_red - E_blue for EVERY sigma (the energies do not depend on the prime), so the flag tests (x, p), not sigma.  Shown two ways: (a) at (1, 1) the ratio is -661/1200 for all 41 sigma;
    (b) choosing (x, p) with E_red = E_blue makes the flag TRUE at every sigma, not only 1/2.  The special role of sigma = 1/2 is not in the scalar evaluation (it is in the analytic continuation of the prime sum, section 3, and in lift B off the real axis).
    IF FALSE: the ratio would vary with sigma or the flag would single out 1/2."""
    for s in SIGMAS[1:]:
        r = M.sigma_rb_evaluate(s, 1.0, 1.0); assert abs(r["balance"] / r["total_G"] - (-661 / 1200)) < 1e-12 and not r["on_critical_line"]
    x = 2.0; wp = M.blue_energy_weierstrass(x); pm = (4 - math.sqrt(16 - 8 * wp)) / 2                       # x p = p^2/2 + wp(x)  ->  p^2 - 4 p + 2 wp = 0
    assert abs(M.red_energy(x, pm) - M.blue_energy(x, pm)) < 1e-12
    assert all(M.sigma_rb_evaluate(s, x, pm)["on_critical_line"] for s in (0.3, 0.5, 1.0, 2.0, 7.0))


def test_S3_exact_prime_zeta_limit_above_one_and_divergence_at_and_below_one():
    """sigma > 1: P_N(sigma) -> P(sigma) = sum_k mu(k)/k ln zeta(k sigma);  sigma <= 1: the sum has no limit (it grows with N).  IF FALSE the partial sums would converge at sigma = 1 or fail to approach the exact value above 1."""
    for s in (2.0, 3.0, 5.0):
        assert abs(T.P_N(s, 100_000) - T.P_exact(s)) / T.P_exact(s) < 1e-4
    assert abs(T.P_exact(2) - mp.mpf("0.4522474200410654985065")) < 1e-18                                    # the known value of the prime zeta function P(2)
    g1 = T.P_N(1.0, 100_000) - T.P_N(1.0, 1000); g05 = T.P_N(0.5, 100_000) / T.P_N(0.5, 1000)
    # P_N(1) ~ ln ln p_N + Mertens: from N = 1000 (p = 7919) to 100000 (p = 1299709) the growth is ln(ln 1299709 / ln 7919) = 0.4503 (measured 0.4487); the first version of this test expected > 0.9 and was wrong (kept as found)
    assert abs(g1 - math.log(math.log(1299709) / math.log(7919))) < 0.01 and g05 > 5                         # ln ln N growth at 1; N^(1/2)/ln N growth at 1/2


def test_S4_the_large_sigma_decay_rate_tends_to_ln_2_the_first_prime_is_the_ground_state_of_the_prime_sum():
    """-ln Out(sigma) / sigma = ln 2 - ln(E)/sigma - ln(1 + (2/3)^sigma + ...)/sigma -> ln 2 as sigma -> infinity: the p = 2 term dominates and the 'ground state' decay rate is the logarithm of the smallest prime.
    IF FALSE the rate would tend to another constant."""
    rates = []
    for s in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        out = E_RB * T.P_N(float(s), 20); rates.append(float(-mp.log(out) / s))
    print("S4 -ln(Out)/sigma at sigma = 1e1 ... 1e6:", [f"{r:.6f}" for r in rates], " ln 2 =", f"{math.log(2):.6f}")
    assert abs(rates[-1] - math.log(2)) < 1e-4 and abs(rates[-2] - math.log(2)) < 1e-3 and abs(rates[0] - math.log(2)) > 0.01


# ---------------------------------------------------------------------- F = ma in the blue term
def wp_prime(x, g2=1.0, g3=0.0):
    return -2 / x ** 3 + g2 * x / 10 + g3 * x ** 3 / 7 + g2 * g2 * x ** 5 / 200


def test_S5_newtons_second_law_is_the_hamilton_flow_of_the_blue_term_at_clock_rate_p_to_the_minus_sigma():
    """The p-th facet of the blue part is H_p = G (pi^2/2 + wp(x)),  G = p^(-sigma).  Hamilton: dx/dt = G pi, dpi/dt = -G wp'(x), so x'' = -G^2 wp'(x): F = m a with m = 1 and F = -wp'(x), run at the clock rate G.  Also the
    force is the x-derivative of the module's own blue energy.  Dimensionally energy / force = length, so H/F is a length, not a number.  IF FALSE: an integrated trajectory would not satisfy x'' = -G^2 wp'(x), the energy would drift,
    or the module's blue energy would not differentiate to -F."""
    h = 1e-6
    for x in (0.8, 1.3, 2.0):
        assert abs((M.blue_energy_weierstrass(x + h) - M.blue_energy_weierstrass(x - h)) / (2 * h) - wp_prime(x)) < 1e-5       # F = -dE_blue/dx with the Laurent series of the module
    def run(G, x0=1.2, v0=0.0, T_end=2.0, n=20000):
        dt = T_end / n; x, pi = x0, v0
        f = lambda x_, p_: (G * p_, -G * wp_prime(x_))
        xs = [x]
        for _ in range(n):
            k1 = f(x, pi); k2 = f(x + dt / 2 * k1[0], pi + dt / 2 * k1[1]); k3 = f(x + dt / 2 * k2[0], pi + dt / 2 * k2[1]); k4 = f(x + dt * k3[0], pi + dt * k3[1])
            x += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); pi += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); xs.append(x)
        E = G * (pi ** 2 / 2 + M.blue_energy_weierstrass(x)); return np.array(xs), dt, E
    for p, s in ((2, 1.0), (3, 1.0), (5, 2.0)):
        G = p ** (-s); xs, dt, E1 = run(G); E0 = G * (0.0 + M.blue_energy_weierstrass(1.2)); assert abs(E1 - E0) < 1e-8 * abs(E0)
        acc = (xs[2:] - 2 * xs[1:-1] + xs[:-2]) / dt ** 2; ref = np.array([-G * G * wp_prime(x) for x in xs[1:-1]])
        assert np.max(np.abs(acc - ref)) < 5e-3 * max(1, np.max(np.abs(ref)))
    a2 = -(2.0 ** -1.0) ** 2 * wp_prime(1.2); a3 = -(3.0 ** -1.0) ** 2 * wp_prime(1.2); assert abs(a2 / a3 - (3 / 2) ** 2) < 1e-12        # the facets differ only by the clock: (q/p)^(2 sigma)
    print("S5 ratio of the accelerations of the p = 2 and p = 3 facets at sigma = 1:", a2 / a3, " = (3/2)^2")


# ---------------------------------------------------------------------- the real axis of the 16-dimensional lift
def test_S6_on_the_real_axis_the_sedenion_coupling_is_a_pure_scalar_and_the_current_balance_vanishes():
    """Lift B (sigma16.py): C = sum p^(-sigma_RB) in the sedenions.  For real sigma (tau = 0) C = alpha e_0 with alpha = P_N(sigma): H_RB = H_BR = alpha I and H_RB - H_BR = J_red + J_blue = 0 exactly: the scalar (e_0) object carries only
    the prime sum and no structure.  For tau != 0 the balance is beta * ad(u) and is not zero.  IF FALSE the real-axis balance would not vanish, or off the axis it would."""
    for s in SIGMAS[1:]:
        r = S.lift_b(S.sigma_rb_vector(s), n_primes=20); alpha = sum(float(p) ** (-s) for p in T.PR[:20])
        assert np.linalg.norm(r["asym"]) < 1e-12 and np.allclose(r["H_RB"], alpha * np.eye(16), atol=1e-12) and np.allclose(r["H_BR"], r["H_RB"])
    u = np.eye(15)[2]
    for s, tau in ((2.0, 3.0), (0.5, 14.134725)):
        r = S.lift_b(S.sigma_rb_vector(s, u=u, tau=tau), n_primes=20); assert np.linalg.norm(r["asym"]) > 0.1


# ---------------------------------------------------------------------- the constants as axes
def test_S7_pslq_finds_the_two_exact_relations_and_rejects_spurious_ones_the_rest_are_independent_below_the_bound():
    """Additive relations over the 20 constants available to 100 digits (coefficients <= 1000): exactly two are accepted: sqrt5 = 2 phi - 1 and ln 10 = ln 2 + ln 5; the other 18 are independent below the bound (evidence, not proof).
    Multiplicative: exactly one: d* = Omega / ln 10.  A control at 60 digits / coefficient bound 10^4 produces spurious relations among 12 numbers and every one is REJECTED at doubled precision.
    IF FALSE: other relations would be accepted, or the spurious ones would survive the doubled-precision check."""
    ind, acc, rej = IC.relation_rank(additive=True, maxcoeff=1000, dps=100)
    assert [a[0] for a in acc] == ["√5", "ln10"] and len(ind) == 18, (ind, acc)
    indm, accm, rejm = IC.relation_rank(additive=False, maxcoeff=1000, dps=100)
    assert [a[0] for a in accm] == ["d*"] and accm[0][1] == {"ln10": 1, "Ω": -1, "d*": 1}
    sub = [c for c in IC.CONSTANTS if c.symbol in ("π", "e", "φ", "√2", "√3", "ln2", "ln3", "ln5", "γ", "ζ(3)", "G", "Ω")]
    ind2, acc2, rej2 = IC.relation_rank(sub, additive=True, maxcoeff=10 ** 4, dps=60)
    print(f"S7 control (12 numbers, 60 digits, bound 1e4): accepted {len(acc2)}, rejected as spurious {len(rej2)}")
    assert len(acc2) == 0 and len(rej2) >= 1


def test_S8_the_log_primes_are_independent_and_carry_integer_coordinates_the_unit_axes_of_the_multiplicative_integers():
    """Every positive rational has a UNIQUE integer exponent vector over the primes (fundamental theorem of arithmetic), so ln 2, ln 3, ln 5, ln 7, ... are linearly independent over Q and the exponent vector is the coordinate
    of ln n.  Checked here for ln 2 ... ln 53 at 100 digits (PSLQ, coefficients <= 1000: no relation) with the control ln 6 = ln 2 + ln 3 found.  The axes are not unit-LENGTH: their lengths ln p are the constants themselves.
    IF FALSE: PSLQ would find a relation among the log primes, or miss the planted one."""
    mp.mp.dps = 100
    ps = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    assert mp.pslq([mp.log(p) for p in ps], maxcoeff=1000, maxsteps=200000) is None
    assert mp.pslq([mp.log(2), mp.log(3), mp.log(6)], maxcoeff=1000) is not None
    mp.mp.dps = 60


def test_S9_the_irrationality_operator_is_diagonal_with_the_constants_as_its_spectrum():
    """K = diag(constants): self-adjoint, spectrum = the list, ground state = the smallest entry (a definition: here d* = 0.2463).  Its 'expectation' of the H_hat_RB output is the output at sigma = each constant.
    IF FALSE: K would not be diagonal or its smallest eigenvalue would not be the smallest constant."""
    K = IC.IrrationalityOperator(); ev = np.linalg.eigvalsh(K.K)
    assert np.allclose(np.sort(ev), np.sort(np.diag(K.K))) and K.ground_state()[0] == "d*" and abs(K.ground_state()[1] - 0.24630720147342258) < 1e-15
    outs = K.expectation(lambda c: E_RB * float(T.P_N(c, 20)))
    assert all(o > 0 for o in outs)


def test_S5b_the_full_red_plus_blue_energy_gives_newtons_law_with_an_extra_linear_force_from_the_red_term():
    """The module adds E_red + E_blue, so the scalar energy of the p-th facet is H = G (x pi + pi^2/2 + wp(x)).  Hamilton: x' = G (x + pi), pi' = -G (pi + wp'(x)), hence x'' = G^2 (x - wp'(x)):
    Newton's second law with m = 1, F = x - wp'(x) at clock rate G.  The red term xp contributes the linear force +x (the dilation / inverted-oscillator flow, Berry-Keating), the blue term -wp'(x).
    IF FALSE: an integrated trajectory would not satisfy x'' = G^2 (x - wp'(x)), or the energy would not be conserved."""
    def run(G, x0=1.2, pi0=0.3, T_end=1.0, n=20000):
        dt = T_end / n; x, pi = x0, pi0; xs = [x]
        f = lambda x_, p_: (G * (x_ + p_), -G * (p_ + wp_prime(x_)))
        for _ in range(n):
            k1 = f(x, pi); k2 = f(x + dt / 2 * k1[0], pi + dt / 2 * k1[1]); k3 = f(x + dt / 2 * k2[0], pi + dt / 2 * k2[1]); k4 = f(x + dt * k3[0], pi + dt * k3[1])
            x += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); pi += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]); xs.append(x)
        return np.array(xs), dt, G * (x * pi + pi ** 2 / 2 + M.blue_energy_weierstrass(x))
    for p, s in ((2, 1.0), (3, 0.5), (5, 2.0)):
        G = p ** (-s); xs, dt, E1 = run(G); E0 = G * (1.2 * 0.3 + 0.045 + M.blue_energy_weierstrass(1.2)); assert abs(E1 - E0) < 1e-8 * abs(E0)
        acc = (xs[2:] - 2 * xs[1:-1] + xs[:-2]) / dt ** 2; ref = np.array([G * G * (x - wp_prime(x)) for x in xs[1:-1]])
        assert np.max(np.abs(acc - ref)) < 5e-3 * max(1, np.max(np.abs(ref)))
