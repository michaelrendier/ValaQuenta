"""
ValaQuenta.engines.foundations.pi_derivations.maths
===================================================
THE PI DERIVATION TOOLSET. Every route to π the project meets, each as a function that
computes π from its own inputs WITHOUT reading ``math.pi`` (the constant appears only in the
comparison column). Each route carries a ``circle_in`` label: what, if anything, of a circle
is already present in the route's inputs.

Cody's rule (2026-11-16): a circle causes π to be found, one way or another. The π that DEFINES
a circle is the emergent π: ``cos_zero`` below (π = twice the first positive zero of the cosine
power series; no diameter, circumference or construction). Every other route is kept beside it
and classified, so that "literal π everywhere" can be searched for and each place where the
circle was already in the inputs is on the record.

``kind`` (Cody, 2026-11-28): EMERGENT = π arrives with no circle drawn; CONSTRUCTED = a circle, polygon or ball is built first (from squares, from a radius).
Both are kept; constructed routes are labelled, never discarded. ``face`` is PiFromAbove §5's sorting (F, R, N), an interpretation recorded, not computed.

``circle_in`` values::

    none         no circle, angle or periodic object in the inputs (series, products, integrals of exp)
    orbit        a flow that closes (the circle arrives as the orbit, e.g. x'' = -x)
    constructed  the circle or a polygon in it is drawn first (Archimedes, Monte Carlo)
    dual         the circle group U(1) or its dual (the integers) is the setting (Basel via sin, Parseval)
    path         a closed curve that is NOT a circle (a square) whose winding is counted (Cauchy residue)
    library      a library special function whose own definition is not shown here (Gamma)
    identity     not a derivation: holds for any value of π (e.g. (2/π)·π = 2)

Version: 0.2 (2026-11-28: ten routes added, ``kind`` and ``face`` fields, ``NON_ROUTES`` recorded)
"""
import math
from decimal import Decimal, getcontext
from typing import Any, Callable, Dict, List

_REF = math.pi            # comparison only; no route below reads it


def _err(v: float) -> float:
    return abs(v - _REF)


def cos_zero(tol: float = 1e-15) -> float:
    """
    The emergent π: twice the first positive zero of cos, with cos defined only by its power series.

    :param tol: bisection tolerance on the zero
    :type tol: float
    :returns: π as a float
    :rtype: float
    """
    def cos_series(x):
        term, s, k = 1.0, 1.0, 0
        while abs(term) > 1e-18:
            k += 2
            term *= -x * x / ((k - 1) * k)
            s += term
        return s
    lo, hi = 1.0, 2.0                      # cos(1) > 0 > cos(2) by the series itself
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cos_series(mid) > 0 else (lo, mid)
    return 2 * (lo + hi) / 2


def oscillator_period(dt: float = 1e-4) -> float:
    """
    π from the closing time of the flow x'' = -x, x(0)=1, x'(0)=0 (RK4): half the period.

    :param dt: step
    :type dt: float
    :returns: π as a float
    :rtype: float
    """
    x, v, t = 1.0, 0.0, 0.0

    def f(x, v): return v, -x
    while True:
        k1 = f(x, v); k2 = f(x + dt / 2 * k1[0], v + dt / 2 * k1[1])
        k3 = f(x + dt / 2 * k2[0], v + dt / 2 * k2[1]); k4 = f(x + dt * k3[0], v + dt * k3[1])
        xn = x + dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); vn = v + dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        if xn <= 0:
            t_zero = t + dt * x / (x - xn)       # linear interpolation of the first zero of x
            return 2 * t_zero
        x, v, t = xn, vn, t + dt


def archimedes(doublings: int = 20) -> float:
    """
    Perimeter of the inscribed regular polygon, starting at the hexagon, sides doubled with square roots only.

    :param doublings: number of side doublings
    :type doublings: int
    :returns: half the perimeter of the unit circle's inscribed polygon (π from below)
    :rtype: float
    """
    # stable form of the side-doubling recurrence: s_{2n} = s / sqrt(2 + sqrt(4 - s^2))
    s, n = 1.0, 6
    for _ in range(doublings):
        s = s / math.sqrt(2 + math.sqrt(4 - s * s)); n *= 2
    return n * s / 2


def gregory_leibniz(terms: int = 2_000_000) -> float:
    """
    π/4 = 1 − 1/3 + 1/5 − …  (the arctangent series at 1), averaged over the last two partial sums.

    :param terms: number of terms
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    s, prev = 0.0, 0.0
    for k in range(terms):
        prev = s; s += (-1.0) ** k / (2 * k + 1)
    return 4 * (s + prev) / 2


def machin(terms: int = 30) -> float:
    """
    π/4 = 4 arctan(1/5) − arctan(1/239), each arctangent by its own power series.

    :param terms: series terms per arctangent
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    def at(x):
        return sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
    return 4 * (4 * at(1 / 5) - at(1 / 239))


def madhava(terms: int = 30) -> float:
    """
    π = √12 · Σ (−1/3)^k / (2k+1).

    :param terms: number of terms
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    return math.sqrt(12) * sum((-1 / 3) ** k / (2 * k + 1) for k in range(terms))


def wallis(terms: int = 2_000_000) -> float:
    """
    π/2 = ∏ (2k)²/((2k−1)(2k+1)).

    :param terms: number of factors
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    p = 1.0
    for k in range(1, terms + 1):
        p *= (2.0 * k) ** 2 / ((2.0 * k - 1) * (2.0 * k + 1))
    return 2 * p


def viete(factors: int = 40) -> float:
    """
    2/π = ∏ cos(π/2^(k+1)) written with nested square roots only: √(1/2)·√(1/2+½√(1/2))·…

    :param factors: number of factors
    :type factors: int
    :returns: π as a float
    :rtype: float
    """
    a, prod = 0.0, 1.0
    for _ in range(factors):
        a = math.sqrt(2 + a); prod *= a / 2
    return 2 / prod


