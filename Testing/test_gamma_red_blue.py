"""The Gamma function (Euler's, the one in Veneziano's beta function that became string theory) inside the red/blue pair  (Cody 2026-12-02: "factor the Gamma Function OUT of H_hat_RB and tell me
what's left ... sigma_rb may be the gamma function").

WHAT IS TESTED.  The projection of ptol.c puts J_red in cosine channels and J_blue in sine channels of  sum_i c_i i^(-sigma) cos|sin(2 pi i / p_k).  Their continuous (Mellin) counterparts and their
exact discrete counterparts (Hurwitz's formula) are computed, the Gamma factor is divided out, and what is left is stated.  LIMITS, stated here and in wiki 148: the operator H_RB as defined in
h_rb_hat/maths.py (R_p = xp, B_p = p^2/2 + Weierstrass p) contains NO explicit Gamma, so this is the Gamma of its Dirichlet/Mellin reading (the J_red/J_blue pair), not of the operator literally.
Every test says what it returns if the hypothesis is false.

    PYTHONPATH=/home/rendier/Projects/ThePlace ValaQuenta/.venv/bin/python -m pytest Testing/test_gamma_red_blue.py -p no:cacheprovider -s
"""
import math
import random

import mpmath as mp

mp.mp.dps = 30
random.seed(20261202)
def damped(s, w, kind, eps):
    """int_0^inf x^(s-1) e^(-eps x) cos|sin(w x) dx by quadrature over single periods (conditionally convergent at eps = 0, so a damping eps is used and the limit eps -> 0 is taken analytically below)."""
    f = (lambda x: x ** (s - 1) * mp.exp(-eps * x) * mp.cos(w * x)) if kind == 'cos' else (lambda x: x ** (s - 1) * mp.exp(-eps * x) * mp.sin(w * x))
    pts = [0, mp.mpf(1) / 2, 1] + [1 + k * mp.pi / w for k in range(1, int(60 / (eps * (1 if w <= 1 else 1))) // 3 + 2)]
    return mp.quad(f, pts)


def closed(s, w, kind, eps):
    """the exact value at damping eps: Gamma(s) [ (eps - i w)^(-s) +- (eps + i w)^(-s) ] / (2 or 2i)"""
    a, b = (eps - 1j * w) ** (-s), (eps + 1j * w) ** (-s)
    return mp.gamma(s) * ((a + b) / 2 if kind == 'cos' else (a - b) / (2j))


PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]       # ptol.c P[16]


def test_G1_the_cosine_and_sine_channels_share_one_Gamma_in_their_Mellin_transforms():
    """int_0^inf x^(s-1) cos x dx = Gamma(s) cos(pi s/2);  int x^(s-1) sin x dx = Gamma(s) sin(pi s/2)  (0 < Re s < 1).  So red and blue are the SAME Gamma times a quarter-turn pair:
    int x^(s-1) e^(ix) dx = Gamma(s) e^(i pi s/2).  These integrals converge only conditionally (the first version of this test used mpmath's quadosc and was 0.6-5 % off: an artefact of the quadrature,
    kept in the record); here a damping e^(-eps x) makes them absolutely convergent: the integral is checked by quadrature at eps = 0.1 and 0.05 against the exact finite-eps closed form, and the limit eps -> 0
    of the closed form is Gamma(s) cos|sin(pi s/2).  IF FALSE: the quadrature would not match the closed form, or the limit would not be Gamma(s) cos(pi s/2)."""
    for s in (mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8'), mp.mpc('0.5', '2.0'), mp.mpc('0.4', '-1.3')):
        for eps in (mp.mpf('0.1'), mp.mpf('0.05')):
            for kind in ('cos', 'sin'):
                assert abs(damped(s, 1, kind, eps) - closed(s, 1, kind, eps)) < 1e-8, (s, eps, kind)
        e0 = mp.mpf(10) ** (-25)
        assert abs(closed(s, 1, 'cos', e0) - mp.gamma(s) * mp.cos(mp.pi * s / 2)) < 1e-10
        assert abs(closed(s, 1, 'sin', e0) - mp.gamma(s) * mp.sin(mp.pi * s / 2)) < 1e-10
        assert abs(closed(s, 1, 'cos', e0) + 1j * closed(s, 1, 'sin', e0) - mp.gamma(s) * mp.exp(1j * mp.pi * s / 2)) < 1e-10
    s = mp.mpf('0.3')                                                                      # negative control: a shifted gamma argument does not fit
    assert abs(closed(s, 1, 'cos', mp.mpf(10) ** (-25)) - mp.gamma(s + mp.mpf('0.5')) * mp.cos(mp.pi * s / 2)) > 0.01


def test_G2_the_red_times_blue_product_is_the_gamma_ratio_of_the_functional_equation_and_is_a_pure_phase_only_on_the_critical_line():
    """sigma_RB is the product of a red and a blue channel (ptol.c: psi_k psi_(k xor 4)).  Mellin product:  Gamma(s)^2 cos(pi s/2) sin(pi s/2) = (pi/2) Gamma(s)/Gamma(1-s)  (reflection formula).
    The ratio R(s) = Gamma(s)/Gamma(1-s) has modulus exactly 1 on Re s = 1/2 (there 1 - s = conj(s)) and a modulus that moves like |t|^(2 sigma - 1) off it.
    IF FALSE: the modulus would equal 1 away from sigma = 1/2 too (scan below), or the product would differ from the ratio."""
    for _ in range(200):
        s = mp.mpc(random.uniform(0.05, 0.95), random.uniform(-30, 30))
        assert abs(mp.gamma(s) ** 2 * mp.cos(mp.pi * s / 2) * mp.sin(mp.pi * s / 2) - (mp.pi / 2) * mp.gamma(s) / mp.gamma(1 - s)) < 1e-20
    on_line = max(abs(abs(mp.gamma(mp.mpc(0.5, t)) / mp.gamma(mp.mpc(0.5, -t))) - 1) for t in [0.1 * k for k in range(1, 400)])
    assert on_line < 1e-20
    worst_gap = min(abs(abs(mp.gamma(mp.mpc(sg, 20)) / mp.gamma(mp.mpc(1 - sg, -20))) - 1) for sg in (mp.mpf('0.2'), mp.mpf('0.35'), mp.mpf('0.45'), mp.mpf('0.55'), mp.mpf('0.65'), mp.mpf('0.8')))
    print(f"G2 |Gamma(s)/Gamma(1-s)| - 1:  on sigma=1/2 (400 heights) <= {float(on_line):.1e};  off the line (sigma 0.2 ... 0.8, t = 20) smallest |.| = {float(worst_gap):.3f}")
    assert worst_gap > 0.05
    # the exponent: |R(sigma+it)| ~ t^(2 sigma - 1) for large t
    for sg in (0.3, 0.7):
        r1 = abs(mp.gamma(mp.mpc(sg, 200)) / mp.gamma(mp.mpc(1 - sg, -200))); r2 = abs(mp.gamma(mp.mpc(sg, 400)) / mp.gamma(mp.mpc(1 - sg, -400)))
        assert abs(mp.log(r2 / r1) / mp.log(2) - (2 * sg - 1)) < 0.01


def test_G3_hurwitz_formula_the_discrete_channels_with_the_Gamma_divided_out_leave_a_rotation_by_pi_s_over_2():
    """The exact discrete counterpart (Hurwitz 1882): zeta(1-s, a) = 2 Gamma(s) (2 pi)^(-s) [ cos(pi s/2) C + sin(pi s/2) S ],  C = sum_n cos(2 pi n a)/n^s (the J_red channel, unit weights, a = 1/p),
    S = sum_n sin(2 pi n a)/n^s (the J_blue channel).  Dividing the Gamma factor (2 Gamma(s)(2 pi)^(-s)) OUT leaves  cos(pi s/2) C + sin(pi s/2) S: the red/blue pair PROJECTED on the unit vector at angle
    pi s/2.  The Gamma is the scale; what is left is the rotation (i).  Checked for every prime shell of ptol.c and complex s.  IF FALSE: a different angle (pi s/3) or a different scale would not fit."""
    worst = 0
    for p in PRIMES:
        a = mp.mpf(1) / p
        for s in (mp.mpf(2.5), mp.mpc(1.7, 2.0), mp.mpc(3.0, -1.0), mp.mpc(2.2, 5.0)):
            z = mp.polylog(s, mp.exp(2j * mp.pi * a)); zb = mp.polylog(s, mp.exp(-2j * mp.pi * a))
            C, S = (z + zb) / 2, (z - zb) / (2j)
            lhs = mp.zeta(1 - s, a); scale = 2 * mp.gamma(s) * (2 * mp.pi) ** (-s)
            left = mp.cos(mp.pi * s / 2) * C + mp.sin(mp.pi * s / 2) * S
            worst = max(worst, abs(lhs - scale * left) / abs(lhs))
    print(f"G3 Hurwitz formula, 16 prime shells x 4 values of s: worst relative error {float(worst):.1e}")
    assert worst < 1e-15
    # negative control
    p, s = 7, mp.mpc(1.7, 2.0); a = mp.mpf(1) / p; z = mp.polylog(s, mp.exp(2j * mp.pi * a)); zb = mp.polylog(s, mp.exp(-2j * mp.pi * a))
    C, S = (z + zb) / 2, (z - zb) / (2j)
    wrong = 2 * mp.gamma(s) * (2 * mp.pi) ** (-s) * (mp.cos(mp.pi * s / 3) * C + mp.sin(mp.pi * s / 3) * S)
    assert abs(mp.zeta(1 - s, a) - wrong) / abs(mp.zeta(1 - s, a)) > 0.05


def test_G4_euler_beta_function_is_the_veneziano_amplitude_it_is_crossing_symmetric_and_its_poles_are_the_gamma_poles():
    """The function that started string theory: A(s,t) = B(-alpha(s), -alpha(t)) = Gamma(-alpha(s)) Gamma(-alpha(t)) / Gamma(-alpha(s) - alpha(t)).  Checked here (algebra only, no physics claim):
    the Euler integral B(x,y) = int_0^1 u^(x-1) (1-u)^(y-1) du = Gamma(x)Gamma(y)/Gamma(x+y);  CROSSING symmetry B(x,y) = B(y,x) (the exchange of the two channels);  B(s, 1-s) = pi / sin(pi s) (the reflection
    formula: the same sin(pi s) as in G2);  simple poles of Gamma(x) at x = 0, -1, -2, ... with residue (-1)^n / n!  (the spikes in the picture).  IF FALSE: these would not hold."""
    for x, y in ((mp.mpf('0.7'), mp.mpf('1.3')), (mp.mpf('2.2'), mp.mpf('0.4')), (mp.mpc('1.1', '0.5'), mp.mpc('0.6', '-0.9'))):
        assert abs(mp.quad(lambda u: u ** (x - 1) * (1 - u) ** (y - 1), [0, 1]) - mp.gamma(x) * mp.gamma(y) / mp.gamma(x + y)) < 1e-12
        assert abs(mp.beta(x, y) - mp.beta(y, x)) < 1e-25
    for s in (mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.77'), mp.mpc('0.5', '4')):
        assert abs(mp.beta(s, 1 - s) - mp.pi / mp.sin(mp.pi * s)) < 1e-22
    for n in range(0, 6):
        eps = mp.mpf(10) ** (-12)
        assert abs(eps * mp.gamma(-n + eps) - (-1) ** n / mp.factorial(n)) < 1e-9


def test_G5_the_sixteen_channel_product_sigma_RB_is_the_Gamma_ratio_times_prime_powers():
    """The 16 channels of ptol.c (red shells {0-3, 8-11} cosine, blue {4-7, 12-15} sine, shell k carrying frequency w_k = 2 pi / P[k]) in their Mellin form:  red_k = Gamma(s) cos(pi s/2) w_k^(-s), blue_k = Gamma(s) sin(pi s/2) w_k^(-s).
    The eight products sigma_RB,k = red_k * blue_(k xor 4) = (pi/2) [Gamma(s)/Gamma(1-s)] (w_k w_(k xor 4))^(-s).  Divide the common Gamma ratio OUT: what is left is the vector of PRIME POWERS (P_k P_(k xor 4) / 4 pi^2)^s,
    one per pair, with no Gamma in it.  (The Gamma ratio is the place at infinity; the prime powers are the finite places.)  Checked by quadrature for one pair and by algebra for all eight.
    IF FALSE: the leftover would still depend on Gamma (it would vary with s in a way that is not a pure power of the primes)."""
    s = mp.mpc('0.45', '1.7')
    k = 0; kk = k ^ 4; wk, wkk = 2 * mp.pi / PRIMES[k], 2 * mp.pi / PRIMES[kk]
    for kind, w in (('cos', wk), ('sin', wkk)):                                           # the damped integrals by quadrature agree with the closed forms (as in G1), at the shell frequencies
        assert abs(damped(s, w, kind, mp.mpf('0.2')) - closed(s, w, kind, mp.mpf('0.2'))) < 1e-8
    e0 = mp.mpf(10) ** (-25); red = closed(s, wk, 'cos', e0); blue = closed(s, wkk, 'sin', e0)
    ratio = mp.gamma(s) / mp.gamma(1 - s)
    assert abs(red * blue - (mp.pi / 2) * ratio * (wk * wkk) ** (-s)) < 1e-10 * abs(red * blue)
    reds = [k for k in range(16) if k not in (4, 5, 6, 7, 12, 13, 14, 15)]
    for k in reds:
        kk = k ^ 4; w1, w2 = 2 * mp.pi / PRIMES[k], 2 * mp.pi / PRIMES[kk]
        prod = (mp.gamma(s) * mp.cos(mp.pi * s / 2) * w1 ** (-s)) * (mp.gamma(s) * mp.sin(mp.pi * s / 2) * w2 ** (-s))
        left = prod / ((mp.pi / 2) * ratio)
        assert abs(left - (PRIMES[k] * PRIMES[kk] / (4 * mp.pi ** 2)) ** s) < 1e-20
    print("G5 the eight pairs (k, k xor 4):", [(PRIMES[k], PRIMES[k ^ 4]) for k in reds])


def test_G6_gamma_times_what_is_left_is_the_reflected_object_and_on_the_critical_line_it_is_a_pure_rotation():
    """THE RECOMBINATION (Cody: 'what happens if you do Gamma * (what's left)').  Exactly:
      (a) discrete pair (G3):  2 Gamma(s) (2 pi)^(-s) * [cos(pi s/2) C + sin(pi s/2) S]  =  zeta(1 - s, a):  the Gamma times the rotated red/blue projection is the SAME family evaluated at 1 - s.
      (b) zeta itself:  zeta(1 - s) = 2 (2 pi)^(-s) cos(pi s/2) Gamma(s) zeta(s): the Gamma-containing factor times zeta(s) is zeta at the reflected point.  Equivalently zeta(s) = chi(s) zeta(1 - s),
          chi(s) = 2^s pi^(s-1) sin(pi s/2) Gamma(1 - s).
      (c) the completed function Lambda(s) = pi^(-s/2) Gamma(s/2) zeta(s) satisfies Lambda(s) = Lambda(1 - s): with the Gamma factor IN, the s <-> 1-s symmetry is exact (this is the functional equation, R^dagger = B).
      (d) on sigma = 1/2: |chi| = 1, so Gamma x (the rest) changes only the PHASE of the rest: a rotation; off the line it also rescales by about t^(2 sigma - 1).
    IF FALSE: (a)-(c) would not hold to working precision, or |chi| would differ from 1 on the line."""
    for _ in range(100):
        s = mp.mpc(random.uniform(0.1, 0.9), random.uniform(-25, 25))
        assert abs(mp.zeta(1 - s) - 2 * (2 * mp.pi) ** (-s) * mp.cos(mp.pi * s / 2) * mp.gamma(s) * mp.zeta(s)) < 1e-20 * (1 + abs(mp.zeta(1 - s)))
        chi = 2 ** s * mp.pi ** (s - 1) * mp.sin(mp.pi * s / 2) * mp.gamma(1 - s)
        assert abs(mp.zeta(s) - chi * mp.zeta(1 - s)) < 1e-20 * (1 + abs(mp.zeta(s)))
        Lam = lambda z: mp.pi ** (-z / 2) * mp.gamma(z / 2) * mp.zeta(z)
        assert abs(Lam(s) - Lam(1 - s)) < 1e-20 * (1 + abs(Lam(s)))
    worst = max(abs(abs(2 ** mp.mpc(0.5, t) * mp.pi ** (mp.mpc(0.5, t) - 1) * mp.sin(mp.pi * mp.mpc(0.5, t) / 2) * mp.gamma(1 - mp.mpc(0.5, t))) - 1) for t in [0.5 * k for k in range(1, 120)])
    print(f"G6 |chi(1/2 + it)| - 1: worst over 119 heights {float(worst):.1e};   off the line sigma = 0.3: |chi| = {float(abs(2 ** mp.mpc(0.3, 30) * mp.pi ** (mp.mpc(0.3, 30) - 1) * mp.sin(mp.pi * mp.mpc(0.3, 30) / 2) * mp.gamma(1 - mp.mpc(0.3, 30)))):.3f}")
    assert worst < 1e-20
    s = mp.mpc(0.3, 30); assert abs(abs(2 ** s * mp.pi ** (s - 1) * mp.sin(mp.pi * s / 2) * mp.gamma(1 - s)) - 1) > 0.1
    # a few zeros: at a nontrivial zero zeta = 0 on the critical line, and then Gamma x (rest) = 0 too: the zero is where the rotation acts on nothing
    for z in (mp.zetazero(1), mp.zetazero(2), mp.zetazero(5)):
        assert abs(mp.zeta(z)) < 1e-15 and abs(mp.zeta(1 - z)) < 1e-15
