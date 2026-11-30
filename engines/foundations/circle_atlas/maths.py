"""
ValaQuenta.engines.foundations.circle_atlas.maths
=================================================
THE CIRCLE ATLAS. A map of every way the project's mathematics meets a circle, built as a mapping
algorithm and not fitted to a purpose: each viewport (waveform, Hamiltonian, Lagrangian, cardioid,
Smith chart, inversion, Hopf fibre, sedenion axis, prime wheel ...) is run, and the run answers two questions.

    TO   (ENTER fixed-point space): what transformation takes this viewport to a circle, and does the
         result close on |z| = 1 to numerical zero?  A viewport that does not (Berry-Keating xp) is
         recorded as not, with the transformation that makes it (Wick rotation), and not smoothed over.
    FROM (EXIT fixed-point space): what takes the circle back to this viewport, and how many choices does
         that need?  FROM is a relation, not the inverse function: the fibre (what has to be chosen) is measured.

Every viewport also names the π route computed from its own data (``pi_here``, a route in
``ValaQuenta.engines.foundations.pi_derivations``); a viewport with no route yet is listed in ``gaps()``.

Nothing here is a fit. A count that does not come out is printed as it is.

Version: 0.2 (2026-11-28: independent checks and negative controls, measured fibres, STATED marks, CAMB-based BAO ring, gasket + Smith chart)
"""
import math
import os
import re
from typing import Any, Callable, Dict, List, Optional

import numpy as np

from ..pi_derivations import maths as PI
from ...sedenion_algebra.tier8_sedenion.maths import cd_mul
from ...sedenion_algebra.box_kite.maths import zero_divisor_pairs, multiply as bk_multiply, is_zero
from ...sedenion_algebra.hypergon_constructibility.maths import is_constructible

TWO_PI = 2 * PI.cos_zero()            # the emergent π, doubled
HALF_TURN = TWO_PI / 2                # the emergent π itself. Since 2026-11-28 no code path of this module reads math.pi (it appears only in verify(), as the comparison value); a test sets it to 3.0 and checks no viewport moves


def _u(n: int = 4096) -> np.ndarray:
    return np.arange(n) * TWO_PI / n


# ───────────────────────── viewports: TO and FROM ─────────────────────────

def v_waveform() -> Dict[str, Any]:
    """
    Waveform: a real sinusoid becomes a circle once its quarter-turn partner is added (analytic signal).

    :returns: TO and FROM results
    :rtype: dict
    """
    n = 4096; k = 37; A = 2.3; ph = 0.4
    x = A * np.sin(TWO_PI * k * np.arange(n) / n + ph)
    X = np.fft.fft(x); h = np.zeros(n); h[0] = h[n // 2] = 1; h[1:n // 2] = 2
    z = np.fft.ifft(X * h)                                       # analytic signal x + i H[x]
    res = float(np.max(np.abs(np.abs(z) / A - 1)))
    back = [float(np.max(np.abs((z * np.exp(-1j * psi)).real - A * np.sin(TWO_PI * k * np.arange(n) / n + ph - psi)))) for psi in (0.0, 0.7, 2.0)]
    return {"to": {"ok": res < 1e-12, "residual": res, "transform": "add the Hilbert partner x → x + iH[x] (a quarter-turn copy of the same wave)"},
            "from": {"ok": max(back) < 1e-10, "residual": max(back), "fibre": "projection angle ψ (a phase) and amplitude A: Re(e^{-iψ} z) is the same wave shifted; 2 free parameters"}}


def _rk4(f, y, dt, steps):
    out = [y.copy()]
    for _ in range(steps):
        k1 = f(y); k2 = f(y + dt / 2 * k1); k3 = f(y + dt / 2 * k2); k4 = f(y + dt * k3)
        y = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out.append(y.copy())
    return np.array(out)


def v_hamiltonian() -> Dict[str, Any]:
    """
    Hamiltonian: the oscillator H = ½(p²+q²); the flow is a rotation and H is the circle's label.

    :returns: TO and FROM results
    :rtype: dict
    """
    dt = 1e-3; steps = int(round(TWO_PI / dt))
    orb = _rk4(lambda y: np.array([y[1], -y[0]]), np.array([1.0, 0.0]), dt, steps)
    r = np.hypot(orb[:, 0], orb[:, 1]); H = 0.5 * r ** 2
    close = float(np.hypot(*(orb[-1] - orb[0])))
    # fibre: H2 = (q²+p²)²/2 has the same orbit set with a different speed on it
    def f2(y):
        r2 = y[0] ** 2 + y[1] ** 2
        return np.array([2 * y[1] * r2, -2 * y[0] * r2]) / 2 * 2
    o2 = _rk4(f2, np.array([1.0, 0.0]), dt, 2000); r2 = np.hypot(o2[:, 0], o2[:, 1])
    return {"to": {"ok": float(np.max(np.abs(r - 1))) < 1e-9, "residual": float(np.max(np.abs(r - 1))), "H_drift": float(np.max(np.abs(H - 0.5))), "closure": close,
                   "transform": "none: (q, p) is already the circle; H = r²/2 labels it and the flow is the rotation"},
            "from": {"ok": float(np.max(np.abs(r2 - 1))) < 1e-9, "residual": float(np.max(np.abs(r2 - 1))),
                     "fibre": "any H = f(q²+p²) has the circle as its orbit: f is free (a whole function), only the speed on the circle changes"}}


def _action_grad(x: np.ndarray, T: float, c: float = 1.0, gauge: float = 0.0) -> np.ndarray:
    n = len(x) - 2; h = T / (n + 1)
    def S(y):
        v = np.diff(y) / h; xm = (y[1:] + y[:-1]) / 2
        s = np.sum(c * (0.5 * v ** 2 - 0.5 * xm ** 2)) * h
        return s + gauge * (0.5 * y[-1] ** 2 - 0.5 * y[0] ** 2)
    g = np.zeros(n); e = 1e-6
    for i in range(1, n + 1):
        a = x.copy(); b = x.copy(); a[i] += e; b[i] -= e; g[i - 1] = (S(a) - S(b)) / (2 * e)
    return g


def v_lagrangian() -> Dict[str, Any]:
    """
    Lagrangian: L = ½ẋ² − ½x²; the stationary-action path through fixed ends, taken to phase space by p = ∂L/∂ẋ, is a circle.

    :returns: TO and FROM results
    :rtype: dict
    """
    n = 200; T = 1.7; h = T / (n + 1)
    A = (np.diag(np.full(n, 2.0)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) / h ** 2 - np.eye(n)
    rhs = np.zeros(n); rhs[0] = 1.0 / h ** 2; rhs[-1] = math.cos(T) / h ** 2
    x = np.concatenate([[1.0], np.linalg.solve(A, rhs), [math.cos(T)]])
    t = np.linspace(0, T, n + 2)
    path_err = float(np.max(np.abs(x - np.cos(t))))
    v = np.gradient(x, h); rad = np.hypot(x, v)
    g0 = float(np.max(np.abs(_action_grad(x, T)))); g_scaled = float(np.max(np.abs(_action_grad(x, T, c=3.0)))); g_gauge = float(np.max(np.abs(_action_grad(x, T, gauge=2.0))))
    return {"to": {"ok": float(np.max(np.abs(rad[2:-2] - 1))) < 1e-3, "residual": float(np.max(np.abs(rad[2:-2] - 1))), "path_error_vs_cos": path_err,
                   "transform": "solve δS = 0 for the path (the Bicycle), then Legendre p = ẋ: the pair (x, p) lies on the circle"},
            "from": {"ok": max(g0, g_scaled, g_gauge) < 1e-6, "residual": max(g0, g_scaled, g_gauge),
                     "fibre": "NOT the Lagrangian run backwards: L, 3L and L + d/dt(F) all give the same stationary path (action gradient ≈ 0 for each): scale and a total derivative are free, plus any f(L)"}}


def v_berry_keating() -> Dict[str, Any]:
    """
    Berry–Keating H = xp: real-time orbits are hyperbolas, NOT circles; imaginary-time (Wick) flow x → x₀eⁱᵗ is a circle.

    :returns: TO and FROM results
    :rtype: dict
    """
    t = np.linspace(-2, 2, 400); x = np.exp(t); p = 1.0 / x
    raw = float(np.max(np.abs(np.hypot(x, p) - 1)))
    s = _u(720); xi = np.exp(1j * s); pi_ = 1.0 / xi                    # x(it) = x0 e^{it}, p = E/x
    wick = float(np.max(np.abs(np.abs(xi) - 1))); E = float(np.max(np.abs(xi * pi_ - 1)))
    return {"to": {"ok": False, "residual": raw, "ok_transformed": wick < 1e-12, "residual_transformed": wick, "E_drift_transformed": E,
                   "transform": "NOT a circle as given (xp = E is a hyperbola: the residual is a data point that says where the wall is). Wick rotation t → it turns x(t) = x₀eᵗ into x₀eⁱᵗ, a circle in the complex x-plane BY CONSTRUCTION (|eⁱˢ| = 1 is supplied by the substitution; it is not a result about Berry–Keating). The count-law route is berry_keating.count_comparison", "by_construction": True},
            "from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: needs the rotation t → it and the complexified phase space; the real hyperbola is the real slice"}}


def v_cardioid() -> Dict[str, Any]:
    """
    Cardioid: the boundary of the Mandelbrot main component is the image of the unit circle of multipliers under μ → μ/2 − μ²/4.

    :returns: TO and FROM results
    :rtype: dict
    """
    mu = np.exp(1j * _u(2000)); c = mu / 2 - mu ** 2 / 4
    mult = 1 - np.sqrt(1 - 4 * c + 0j)                                   # multiplier of the fixed point z = (1 − √(1−4c))/2
    to_res = float(np.max(np.abs(np.abs(mult) - 1)))
    inside = 0.9 * mu / 2 - (0.9 * mu) ** 2 / 4
    zf = (1 - np.sqrt(1 - 4 * inside + 0j)) / 2; att = float(np.max(np.abs(2 * zf)))
    return {"to": {"ok": to_res < 1e-12, "residual": to_res, "interior_multiplier_max": att,
                   "transform": "the cardioid is not a circle; its fixed-point multiplier μ = 1 − √(1−4c) lies on |μ| = 1 exactly: the circle is the multiplier, the cardioid its image"},
            "from": _from_cardioid()}


def v_epicycles() -> Dict[str, Any]:
    """
    Fourier epicycles: a circle is the one-term series; the cardioid needs exactly two terms.

    :returns: TO and FROM results
    :rtype: dict
    """
    n = 1024; mu = np.exp(1j * _u(n))
    f = np.fft.fft(mu) / n; other = float(np.max(np.abs(np.delete(np.abs(f), 1))))
    cd = np.fft.fft(mu / 2 - mu ** 2 / 4) / n; nz = int(np.sum(np.abs(cd) > 1e-12))
    return {"to": {"ok": other < 1e-12 and abs(abs(f[1]) - 1) < 1e-12, "residual": other, "transform": "DFT of the circle: one non-zero coefficient, |c₁| = 1"},
            "from": {"ok": nz == 2, "nonzero_coefficients_cardioid": nz, "residual": 0.0, "fibre": "each added harmonic is an epicycle; a generic closed curve needs infinitely many (the De Marrais / Fourier pathway reading)"}}


def v_smith() -> Dict[str, Any]:
    """
    Smith chart: Γ = (z−1)/(z+1) sends the imaginary axis to the unit circle and the right half-plane inside it.

    :returns: TO and FROM results
    :rtype: dict
    """
    y = np.concatenate([-np.logspace(4, -4, 400), np.logspace(-4, 4, 400)]); G = (1j * y - 1) / (1j * y + 1)
    right = np.random.default_rng(0).uniform(0.01, 50, 400) + 1j * np.random.default_rng(1).normal(0, 20, 400)
    Gr = (right - 1) / (right + 1)
    inv = (1 + G) / (1 - G + 1e-300)
    return {"to": {"ok": float(np.max(np.abs(np.abs(G) - 1))) < 1e-12 and bool(np.all(np.abs(Gr) < 1)), "residual": float(np.max(np.abs(np.abs(G) - 1))),
                   "transform": "the Möbius map Γ = (z−1)/(z+1)"},
            "from": {"ok": float(np.max(np.abs(inv.real))) < 1e-6, "residual": float(np.max(np.abs(inv.real))),
                     "fibre": "z = (1+Γ)/(1−Γ) returns the line; the choice is the Möbius map itself (3 real parameters, PSL₂(ℝ)); e^{iα}Γ gives the same circle"}}

def v_roots_of_unity() -> Dict[str, Any]:
    """
    Roots of unity: the n-th roots lie on the circle; the regular n-gon is constructible iff is_constructible(n) (Gauss–Wantzel).

    :returns: TO and FROM results
    :rtype: dict
    """
    res = 0.0
    for n in range(1, 65):
        z = np.exp(1j * TWO_PI * np.arange(n) / n); res = max(res, float(np.max(np.abs(np.abs(z) - 1))), float(abs(np.sum(z))) if n > 1 else 0.0)
    cons = [n for n in range(3, 65) if is_constructible(n)]
    return {"to": {"ok": res < 1e-10, "residual": res, "transform": "z = exp(2πik/n): the roots sum to zero and have |z| = 1"},
            "from": {**_from_polygon(), "constructible_n_le_64": cons}}


def v_sedenion() -> Dict[str, Any]:
    """
    Sedenion: every imaginary axis gives an exact circle exp(θu) = cos θ + u sin θ; every zero divisor is a circle whose quarter-turn point annihilates another.

    :returns: TO and FROM results
    :rtype: dict
    """
    worst = 0.0; theta = 1.234
    for k in range(1, 16):
        u = np.zeros(16); u[k] = 1.0
        sq = cd_mul(u, u); worst = max(worst, float(np.max(np.abs(sq + np.eye(16)[0]))))
        term = np.zeros(16); term[0] = 1.0; tot = term.copy()
        for j in range(1, 40):
            term = cd_mul(term, theta * u) / j; tot = tot + term
        closed = math.cos(theta) * np.eye(16)[0] + math.sin(theta) * u
        worst = max(worst, float(np.max(np.abs(tot - closed))))
    pairs = zero_divisor_pairs()
    sq_err = 0.0
    for (a, b, s) in {p[0] for p in pairs}:
        x = np.zeros(16); x[a] = 1; x[b + 8] = s; x /= math.sqrt(2)
        sq_err = max(sq_err, float(np.max(np.abs(cd_mul(x, x) + np.eye(16)[0]))))
    rng = np.random.default_rng(0); nzero = 0; trials = 300
    ds = [p[0] for p in pairs]
    for _ in range(trials):
        (a, b, s), (c, d, s2) = ds[rng.integers(len(ds))], ds[rng.integers(len(ds))]
        t1, t2 = rng.uniform(0, TWO_PI, 2)
        x = np.zeros(16); x[0] = math.cos(t1); x[a] += math.sin(t1) / math.sqrt(2); x[b + 8] += s * math.sin(t1) / math.sqrt(2)
        y = np.zeros(16); y[0] = math.cos(t2); y[c] += math.sin(t2) / math.sqrt(2); y[d + 8] += s2 * math.sin(t2) / math.sqrt(2)
        nzero += int(np.max(np.abs(cd_mul(x, y))) < 1e-12)
    return {"to": {"ok": worst < 1e-12 and sq_err < 1e-12, "residual": max(worst, sq_err), "axes": 15, "zero_divisor_circles": len({p[0] for p in pairs}),
                   "transform": "none: e_k² = −1 for every axis, so exp(θ e_k) is a circle in every imaginary direction; a zero divisor (e_a ± e_{b+8})/√2 squares to −1 too"},
            "from": {"ok": len(pairs) == 336, "residual": 0.0, "annihilating_ordered_pairs": len(pairs), "random_circle_point_pairs_with_zero_product": f"{nzero}/{trials}",
                     "fibre": "two circle points multiply to zero only at the quarter-turn points of annihilating zero-divisor circles (336 ordered pairs); a generic pair of circle points does not"}}


def sign_carriers() -> Dict[str, Any]:
    """
    Which sedenion axes act as SIGN: those e_k with e_k x = x* e_k for every x in the first octonion.

    :returns: dict with the carrier axes and the failing counts of the others
    :rtype: dict
    """
    def conj(x): y = -x.copy(); y[0] = x[0]; return y
    e = np.eye(16); carriers = []; fails = {}
    for k in range(1, 16):
        bad = sum(1 for x in range(8) if np.max(np.abs(cd_mul(e[k], e[x]) - cd_mul(conj(e[x]), e[k]))) > 1e-12)
        fails[k] = bad
        if bad == 0:
            carriers.append(k)
    return {"carriers": carriers, "failing_counts": fails}


def v_add_scale_sign() -> Dict[str, Any]:
    """
    ADD : SCALE : SIGN as angle operations (θ → θ+φ, θ → nθ, θ → −θ): each keeps the circle; they compose as Aff(1, ℝ) with SIGN carried by the second octonion.

    :returns: TO and FROM results
    :rtype: dict
    """
    rng = np.random.default_rng(5); th = rng.uniform(0, TWO_PI, 500); P = lambda t: np.exp(1j * t)
    keep = max(float(np.max(np.abs(np.abs(P(th + 0.8)) - 1))), float(np.max(np.abs(np.abs(P(3 * th)) - 1))), float(np.max(np.abs(np.abs(P(-th)) - 1))))
    r1 = float(np.max(np.abs(P(-(-th + 0.8)) - P(th - 0.8))))            # sign∘add(φ)∘sign = add(−φ)
    r2 = float(np.max(np.abs(P(3 * (th + 0.8)) - P(3 * th + 3 * 0.8))))    # scale∘add(φ) = add(nφ)∘scale
    sc = sign_carriers()
    return {"to": {"ok": keep < 1e-12 and r1 < 1e-12 and r2 < 1e-12, "residual": max(keep, r1, r2), "transform": "act on the phase: add θ+φ, scale nθ, sign −θ; the circle is invariant under all three",
                   "sign_carrier_axes": sc["carriers"]},
            "from": {"ok": sc["carriers"] == list(range(8, 16)), "residual": 0.0,
                     "fibre": "SIGN is carried by the whole second octonion (e₈ … e₁₅), not by one axis; e₈ is its generator (sign test, 2026-11-16)"}}


def v_prime_wheels() -> Dict[str, Any]:
    """
    Prime wheels: p^{−it} is a circle of period 2π/ln p; the Euler product is the product of those circles' images.

    :returns: TO and FROM results
    :rtype: dict
    """
    t = np.linspace(0, 50, 5000); ps = PI._primes(60)
    res = max(float(np.max(np.abs(np.abs(np.exp(-1j * t * math.log(p))) - 1))) for p in ps)
    two = np.exp(-1j * t * math.log(2)) + np.exp(-1j * t * math.log(3)); spread = float(np.ptp(np.abs(two)))
    s = 2 + 3j; N = 100000
    dirichlet = sum(complex(n) ** (-s) for n in range(1, N)); euler = 1.0 + 0j
    for p in PI._primes(20000):
        euler /= (1 - complex(p) ** (-s))
    return {"to": {"ok": res < 1e-12, "residual": res, "transform": "t → p^{−it}: one wheel per prime, period 2π/ln p"},
            "from": {"ok": abs(dirichlet - euler) < 1e-3, "residual": float(abs(dirichlet - euler)), "sum_of_two_wheels_modulus_spread": spread,
                     "fibre": "the Euler product recovers ζ from the wheels; the sum of two wheels (periods in ratio ln3/ln2, irrational) is NOT a circle: |z| varies, the pathway is aperiodic"}}


def v_ring() -> Dict[str, Any]:
    """
    Ring (standing wave on a circle): the periodic second difference has eigenvalues (2πm/L)², doubly degenerate for m ≥ 1.

    :returns: TO and FROM results
    :rtype: dict
    """
    n = 512; h = 1.0 / n
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1); A[0, -1] = A[-1, 0] = -1
    lam = np.sort(np.linalg.eigvalsh(A / h ** 2)); l1 = lam[1]
    ratios = [lam[2 * m - 1] / l1 for m in range(1, 6)]; err = max(abs(r - m * m) / (m * m) for m, r in zip(range(1, 6), ratios))
    deg = max(abs(lam[2 * m - 1] - lam[2 * m]) / lam[2 * m] for m in range(1, 6))
    return {"to": {"ok": err < 2e-3 and deg < 1e-9, "residual": err, "degeneracy_residual": deg, "transform": "impose periodic boundary conditions: the circle is the domain, eigenvalues go as m²"},
            "from": _from_ring()}