def basel(terms: int = 2_000_000) -> float:
    """
    π = √(6 Σ 1/n²) with the 1/N tail added.

    :param terms: number of terms
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    s = sum(1.0 / (n * n) for n in range(terms, 0, -1)) + 1.0 / terms - 1.0 / (2 * terms * terms)
    return math.sqrt(6 * s)


def _primes(n: int) -> List[int]:
    sieve = bytearray([1]) * (n + 1); sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


def euler_product(limit: int = 2_000_000) -> float:
    """
    π = √(6 ∏_p (1 − p⁻²)⁻¹): Basel through the Euler product over the primes (Telperion side).

    :param limit: largest prime used
    :type limit: int
    :returns: π as a float
    :rtype: float
    """
    prod = 1.0
    for p in _primes(limit):
        prod /= (1 - 1.0 / (p * p))
    return math.sqrt(6 * prod)


def coprime_probability(n: int = 2000) -> float:
    """
    π = √(6/P) where P is the fraction of pairs (a, b) ≤ n with gcd 1.

    :param n: range
    :type n: int
    :returns: π as a float
    :rtype: float
    """
    c = sum(1 for a in range(1, n + 1) for b in range(1, n + 1) if math.gcd(a, b) == 1)
    return math.sqrt(6 * n * n / c)


def gaussian_integral(half_width: float = 9.0, steps: int = 20000) -> float:
    """
    π = (∫ e^{−x²} dx)², trapezoid rule on [−L, L].

    :param half_width: L
    :type half_width: float
    :param steps: number of intervals
    :type steps: int
    :returns: π as a float
    :rtype: float
    """
    h = 2 * half_width / steps
    s = sum(math.exp(-(-half_width + i * h) ** 2) for i in range(1, steps)) + 0.5 * (2 * math.exp(-half_width ** 2))
    return (s * h) ** 2


def gamma_half() -> float:
    """
    π = Γ(½)².

    :returns: π as a float
    :rtype: float
    """
    return math.gamma(0.5) ** 2


def stirling_ratio(n: int = 200000) -> float:
    """
    n! ≈ √(2πn)(n/e)ⁿ: π = ½ (n!/(√n (n/e)ⁿ))² with the 1/(12n) correction removed.

    :param n: n
    :type n: int
    :returns: π as a float
    :rtype: float
    """
    r = math.exp(math.lgamma(n + 1) - 0.5 * math.log(n) - n * (math.log(n) - 1))
    r /= (1 + 1 / (12 * n))
    return r * r / 2


def gauss_legendre(iterations: int = 4) -> float:
    """
    The arithmetic–geometric mean route (Gauss–Legendre): quadratic convergence.

    :param iterations: AGM iterations
    :type iterations: int
    :returns: π as a float
    :rtype: float
    """
    a, b, t, p = 1.0, 1 / math.sqrt(2), 0.25, 1.0
    for _ in range(iterations):
        an = (a + b) / 2; b = math.sqrt(a * b); t -= p * (a - an) ** 2; a = an; p *= 2
    return (a + b) ** 2 / (4 * t)


def ramanujan_1_over_pi(terms: int = 3) -> float:
    """
    Ramanujan (1914): 1/π = (2√2/9801) Σ (4k)!(1103+26390k)/((k!)⁴ 396^{4k}) (modular-form route).

    :param terms: number of terms
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    s = sum(math.factorial(4 * k) * (1103 + 26390 * k) / (math.factorial(k) ** 4 * 396 ** (4 * k)) for k in range(terms))
    return 1 / (2 * math.sqrt(2) / 9801 * s)