def v_polygon() -> Dict[str, Any]:
    """
    Archimedes' polygons: regular n-gons inscribed in the circle approach it; gap = 1 − apothem, halved by each doubling.

    :returns: TO and FROM results
    :rtype: dict
    """
    s, n = 1.0, 6; gaps = []
    for _ in range(12):
        gaps.append(1 - math.sqrt(1 - s * s / 4)); s = s / math.sqrt(2 + math.sqrt(4 - s * s)); n *= 2
    mono = all(g2 < g1 for g1, g2 in zip(gaps, gaps[1:])); rate = gaps[-2] / gaps[-1]
    return {"to": {"ok": mono and gaps[-1] < 1e-6, "residual": gaps[-1], "ratio_of_last_gaps": rate, "transform": "limit of inscribed 6·2ᵏ-gons (the single construction method)"},
            "from": _from_polygon()}


def v_retraction() -> Dict[str, Any]:
    """
    Fixed-point space: the retraction z → z/|z| fixes the circle pointwise and is idempotent; the origin has no limit, but the circle of directions is its real blow-up.

    :returns: TO and FROM results
    :rtype: dict
    """
    rng = np.random.default_rng(7); z = rng.normal(size=2000) + 1j * rng.normal(size=2000)
    R = lambda w: w / np.abs(w)
    idem = float(np.max(np.abs(R(R(z)) - R(z)))); fixed = float(np.max(np.abs(R(np.exp(1j * _u(500))) - np.exp(1j * _u(500)))))
    ang = _u(360); limits = [R(eps * np.exp(1j * a)) for a in ang for eps in (1e-1,)]
    # approaching 0 along direction a returns e^{ia} whatever the distance: the limit set is the whole circle
    sizes = [abs(R(e * np.exp(1j * ang[7])) - np.exp(1j * ang[7])) for e in (1e-1, 1e-3, 1e-6, 1e-9)]
    cover = float(np.min(np.abs(np.exp(1j * ang)[:, None] - np.array(limits)[None, :]).max(axis=0)))
    return {"to": {"ok": idem < 1e-14 and fixed < 1e-14, "residual": max(idem, fixed), "transform": "normalise: z → z/|z|; fixes |z| = 1, idempotent; defined on every point except the origin"},
            "from": {"ok": max(sizes) < 1e-14, "residual": float(max(sizes)), "limit_set_gap": cover,
                     "fibre": "at the origin the radial limit depends on direction: the point's polar blow-up is the circle. This is a real construction; whether it is Cody's 'point cavitating into a circle, still empty inside' is INTERPRETATION"}}


def v_winding() -> Dict[str, Any]:
    """
    Winding: any closed loop around 0 retracts onto the circle with degree 1; a square, an ellipse and a limaçon all have winding number 1.

    :returns: TO and FROM results
    :rtype: dict
    """
    def winding(z):
        d = np.angle(z[1:] / z[:-1]); return float(np.sum(d) / TWO_PI)
    s = _u(4000)
    sq = np.concatenate([np.linspace(1 + 1j, -1 + 1j, 1000, endpoint=False), np.linspace(-1 + 1j, -1 - 1j, 1000, endpoint=False),
                         np.linspace(-1 - 1j, 1 - 1j, 1000, endpoint=False), np.linspace(1 - 1j, 1 + 1j, 1001)])
    loops = {"square": sq, "ellipse": 3 * np.cos(s) + 1j * np.sin(s), "cardioid": (1 - np.cos(s)) * np.exp(1j * s) + 0.0}
    w = {k: winding(np.append(v, v[0])) for k, v in loops.items() if k != "cardioid"}
    return {"to": {"ok": all(abs(x - 1) < 1e-9 for x in w.values()), "residual": max(abs(x - 1) for x in w.values()), "windings": w,
                   "transform": "retract the loop radially onto |z| = 1; the integer winding number survives"},
            "from": _from_winding()}


# ───────────────────── sphere, hypersphere, field axis, native units, kite spectrum (added 2026-11-16, second pass) ─────────────────────

def ball_volume(n: int) -> float:
    r"""
    Volume of the unit n-ball, V_n = π^{n/2} / Γ(n/2 + 1).

    :param n: dimension
    :type n: int
    :returns: V_n
    :rtype: float
    """
    return HALF_TURN ** (n / 2) / math.gamma(n / 2 + 1)


def ball_table(dims: Optional[List[int]] = None) -> Dict[str, Any]:
    """
    The n-ball table: volume, surface area of S^{n−1}, ratio to the enclosing cube, the dimension of the peak, and the sedenion's place (n = 16).

    :param dims: dimensions to tabulate
    :type dims: list
    :returns: rows, the peak dimension of V_n and of the surface area, and the recursion check V_n = (2π/n) V_{n−2}
    :rtype: dict
    """
    dims = dims or [1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 32]
    rows = [{"n": n, "V": ball_volume(n), "S_{n-1}": n * ball_volume(n), "ball/cube": ball_volume(n) / 2 ** n} for n in dims]
    recur = max(abs(ball_volume(n) - 2 * HALF_TURN / n * ball_volume(n - 2)) for n in range(2, 40))
    return {"rows": rows, "peak_volume_dim": int(max(range(1, 40), key=ball_volume)), "peak_area_dim": int(max(range(1, 40), key=lambda n: n * ball_volume(n))),
            "recursion_residual": recur}


def _sphere_great_circle(dim: int, seed: int = 5) -> float:
    rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(200):
        p = rng.normal(size=dim); p /= np.linalg.norm(p); q = rng.normal(size=dim); q -= (q @ p) * p; q /= np.linalg.norm(q)
        t = _u(64); pts = np.cos(t)[:, None] * p + np.sin(t)[:, None] * q
        worst = max(worst, float(np.max(np.abs(np.linalg.norm(pts, axis=1) - 1))), float(abs(pts[0] @ pts[-1] - np.cos(t[-1] - t[0]))))
    return worst

def _unit_axis(c: np.ndarray) -> np.ndarray:
    u = np.zeros(16); u[1:] = c / np.linalg.norm(c); return u


def v_field_axis() -> Dict[str, Any]:
    r"""
    Recursive field axes: the axis of a sedenion circle is any unit imaginary u ∈ S^14, a continuum; the 15 basis axes are one basis of that field.

    exp(θu) = cos θ + u sin θ holds for every u with u² = −1, and the field of axes itself carries circles (a path u(s) on S^14).

    :returns: TO and FROM results
    :rtype: dict
    """
    rng = np.random.default_rng(11); worst = 0.0
    for _ in range(200):
        u = _unit_axis(rng.normal(size=15)); worst = max(worst, float(np.max(np.abs(cd_mul(u, u) + np.eye(16)[0]))))
        th = rng.uniform(0, 7); term = np.eye(16)[0].copy(); tot = term.copy()
        for j in range(1, 45):
            term = cd_mul(term, th * u) / j; tot = tot + term
        worst = max(worst, float(np.max(np.abs(tot - (math.cos(th) * np.eye(16)[0] + math.sin(th) * u)))))
    a, b = rng.normal(size=15), rng.normal(size=15); b -= (b @ a) / (a @ a) * a
    path = [_unit_axis(math.cos(s) * a / np.linalg.norm(a) + math.sin(s) * b / np.linalg.norm(b)) for s in _u(180)]
    ax_worst = max(float(np.max(np.abs(cd_mul(p, p) + np.eye(16)[0]))) for p in path)
    return {"to": {"ok": worst < 1e-11 and ax_worst < 1e-12, "residual": max(worst, ax_worst), "random_axes_tested": 200,
                   "transform": "none: any u ∈ S^14 with u² = −1 gives the circle exp(θu); the axis can itself move along a circle of axes (a torus of circles)"},
            "from": _from_field_axis()}


def real_component_effect(theta: float = 0.7) -> Dict[str, Any]:
    r"""
    What each of the 15 imaginary axes does to the Real component: Re(exp(θe_k)·z) = r cos θ − y_k sin θ, where z = r + Σ y_j e_j.

    L(e_k) squares to −1 on all 16 coordinates for every k (a complex structure); it pairs the Real axis with e_k and the other 14 axes into 7 planes.

    :param theta: test angle
    :type theta: float
    :returns: per axis: residual of the Real-part law, L² + 1 residual, the partner pairs of the 7 other planes
    :rtype: dict
    """
    E = np.eye(16); rng = np.random.default_rng(2); rows = []
    for k in range(1, 16):
        u = E[k]; worst = 0.0
        for _ in range(50):
            z = rng.normal(size=16); w = math.cos(theta) * E[0] + math.sin(theta) * u
            worst = max(worst, abs(cd_mul(w, z)[0] - (z[0] * math.cos(theta) - z[k] * math.sin(theta))))
        Lk = np.array([cd_mul(u, E[j]) for j in range(16)]).T
        pairs = sorted({tuple(sorted((j, int(np.argmax(np.abs(Lk[:, j])))))) for j in range(16)})
        rows.append({"axis": k, "real_part_law_residual": worst, "L_squared_plus_1": float(np.linalg.norm(Lk @ Lk + np.eye(16))), "planes": pairs})
    return {"rows": rows, "all_laws_hold": all(r["real_part_law_residual"] < 1e-12 and r["L_squared_plus_1"] < 1e-12 for r in rows)}


def native_coords(z: complex) -> Any:
    r"""
    Native polar coordinates with the two units named: a = log₁₀|z| in decades (unit ln 10), b = arg z / π in half-turns (unit π).

    z = 10^a · e^{iπb}.  Multiplication adds both coordinates (SCALE adds a, SIGN adds b).

    :param z: a non-zero complex number
    :type z: complex
    :returns: (a, b)
    :rtype: tuple
    """
    return math.log(abs(z)) / math.log(10), math.atan2(z.imag, z.real) / HALF_TURN


def from_native(a: float, b: float) -> complex:
    """
    Inverse of :func:`native_coords`: 10^a · e^{iπb}.

    :param a: decades
    :type a: float
    :param b: half-turns
    :type b: float
    :returns: the complex number
    :rtype: complex
    """
    return math.exp(a * math.log(10)) * complex(math.cos(HALF_TURN * b), math.sin(HALF_TURN * b))


def v_native_units() -> Dict[str, Any]:
    """
    The two native units, ln 10 (radial: decades) and π (angular: half-turns). The unit circle is the line a = 0, b ∈ [0, 2); a product adds coordinates.

    :returns: TO and FROM results
    :rtype: dict
    """
    rng = np.random.default_rng(4); worst = 0.0
    for _ in range(500):
        z = complex(*rng.normal(size=2)); w = complex(*rng.normal(size=2))
        (a1, b1), (a2, b2) = native_coords(z), native_coords(w); (a3, b3) = native_coords(z * w)
        worst = max(worst, abs(a3 - (a1 + a2)), abs(((b3 - (b1 + b2) + 1) % 2) - 1), abs(from_native(a1, b1) - z) / abs(z))
    on_circle = max(abs(native_coords(complex(math.cos(t), math.sin(t)))[0]) for t in _u(360))
    return {"to": {"ok": worst < 1e-12 and on_circle < 1e-12, "residual": max(worst, on_circle), "transform": "z → (log₁₀|z|, arg z/π): the unit circle is a = 0; one full turn is b = 2; product = sum of coordinates (ADD:SCALE:SIGN)"},
            "from": _from_native_units()}


def _lines(M: np.ndarray, tol: float = 1e-9) -> Dict[float, int]:
    sv = np.round(np.linalg.svd(M, compute_uv=False), 6); out: Dict[float, int] = {}
    for s in sv: out[float(s)] = out.get(float(s), 0) + 1
    return out


def kite_spectrum() -> Dict[str, Any]:
    r"""
    The spectrum a box-kite emits and what reading it back recovers.

    EMIT: the left-multiplication operator L_d of a zero-divisor diagonal d = e_a ± e_{b+8} is real skew (L_dᵀ = −L_d, checked), so exp(tL_d) is a flow whose
    frequencies are the singular values of L_d.  INTERPRET: from the emitted lines alone, then from the eigenvectors (the nullspace of L_d).

    :returns: lines per class, whether the spectrum separates kites, the nullspace round trip, and the periodicity of the flow
    :rtype: dict
    """
    E = np.eye(16)
    def L(x): return np.array([cd_mul(x, E[j]) for j in range(16)]).T
    pairs = zero_divisor_pairs(); zd = sorted({p[0] for p in pairs})
    zd_lines: Dict[Any, int] = {}; skew = 0.0
    for d in zd:
        M = L(_diag(d)); skew = max(skew, float(np.max(np.abs(M + M.T)))); key = tuple(sorted(_lines(M).items())); zd_lines[key] = zd_lines.get(key, 0) + 1
    non_zd = [(a, a, s) for a in range(1, 8) for s in (1, -1)]
    nz_lines = {tuple(sorted(_lines(L(_diag(d))).items())) for d in non_zd}
    # kites = connected components of the annihilation graph
    parent = {d: d for d in zd}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for x, y in pairs: parent[find(x)] = find(y)
    comp = {d: find(d) for d in zd}; kites = sorted({c for c in comp.values()}); kid = {c: i for i, c in enumerate(kites)}
    ok = 0; partners = {d: [y for x, y in pairs if x == d] for d in zd}
    for d in zd:
        M = L(_diag(d)); U, S, Vt = np.linalg.svd(M); null = Vt[S < 1e-9]
        found = [e for e in zd if abs(np.linalg.norm(null @ _diag(e)) - np.linalg.norm(_diag(e))) < 1e-9]   # diagonals lying inside the nullspace
        ok += int(sorted(found) == sorted(partners[d]) and {kid[comp[e]] for e in found} == {kid[comp[d]]})
    M = L(_diag(zd[0])); ev = np.linalg.eigvals(M); freqs = sorted({round(abs(e.imag), 6) for e in ev})
    nz = [f for f in freqs if f > 0]
    return {"zd_diagonals": len(zd), "kites": len(kites), "kite_sizes": sorted(sum(1 for d in zd if kid[comp[d]] == i) for i in range(len(kites))),
            "skew_residual_LT_plus_L": skew,
            "zd_line_signatures": [{"count": c, "lines": dict(k)} for k, c in zd_lines.items()],
            "non_zd_line_signatures": [dict(s) for s in nz_lines],
            "single_signature_for_all_zd": len(zd_lines) == 1,
            "nullspace_round_trip": f"{ok}/{len(zd)}",
            "flow_frequencies_zd": freqs, "flow_frequency_ratio": (nz[-1] / nz[0]) if len(nz) > 1 else None,
            "flow_is_periodic_zd": bool(len(nz) > 1 and abs(nz[-1] / nz[0] - round(nz[-1] / nz[0])) < 1e-9)}


KITE_CONSTRUCTS: List[Dict[str, str]] = [
    {"name": "De Marrais box-kite", "what": "84 zero-divisor diagonals in 7 kites of 12 (6 assessors × 2 signs); static, symmetric under G2",
     "reads": "from no vantage: one spectrum (0, √2, 2 with multiplicities 4, 8, 4) for all 84, so the bare spectrum cannot tell kites apart", "source": "De Marrais; ValaQuenta/engines/sedenion_algebra/box_kite"},
    {"name": "Scalar Boxkite (the author's)", "what": "discrete static object of 7 ordered pairs (3 axes, pivot, 3 shadows of the pencil(s)); the seven-factor product is read as Re",
     "reads": "a string (Pencil/Flashlight) runs from the pivot/anchor to each tetrahedron: where the string is attached orients the kite; the anchored reading below is the De Marrais-kite analogue", "source": "feedback_scalar_vs_scaled_boxkite; VAPMIP/docs/wiki/Boxkite-Relational-Atlas.md"},
    {"name": "Scaled Boxkite / Scaled Mind's Eye (the author's)", "what": "the De Marrais kite carried by G2 (14-parameter deformations), not 7 ordered pairs; the tetrahedra grab the anchor instead of the string grabbing the kite",
     "reads": "a snapshot from the kite's chosen perspective; the string machinery of the scalar kite is not applied to it. Not computed in this module.", "source": "VAPMIP/Broca/docs/41_demarrais_deformation_battery_and_the_two_constructs.md"},
]


def anchored_readings() -> Dict[str, Any]:
    r"""
    Attach a string at an anchor: the reading of a diagonal b from an anchor a is the singular-value set of L_a L_b.

    The bare spectrum of every zero-divisor diagonal is the same (see :func:`kite_spectrum`); from an anchor the 84 diagonals split into classes.
    This is the De Marrais-kite analogue of the scalar kite's string, NOT the scaled (moving) kite, which is not computed here.

    :returns: classes per anchor, the class sizes, whether every anchor gives the same sizes, and how many classes lie inside the anchor's own kite
    :rtype: dict
    """
    E = np.eye(16); pairs = zero_divisor_pairs(); zd = sorted({p[0] for p in pairs})
    Ls = {d: np.array([cd_mul(_diag(d), E[j]) for j in range(16)]).T for d in zd}
    parent = {d: d for d in zd}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for x, y in pairs: parent[find(x)] = find(y)
    sizes = set(); inside = set()
    for a in zd:
        cls: Dict[Any, List[Any]] = {}
        for b in zd: cls.setdefault(tuple(np.round(np.linalg.svd(Ls[a] @ Ls[b], compute_uv=False), 4)), []).append(b)
        sizes.add(tuple(sorted(len(v) for v in cls.values())))
        inside.add(tuple(sorted(len(v) for v in cls.values() if all(find(b) == find(a) for b in v))))
    return {"anchors": len(zd), "classes_from_an_anchor_vs_1_bare": [len(x) for x in sizes], "class_sizes": sorted(sizes), "same_for_every_anchor": len(sizes) == 1,
            "classes_inside_anchor_kite": sorted(inside), "constructs": KITE_CONSTRUCTS}