def chudnovsky(digits: int = 60) -> str:
    """
    The Chudnovsky series (14 digits per term), in decimal arithmetic.

    :param digits: digits wanted
    :type digits: int
    :returns: π as a decimal string
    :rtype: str
    """
    getcontext().prec = digits + 10
    C = 426880 * Decimal(10005).sqrt(); M, L, X, K, S = 1, 13591409, 1, 6, Decimal(13591409)
    for q in range(1, digits // 14 + 2):
        M = M * (K ** 3 - 16 * K) // q ** 3; L += 545140134; X *= -262537412640768000; S += Decimal(M * L) / X; K += 12
    return str(+(C / S))[:digits + 1]


def bbp_digit_sum(terms: int = 12) -> float:
    """
    Bailey–Borwein–Plouffe: π = Σ 16⁻ᵏ (4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6)).

    :param terms: number of terms
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    return sum(16.0 ** -k * (4 / (8 * k + 1) - 2 / (8 * k + 4) - 1 / (8 * k + 5) - 1 / (8 * k + 6)) for k in range(terms))


def grid_circle_area(n: int = 3000) -> float:
    """
    Monte-Carlo's deterministic twin: count grid points with x² + y² < 1 (the circle is the test), scaled.

    :param n: grid points per axis
    :type n: int
    :returns: π as a float
    :rtype: float
    """
    h = 2.0 / n; cnt = 0
    for i in range(n):
        x = -1 + (i + 0.5) * h
        w = 1 - x * x
        cnt += sum(1 for j in range(n) if (-1 + (j + 0.5) * h) ** 2 < w)
    return cnt * h * h


def residue_square(steps: int = 40000) -> float:
    """
    Im ∮ dz/z around the SQUARE |Re z|,|Im z| = 1 (not a circle): the winding is 2π, so half of it is π.

    :param steps: number of segments on the whole path
    :type steps: int
    :returns: π as a float
    :rtype: float
    """
    corners = [1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j, 1 + 1j]
    per = steps // 4; total = 0j
    for a, b in zip(corners[:-1], corners[1:]):
        for k in range(per):
            z0 = a + (b - a) * k / per; z1 = a + (b - a) * (k + 1) / per
            zm = (z0 + z1) / 2
            total += (z1 - z0) / zm
    return total.imag / 2


def cardioid_area(points: int = 20000) -> float:
    """
    π from the area of the main-cardioid boundary c(μ) = μ/2 − μ²/4, |μ| = 1 (shoelace sum): area = 3π/8.

    :param points: number of boundary samples
    :type points: int
    :returns: π as a float
    :rtype: float
    """
    cs = math.cos; sn = math.sin
    # the unit circle is sampled by the project's own emergent π
    two_pi = 2 * cos_zero()
    pts = []
    for k in range(points):
        a = two_pi * k / points; mu = complex(cs(a), sn(a))
        pts.append(mu / 2 - mu * mu / 4)
    area = 0.5 * sum(pts[k].real * pts[(k + 1) % points].imag - pts[(k + 1) % points].real * pts[k].imag for k in range(points))
    return 8 * area / 3


def smith_arc_length(steps: int = 200000) -> float:
    """
    π from the Smith-chart map Γ = (z−1)/(z+1): the imaginary axis maps onto the unit circle, and
    ∫ dy/(1+y²) over the whole axis is π (arc length of Γ(iy) is 2/(1+y²) dy, a full turn = 2π).

    :param steps: number of intervals in the substitution y = tan(u)-free uniform grid on [−Y, Y]
    :type steps: int
    :returns: π as a float
    :rtype: float
    """
    Y = 2000.0; h = 2 * Y / steps; tot = 0.0
    for i in range(steps):
        y0 = -Y + i * h; y1 = y0 + h; ym = (y0 + y1) / 2
        g0 = (complex(0, y0) - 1) / (complex(0, y0) + 1); g1 = (complex(0, y1) - 1) / (complex(0, y1) + 1)
        tot += abs(g1 - g0)
    return tot / 2 + 2 / Y        # half the turn, plus the arc beyond ±Y (2 arctan tail ≈ 2/Y per side, halved)


def jacobi_conjugate_point(n: int = 400) -> float:
    """
    π from the Lagrangian L = ½ẋ² − ½x²: the discrete stationary-action boundary problem on [0, T] becomes singular
    (a conjugate point: the stationary path stops being unique) first at T = π. Bisection on the sign of the determinant.

    :param n: number of interior grid points
    :type n: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np

    def det(T):
        h = T / (n + 1)
        A = (np.diag(np.full(n, 2.0)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) / h ** 2 - np.eye(n)
        return np.linalg.slogdet(A)[0]
    lo, hi = 2.0, 4.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if det(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def sedenion_exp_period(axis: int = 15) -> float:
    """
    π from inside the sedenion: exp(θ e_axis) built by its power series with the project's own Cayley–Dickson product;
    twice the first positive zero of the real part is π (the circle exists in every imaginary direction).

    :param axis: imaginary axis 1..15
    :type axis: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    from ...sedenion_algebra.tier8_sedenion.maths import cd_mul
    u = np.zeros(16); u[axis] = 1.0

    def re_exp(theta):
        term = np.zeros(16); term[0] = 1.0; tot = term.copy()
        for k in range(1, 40):
            term = cd_mul(term, theta * u) / k
            tot = tot + term
        return tot[0]
    lo, hi = 1.0, 2.0
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if re_exp(mid) > 0 else (lo, mid)
    return (lo + hi)


def ring_eigenvalue(n: int = 2000, circumference: float = 1.0) -> float:
    """
    π from a ring: the lowest non-zero eigenvalue of the periodic second difference on n points around a ring of given
    circumference is (2π/L)²; the matrix is built without π, the eigenvalue is found numerically.

    :param n: points on the ring
    :type n: int
    :param circumference: L
    :type circumference: float
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    h = circumference / n
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1); A[0, -1] = A[-1, 0] = -1
    lam = np.sort(np.linalg.eigvalsh(A / h ** 2))
    return float(circumference * math.sqrt(lam[1]) / 2)


def u1_normalisation() -> float:
    """
    (2/π)·π = 2: the project's U(1) normalisation. Holds for ANY value of π, so it derives nothing.

    :returns: nan (no value is produced)
    :rtype: float
    """
    return float("nan")


# id -> (function, name, circle_in, what the route needs, tier)

def ball3_lattice(n: int = 300) -> float:
    """
    π from the VOLUME of the unit 3-ball counted on a lattice: V₃ = 4π/3, so π = 3V₃/4. Counts cell centres of a grid of n³ cells inside |x| ≤ 1.

    :param n: cells per axis over [−1, 1]
    :type n: int
    :returns: the estimate of π
    :rtype: float
    """
    import numpy as np
    c = (np.arange(n) + 0.5) / n * 2 - 1
    x2 = c[:, None, None] ** 2 + c[None, :, None] ** 2 + c[None, None, :] ** 2
    return 3 * (float(np.count_nonzero(x2 <= 1.0)) * (2.0 / n) ** 3) / 4


def heegner_163(digits: int = 60) -> float:
    """
    π from the Heegner number 163: e^{π√163} = 640320³ + 744 − ε with ε ≈ 7.5·10⁻¹³ (the j-invariant of Z[(1+√−163)/2] is −640320³), so π = ln(640320³ + 744)/√163.

    Uses mpmath's logarithm and square root only; the constant that makes it work is an integer (the modular j-invariant).

    :param digits: working precision in decimal digits
    :type digits: int
    :returns: π as a float; :func:`heegner_error` gives the true error at ``digits`` precision
    :rtype: float
    """
    import mpmath as mp
    mp.mp.dps = digits
    return float(mp.log(mp.mpf(640320) ** 3 + 744) / mp.sqrt(163))


def heegner_error(digits: int = 60) -> Any:
    """
    The error of :func:`heegner_163` at full precision, compared with mpmath's π (comparison only).

    :param digits: working precision
    :type digits: int
    :returns: the absolute error as an mpmath number
    :rtype: mpmath.mpf
    """
    import mpmath as mp
    mp.mp.dps = digits
    return abs(mp.log(mp.mpf(640320) ** 3 + 744) / mp.sqrt(163) - mp.pi)


def series_speed(d: int = 163, terms: int = 20) -> Dict[str, float]:
    """
    Digits gained per term by the Chudnovsky (d = 163) or Ramanujan 1103 (d = 58) series, against π√d / ln 10 (the decade coordinate of e^{π√d}).

    The series are exact identities; what is measured is how fast the partial sums close, in decades per term.

    :param d: 163 or 58
    :type d: int
    :param terms: terms to sum
    :type terms: int
    :returns: measured digits per term, π√d/ln 10, and their difference
    :rtype: dict
    """
    import mpmath as mp
    mp.mp.dps = 400; fact = mp.factorial
    if d == 163:
        def term(k): return mp.mpf(-1) ** k * fact(6 * k) * (13591409 + 545140134 * k) / (fact(3 * k) * fact(k) ** 3 * mp.mpf(640320) ** (3 * k))
        const = 12 / mp.mpf(640320) ** mp.mpf(1.5)
        val = lambda S: 1 / (const * S)
    else:
        def term(k): return fact(4 * k) * (1103 + 26390 * k) / (fact(k) ** 4 * mp.mpf(396) ** (4 * k))
        const = 2 * mp.sqrt(2) / 9801
        val = lambda S: 1 / (const * S)
    errs = []; S = mp.mpf(0)
    for k in range(terms):
        S += term(k); errs.append(abs(val(S) - mp.pi))
    slope = float(-(mp.log10(errs[-1]) - mp.log10(errs[8])) / (terms - 9))
    cd = float(mp.pi * mp.sqrt(d) / mp.log(10))
    return {"measured_digits_per_term": slope, "decade_coordinate_pi_sqrt_d": cd, "difference": cd - slope}


# ───────────── routes added 2026-11-28 (version 0.2): each computes π from its own definition; none reads math.pi ─────────────

def _simpson(f: Callable, a: float, b: float, n: int) -> float:
    import numpy as np
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return float(h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum()))


def stefan_boltzmann(steps: int = 400000) -> float:
    """
    π from the Planck integral I = ∫₀^∞ x³/(eˣ − 1) dx. Its value is Γ(4)ζ(4) = π⁴/15 (PiFromAbove §5, all three faces), so π = (15 I)^{1/4}.

    I is computed by Simpson's rule on [0, 100] (the tail beyond 100 is below 1e-37); the relation I = π⁴/15 is the route's content, not an input value.

    :param steps: Simpson intervals (even)
    :type steps: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    f = lambda x: np.where(x == 0, 0.0, x ** 3 / np.expm1(np.where(x == 0, 1.0, x)))
    return (15 * _simpson(f, 0.0, 100.0, steps)) ** 0.25


def _bernoulli(n: int) -> List[Any]:
    from fractions import Fraction
    from math import comb
    B = [Fraction(1)]
    for m in range(1, n + 1):
        B.append(-sum(comb(m + 1, k) * B[k] for k in range(m)) / Fraction(m + 1))
    return B


def zeta_even_bernoulli(n: int = 10, terms: int = 2000) -> float:
    """
    π from ζ(2n) = (−1)ⁿ⁺¹ (2π)²ⁿ B₂ₙ / (2 (2n)!): the Bernoulli number B₂ₙ is exact (recurrence over fractions) and ζ(2n) is the direct sum Σ k⁻²ⁿ,
    so π = ½ (2 ζ(2n) (2n)! / |B₂ₙ|)^{1/2n}. Two independent computations meet; neither contains π.

    :param n: ζ(2n), n ≥ 2
    :type n: int
    :param terms: terms of the direct sum (tail ≈ terms^(1−2n))
    :type terms: int
    :returns: π as a float
    :rtype: float
    """
    B = _bernoulli(2 * n)[2 * n]
    z = sum(float(k) ** (-2.0 * n) for k in range(1, terms))
    return 0.5 * (2 * z * math.factorial(2 * n) / abs(float(B))) ** (1.0 / (2 * n))


def gauss_circle_divisors(M: int = 200000) -> float:
    """
    π from the number of integer points (x, y) with x² + y² ≤ M, counted by the divisor sum 4 Σ_{d odd} (−1)^((d−1)/2) ⌊M/d⌋ (Jacobi) and equated to πM.
    CONSTRUCTED: the disc of radius √M is the counting test; only the counting is done without a circle. The sum is the Gregory–Leibniz series by another route.

    :param M: x² + y² ≤ M
    :type M: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    d = np.arange(1, M + 1, 2); sgn = np.where(((d - 1) // 2) % 2 == 0, 1, -1)
    return (1 + 4 * int((sgn * (M // d)).sum())) / M


def jacobi_four_squares(M: int = 200000) -> float:
    """
    π from the number of integer points with x₁² + x₂² + x₃² + x₄² ≤ M, counted by r₄(n) = 8 Σ_{d|n, 4∤d} d (Jacobi) and equated to the 4-ball volume (π²/2) M².
    CONSTRUCTED: the 4-ball is the counting test.

    :param M: sum of four squares ≤ M
    :type M: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    d = np.arange(1, M + 1); d = d[d % 4 != 0]
    return math.sqrt(2 * (1 + 8 * int((d * (M // d)).sum()))) / M


def _zero_heights(n: int) -> List[float]:
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "data", "zeros_1_to_3600.csv")           # byte-identical copy of RiemannHypothesisProof/data/zeros_1_to_3600.csv (data/README.md)
    if os.path.exists(path):
        vals = [float(l) for l in open(path) if l.strip() and not l.startswith("#")]
        return vals[:n]
    import mpmath as mp
    return [float(mp.zetazero(k).imag) for k in range(1, min(n, 60) + 1)]      # fallback only if the data file is missing: about 1e-3, so verify() would flag it


def zero_density(n_zeros: int = 3000) -> float:
    """
    MEASURED, not derived. The Riemann–von Mangoldt count N(T) = (T/c)(ln(T/c) − 1) + 7/8 + S(T) has one scale c. For each zero γₙ solve N(γₙ) = n − ½ for c,
    average over the second half of the zeros (S(T) oscillates about 0), and return c/2. The functional form of the law is ASSUMED (it contains 2π in three
    places), so this checks that the data's density scale is 2π; it does not derive π (Prime Directive #1: one scale solved from data).
    Zeros: `data/zeros_1_to_3600.csv` beside this module (3,066 zeros, mpmath siegelz, 12 digits; a byte-identical copy of the RiemannHypothesisProof file, see data/README.md), else the first 60 from mpmath.

    :param n_zeros: how many zeros
    :type n_zeros: int
    :returns: π as a float
    :rtype: float
    """
    Z = _zero_heights(n_zeros)
    cs = []
    for n, g in enumerate(Z, start=1):
        lo, hi = 1.0, 20.0
        for _ in range(60):
            mid = (lo + hi) / 2
            N = (g / mid) * (math.log(g / mid) - 1) + 7 / 8
            lo, hi = (mid, hi) if N > n - 0.5 else (lo, mid)     # N falls as c grows
        cs.append((lo + hi) / 2)
    half = cs[len(cs) // 2:]
    return sum(half) / len(half) / 2


def _cd_exp_period(u) -> float:
    import numpy as np
    from ...sedenion_algebra.tier8_sedenion.maths import cd_mul

    def re_exp(theta):
        term = np.zeros(16); term[0] = 1.0; tot = term.copy()
        for k in range(1, 40):
            term = cd_mul(term, theta * u) / k
            tot = tot + term
        return tot[0]
    lo, hi = 1.0, 2.0
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if re_exp(mid) > 0 else (lo, mid)
    return lo + hi


def zero_divisor_circle() -> float:
    """
    π from exp(θ a) in the sedenion, a = (e₁ + e₁₀)/√2, a member of a zero-divisor pair (a·b = 0 for b = (e₄ − e₁₅)/√2, checked in
    :func:`zero_divisor_circle_report`). a² = −1, so exp(θ a) = cos θ + a sin θ: the circle survives although the algebra is not normed.
    Twice the first positive zero of the real part is π.

    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    u = np.zeros(16); u[1] = u[10] = 1 / math.sqrt(2)
    return _cd_exp_period(u)


def zero_divisor_circle_report() -> Dict[str, Any]:
    """
    The facts behind :func:`zero_divisor_circle`: a² = −1, the partner b with a·b = 0, and that the unit sedenion b is not invertible against a.

    :returns: dict of measured norms
    :rtype: dict
    """
    import numpy as np
    from ...sedenion_algebra.tier8_sedenion.maths import cd_mul
    e = lambda k: np.eye(16)[k]
    a = (e(1) + e(10)) / math.sqrt(2)
    out = {"a_squared_plus_one_norm": float(np.linalg.norm(cd_mul(a, a) + e(0))), "partners": []}
    for k in range(1, 16):
        for l in range(k + 1, 16):
            for g in (1, -1):
                b = (e(k) + g * e(l)) / math.sqrt(2)
                if np.linalg.norm(cd_mul(a, b)) < 1e-12:
                    out["partners"].append((k, l, g))
    return out


def straight_line_sweep(h: float = 1e-4) -> float:
    """
    π as the angle swept by a straight light ray in flat space: u = 1/r obeys u'' + u = 0 (angle φ), u(0) = 0, u'(0) = 1/b. The ray returns to u = 0 (infinity) after
    sweeping φ = π. Integrated by RK4; the first return is located by linear interpolation. The baseline under the 4M/b deflection of the ``relativity`` engine.

    :param h: step in φ
    :type h: float
    :returns: π as a float
    :rtype: float
    """
    y = [0.0, 1.0]; phi = 0.0
    while True:
        def f(v): return (v[1], -v[0])
        k1 = f(y); k2 = f([y[0] + h / 2 * k1[0], y[1] + h / 2 * k1[1]]); k3 = f([y[0] + h / 2 * k2[0], y[1] + h / 2 * k2[1]]); k4 = f([y[0] + h * k3[0], y[1] + h * k3[1]])
        yn = [y[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])]
        if yn[0] < 0 and phi > 0.5:
            return phi + h * y[0] / (y[0] - yn[0])
        y = yn; phi += h


def _schwarzschild_sweep(eps: float, h: float) -> float:
    y = [0.0, eps]; phi = 0.0           # units G = c = M = 1; u'' + u = 3u²; ε = M/b
    while True:
        def f(v): return (v[1], 3 * v[0] ** 2 - v[0])
        k1 = f(y); k2 = f([y[0] + h / 2 * k1[0], y[1] + h / 2 * k1[1]]); k3 = f([y[0] + h / 2 * k2[0], y[1] + h / 2 * k2[1]]); k4 = f([y[0] + h * k3[0], y[1] + h * k3[1]])
        yn = [y[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])]
        if yn[0] < 0 and phi > 0.5:
            return phi + h * y[0] / (y[0] - yn[0])
        y = yn; phi += h


def schwarzschild_sweep_limit(eps0: float = 4e-3, levels: int = 4, h: float = 1e-4) -> float:
    """
    π as the b → ∞ limit of the angle swept by a light ray in the Schwarzschild geometry (u'' + u = 3u², the equation of the photon sphere at u = 1/3).
    The sweep is π + 4ε + O(ε²) with ε = M/b; it is computed for ε₀, ε₀/2, ε₀/4 … by RK4 and extrapolated to ε → 0 by Richardson elimination of the powers of ε
    (no form is fitted: each level removes one power). The sweep diverges at b = 3√3 M, the photon sphere.

    :param eps0: largest M/b
    :type eps0: float
    :param levels: number of halvings (≥ 3 for 1e-9)
    :type levels: int
    :param h: RK4 step in φ
    :type h: float
    :returns: π as a float
    :rtype: float
    """
    T = [_schwarzschild_sweep(eps0 / 2 ** k, h) for k in range(levels)]
    for lev in range(1, levels):
        T = [(2 ** lev * T[i + 1] - T[i]) / (2 ** lev - 1) for i in range(len(T) - 1)]
    return T[0]


def ball_slices(n: int = 2, order: int = 40) -> float:
    """
    π from slicing balls. The n-ball is built from the (n−1)-balls cut from it: Vₙ = ∫₋₁¹ Vₙ₋₁ (1 − t²)^((n−1)/2) dt, starting from V₀ = 1. V₁ = 2 and V₂ = π
    (the slice of a disc is a chord). CONSTRUCTED: the ball |x| ≤ 1 is the constraint. The integrals are Gauss–Legendre after the substitution t = (3x − x³)/2,
    which makes √(1 − t²) = (1 − x²)√(4 − x²)/2 smooth. :func:`ball_volumes` returns every Vₙ; they obey V₂ₘ = π^m/m! and V₄ = V₂²/2 is an internal check.

    :param n: which volume to return as π (must be 2)
    :type n: int
    :param order: Gauss–Legendre points
    :type order: int
    :returns: π as a float
    :rtype: float
    """
    return ball_volumes(2, order)[2]


def ball_volumes(nmax: int = 8, order: int = 40) -> List[float]:
    """
    The volumes V₀…Vₙₘₐₓ of the unit n-balls built by slicing (see :func:`ball_slices`): 1, 2, π, 4π/3, π²/2, 8π²/15 …

    :param nmax: highest dimension
    :type nmax: int
    :param order: Gauss–Legendre points
    :type order: int
    :returns: list of volumes
    :rtype: list
    """
    import numpy as np
    xg, wg = np.polynomial.legendre.leggauss(order)
    dt = 3 * (1 - xg ** 2) / 2 * wg
    s = (1 - xg ** 2) * np.sqrt(4 - xg ** 2) / 2
    V = [1.0, 2.0]
    for k in range(2, nmax + 1):
        V.append(float(np.sum(dt * V[k - 1] * s ** (k - 1))))
    return V[:nmax + 1]


def enclosure_residue(centre: complex = 0j, steps: int = 40000, invert: bool = True) -> float:
    """
    Im ∮ dz/z / 2 around a loop, by chords: the loop is a unit square centred at ``centre``, and (``invert``) its image under the inversion z → 1/z̄.
    Inside the loop (it encloses 0) the value is π; outside (it does not) it is 0. This is the inside/outside definition of the circle's complement made computable.

    :param centre: centre of the square before inversion (the loop encloses 0 iff the image does)
    :type centre: complex
    :param steps: segments on the whole square
    :type steps: int
    :param invert: apply z → 1/z̄ to every sample point
    :type invert: bool
    :returns: Im∮dz/z / 2
    :rtype: float
    """
    corners = [1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j, 1 + 1j]
    per = steps // 4; total = 0j
    T = (lambda z: 1 / z.conjugate()) if invert else (lambda z: z)
    for a, b in zip(corners[:-1], corners[1:]):
        for k in range(per):
            z0 = T(centre + a + (b - a) * k / per); z1 = T(centre + a + (b - a) * (k + 1) / per)
            total += (z1 - z0) / ((z0 + z1) / 2)
    return total.imag / 2


def residue_inversion(steps: int = 40000) -> float:
    """
    π from the inversion image of a square: Im ∮ dz/z over {1/z̄ : z on the square |Re z|, |Im z| = 1}. The image curve is four circular arcs through the origin's
    neighbourhood, not a circle, and it encloses 0, so the winding is 1. :func:`enclosure_residue` with centre 3 (the loop outside 0) returns 0.

    :param steps: segments
    :type steps: int
    :returns: π as a float
    :rtype: float
    """
    return enclosure_residue(0j, steps, True)


def hopf_fibre_period(h: float = 1e-4) -> float:
    """
    π from the Hopf fibre. The fibre through a point (z₁, z₂) of S³ is its orbit under the U(1) flow d(z₁, z₂)/dφ = i (z₁, z₂), written as four real coordinates and
    integrated by RK4. The Hopf image (2 Re z₁z̄₂, 2 Im z₁z̄₂, |z₁|² − |z₂|²) is constant along it, and the orbit first returns to its start at φ = 2·(the half-turn): π is
    half that return time. Emergent: the circle is the orbit of the generator, no radius or angle is given.

    :param h: RK4 step in φ
    :type h: float
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    x0 = np.array([0.5, -0.3, 0.7, 0.2]); x0 = x0 / np.linalg.norm(x0)

    def f(x): return np.array([-x[1], x[0], -x[3], x[2]])        # multiplication by i on (x₀+ix₁, x₂+ix₃)
    x = x0.copy(); phi = 0.0; best = None
    while phi < 7.0:
        k1 = f(x); k2 = f(x + h / 2 * k1); k3 = f(x + h / 2 * k2); k4 = f(x + h * k3)
        xn = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); phin = phi + h
        if phin > 1.0:
            d0 = float(np.dot(x - x0, f(x0))); d1 = float(np.dot(xn - x0, f(x0)))       # the return is where the displacement ⟂ the velocity crosses 0 going back
            if d0 < 0 <= d1 or d0 > 0 >= d1:
                if np.linalg.norm(x - x0) < 0.05:
                    return (phi + h * abs(d0) / (abs(d0) + abs(d1))) / 2
        x, phi = xn, phin
    raise RuntimeError("fibre did not close")


def sign_half_turn() -> float:
    """
    π from the Sign operation of ADD:SCALE:SIGN. Sign is multiplication by −1, the half-turn; Add is angle addition, e^{iα}e^{iβ} = e^{i(α+β)}. The half-turn is the first
    θ > 0 at which the exponential series Σ (iθ)^k/k! returns to −1, i.e. the first zero of its imaginary part (the sine series); π is that θ. Emergent: no circle, only the series.

    :returns: π as a float
    :rtype: float
    """
    def im_exp(t):
        term = 1.0; tot = 0.0
        for k in range(1, 60):
            term *= t / k
            if k % 4 == 1: tot += term
            elif k % 4 == 3: tot -= term
        return tot
    lo, hi = 2.0, 4.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if im_exp(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def field_axis_period(seed: int = 11) -> float:
    """
    π from a random axis of the sedenion field: u is a unit vector of the 15 imaginary directions (a random point of S¹⁴), u² = −1, and exp(θu) first returns to −1 at θ = π.
    Any seed gives the same π: every point of the field of axes carries the same circle.

    :param seed: seed of the random axis
    :type seed: int
    :returns: π as a float
    :rtype: float
    """
    import numpy as np
    c = np.random.default_rng(seed).normal(size=15); u = np.zeros(16); u[1:] = c / np.linalg.norm(c)
    return _cd_exp_period(u)


def ball_slices_sphere(order: int = 40) -> float:
    """
    π from the 3-ball built by slicing: V₃ = 4π/3, so π = 3V₃/4, with V₃ = ∫₋₁¹ V₂(1 − t²) dt from the slices (discs of radius √(1 − t²)) and V₂ from :func:`ball_slices`.
    CONSTRUCTED: the ball is the constraint.

    :param order: Gauss–Legendre points
    :type order: int
    :returns: π as a float
    :rtype: float
    """
    return 3 * ball_volumes(3, order)[3] / 4


def ball_slices_even(n: int = 10, order: int = 60) -> float:
    """
    π from the 2m-ball built by slicing: V₂ₘ = π^m/m!, so π = (m! V₂ₘ)^{1/m}. The volumes come from the slice recurrence (:func:`ball_volumes`); the hypersphere's volume curve
    Vₙ rises to n = 5 and falls (balls of different sizes, one per dimension). CONSTRUCTED.

    :param n: even dimension
    :type n: int
    :param order: Gauss–Legendre points
    :type order: int
    :returns: π as a float
    :rtype: float
    """
    m = n // 2
    return (math.factorial(m) * ball_volumes(n, order)[n]) ** (1.0 / m)


# routes that do not exist, with the reason recorded (failures stay recorded, Prime Directive #2)
NON_ROUTES: Dict[str, str] = {
    "euclidean_horizon_period": "π from requiring a smooth Euclidean horizon needs the period 8πM, which is fixed by the Hawking temperature 1/(8πM); the smoothness condition is "
                                "'the angle τ/4M has period 2π', so 2π is the input. A named quantity (the period) cannot enter without π: no route (Prime Directive #5).",
    "apollonian_area": "The gasket's circles fill the disc up to a set of zero area, so Σ rᵢ² = R² and π cancels from the area identity. Any π would have to come from "
                       "the area of a disc, which is the quantity being measured: circular. See circle_atlas.apollonian_area_identity (computed).",
    "bao_ring": "The BAO ring's radius is the sound horizon r_s (CAMB: r_drag 147.06 Mpc; the peak of r²ξ at 150.5 Mpc). π would come from Δk·r_s = 2π, the Fourier property of a "
                "spherical shell (the kernel sin kr), which holds by the definition of the shell: circular. No route. A π from the wiggle spacing of a CAMB P(k) would be a consistency "
                "measurement, not a derivation.",
    "retraction": "z → z/|z| is the TO operator of the atlas (the pathway into fixed-point space), not a circle viewport; it holds no number of its own.",
}


ROUTES: Dict[str, Dict[str, Any]] = {
    "cos_zero":           dict(fn=cos_zero, name="First zero of the cosine power series (π/2)", circle_in="none", tier="ESTABLISHED",
                               needs="the power series of cos, nothing geometric. THE EMERGENT π: it defines the circle's period before any circle is drawn."),
    "oscillator_period":  dict(fn=oscillator_period, name="Closing time of x'' = −x (Hamiltonian / Lagrangian orbit)", circle_in="orbit", tier="ESTABLISHED",
                               needs="a flow; the circle is the orbit it closes on, with no radius given"),
    "archimedes":         dict(fn=archimedes, name="Archimedes: inscribed polygon, sides doubled", circle_in="constructed", tier="ESTABLISHED",
                               needs="a circle drawn first, then polygons inside it"),
    "gregory_leibniz":    dict(fn=gregory_leibniz, name="Gregory–Leibniz: arctan(1) series", circle_in="none", tier="ESTABLISHED", needs="the arctangent power series"),
    "machin":             dict(fn=machin, name="Machin: 4 arctan(1/5) − arctan(1/239)", circle_in="none", tier="ESTABLISHED", needs="the arctangent power series"),
    "madhava":            dict(fn=madhava, name="Madhava: √12 Σ (−1/3)^k/(2k+1)", circle_in="none", tier="ESTABLISHED", needs="the arctangent series at 1/√3"),
    "wallis":             dict(fn=wallis, name="Wallis product", circle_in="none", tier="ESTABLISHED", needs="products of rationals"),
    "viete":              dict(fn=viete, name="Viète: nested square roots", circle_in="constructed", tier="ESTABLISHED", needs="half-angle cosines (polygons) behind the radicals"),
    "basel":              dict(fn=basel, name="Basel: ζ(2) = π²/6", circle_in="dual", tier="ESTABLISHED", needs="the integers as the dual of U(1); sin zeros at the integers"),
    "euler_product":      dict(fn=euler_product, name="Basel through the Euler product over primes (Telperion)", circle_in="dual", tier="ESTABLISHED", needs="primes; the value comes with ζ(2)"),
    "coprime_probability": dict(fn=coprime_probability, name="Probability that two integers are coprime = 6/π²", circle_in="dual", tier="ESTABLISHED", needs="integers only, via ζ(2)"),
    "gaussian_integral":  dict(fn=gaussian_integral, name="(∫e^{−x²}dx)² = π", circle_in="none", tier="ESTABLISHED", needs="a real integral of exp; the usual proof uses polar coordinates, the number does not"),
    "gamma_half":         dict(fn=gamma_half, name="Γ(½)² = π", circle_in="library", tier="ESTABLISHED", needs="the Gamma function"),
    "stirling_ratio":     dict(fn=stirling_ratio, name="Stirling: n! ≈ √(2πn)(n/e)ⁿ", circle_in="none", tier="ESTABLISHED", needs="factorials (the constant comes from Wallis)"),
    "gauss_legendre":     dict(fn=gauss_legendre, name="Gauss–Legendre arithmetic–geometric mean", circle_in="none", tier="ESTABLISHED", needs="square roots and means; the elliptic integral K behind it"),
    "ramanujan":          dict(fn=ramanujan_1_over_pi, name="Ramanujan's 1/π series (modular forms)", circle_in="none", tier="ESTABLISHED", needs="factorials; singular moduli of modular forms behind it"),
    "chudnovsky":         dict(fn=chudnovsky, name="Chudnovsky series (14 digits per term)", circle_in="none", tier="ESTABLISHED", needs="factorials and √10005"),
    "bbp":                dict(fn=bbp_digit_sum, name="Bailey–Borwein–Plouffe (hexadecimal digits)", circle_in="none", tier="ESTABLISHED", needs="rationals"),
    "grid_circle_area":   dict(fn=grid_circle_area, name="Area of the unit disc by counting a grid", circle_in="constructed", tier="ESTABLISHED", needs="the circle as the counting test"),
    "residue_square":     dict(fn=residue_square, name="Cauchy residue: ∮dz/z around a SQUARE", circle_in="path", tier="ESTABLISHED", needs="a closed loop of any shape around 0; no circle"),
    "cardioid_area":      dict(fn=cardioid_area, name="Area of the main cardioid c(μ) = μ/2 − μ²/4 = 3π/8", circle_in="constructed", tier="ESTABLISHED", needs="the unit circle of multipliers, sampled; the cardioid is its image"),
    "smith_arc_length":   dict(fn=smith_arc_length, name="Smith chart: arc length of Γ(iy), the line becomes the circle", circle_in="path", tier="ESTABLISHED", needs="a Möbius map of a straight line; the circle appears as its image"),
    "jacobi_conjugate_point": dict(fn=jacobi_conjugate_point, name="Lagrangian: first conjugate point of L = ½ẋ² − ½x² at T = π", circle_in="orbit", tier="ESTABLISHED", needs="the action's second variation; no circle, no angle"),
    "sedenion_exp_period": dict(fn=sedenion_exp_period, name="exp(θ·e₁₅) in the sedenion, first return to −1", circle_in="none", tier="ESTABLISHED", needs="the Cayley–Dickson product and the exponential series; a circle in every imaginary direction"),
    "ring_eigenvalue":    dict(fn=ring_eigenvalue, name="Lowest eigenvalue of the periodic second difference on a ring", circle_in="constructed", tier="ESTABLISHED", needs="periodic boundary conditions (the ring), no angle"),
    "ball3_lattice":      dict(fn=ball3_lattice, name="Volume of the unit 3-ball by lattice count: π = 3V₃/4", circle_in="constructed", tier="ESTABLISHED", needs="the ball as the counting test; the sphere's own volume"),
    "heegner_163":        dict(fn=heegner_163, name="π = ln(640320³ + 744)/√163 (Heegner number, modular j-invariant)", circle_in="none", tier="ESTABLISHED", needs="an integer that is a singular modulus of an elliptic curve with complex multiplication; log and sqrt"),
    "u1_normalisation":   dict(fn=u1_normalisation, name="(2/π)·π = 2 (the project's U(1) normalisation)", circle_in="identity", tier="OPEN", needs="nothing: an identity for any value of π, not a derivation"),

    # ── added 2026-11-28 (version 0.2) ──
    "stefan_boltzmann":   dict(fn=stefan_boltzmann, name="Planck integral ∫x³/(eˣ−1)dx = π⁴/15 (Γ(4)ζ(4)); π = (15 I)^¼", circle_in="none", tier="ESTABLISHED", needs="a real integral of exp and a rational; PiFromAbove §5, all three faces"),
    "zeta_even_bernoulli": dict(fn=zeta_even_bernoulli, name="ζ(2n) = (−1)ⁿ⁺¹(2π)²ⁿB₂ₙ/(2(2n)!), n = 10: exact B₂ₙ against the direct sum", circle_in="dual", tier="ESTABLISHED", needs="Bernoulli numbers (exact fractions) and the integers; two independent computations meet"),
    "gauss_circle_divisors": dict(fn=gauss_circle_divisors, name="Lattice points of the disc x²+y² ≤ M by the Jacobi divisor sum (the Gregory–Leibniz series in another guise)", circle_in="constructed", tier="ESTABLISHED", needs="the disc as the counting test; the counting itself uses divisors only"),
    "jacobi_four_squares": dict(fn=jacobi_four_squares, name="Lattice points of the 4-ball by r₄(n) = 8Σ_{d|n,4∤d} d, volume π²/2·M²", circle_in="constructed", tier="ESTABLISHED", needs="the 4-ball as the counting test; the counting itself uses divisors only"),
    "zero_density":       dict(fn=zero_density, name="MEASURED: the scale c of the Riemann–von Mangoldt zero count, from the actual zeros; π = c/2", circle_in="none", tier="ESTABLISHED", needs="the zeros; the form of the counting law is ASSUMED (one scale solved from data: a measurement, not a derivation)", measured=True),
    "zero_divisor_circle": dict(fn=zero_divisor_circle, name="exp(θa) in the sedenion for a = (e₁+e₁₀)/√2, a zero divisor: first return to −1", circle_in="none", tier="ESTABLISHED", needs="the Cayley–Dickson product and the exponential series; a² = −1 even though the algebra is not normed"),
    "straight_line_sweep": dict(fn=straight_line_sweep, name="Flat-space light ray: u'' + u = 0 sweeps exactly π from infinity to infinity", circle_in="orbit", tier="ESTABLISHED", needs="the ray equation u'' + u = 0 in u = 1/r; equivalent to x'' = −x (oscillator_period) with the physical reading of the angle"),
    "schwarzschild_sweep_limit": dict(fn=schwarzschild_sweep_limit, name="Schwarzschild ray u'' + u = 3u²: the sweep angle as b → ∞ (Richardson), the photon sphere's own equation", circle_in="path", tier="ESTABLISHED", needs="the null-geodesic equation and RK4; no closed orbit is used; the sweep diverges at b = 3√3 M"),
    "ball_slices":        dict(fn=ball_slices, name="Balls from slices: Vₙ = ∫Vₙ₋₁(1−t²)^((n−1)/2)dt from V₀ = 1; V₂ = π", circle_in="constructed", tier="ESTABLISHED", needs="the ball |x| ≤ 1 as the constraint; V₄ = V₂²/2 is an internal check"),
    "residue_inversion":  dict(fn=residue_inversion, name="Inside/outside: Im∮dz/z over the inversion image of a square = π (outside the loop: 0)", circle_in="path", tier="ESTABLISHED", needs="inversion z → 1/z̄ and a loop that encloses 0; the winding number is the inside/outside test"),
    "hopf_fibre_period":  dict(fn=hopf_fibre_period, name="Hopf fibre: first return of the U(1) orbit through a point of S³ (the Hopf image is constant along it)", circle_in="orbit", tier="ESTABLISHED", needs="the generator of the fibre flow, RK4; no radius or angle given"),
    "sign_half_turn":     dict(fn=sign_half_turn, name="ADD:SCALE:SIGN: the Sign half-turn, first return of Σ(iθ)^k/k! to −1", circle_in="none", tier="ESTABLISHED", needs="the exponential series of iθ; the first zero of its imaginary part"),
    "field_axis_period":  dict(fn=field_axis_period, name="exp(θu) for a random unit imaginary u in the sedenion (a point of S¹⁴): first return to −1", circle_in="none", tier="ESTABLISHED", needs="the Cayley–Dickson product and the exponential series; any axis of the field gives the same circle"),
    "ball_slices_sphere": dict(fn=ball_slices_sphere, name="S²/B³ by slices: V₃ = 4π/3 from the discs cut from the ball", circle_in="constructed", tier="ESTABLISHED", needs="the ball as the constraint; slices of a ball are balls one dimension lower"),
    "ball_slices_even":   dict(fn=ball_slices_even, name="B¹⁰ by slices: V₁₀ = π⁵/5!, π = (5! V₁₀)^{1/5} (the hypersphere's volume curve)", circle_in="constructed", tier="ESTABLISHED", needs="the ball as the constraint; the recurrence over dimensions"),
}


# kind: Cody's two kinds of π (2026-11-28). CONSTRUCTED = a radius, circumference, polygon or ball is in the route's inputs (a circle was built first, e.g. from squares).
# EMERGENT = π arrives as a period, zero, exponent or integral with no circle drawn. Mechanical, from circle_in; constructed routes are kept and labelled, not discarded.
KIND = {"none": "emergent", "orbit": "emergent", "path": "emergent", "dual": "emergent", "constructed": "constructed", "library": "library", "identity": "identity"}

# face: PiFromAbove §5 sorts derivations by face (F Fermat, R Riemann, N Noether). Only routes named in that section carry a face; the paper's assignment is
# interpretation, recorded here as the paper states it, not computed. None = not assigned in the paper.
FACE = {"archimedes": "F", "gregory_leibniz": "F", "wallis": "F", "zeta_even_bernoulli": "R", "coprime_probability": "R", "cos_zero": "N", "gaussian_integral": "N",
        "stefan_boltzmann": "RFN"}


def derive(name: str, **kw) -> Dict[str, Any]:
    """
    Run one route and report value, error against ``math.pi`` and the circle classification.

    :param name: a key of ``ROUTES``
    :type name: str
    :param kw: parameters passed to the route
    :returns: dict with value, error, circle_in, needs, tier
    :rtype: dict
    """
    r = ROUTES[name]
    v = r["fn"](**kw)
    if isinstance(v, str):
        err = abs(Decimal(v) - Decimal("3.14159265358979323846264338327950288419716939937510582097494459"[:len(v)]))
        err = float(err)
    else:
        err = _err(v) if v == v else float("nan")
    return {"id": name, "name": r["name"], "value": v, "error": err, "circle_in": r["circle_in"], "kind": KIND[r["circle_in"]], "face": FACE.get(name),
            "measured": bool(r.get("measured", False)), "needs": r["needs"], "tier": r["tier"]}


def all_routes() -> List[Dict[str, Any]]:
    """
    Run every route with its default parameters.

    :returns: one result dict per route, in registry order
    :rtype: list
    """
    return [derive(k) for k in ROUTES]


def circle_audit() -> Dict[str, Any]:
    """
    Group the routes by what of the circle their inputs already contain.

    :returns: dict of circle_in label -> list of route ids
    :rtype: dict
    """
    out: Dict[str, List[str]] = {}
    for k, r in ROUTES.items():
        out.setdefault(r["circle_in"], []).append(k)
    return out


def kind_audit() -> Dict[str, List[str]]:
    """
    Group the routes by kind: emergent (no circle drawn), constructed (a circle, polygon or ball built first), library, identity.

    :returns: dict of kind -> route ids
    :rtype: dict
    """
    out: Dict[str, List[str]] = {}
    for k, r in ROUTES.items():
        out.setdefault(KIND[r["circle_in"]], []).append(k)
    return out


def emergent_pi() -> Dict[str, Any]:
    """
    The emergent π (cos_zero) with its disclosure: what it was computed from.

    :returns: dict with value, error and the inputs statement
    :rtype: dict
    """
    d = derive("cos_zero")
    d["inputs"] = "the power series cos x = Σ (−1)^k x^{2k}/(2k)! and bisection; no diameter, circumference, angle or polygon"
    return d


def verify() -> Dict[str, Any]:
    """
    Self-checks: every route that claims a value lands within its stated tolerance; the identity route is flagged.

    :returns: dict of check name -> measured value or bool
    :rtype: dict
    """
    tol = {"cos_zero": 1e-13, "oscillator_period": 1e-6, "archimedes": 1e-9, "gregory_leibniz": 1e-5, "machin": 1e-13, "madhava": 1e-13,
           "wallis": 1e-5, "viete": 1e-12, "basel": 1e-6, "euler_product": 1e-6, "coprime_probability": 5e-3, "gaussian_integral": 1e-9,
           "gamma_half": 1e-12, "stirling_ratio": 1e-8, "gauss_legendre": 1e-12, "ramanujan": 1e-12, "bbp": 1e-12,
           "grid_circle_area": 1e-3, "residue_square": 1e-3, "cardioid_area": 1e-6,
           "smith_arc_length": 1e-4, "jacobi_conjugate_point": 1e-3, "sedenion_exp_period": 1e-12, "ring_eigenvalue": 1e-5,
           "ball3_lattice": 1e-3, "heegner_163": 1e-15,
           "stefan_boltzmann": 1e-12, "zeta_even_bernoulli": 1e-14, "gauss_circle_divisors": 1e-3, "jacobi_four_squares": 1e-5, "zero_density": 1e-4, "zero_divisor_circle": 1e-12,
           "straight_line_sweep": 1e-9, "schwarzschild_sweep_limit": 1e-8, "ball_slices": 1e-12, "residue_inversion": 1e-6,
           "hopf_fibre_period": 1e-9, "sign_half_turn": 1e-13, "field_axis_period": 1e-12, "ball_slices_sphere": 1e-12, "ball_slices_even": 1e-10}
    out: Dict[str, Any] = {}
    for k, t in tol.items():
        out[f"{k}: error ≤ {t:g}"] = derive(k)["error"] <= t
    chud = derive("chudnovsky")
    out["chudnovsky: 60 digits"] = chud["error"] < 1e-55
    out["heegner_163: 30 digits at 60-digit precision"] = float(heegner_error(60)) < 1e-30
    out["u1_normalisation is an identity (value nan)"] = math.isnan(ROUTES["u1_normalisation"]["fn"]())
    return out