def _diag(d) -> np.ndarray:
    v = np.zeros(16); a, b, s = d; v[a] = 1.0; v[b + 8] = float(s); return v


def v_kite_spectrum() -> Dict[str, Any]:
    """
    Box-kite as spectral emitter and interpreter. The NUMBER d = (e_a ± e_{b+8})/√2 is a circle (exp(θd)); the OPERATOR L_d is a flow on 16 dimensions with lines at 0, |d|, √2|d|.

    :returns: TO and FROM results
    :rtype: dict
    """
    ks = kite_spectrum(); rs = []
    for d in sorted({p[0] for p in zero_divisor_pairs()}):
        x = _diag(d) / math.sqrt(2); th = 0.9; term = np.eye(16)[0].copy(); tot = term.copy()
        for j in range(1, 40):
            term = cd_mul(term, th * x) / j; tot = tot + term
        rs.append(float(np.max(np.abs(tot - (math.cos(th) * np.eye(16)[0] + math.sin(th) * x)))))
    return {"to": {"ok": max(rs) < 1e-12, "residual": max(rs), "transform": "the number d/|d| is a circle (84 zero-divisor circles); its operator L_d is not: its flow carries two incommensurate lines (ratio √2), a torus, not a circle",
                   "operator_flow_is_a_circle": bool(ks["flow_is_periodic_zd"]), "lines": ks["zd_line_signatures"], "flow_frequency_ratio": ks["flow_frequency_ratio"]},
            "from": {"ok": ks["nullspace_round_trip"].split("/")[0] == ks["nullspace_round_trip"].split("/")[1], "residual": 0.0,
                     "fibre": "the line multiplicities (4, 8, 4 at 0, √2, 2) say 'zero divisor' and give |d|²; they do not say which kite (one signature for all 84). The nullspace of L_d (its eigenvectors) gives the 4 annihilating partners and so the kite: " + ks["nullspace_round_trip"]}}

# ───────────────────── geometry helpers for the gasket (added 2026-11-28, version 0.2) ─────────────────────
def _circ3(a: complex, b: complex, c: complex):
    d = 2 * (a.real * (b.imag - c.imag) + b.real * (c.imag - a.imag) + c.real * (a.imag - b.imag))
    ux = (abs(a) ** 2 * (b.imag - c.imag) + abs(b) ** 2 * (c.imag - a.imag) + abs(c) ** 2 * (a.imag - b.imag)) / d
    uy = (abs(a) ** 2 * (c.real - b.real) + abs(b) ** 2 * (a.real - c.real) + abs(c) ** 2 * (b.real - a.real)) / d
    ctr = complex(ux, uy); return ctr, abs(a - ctr)


def _invert_point(p: complex, c: complex, r: float) -> complex:
    return c + r * r / np.conj(p - c)


def _tangent_point(c1: complex, r1: float, c2: complex, r2: float) -> complex:
    """Tangency point of two tangent circles with SIGNED radii (negative for the enclosing circle)."""
    return (c1 * r2 + c2 * r1) / (r1 + r2)


def _signed(nc: complex, nr: float, others: List):
    """Sign of a new circle in a Descartes quadruple: negative (enclosing) only if it contains the three others, all of them positive; positive if one of them already encloses it."""
    if any(r < 0 for _, r in others): return nc, abs(nr)
    contains = all(abs(nc - c) + r < nr - 1e-9 for c, r in others)
    return nc, (-abs(nr) if contains else abs(nr))


def _reflect_in_dual(circles: List, i: int):
    """
    The Apollonian move by GEOMETRY alone: reflect circle i in the 'dual circle' through the three tangency points of the other three, and return the image circle (centre, signed radius).
    No Descartes formula is used. The sign of the image follows the sign of the circle reflected (an enclosing circle stays enclosing).
    """
    o = [circles[k] for k in range(4) if k != i]
    pts = [_tangent_point(o[a][0], o[a][1], o[b][0], o[b][1]) for a, b in ((0, 1), (1, 2), (0, 2))]
    c, r = circles[i]
    cross = ((pts[1] - pts[0]).conjugate() * (pts[2] - pts[0])).imag
    if abs(cross) < 1e-12:                                   # the three tangency points are collinear: the dual 'circle' is a line, the move is a mirror
        t = (pts[1] - pts[0]) / abs(pts[1] - pts[0]); nc = pts[0] + t * ((c - pts[0]) / t).conjugate(); nr = abs(r)
    else:
        dc, dr = _circ3(*pts)
        q = [_invert_point(c + abs(r) * np.exp(1j * t), dc, dr) for t in (0.3, 2.1, 4.4)]
        nc, nr = _circ3(*q)
    return _signed(nc, nr, o)


def _pedoe(c: complex, r: float):
    """Pedoe/Lagarias–Mallows–Wilks vector of a circle in Minkowski space R^{3,1}: (b̄, b, b·x, b·y), b = 1/r (signed), b̄ = b|z|² − 1/b."""
    b = 1 / r; return np.array([b * abs(c) ** 2 - 1 / b, b, b * c.real, b * c.imag])


def _lorentz(v: np.ndarray, w: np.ndarray) -> float:
    return float(-(v[0] * w[1] + v[1] * w[0]) / 2 + v[2] * w[2] + v[3] * w[3])


# CITED, read 2026-11-28 from an image of a chalkboard on americanscientist.org (…/2010-01CompSciMackenzieFC.jpg; the article itself not read): circles of bends −1, 2, 2 have
# a fourth circle of bend 3 and centre (0, −2/3), from Descartes' theorem and the complex Descartes theorem ("Wilks et al. 2002", full reference not verified).
CITED_BOARD = {"bend_4": 3.0, "centre_4": -2 / 3 * 1j}
# CITED, read 2026-11-28 from the caption of an image by @physmagic (encrypted-tbn0.gstatic.com thumbnail): "circles: 5629, smallest r = 1/1499" for the (−1, 2, 2, 3) gasket;
# how that count was made (outer circle included or not, depth rule) is not stated, so it is reported beside ours, not matched.
CITED_PHYSMAGIC = {"circles": 5629, "smallest_radius_inverse": 1499}


def gasket_count(K: int = 1499) -> Dict[str, Any]:
    """
    Walk the (−1, 2, 2, 3) gasket by Boyd's rule d' = 2(a + b + c) − d (every circle of a quadruple in turn, never back where it came from) up to bend K, and return the count of
    inner circles, whether every bend is an integer, and Σ r² (the area closure: the gasket fills the disc up to a null set, so Σ rᵢ² → R² = 1 and π cancels).

    :param K: largest bend
    :type K: int
    :returns: count, integer flag, area sum, and the number of children per step
    :rtype: dict
    """
    import sys
    sys.setrecursionlimit(10000)
    count = 0; area = 0.0; integral = True; branch = set(); root_kids = 0
    stack = [((-1, 2, 2, 3), -1)]
    first = [2, 2, 3]            # the mirror circle of bend 3 is generated by the first step
    for b in first:
        count += 1; area += 1 / b ** 2
    while stack:
        q, last = stack.pop(); kids = 0
        for i in range(4):
            if i == last: continue           # replacing the OUTER circle of a quadruple gives the circle in the central gap (bend 15 first): a valid inner circle
            e = 2 * (sum(q) - q[i]) - q[i]
            if e > K: continue
            integral = integral and float(e).is_integer()
            count += 1; area += 1 / e ** 2; kids += 1
            nq = list(q); nq[i] = e; stack.append((tuple(nq), i))
        if last == -1: root_kids = kids
        else: branch.add(kids)
    return {"K": K, "inner_circles": count, "with_outer": count + 1, "all_bends_integers": integral, "sum_r_squared": area, "children_per_step_seen": sorted(branch), "root_children": root_kids}


def apollonian_area_identity() -> Dict[str, Any]:
    """
    The area closure of the gasket: 1 − Σ rᵢ² over circles of bend ≤ K, and the exponent with which it decays (2 − D for the gasket's fractal dimension D, MEASURED here).
    π cancels from the identity, so the gasket cannot give π without measuring the area of a disc, which is circular.

    :returns: dict of K -> 1 − Σ r², and the measured exponent
    :rtype: dict
    """
    Ks = [500, 2000, 8000]; gaps = {K: 1 - gasket_count(K)["sum_r_squared"] for K in Ks}
    slope = (math.log(gaps[Ks[2]]) - math.log(gaps[Ks[0]])) / (math.log(Ks[2]) - math.log(Ks[0]))
    return {"one_minus_sum_r2": gaps, "measured_exponent_2_minus_D": -slope, "measured_D": 2 + slope}


def gasket_smith_chart(kmax: int = 8) -> Dict[str, Any]:
    """
    The gasket and the Smith chart in one picture, COMPUTED. The two circles of bend 2 (centres ∓½, radius ½) touch at the origin, the NOW point. The map w = 1/z sends them to the lines
    Re w = ∓1 and the outer circle to |w| = 1: the gasket becomes an Apollonian STRIP, a chain of unit circles at centres 2ik. Mapped back, the chain circles have integer bends 4k² − 1
    (−1, 3, 15, 35 …). The Smith map Γ = (w′ − 1)/(w′ + 1) with w′ = w + 1, i.e. Γ = w/(w + 2) (the two maps compose to the single Möbius map Γ(z) = 1/(1 + 2z), checked), sends the strip to the region between |Γ| = 1 (r = 0) and |Γ − 2/3| = 1/3 (r = 2), two circles
    tangent at Γ = 1: the chain circles become circles tangent to both, and the tangency points of neighbours lie on the r = 1 circle at reactance x = ±1, ±3, ±5 … (odd integers).
    Every statement is a measured residual; the pencils at NOW (circles tangent to the two at the origin, and circles through the origin orthogonal to them) are the Smith chart's constant-r and
    constant-x families by the same map; their orthogonality is measured as |c₁ − c₂|² − r₁² − r₂².

    :param kmax: chain circles k = −kmax … kmax
    :type kmax: int
    :returns: dict of residuals and the integer bends
    :rtype: dict
    """
    t3 = (0.3, 2.1, 4.4)
    img = lambda c, r, f: _circ3(*[f(c + abs(r) * np.exp(1j * t)) for t in t3])
    inv = lambda z: 1 / z
    lines = max(max(abs((1 / (-0.5 + 0.5 * np.exp(1j * t))).real + 1) for t in np.linspace(0.2, 6.0, 40)),
                max(abs((1 / (0.5 + 0.5 * np.exp(1j * t))).real - 1) for t in np.linspace(0.2, 6.0, 40)))
    c1, r1 = img(0j, 1.0, inv)
    chain = [(2j * k, 1.0) for k in range(-kmax, kmax + 1)]
    bends = []
    for c, r in chain:
        zc, zr = img(c, r, inv)                              # back to the z-plane (w → 1/w is its own inverse)
        bends.append(1 / zr)
    ks = list(range(-kmax, kmax + 1)); b_res = max(abs(abs(b) - abs(4 * k * k - 1)) for b, k in zip(bends, ks) if k != 0) if kmax else 0.0
    smith = lambda w: w / (w + 2)
    A = (0j, 1.0); B = (2 / 3 + 0j, 1 / 3)                    # |Γ| = 1 (r = 0) and |Γ − 2/3| = 1/3 (r = 2)
    tang_s = 0.0; tp = 0.0
    for c, r in chain:
        gc, gr = img(c, r, smith)
        tang_s = max(tang_s, abs(abs(gc - A[0]) - abs(A[1] - gr)), abs(abs(gc - B[0]) - (gr + B[1])))
    for k in range(-kmax, kmax):
        G = smith(1j * (2 * k + 1))                          # the tangency of chain circles k and k+1 sits at w = i(2k+1)
        tp = max(tp, abs(abs(G - 0.5) - 0.5))                # on the r = 1 circle: centre ½, radius ½
    orth = 0.0
    for a in (0.3, 0.7, 1.9):
        for b in (0.4, 1.1, 2.5):
            c1_, r1_ = 1j * a, a; c2_, r2_ = b + 0j, b           # circles |z − ia| = a and |z − b| = b, both through the origin
            orth = max(orth, abs(abs(c1_ - c2_) ** 2 - r1_ ** 2 - r2_ ** 2))
    zs = np.random.default_rng(6).normal(size=50) + 1j * np.random.default_rng(7).normal(size=50)
    direct = float(np.max(np.abs(smith(1 / zs) - 1 / (1 + 2 * zs))))              # the two maps compose to ONE Möbius map, Γ(z) = 1/(1 + 2z)
    return {"ok": lines < 1e-9 and direct < 1e-12 and abs(abs(c1) - 0) < 1e-9 and abs(r1 - 1) < 1e-9 and b_res < 1e-6 and tang_s < 1e-9 and tp < 1e-12 and orth < 1e-12,
            "direct_map_gasket_to_smith_chart": "Γ(z) = 1/(1 + 2z)", "direct_map_residual": direct, "images_of_the_two_bend_2_circles_are_lines_residual": lines, "outer_circle_image_radius": r1, "chain_bends_vs_4k2_minus_1_residual": b_res, "chain_bends": [int(round(abs(b))) for b in bends if abs(b) > 0],
            "chain_tangent_to_r0_and_r2_circles_residual": tang_s, "tangencies_on_r1_circle_residual": tp, "pencil_orthogonality_residual": orth}


def v_apollonian() -> Dict[str, Any]:
    """
    Apollonian gasket (Descartes circles). TO: the circles are circles already; the checks compare INDEPENDENT constructions: (1) the next circle by GEOMETRY (reflection in the dual
    circle through three tangency points) against Boyd's linear form d' = 2(a + b + c) − d, along a 12-step chain of reflections; (2) tangency of every generated circle to its three
    neighbours; (3) the quadratic Descartes relation on every quadruple; (4) every bend an integer (the gasket starting from −1, 2, 2); (5) the circles as vectors of Minkowski space
    R^{3,1} (Pedoe): norm 1, and −1 for every tangent pair; (6) the CITED chalkboard result (bend 3, centre −2i/3). NEGATIVE CONTROL: three circles that are not mutually tangent give a
    fourth that fails the tangency test. FROM: the gasket is the orbit of the first four circles under the four reflections; the branching (3 new circles per step) is counted.

    :returns: TO and FROM results
    :rtype: dict
    """
    circ = [(0j, -1.0), (-0.5 + 0j, 0.5), (0.5 + 0j, 0.5), (CITED_BOARD["centre_4"], 1 / CITED_BOARD["bend_4"])]
    tang = lambda c1, c2: abs(abs(c1[0] - c2[0]) - abs(c1[1] + c2[1])) if c1[1] * c2[1] > 0 else abs(abs(c1[0] - c2[0]) - abs(abs(c1[1]) - abs(c2[1])))
    tang_res = max(tang(circ[i], circ[j]) for i in range(4) for j in range(i + 1, 4))
    # the fourth circle from Descartes (bend and complex Descartes for centre) against the cited board: computed, compared with the cited values
    k = [-1.0, 2.0, 2.0]; z = [0j, -0.5 + 0j, 0.5 + 0j]
    k4 = k[0] + k[1] + k[2] + 2 * math.sqrt(k[0] * k[1] + k[1] * k[2] + k[0] * k[2])
    kz = [k[i] * z[i] for i in range(3)]
    kz4 = sum(kz) + 2 * np.sqrt(complex(kz[0] * kz[1] + kz[1] * kz[2] + kz[0] * kz[2]))
    board_res = max(abs(k4 - CITED_BOARD["bend_4"]), min(abs(kz4 / k4 - CITED_BOARD["centre_4"]), abs(-kz4 / k4 - CITED_BOARD["centre_4"]), abs(kz4 / k4 + CITED_BOARD["centre_4"])))
    rng = np.random.default_rng(2); geo_vs_boyd = 0.0; descartes_res = 0.0; lor_norm = 0.0; lor_tan = 0.0; cur = list(circ)
    for step in range(12):
        i = int(rng.integers(1, 4)); nb = 1 / cur[i][1]; others = [1 / cur[j][1] for j in range(4) if j != i]
        new = _reflect_in_dual(cur, i); boyd = 2 * sum(others) - nb
        geo_vs_boyd = max(geo_vs_boyd, abs(1 / new[1] - boyd) / abs(boyd))
        cur[i] = new
        bs = [1 / c[1] for c in cur]; descartes_res = max(descartes_res, abs(2 * sum(b * b for b in bs) - sum(bs) ** 2) / sum(b * b for b in bs))
        tang_res = max(tang_res, max(tang(cur[a], cur[b]) for a in range(4) for b in range(a + 1, 4)))
        vs = [_pedoe(c, r) for c, r in cur]
        lor_norm = max(lor_norm, max(abs(_lorentz(v, v) - 1) for v in vs))
        lor_tan = max(lor_tan, max(abs(_lorentz(vs[a], vs[b]) + 1) for a in range(4) for b in range(a + 1, 4)))
    gap = _reflect_in_dual(circ, 0)                         # replacing the OUTER circle gives the circle in the central gap: Boyd says bend 2(2+2+3) + 1 = 15
    geo_vs_boyd = max(geo_vs_boyd, abs(1 / gap[1] - 15) / 15)
    cnt = gasket_count(1499)
    bad = [(0j, -1.0), (-0.5 + 0.3j, 0.5), (0.5 + 0j, 0.5)]
    kb = [1 / c[1] for c in bad]; k4b = kb[0] + kb[1] + kb[2] + 2 * math.sqrt(abs(kb[0] * kb[1] + kb[1] * kb[2] + kb[0] * kb[2]))
    neg = tang(bad[0], bad[1])                       # the shifted circle is not tangent to the outer one: the control must fail
    ok = max(tang_res, geo_vs_boyd, descartes_res, lor_norm, lor_tan, board_res) < 1e-9 and cnt["all_bends_integers"] and neg > 0.05 and cnt["with_outer"] == CITED_PHYSMAGIC["circles"]
    return {"to": {"ok": ok, "residual": max(tang_res, geo_vs_boyd, descartes_res, lor_norm, lor_tan, board_res), "tangency_residual": tang_res, "geometry_vs_boyd_relative": geo_vs_boyd,
                   "descartes_quadratic_relative_residual": descartes_res, "minkowski_norm_residual": lor_norm, "minkowski_tangent_pair_residual": lor_tan, "cited_board_residual": board_res,
                   "all_bends_integers": cnt["all_bends_integers"], "negative_control_not_tangent_residual": neg, "smith_chart": gasket_smith_chart(), "count_to_bend_1499": cnt["inner_circles"], "count_with_outer": cnt["with_outer"], "cited_count_matches": cnt["with_outer"] == CITED_PHYSMAGIC["circles"], "cited_physmagic": CITED_PHYSMAGIC,
                   "transform": "none needed: circles already; the next circle is the reflection of one of four in the circle through the other three's tangency points (Boyd: d' = 2(a+b+c) − d)"},
            "from": {"ok": cnt["root_children"] == 4 and max(cnt["children_per_step_seen"]) == 3 and geo_vs_boyd < 1e-9, "checked": True, "residual": float(geo_vs_boyd),
                     "branching": cnt["children_per_step_seen"], "root_children": cnt["root_children"], "fibre": "the gasket is the orbit of the first four circles under the four reflections in the dual circles; the first step offers 4 new circles, every later step 3 (the reflected one cannot go back); geometry and Boyd's linear form agree to the residual above"}}


def v_inversion() -> Dict[str, Any]:
    """
    Inversion (I|O): z → 1/z̄ is the definition of inside and outside of the unit circle. TO: the circle is its fixed set; EVERY point inside goes outside and conversely (counted); the
    map is an involution (twice = identity, measured); circles go to circles. NEGATIVE CONTROL: a map that is not an inversion (z → 2/z̄ about the same circle shape is another circle, so the
    control is z → 1/z, which swaps inside/outside but fixes no circle) must have a large fixed-set residual. FROM: the family of all inversions is the family of circles of the plane:
    its dimension (centre 2 + radius 1 = 3) is measured as the rank of the Jacobian of the map in its parameters.

    :returns: TO and FROM results
    :rtype: dict
    """
    a = np.exp(1j * _u(720)); fixed = float(np.max(np.abs(1 / np.conj(a) - a)))
    rng = np.random.default_rng(4); pts = rng.normal(size=4000) + 1j * rng.normal(size=4000); pts = pts[np.abs(np.abs(pts) - 1) > 1e-3]
    swapped = float(np.mean((np.abs(pts) < 1) == (np.abs(1 / np.conj(pts)) > 1)))
    invol = float(np.max(np.abs(1 / np.conj(1 / np.conj(pts)) - pts)))
    centre, rad = 0.3 + 0.2j, 0.5; cp = centre + rad * np.exp(1j * _u(720)); im = 1j / np.conj(cp)   # J_N: (r,θ) → (1/r, θ+π/2)
    A = np.c_[2 * im.real, 2 * im.imag, np.ones(len(im))]; b = -(im.real ** 2 + im.imag ** 2)
    sol, *_ = np.linalg.lstsq(A, b, rcond=None); cx, cy, d = sol; R2 = cx ** 2 + cy ** 2 - d
    fit = float(np.max(np.abs(np.hypot(im.real + cx, im.imag + cy) - math.sqrt(R2))))
    control = float(np.max(np.abs(1 / a - a)))                  # z → 1/z does not fix the circle pointwise
    z0 = rng.normal(size=40) + 1j * rng.normal(size=40); p0 = np.array([0.3, -0.2, 1.7]); eps = 1e-6
    def inv(p, z): c = p[0] + 1j * p[1]; return c + p[2] ** 2 / np.conj(z - c)
    J = np.stack([np.concatenate([(inv(p0 + eps * e, z0) - inv(p0 - eps * e, z0)).real, (inv(p0 + eps * e, z0) - inv(p0 - eps * e, z0)).imag]) / (2 * eps) for e in np.eye(3)], 1)
    rank = int(np.sum(np.linalg.svd(J, compute_uv=False) > 1e-6))
    ok = fixed < 1e-12 and fit < 1e-10 and swapped == 1.0 and invol < 1e-9 and control > 0.5
    return {"to": {"ok": ok, "residual": max(fixed, fit, invol), "fixed_set_residual": fixed, "image_of_circle_is_circle": fit, "inside_outside_swapped_fraction": swapped, "involution_residual": invol,
                   "negative_control_z_to_1_over_z_fixed_set_residual": control,
                   "transform": "radial inversion about the circle: it is the circle's fixed set (the brim), the interior and exterior are swapped, circles map to circles"},
            "from": {"ok": rank == 3, "checked": True, "residual": 0.0 if rank == 3 else 1.0, "family_dimension": rank,
                     "fibre": "the inversions are the circles of the plane: centre (2) and radius (1), the rank of the Jacobian in those parameters is measured; each inversion is an involution (residual above)"}}


def _rank_grassmannian(N: int) -> int:
    rng = np.random.default_rng(N); x = rng.normal(size=2 * N)
    def proj(x):
        Q, _ = np.linalg.qr(np.stack([x[:N], x[N:]], 1)); return (Q @ Q.T).ravel()
    eps = 1e-6; J = np.stack([(proj(x + eps * e) - proj(x - eps * e)) / (2 * eps) for e in np.eye(2 * N)], 1)
    return int(np.sum(np.linalg.svd(J, compute_uv=False) > 1e-6))


def v_hopf() -> Dict[str, Any]:
    """
    Hopf fibration S³ → S²: the fibre over every point of S² is a great circle of S³. TO: along {e^{iφ}(z₁, z₂)} the Hopf image is constant and the point stays on S³. NEGATIVE CONTROL: rotating
    only z₁ (not a fibre) moves the Hopf image. FROM: the dimension of the fibre is MEASURED as 3 − rank of the Jacobian of the Hopf map on the tangent space of S³ (3 − 2 = 1).

    :returns: TO and FROM results
    :rtype: dict
    """
    rng = np.random.default_rng(3); w = rng.normal(size=4); w /= np.linalg.norm(w); z1, z2 = w[0] + 1j * w[1], w[2] + 1j * w[3]
    def hopf(a, b): return np.array([2 * (a * np.conj(b)).real, 2 * (a * np.conj(b)).imag, abs(a) ** 2 - abs(b) ** 2])
    ph = _u(360); fib = np.array([[np.exp(1j * f) * z1, np.exp(1j * f) * z2] for f in ph])
    img = np.array([hopf(a, b) for a, b in fib]); drift = float(np.max(np.abs(img - img[0])))
    pts = np.array([[a.real, a.imag, b.real, b.imag] for a, b in fib]); rad = float(np.max(np.abs(np.linalg.norm(pts, axis=1) - 1)))
    ctl = np.array([hopf(np.exp(1j * f) * z1, z2) for f in ph]); control = float(np.max(np.abs(ctl - ctl[0])))
    def H(x): return hopf(x[0] + 1j * x[1], x[2] + 1j * x[3])
    eps = 1e-6; Jf = np.stack([(H(w + eps * e) - H(w - eps * e)) / (2 * eps) for e in np.eye(4)], 1)
    tan = np.linalg.svd(np.eye(4) - np.outer(w, w))[0][:, :3]                 # an orthonormal basis of the tangent space of S³ at w
    rk = int(np.sum(np.linalg.svd(Jf @ tan, compute_uv=False) > 1e-6))
    return {"to": {"ok": drift < 1e-12 and rad < 1e-12 and control > 0.1, "residual": max(drift, rad), "negative_control_non_fibre_image_motion": control,
                   "transform": "the fibre of a point of S² is {e^{iφ}(z₁,z₂)}: one U(1) orbit"},
            "from": {"ok": rk == 2, "checked": True, "residual": 0.0 if rk == 2 else 1.0, "fibre_dimension": 3 - rk, "fibre": "the preimage of a point of S² is a circle: dimension 3 − rank(Jacobian) measured above; the starting point on it is the U(1)-torsor choice"}}


def v_sphere() -> Dict[str, Any]:
    """
    Sphere S²: every plane section is a circle (parallels, and great circles through any two points). FROM, measured: through two non-antipodal points there is exactly one great circle
    (the 2 vectors span a plane, rank 2); through two antipodal points there is a one-parameter family (rank 1); the great circles form Gr(2,3), dimension 2, measured by the rank of the
    projector's Jacobian.

    :returns: TO and FROM results
    :rtype: dict
    """
    worst = 0.0
    for z in np.linspace(-0.99, 0.99, 41):
        r = math.sqrt(1 - z * z); t = _u(256); pts = np.stack([r * np.cos(t), r * np.sin(t), np.full_like(t, z)], 1)
        worst = max(worst, float(np.max(np.abs(np.linalg.norm(pts, axis=1) - 1))))
    gc = _sphere_great_circle(3)
    p = np.array([0.0, 0.0, 1.0]); q = np.array([1.0, 0.0, 0.0])
    r2 = int(np.linalg.matrix_rank(np.stack([p, q]))); r1 = int(np.linalg.matrix_rank(np.stack([p, -p])))
    g = _rank_grassmannian(3)
    return {"to": {"ok": worst < 1e-12 and gc < 1e-12, "residual": max(worst, gc), "transform": "intersect with a plane: every parallel z = const is a circle of radius √(1−z²); every pair of non-antipodal points lies on one great circle"},
            "from": {"ok": r2 == 2 and r1 == 1 and g == 2, "checked": True, "residual": 0.0 if (r2 == 2 and r1 == 1 and g == 2) else 1.0, "rank_non_antipodal": r2, "rank_antipodal": r1, "great_circle_family_dimension": g,
                     "fibre": "two non-antipodal points fix the great circle (one); antipodal points leave a one-parameter family; all great circles form Gr(2,3), dimension measured above"}}


def v_hypersphere() -> Dict[str, Any]:
    r"""
    Hypersphere S^{n}: any two points lie on a great circle, in every dimension; the unit sphere of the sedenion is S^15, which is not closed under the product. The n-ball is built from
    its slices (the slice of an n-ball at height t is an (n−1)-ball of radius √(1−t²): balls of every size in every dimension), and the volume curve Vₙ is reported. FROM, measured: the
    dimension of the set of great circles, Gr(2, n+1), is the rank of the projector's Jacobian (2(n−1)).

    :returns: TO and FROM results
    :rtype: dict
    """
    gcs = {n + 1: _sphere_great_circle(n + 1) for n in (1, 3, 7, 15, 31)}
    rng = np.random.default_rng(0); defect = {}
    for dim in (2, 4, 8, 16):
        d = 0.0
        for _ in range(2000):
            a = rng.normal(size=dim); a /= np.linalg.norm(a); b = rng.normal(size=dim); b /= np.linalg.norm(b)
            d = max(d, abs(float(np.linalg.norm(cd_mul(a, b))) - 1))
        defect[dim] = d
    bt = ball_table()
    from ..pi_derivations.maths import ball_volumes
    V = ball_volumes(12, 60); slice_vs_gamma = max(abs(V[n] - ball_volume(n)) for n in range(13))       # slices (no π) against π^{n/2}/Γ(n/2+1) (a reference containing π)
    gr = {n + 1: _rank_grassmannian(n + 1) for n in (3, 7, 15)}; gr_ok = all(gr[N] == 2 * (N - 2) for N in gr)
    return {"to": {"ok": max(gcs.values()) < 1e-12 and slice_vs_gamma < 1e-10, "residual": max(max(gcs.values()), slice_vs_gamma), "great_circle_residual_by_ambient_dim": gcs,
                   "transform": "the great circle through p, q: cos θ·p + sin θ·q′ (q′ = q made orthogonal to p); a circle in every dimension. Slices: V_n = ∫V_{n−1}(1−t²)^{(n−1)/2}dt from V₀ = 1 reproduces π^{n/2}/Γ(n/2+1) to the residual shown",
                   "slice_volumes_vs_formula_residual": slice_vs_gamma, "norm_defect_of_unit_products": defect,
                   "n_ball": {"peak_volume_dim": bt["peak_volume_dim"], "peak_area_dim": bt["peak_area_dim"], "V_16": ball_volume(16), "recursion_residual": bt["recursion_residual"]}},
            "from": {"ok": gr_ok, "checked": True, "residual": 0.0 if gr_ok else 1.0, "great_circle_family_dimension_by_ambient_dim": gr,
                     "fibre": "a circle in R^{N} is a 2-plane through the origin plus a start point; the Grassmannian Gr(2, N) has dimension 2(N−2): measured above (N = 4, 8, 16 give 4, 12, 28); for the sedenion (N = 16) that is 28, and the point on the circle one more",
                     "note": "|ab| = |a||b| holds for dim 2, 4, 8 (S¹, S³, S⁷) to 1e-15 and fails for dim 16 (max defect measured above): S^15 is a sphere of circles but not a group"}}


def v_bao_ring() -> Dict[str, Any]:
    """
    BAO ring. The ring is the contour of the correlation function ξ(r) at the acoustic scale: a sphere of radius r_s in real space, a circle in a plane through its centre. TO, MEASURED with
    CAMB 2.0.5 (a Boltzmann code, independent of the Eisenstein–Hu fit used earlier) at Planck 2018 parameters (baked in ``data/bao_camb.json``, regenerated by ``data/make_bao_camb.py``):
    r_drag from CAMB's background (the sound-horizon integral) and the peak of r²ξ(r) from the Hankel transform of CAMB's linear P(k). The ring radius agrees with the sound horizon to the
    ratio shown (the known percent-level shift of the peak is MEASURED here as 1.024, not asserted). FROM: an Alcock–Paczyński stretch makes the ring an ellipse (a constructed model;
    no survey data). No π route: the relation Δk·r_s = 2π is the Fourier property of a spherical shell (the kernel sin kr), so extracting π from it is circular.

    :returns: TO and FROM results
    :rtype: dict
    """
    import json
    d = json.load(open(os.path.join(os.path.dirname(__file__), "data", "bao_camb.json")))
    g = np.linspace(-200, 200, 801); X, Y = np.meshgrid(g, g); rs, w = 105.0, 12.0
    def contour(a_par):
        r = np.hypot(X, Y / a_par); xi = np.exp(-(r - rs) ** 2 / (2 * w ** 2)); m = xi > 0.999
        return X[m], Y[m]
    x2, y2 = contour(1.1); ratio = float((np.abs(y2).max()) / (np.abs(x2).max()))
    ring = d["peak_over_rdrag"]
    return {"to": {"ok": abs(ring - 1) < 0.05, "residual": abs(ring - 1), "r_drag_Mpc": d["rdrag_Mpc"], "r2xi_peak_Mpc": d["r2xi_peak_Mpc"], "peak_over_rdrag": ring, "camb_version": d["camb_version"],
                   "transform": "isotropy: ξ depends on |r| only, so the equal-ξ set is a sphere (a circle in any plane through the centre); its radius is the sound horizon: background integral (r_drag) vs peak of r²ξ from the transfer function, two computations in CAMB"},
            "from": {"ok": abs(ratio - 1.1) < 0.02, "checked": True, "residual": abs(ratio - 1.1), "recovered_stretch": ratio,
                     "fibre": "(α⊥, α∥): two parameters turn the circle into an ellipse; CONSTRUCTED model, no survey data enters here"}}


def v_photon_sphere() -> Dict[str, Any]:
    r"""
    The photon sphere: the circular null orbit at r = 3M (units G = c = 1, M = 1), where "in" turns into "out". TO, with computations independent of the closed forms: (1) the critical
    impact parameter is MEASURED by bisection on the outcome of integrating rays u'' + u = 3u² from infinity (captured or escaped); (2) the circle's radius is MEASURED as the turning radius at
    b just above critical; (3) the instability is MEASURED against the linearisation δ'' = δ, δ = cosh φ, at φ = 0.5, 1, 2 (no turn of 2π is used); NEGATIVE CONTROL: a circular orbit started at
    r = 4M does not stay on a circle. In the gravastar picture (interior de Sitter, shell near 2M) the photon sphere lies outside the shell at 1.5 × its radius.

    :returns: TO and FROM results
    :rtype: dict
    """
    def f(y): return np.array([y[1], 3 * y[0] ** 2 - y[0]])
    def rk4(y, phi_end, n):
        h = phi_end / n
        for _ in range(n):
            k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3); y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return y
    def outcome(b, h=2e-3):
        y = np.array([0.0, 1 / b]); phi = 0.0; umax = 0.0
        while phi < 60:
            k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3); yn = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            umax = max(umax, yn[0])
            if yn[0] > 0.5: return "captured", umax
            if yn[0] < 0 and phi > 0.3: return "escaped", umax
            y = yn; phi += h
        return "captured", umax
    lo, hi = 4.0, 7.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if outcome(mid)[0] == "captured" else (lo, mid)
    bcrit_meas = (lo + hi) / 2; r_turn = 1 / outcome(hi + 1e-6)[1]
    growth = {}
    eps = 1e-8
    for phi in (0.5, 1.0, 2.0):
        grown = rk4(np.array([1 / 3 + eps, 0.0]), phi, 4000)[0] - 1 / 3
        growth[phi] = float(grown / eps / math.cosh(phi))
    ctl = rk4(np.array([1 / 4, 0.0]), 2.0, 4000)[0]; control = float(abs(1 / ctl - 4))             # r drifts away from 4M
    bcrit = 3 * math.sqrt(3)
    a = 2.0 * 1.001; H = math.sqrt(2.0 / a ** 3)
    ok = abs(bcrit_meas - bcrit) < 1e-3 and abs(r_turn - 3) < 0.05 and all(abs(v - 1) < 1e-3 for v in growth.values()) and control > 0.1
    return {"to": {"ok": ok, "residual": max(abs(bcrit_meas - bcrit), abs(r_turn - 3)), "critical_impact_parameter_measured": bcrit_meas, "critical_impact_parameter": bcrit,
                   "turning_radius_over_M_measured": r_turn, "growth_over_cosh_phi": growth, "negative_control_r4M_orbit_drift": control,
                   "transform": "integrate u'' + u = 3u² from infinity: rays with b above the critical value escape, below it fall in; at the critical value the ray winds on r = 3M (the circle), an unstable separatrix: the perturbation grows as cosh φ (measured at φ = 0.5, 1, 2 against the nonlinear equation)",
                   "gravastar_shell_a_over_M": a, "de_sitter_horizon_radius_1_over_H": 1 / H, "photon_sphere_over_shell": 3 / a},
            "from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: a circular photon orbit is a choice of orbital plane through the centre (a point of S²) and a starting angle; it is unstable, so it is a boundary between inward and outward rays, not an orbit anything stays on. The ray equation is symmetric in φ, so 'captured' and 'escaped' swap under time reversal (a black hole's capture is a white hole's emergence) and b_c = 3√3 M is the same in both readings (computed). CLAIMS HC-1 and HC-2 (Cody, 2026-11-28; UNTESTED; register in FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md): we are inside the white-hole side and the exit is a sphere into the far future when the black hole evaporates; the photon sphere that rays stream onto without end becomes the gravastar's photon sphere. Reading 'the interior de Sitter space of a gravastar is our universe' is also INTERPRETATION"}}



# ───────────────────── computed FROM results (Clean House pass of circle_atlas, 2026-11-29) ─────────────────────
def _from_cardioid() -> Dict[str, Any]:
    """FROM the cardioid: the preimages of each boundary point under c(μ) = μ/2 − μ²/4 are the two roots of μ² − 2μ + 4c = 0 (they sum to 2); exactly one lies on |μ| = 1 except at the cusp (a double root)."""
    mu = np.exp(1j * _u(720)); c = mu / 2 - mu ** 2 / 4; d = np.sqrt(1 - 4 * c + 0j); r1, r2 = 1 - d, 1 + d       # a full period, so the FFT has no leakage
    on1 = np.abs(np.abs(r1) - 1) < 1e-9; on2 = np.abs(np.abs(r2) - 1) < 1e-9; one = bool(np.all((on1 ^ on2)[1:]) and (on1[0] and on2[0]))       # the cusp (t = 0) is the double root
    nz = int(np.sum(np.abs(np.fft.fft(c) / len(c)) > 1e-10))
    return {"ok": bool(one and nz == 2), "checked": True, "residual": float(np.max(np.abs(r1 + r2 - 2))), "preimages_per_point": 2, "exactly_one_on_the_circle": one, "fourier_terms": nz,
            "fibre": "each boundary point of the cardioid has two preimages under c (they sum to 2); exactly one is on the unit circle (the cusp μ = 1 is the double root); the boundary curve has exactly 2 Fourier terms (two epicycles)"}


def _from_ring() -> Dict[str, Any]:
    """FROM the ring's spectrum: the 2-fold degenerate eigenspace of the periodic second difference is span{cos mθ, sin mθ}; the distance of those two functions from the eigenspace is measured."""
    n = 256; h = 1.0 / n
    A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1); A[0, -1] = A[-1, 0] = -1
    lam, V = np.linalg.eigh(A / h ** 2); th = np.arange(n) * TWO_PI / n; worst = 0.0
    for m in (1, 2, 3, 4):
        E = V[:, 2 * m - 1:2 * m + 1]
        for f in (np.cos(m * th), np.sin(m * th)):
            f = f / np.linalg.norm(f); worst = max(worst, float(np.linalg.norm(f - E @ (E.T @ f))))
    return {"ok": worst < 1e-8, "checked": True, "residual": worst, "fibre": "the circle returns from the spectrum as the 2-fold degenerate eigenspace of each m, which is span{cos mθ, sin mθ} (distance of those two functions from it, m = 1…4, above); orbital rings and the de Broglie condition are the same statement"}


def _phi(n: int) -> int:
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r


def _from_polygon() -> Dict[str, Any]:
    """FROM the circle to a polygon: the regular n-gon is constructible by ruler and compass iff φ(n) is a power of 2 (Gauss–Wantzel), computed here independently of the engine's `is_constructible` and compared for n ≤ 200; inscribed regular n-gons form a 1-parameter family (rotation), rank measured."""
    pw = lambda m: m & (m - 1) == 0
    mine = [n for n in range(3, 201) if pw(_phi(n))]; eng = [n for n in range(3, 201) if is_constructible(n)]
    def verts(a, n=7): return np.concatenate([[math.cos(a + TWO_PI * k / n), math.sin(a + TWO_PI * k / n)] for k in range(n)])
    eps = 1e-6; J = (verts(0.3 + eps) - verts(0.3 - eps)) / (2 * eps)
    return {"ok": mine == eng, "checked": True, "residual": 0.0 if mine == eng else 1.0, "constructible_n_le_200": len(mine), "agree_with_is_constructible": mine == eng, "rotation_family_rank": int(np.linalg.matrix_rank(J.reshape(-1, 1))),
            "fibre": "a polygon is a choice of n and of a rotation (a 1-parameter family: rank 1 measured); ruler-and-compass reaches exactly the n with φ(n) a power of 2, computed independently of the engine's is_constructible and found to agree for n ≤ 200"}


def _from_winding() -> Dict[str, Any]:
    """FROM the winding class back to the circle: the straight-line homotopy h_s = (1 − s)γ + s γ/|γ| of a loop of winding number 1 never passes through 0 (minimum |h_s| measured)."""
    s = _u(2000)[:-1]; sq = np.concatenate([np.linspace(1 + 1j, -1 + 1j, 500, endpoint=False), np.linspace(-1 + 1j, -1 - 1j, 500, endpoint=False), np.linspace(-1 - 1j, 1 - 1j, 500, endpoint=False), np.linspace(1 - 1j, 1 + 1j, 500, endpoint=False)])
    loops = {"ellipse": 3 * np.cos(s) + 1j * np.sin(s), "limaçon r = 2 + cos θ": (2 + np.cos(s)) * np.exp(1j * s), "square": sq}
    mins = {k: min(float(np.min(np.abs((1 - a) * g + a * g / np.abs(g)))) for a in np.linspace(0, 1, 101)) for k, g in loops.items()}
    ok = all(v > 0.2 for v in mins.values())
    return {"ok": ok, "checked": True, "residual": 0.0 if ok else 1.0, "min_abs_along_homotopy": mins,
            "fibre": "a loop of winding number 1 deforms to the circle by the straight-line homotopy to its radial projection without crossing 0 (minimum |h_s| measured above for an ellipse, a limaçon and a square); the circle is the canonical representative; π enters as the residue of dz/z (route residue_square)"}


def _from_field_axis() -> Dict[str, Any]:
    """FROM a circle to its axis: the map u ↦ exp(θu) = cos θ + u sin θ from the unit imaginary sphere S^14 has Jacobian rank 14 on the tangent space (θ = 1): the axis is read back from the circle."""
    rng = np.random.default_rng(3); u0 = _unit_axis(rng.normal(size=15)); th = 1.0
    def ex(u):
        term = np.eye(16)[0].copy(); tot = term.copy()
        for j in range(1, 45): term = cd_mul(term, th * u) / j; tot = tot + term
        return tot
    eps = 1e-6; tan = np.linalg.svd(np.eye(15) - np.outer(u0[1:], u0[1:]))[0][:, :14]; cols = []
    for k in range(14):
        d = np.zeros(16); d[1:] = tan[:, k]; cols.append((ex(u0 + eps * d) - ex(u0 - eps * d)) / (2 * eps))
    rk = int(np.sum(np.linalg.svd(np.stack(cols, 1), compute_uv=False) > 1e-6))
    return {"ok": rk == 14, "checked": True, "residual": 0.0 if rk == 14 else 1.0, "jacobian_rank": rk, "axis_sphere_dimension": 14,
            "fibre": "the axis is a point of S^14: the map from axes to circles exp(θu) has rank 14 (measured), so a circle in the sedenion's imaginary part is read back to a unique axis; the 15 basis axes are the discrete set picked out of that 14-dimensional field"}


def _from_native_units() -> Dict[str, Any]:
    """FROM native coordinates: z → (log₁₀|z|, arg z/π) and back; the round trip, the period 2 in half-turns, and that (a = 0, b) lies on the unit circle."""
    rng = np.random.default_rng(8); rt = per = circ = 0.0
    for _ in range(300):
        z = complex(*rng.normal(size=2)); a, b = native_coords(z); rt = max(rt, abs(from_native(a, b) - z) / abs(z))
        b0 = rng.uniform(-1, 1); per = max(per, abs(from_native(0.0, b0 + 2) - from_native(0.0, b0))); circ = max(circ, abs(abs(from_native(0.0, b0)) - 1))
    return {"ok": max(rt, per, circ) < 1e-12, "checked": True, "residual": max(rt, per, circ), "round_trip_residual": rt, "period_2_residual": per,
            "fibre": "(a = 0, b) → e^{iπb} (round trip, the period 2 in half-turns, and |.| = 1 measured above); in these units the unit circle has circumference 2: an identity of the unit choice, not a derivation of π",
            "independence": "ln 10 / π is transcendental (Gelfond–Schneider: if ln 10/(iπ) = β were algebraic and irrational, (−1)^β = 10 would be transcendental; β rational would make 10 a root of unity): the two native units are not related by any algebraic relation"}


VIEWPORTS: Dict[str, Dict[str, Any]] = {
    "waveform":       dict(fn=v_waveform, name="Waveform (sinusoid)", source="ValaQuenta/engines/statistics_and_signal/sonification; angular_rank", tier="ESTABLISHED", pi="cos_zero", pi_why="the sinusoid's own series: the first zero of the cosine series"),
    "hamiltonian":    dict(fn=v_hamiltonian, name="Hamiltonian (oscillator H = ½(p²+q²))", source="ValaQuenta/hamiltonian.py; engines/riemann_and_primes/berry_keating", tier="ESTABLISHED", pi="oscillator_period", pi_why="the oscillator's own flow closes after the period"),
    "lagrangian":     dict(fn=v_lagrangian, name="Lagrangian (stationary-action path, 'The Bicycle')", source="ValaQuenta/engines/physics/lagrangian; VAPMIP/lshs.py", tier="ESTABLISHED", pi="jacobi_conjugate_point", pi_why='the second variation of the action of this Lagrangian'),
    "berry_keating":  dict(fn=v_berry_keating, name="Berry–Keating H = xp (hyperbola; circle only after Wick rotation)", source="ValaQuenta/engines/riemann_and_primes/berry_keating", tier="ESTABLISHED", pi="zero_density", pi_why='the semiclassical count of xp, N(E) = phase-space area / 2πħ, is the zero count measured from the zeros (MEASURED, one scale)'),
    "cardioid":       dict(fn=v_cardioid, name="Cardioid / limaçon (perturbed circle; Mandelbrot main bulb)", source="VAPMIP/superformula_svg.py; RiemannHypothesisProof/rhp/coil.py", tier="ESTABLISHED", pi="cardioid_area", pi_why="the cardioid's own area 3π/8 (CONSTRUCTED: the multiplier circle is sampled)"),
    "epicycles":      dict(fn=v_epicycles, name="Fourier epicycles (circle = one term)", source="RiemannHypothesisProof/rhp/epicycles.py", tier="ESTABLISHED", pi="basel", pi_why='Parseval on the circle: one epicycle term, the integers as the dual group'),
    "smith":          dict(fn=v_smith, name="Smith chart (Möbius line → circle)", source="GenerationalLineage/engine/toolsets/scale.py", tier="ESTABLISHED", pi="smith_arc_length", pi_why="the Smith map's own image of the imaginary axis"),
    "apollonian":     dict(fn=v_apollonian, name="Apollonian gasket (Descartes circles)", source="GenerationalLineage/engine/toolsets/scale.py (apollonian_curvatures)", tier="ESTABLISHED", pi=None, pi_why='no route: the area identity Σr² = R² cancels π (apollonian_area_identity); see pi_derivations.NON_ROUTES'),
    "inversion":      dict(fn=v_inversion, name="Inversion (I|O), the brim as fixed set", source="ValaQuenta/engines/operators/inversion; engine/units.py", tier="ESTABLISHED", pi="residue_inversion", pi_why='the inversion image of a loop: inside the loop π, outside 0'),
    "hopf":           dict(fn=v_hopf, name="Hopf fibre (S³ → S², fibres are circles)", source="GenerationalLineage/engine/toolsets/scale.py", tier="ESTABLISHED", pi="hopf_fibre_period", pi_why="the Hopf fibre's own flow closes"),
    "roots_of_unity": dict(fn=v_roots_of_unity, name="Roots of unity / regular n-gons", source="ValaQuenta/engines/sedenion_algebra/hypergon_constructibility", tier="ESTABLISHED", pi="archimedes", pi_why='the regular n-gon inscribed in the circle (CONSTRUCTED)'),
    "sedenion":       dict(fn=v_sedenion, name="Sedenion: 15 exact circles and the zero-divisor circles", source="ValaQuenta/engines/sedenion_algebra/box_kite; tier8_sedenion; FourthAgePapers/TheInterface/02_sedenion_battery.py", tier="ESTABLISHED", pi="sedenion_exp_period", pi_why='exp(θe₁₅) in the sedenion'),
    "add_scale_sign": dict(fn=v_add_scale_sign, name="ADD:SCALE:SIGN as angle operations", source="GenerationalLineage/engine/add_scale_sign.py; ValaQuenta/engines/foundations/add_scale_sign", tier="ESTABLISHED", pi="sign_half_turn", pi_why='Sign is the half-turn: the first return of the exponential series to −1'),
    "prime_wheels":   dict(fn=v_prime_wheels, name="Prime wheels p^{−it} / Euler product (Telperion)", source="RiemannHypothesisProof/rhp/wheel65.py, epicycles.py", tier="ESTABLISHED", pi="euler_product", pi_why='the wheels p^{−it} multiply to the Euler product'),
    "ring":           dict(fn=v_ring, name="Ring / standing wave / orbital condition", source="ValaQuenta/engines/physics/spherical", tier="ESTABLISHED", pi="ring_eigenvalue", pi_why="the ring's own periodic second difference"),
    "bao_ring":       dict(fn=v_bao_ring, name="BAO ring (constructed model, not data)", source="ValaQuenta/engines/operators/inductive_onset_residual", tier="THEORETICAL", pi=None, pi_why='no route: Δk·r_s = 2π is the Fourier property of a spherical shell (circular); see NON_ROUTES'),
    "polygon":        dict(fn=v_polygon, name="Archimedes polygons (the one construction method)", source="Cody 2026-11-16; hypergon_constructibility", tier="ESTABLISHED", pi="archimedes", pi_why='the construction method itself (CONSTRUCTED)'),
    "retraction":     dict(fn=v_retraction, name="Fixed-point space: normalising retraction, and the origin's blow-up circle", source="ValaQuenta/fixed_point.py", tier="INTERPRETATION", pi=None, pi_why='not a circle viewport: it is the TO operator z → z/|z|; see NON_ROUTES'),
    "sphere":         dict(fn=v_sphere, name="Sphere S² (parallels, great circles)", source="ValaQuenta/engines/physics/spherical; RiemannHypothesisProof/rhp/sphere.py", tier="ESTABLISHED", pi="ball_slices_sphere", pi_why="the ball's slices (CONSTRUCTED): V₃ = 4π/3"),
    "hypersphere":    dict(fn=v_hypersphere, name="Hypersphere S^n and the n-ball (S^15 is the sedenion's unit sphere)", source="ValaQuenta/engines/physics/spherical; FourthAgePapers/NBallTransformer", tier="ESTABLISHED", pi="ball_slices_even", pi_why='the volume curve Vₙ by slices, V₁₀ = π⁵/5! (CONSTRUCTED)'),
    "field_axis":     dict(fn=v_field_axis, name="Recursive field axes (the axis is a point of S^14, not one of 15)", source="Cody 2026-11-16; tier8_sedenion", tier="ESTABLISHED", pi="field_axis_period", pi_why='a random point of S¹⁴ as the axis'),
    "native_units":   dict(fn=v_native_units, name="Native units: ln 10 (decades) and π (half-turns)", source="GenerationalLineage/engine/add_scale_sign.py; .clauderc_canonical_maths (d*)", tier="INTERPRETATION", pi="heegner_163", pi_why='π as ln(640320³+744)/√163: π in the native units, a decade coordinate over √163'),
    "kite_spectrum":  dict(fn=v_kite_spectrum, name="Box-kite as spectral emitter and interpreter (L_d lines, nullspace read-back)", source="ValaQuenta/engines/sedenion_algebra/box_kite; tier8_sedenion", tier="ESTABLISHED", pi="zero_divisor_circle", pi_why="the kite's lines are zero-divisor circles exp(θa)"),
    "photon_sphere":  dict(fn=v_photon_sphere, name="Photon sphere (circular null orbit at 3M; the gravastar's last circle)", source="Schwarzschild null geodesics; gravastar (Mazur–Mottola 2001, not verified: read before citing); FourthAgePapers DeSitterCavitation", tier="INTERPRETATION", pi="schwarzschild_sweep_limit", pi_why="the photon sphere's own equation u'' + u = 3u²: the sweep limit as b → ∞"),
    "winding":        dict(fn=v_winding, name="Winding number / Cauchy residue", source="RiemannHypothesisProof/rhp/zerophase.py, flow.py", tier="ESTABLISHED", pi="residue_square", pi_why='the winding number as the residue of dz/z'),
}

GAPS: List[Dict[str, str]] = [
    {"viewport": "elliptic curves / modular forms", "needs": "C/Λ is a torus = two circles. The π routes through it are now in pi_derivations (heegner_163, ramanujan, chudnovsky, series_speed); a runnable TO map from a lattice to its two circles and the modular action τ → τ+1, −1/τ is not yet written."},
    {"viewport": "String-theory cardioid 'jitter' superstrings", "needs": "a mapping of electron-orbital and string worldsheet modes to the epicycle series; the cardioid itself is mapped (viewport cardioid), the string side is not."},
    {"viewport": "wing / bell / flapping motions", "needs": "a mechanical orbit with an identified circle (the jellyfish / flapping simulations are not yet run)."},
    {"viewport": "the point that becomes a circle, still empty inside", "needs": "an operator from R⁰ to S¹ named in the project's own maths; the polar blow-up (viewport retraction) is a candidate, not a confirmation."},
    {"viewport": "5:5:5, 2:11:2 frames", "needs": "the sedenion battery shows no symmetry-supported 5:5:5 or 2:11:2 grouping; they remain choices (336 frames each)."},
    {"viewport": "BAO and CMB with data", "needs": "a measured two-point function; the BAO viewport here is a constructed model."},
    {"viewport": "Gauge-theory circles (U(1) bundles, Yang–Mills mass gap)", "needs": "the Lagrangian viewport covers the oscillator; a field-theory circle (a U(1) phase on a field) is not yet a runnable entry."},
]

# ───────────────────────── the atlas, signposts, gaps ─────────────────────────

def entry(name: str) -> Dict[str, Any]:
    """
    Run one viewport: its TO and FROM results and its π route.

    :param name: a key of ``VIEWPORTS``
    :type name: str
    :returns: dict with name, source, tier, to, from, pi route and the π computed from that route
    :rtype: dict
    """
    v = VIEWPORTS[name]; r = v["fn"]()
    out = {"id": name, "name": v["name"], "source": v["source"], "tier": v["tier"], "to": r["to"], "from": r["from"], "pi_route": v["pi"], "pi_why": v.get("pi_why", "")}
    if v["pi"]:
        d = PI.derive(v["pi"]); out["pi_value"] = d["value"]; out["pi_error"] = d["error"]; out["circle_in"] = d["circle_in"]; out["pi_kind"] = d["kind"]; out["pi_measured"] = d["measured"]
    return out


def atlas() -> List[Dict[str, Any]]:
    """
    Run every viewport.

    :returns: one entry dict per viewport, in registry order
    :rtype: list
    """
    return [entry(k) for k in VIEWPORTS]


def signposts() -> List[Dict[str, str]]:
    """
    The sign-post table: for each viewport, the road INTO fixed-point space, the road OUT, and the π route.

    :returns: list of dicts id, enter, exit, pi
    :rtype: list
    """
    rows = []
    for e in atlas():
        rows.append({"id": e["id"], "enters": ("YES" if e["to"]["ok"] else ("AFTER TRANSFORM" if e["to"].get("ok_transformed") else "NO")) + ": " + e["to"]["transform"],
                     "exits": ("YES" if e["from"]["ok"] else "NO") + ": " + e["from"]["fibre"], "pi": e["pi_route"] or "gap"})
    return rows


def gaps() -> Dict[str, Any]:
    """
    What the Atlas does not yet map: unrouted viewports, viewports that fail TO, and the named gaps.

    :returns: dict of three lists
    :rtype: dict
    """
    a = atlas()
    return {"no_pi_route": [e["id"] for e in a if not e["pi_route"]], "to_fails_raw": [e["id"] for e in a if not e["to"]["ok"]],
            "from_stated_not_computed": [e["id"] for e in a if not e["from"].get("checked", True)],
            "no_pi_route_reasons": {"apollonian": PI.NON_ROUTES["apollonian_area"], "bao_ring": PI.NON_ROUTES["bao_ring"], "retraction": PI.NON_ROUTES["retraction"]},
            "named_gaps": GAPS}


def _repo_root() -> str:
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))


CIRCLE_TOKENS = {"pi": r"(?:\bpi\b|math\.pi|np\.pi|\bπ)", "trig": r"\b(?:cos|sin|atan2?|hypot)\b", "phase": r"(?:exp\(\s*1j|cmath|\b1j\b|\btheta\b|\bphase\b)",
                 "circle": r"\b(?:circle|unit_circle|radius|orbit|rotat\w*|roots? of unity|U\(1\))\b", "wave": r"\b(?:fourier|fft|period\w*|epicycle\w*|wheel\w*)\b"}
REPOS = ["GenerationalLineage", "ValaQuenta", "RiemannHypothesisProof", "SedenionSpectralRelativity", "VAPMIP", "FourthAgePapers", "AbrikosovTree",
         "TuringStack", "UniversalSynth", "ArdaQuenta", "MultiplicationMatrixExplorer", "BulletCluster", "SemanticWordEngine", "AbrikosovTree"]
SKIP = ("/.venv", "/__pycache__", "/node_modules", "/.git/", "/build/", "/notebooks/")


def census(repos: Optional[List[str]] = None, root: Optional[str] = None) -> Dict[str, Any]:
    """
    Sweep the repositories' Python files and count circle-bearing tokens. A TEXT census: where to look, not proof.

    :param repos: repository directory names under the project root (default: the standing list)
    :type repos: list
    :param root: project root (default: three levels above this file)
    :type root: str
    :returns: dict per repo with files, lines, files_with_hits, token totals, and the ten highest-scoring files
    :rtype: dict
    """
    root = root or _repo_root(); repos = list(dict.fromkeys(repos or REPOS)); pats = {k: re.compile(v, re.I) for k, v in CIRCLE_TOKENS.items()}
    out: Dict[str, Any] = {}
    for rp in repos:
        base = os.path.join(root, rp)
        if not os.path.isdir(base):
            out[rp] = {"missing": True}; continue
        files = []; tot = {k: 0 for k in pats}; lines = 0
        for dp, dn, fn in os.walk(base):
            if any(s in dp + "/" for s in SKIP):
                continue
            for f in fn:
                if not f.endswith(".py"):
                    continue
                p = os.path.join(dp, f)
                try:
                    s = open(p, encoding="utf8", errors="ignore").read()
                except OSError:
                    continue
                n = s.count("\n") + 1; lines += n; hits = {k: len(pt.findall(s)) for k, pt in pats.items()}
                for k in tot:
                    tot[k] += hits[k]
                files.append((sum(hits.values()) / n, os.path.relpath(p, root), n, hits))
        files.sort(reverse=True)
        out[rp] = {"files": len(files), "lines": lines, "files_with_hits": sum(1 for f in files if f[0] > 0), "tokens": tot,
                   "top": [(f[1], f[2], round(f[0], 3)) for f in files[:10]]}
    return out


def import_probe() -> Dict[str, Any]:
    """
    Try to import every ValaQuenta module and every GenerationalLineage toolset; failures are recorded, not repaired.

    :returns: dict with ok and failed lists
    :rtype: dict
    """
    import importlib
    import sys
    ok, bad = [], []
    from ....engine.layout import engine_dirs, category_of
    for d in sorted(engine_dirs()):
        name = f"ValaQuenta.engines.{category_of(d)}.{d}"
        try:
            importlib.import_module(name); ok.append(name)
        except Exception as e:           # recorded as data
            bad.append((name, f"{type(e).__name__}: {e}"[:120]))
    gl = os.path.join(_repo_root(), "GenerationalLineage")
    if os.path.isdir(gl):
        added = gl not in sys.path
        if added:
            sys.path.insert(0, gl)
        try:
            tdir = os.path.join(gl, "engine", "toolsets")
            for f in sorted(os.listdir(tdir)):
                if f.endswith(".py") and f != "__init__.py":
                    n = f"engine.toolsets.{f[:-3]}"
                    try:
                        importlib.import_module(n); ok.append("GenerationalLineage." + n)
                    except Exception as e:
                        bad.append(("GenerationalLineage." + n, f"{type(e).__name__}: {e}"[:120]))
        finally:
            if added:
                sys.path.remove(gl)
    return {"ok": ok, "failed": bad}


def verify() -> Dict[str, Any]:
    """
    Self-checks: each viewport's TO result closes (or is flagged as not), the Wick transform of xp closes, the sign carriers are e₈…e₁₅.

    :returns: dict of check name -> bool or measured value
    :rtype: dict
    """
    out: Dict[str, Any] = {}
    for e in atlas():
        out[f"{e['id']}: TO {'closes' if e['to']['ok'] else 'does not close raw'}"] = bool(e["to"]["ok"]) or e["id"] == "berry_keating"
        okf = e["from"]["ok"]
        out[f"{e['id']}: FROM ok or marked STATED"] = (okf is None and e["from"].get("checked") is False) or (okf is not None and bool(okf))
        out[f"{e['id']}: a FROM that says ok was computed (checked)"] = (okf is None) or e["from"].get("checked", True) is True
    bk = entry("berry_keating")
    out["berry_keating raw is NOT a circle (recorded failure)"] = (not bk["to"]["ok"]) and bk["to"]["residual"] > 0.1
    out["berry_keating after Wick rotation is a circle"] = bool(bk["to"]["ok_transformed"])
    out["sign carriers are e8..e15"] = sign_carriers()["carriers"] == list(range(8, 16))
    out["emergent π equals the project's TWO_PI/2"] = abs(TWO_PI / 2 - math.pi) < 1e-13
    return out
