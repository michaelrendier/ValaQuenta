r"""
ValaQuenta.engines.riemann_and_primes.berry_keating.maths
=========================================================
H_NN candidate operator, d\* gap workbench, T coordinate scaffold.

Open Problems::

  Open Problem 2: d* gap — algebraic derivation of 0.00070 gap
  Open Problem 3: T coordinate map — xp Hamiltonian T scaffold
  RESOLVED — T_transform = Eichler-Shimura = Wiles 1995 (CLOSED Second Age)

Berry-Keating spectral value::

  d* = 0.24600  (from xp Hamiltonian literature)
  d* × ln(10) = 0.56644
  Ω  = 0.56714329...
  gap = |Ω - d*×ln(10)| = 0.000707  (OPEN — no closed form known)

H_NN candidate::

  H_NN = -i·ħ_NN·(x·∂_x + ∂_x·x) / 2   (symmetric xp operator)
  Eigenvalues: E_n = ħ_NN · (n + 1/2)   (harmonic oscillator spectrum)

T coordinate map::

  T: x → x·e^{i·d*·ln(x)}   (scaffolded — formal definition open)

Version: 0.2 (Clean House pass 2026-11-29; the lines marked RETRACTED below are kept as written)

Clean House 2026-11-29, what was found (ACA-007; family of ACA-001 and ACA-006)::

  RETRACTED  "RESOLVED — T_transform = Eichler-Shimura = Wiles 1995 (CLOSED Second Age)":
             no code in this engine relates T to Eichler-Shimura or Wiles; the status was written above the evidence (T9).
  RETRACTED  "H_NN ... Eigenvalues: E_n = hbar_NN (n + 1/2) (harmonic oscillator spectrum)": the dilation generator has a
             continuous spectrum; see dilation_spectrum() (computed: the spacing is 2π/L and goes to 0 as the box grows).
  RETRACTED  "d* = 0.24600 (from xp Hamiltonian literature)" and the gap 0.000707 as "OPEN, no closed form known":
             the gap is the rounding of 0.246 (ACA-001); nothing in this module derives 0.246 from xp.
  COMPUTED   xp_cutoff_count() and count_comparison(): the phase-space area under xp < E with cutoffs, divided by 2πħ,
             against the Riemann-von Mangoldt smooth count (from θ(T), mpmath) and against the zeros in the bundled data.
             The difference of the first two tends to 1/8 (measured, not assumed).

The statement of the Riemann hypothesis is not decided by this engine. It is a computer-science engine; its functions
compute the quantities named, and the 3,066 zeros it reads are a data file (pi_derivations/data/zeros_1_to_3600.csv).
"""

import math
from fractions import Fraction
from typing import Dict, List, Any, Optional, Tuple


# ── Constants ──────────────────────────────────────────────────────────────────

D_STAR_SPEC  = 0.24600                        # BK spectral — ACTIVE
A_PI     = 0.56714329040978384            # A_π
LN10         = math.log(10.0)
D_STAR_TAUT  = A_PI / LN10               # tautological — reference only
GAP          = abs(A_PI - D_STAR_SPEC * LN10)   # = 0.000707
PHI          = (1 + math.sqrt(5)) / 2
PI           = math.pi


# ── d* gap workbench ───────────────────────────────────────────────────────────

def d_star_gap_report() -> Dict[str, Any]:
    r"""
    RETRACTED 2026-11-29 (ACA-001 family): the "gap" is |Ω − 0.246·ln 10|, the rounding of d*; it is not an open problem
    of this engine. Kept as written below; its result dict carries ``retracted``.

    Complete d\* gap workbench.

    TWO d\* VALUES — do not conflate::

      d*_spec  = 0.24600   (BK spectral, active)
      d*_taut  = Ω/ln(10)  (tautological reference — gap = 0 by construction)

    The 0.000707 gap is the priority open problem.
    No closed-form expression is currently known.
    """
    d_spec_x_ln10 = D_STAR_SPEC * LN10
    return {
        'd_star_spec'      : D_STAR_SPEC,
        'd_star_taut'      : D_STAR_TAUT,
        'ln_10'            : LN10,
        'omega_zs'         : A_PI,
        'd_star_x_ln10'    : d_spec_x_ln10,
        'gap'              : GAP,
        'gap_taut'         : 0.0,
        'status'           : 'OPEN — algebraic derivation needed',
        'retracted'        : 'ACA-001 family: the gap is the rounding of d*_spec = 0.246 (the Higgs VEV in TeV), see ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md',
        'candidate_1_W'    : 1.0 / lambert_W_approx(math.e**3),  # rejected: off by ~643
        'candidate_1_phi'  : 1.0 / (PHI * LN10),
        'candidate_notes'  : '1/W(e^3) rejected. 1/(phi*ln10) = 0.2418 — close but gap remains.',
        'latex'            : r'd^*\times\ln10\approx\Omega\quad(\Delta\approx0.000707)',
    }


def lambert_W_approx(x: float) -> float:
    """
    Approximate the Lambert W function W(x), the solution of W·e^W = x, by Newton iteration.

    :param x: argument; non-positive x returns 0.0
    :returns: W(x)
    """
    if x <= 0:
        return 0.0
    w = math.log(x + 1)
    for _ in range(50):
        ew = math.exp(w)
        w -= (w * ew - x) / (ew * (w + 1) + 1e-30)
    return w


def two_loop_mass_gap_candidate(alpha_floor: float = 1.0 / 137.035999,
                                omega: float = A_PI,
                                p: float = 4.0 / 3.0) -> Dict[str, Any]:
    """
    RETRACTED 2026-11-29 (ACA-001 family): aimed at the 0.000707 "gap", which is a rounding; the cited source (a Gemini
    synthesis, "Addendum IV §VI") was not read. Kept as written below.

    Lambert W two-loop beta function path for mass gap m.

    From SF-QFT (Scale Factorized QFT), the two-loop running coupling in
    massless Yang-Mills is:

    ::

        α_ρ = 2 / W(π/e · (8ρ / (m · (1 − 2/p)²)))

    Setting α_ρ = α_floor (SMIP domain floor) at ρ = A_π (domain ceiling),
    we solve for m:

    ::

        W_arg = π/e · (8 · Ω / (m · (1 − 2/p)²))
        W_val = 2 / α_floor
        m = 8 · Ω · π / (e · (1 − 2/p)² · exp(W_val) / W_val)

    The (1 − 2/p)² factor with p = 4/3 (holographic/unification exponent)::

        (1 − 2/(4/3))² = (1 − 3/2)² = (−1/2)² = 1/4

    So:  W_arg = π/e · (32ρ/m)

    ::

         W_val = 2/α_floor ≈ 274.07

    Solving  W(x)·e^{W(x)} = x  with W(x) = W_val::

         m = 32 · Ω · π / (e · W_val · exp(W_val))

    This m is an ultra-small number (exp(274) in denominator) — not the
    physical mass gap directly, but establishes the scale hierarchy.
    The physical gap is the ratio m/Ω evaluated at the conformal boundary.

    Status: CANDIDATE PATH — not yet evaluated as closed form for 0.00070 gap.
    From Addendum IV §VI (Gemini deep-research synthesis).

    :param alpha_floor: α at the SMIP domain floor
    :param omega: A_π, the domain ceiling
    :param p: holographic/unification exponent
    :returns: dict with the candidate mass gap m and how far it sits from the target
    """
    W_val  = 2.0 / alpha_floor                       # ≈ 274.07
    factor = (1.0 - 2.0 / p) ** 2                   # = 1/4 for p=4/3
    # m from the transcendental equation (see docstring)
    # m = 32·Ω·π / (e · W_val · exp(W_val))  — astronomically small
    try:
        m = 32.0 * omega * PI / (math.e * W_val * math.exp(min(W_val, 700)))
    except OverflowError:
        m = 0.0

    # More useful: the gap-scale ratio
    ratio = abs(GAP / omega) if omega else 0.0

    # Alternative: solve for m such that the two-loop coupling at ρ = α_floor
    # equals A_π. This gives a different (physically meaningful) m:
    #   α_floor = 2 / W(32 · Ω / m)  →  W(32·Ω/m) = 2/α_floor
    #   32·Ω/m · exp(32·Ω/m) does not close simply.
    # The W-branch inversion:  32·Ω/m = W_val·exp(W_val) ≈ W_val·e^274
    # This path does not yield m ≈ 0.00070 in isolation — it requires
    # additional physical input (the mass gap sets an absolute scale, not
    # a pure coupling ratio). Flagged for second-age evaluation.

    return {
        'path'       : 'two_loop_lambert_W',
        'source'     : 'SF-QFT two-loop beta function (Addendum IV §VI)',
        'W_val'      : W_val,
        'p_exponent' : p,
        'factor_1m2p': factor,
        'm_raw'      : m,
        'gap_ratio'  : ratio,
        'status'     : 'CANDIDATE — scale hierarchy established, closed form for 0.00070 not yet found',
        'latex'      : r'\alpha_\rho = \frac{2}{W\!\left(\frac{\pi}{e}\cdot\frac{8\rho}{m(1-2/p)^2}\right)}',
    }


def lambert_tsallis_Wq_candidate(q: float = 1.1,
                                 z: float = None) -> Dict[str, Any]:
    """
    RETRACTED 2026-11-29 (ACA-001 family): aimed at the 0.000707 "gap", which is a rounding; the first-order correction is
    a placeholder, not a derivation. Kept as written below.

    Lambert-Tsallis W_q function candidate for the 0.00070 gap.

    The W_q function is the solution to  W_q(z) ⊗_q exp_q(W_q(z)) = z,
    where ⊗_q is the Tsallis q-product:  x ⊗_q y = [x^(1-q) + y^(1-q) - 1]^(1/(1-q))

    When q → 1, W_q → standard Lambert W.
    W_q encodes broken statistical symmetry — relevant when the SMIP vacuum
    has non-extensive entropy (sedenion layer, zero-divisor boundary).

    At q = 1.1, W_q(1) differs from W(1) = A_π by a correction term
    that may encode the 0.00070 gap.

    Approximation:  W_q(z) ≈ W(z) + (q-1)·correction(z) + O((q-1)²)

    The first-order correction to W(z) at z = 1::

        W(1) = A_π ≈ 0.56714
        dW_q/dq |_{q=1} = ?   (not yet derived)

    This is a candidate approach, not an evaluation.
    Source: Gemini deep-research synthesis.

    :param q: Tsallis index; q → 1 recovers the standard Lambert W
    :param z: argument; None uses A_π
    :returns: dict with W_q(z) and the comparison with the target gap
    """
    z_val  = z if z is not None else math.e  # W(e) = 1 exactly
    W_std  = lambert_W_approx(z_val)

    # First-order Tsallis correction (placeholder — formal derivation open)
    # The q-exponential: exp_q(x) = [1 + (1-q)·x]^(1/(1-q))
    # At q=1.1, z=e: exp_q(W_std) deviates from e by ~(q-1)·W_std·e ≈ 0.1·0.567·e
    correction_approx = (q - 1.0) * W_std * math.exp(W_std)
    W_q_approx = W_std - correction_approx / (1.0 + W_std)  # Newton-step estimate

    gap_to_target = abs(W_q_approx - W_std - GAP)

    return {
        'path'             : 'lambert_tsallis_W_q',
        'source'           : 'Lambert-Tsallis W_q generalization (Addendum IV §VI)',
        'q'                : q,
        'z'                : z_val,
        'W_std'            : W_std,
        'W_q_approx'       : W_q_approx,
        'correction'       : W_q_approx - W_std,
        'gap_target'       : GAP,
        'gap_to_target'    : gap_to_target,
        'status'           : 'CANDIDATE — first-order only; formal W_q derivation needed',
        'latex'            : r'W_q(z)\otimes_q \exp_q(W_q(z))=z,\quad q\to 1\Rightarrow W_1=W',
    }


def gap_candidates(d_star: float = D_STAR_SPEC) -> List[Dict[str, Any]]:
    r"""
    RETRACTED 2026-11-29 (T6, no look-elsewhere count): eleven elementary expressions tried against a target that is itself
    a rounding; "better" only says an expression is nearer to it. Kept as written below.

    Generate candidate expressions for d\* from elementary constants.
    Each candidate is evaluated and gap from Ω computed.

    :param d_star: the d* the candidates are compared against
    :returns: one dict per candidate expression, with its value and its distance from Ω
    """
    candidates = []
    Ω = A_PI
    ln10 = LN10

    exprs = [
        ('1/(4*pi)',          1.0 / (4 * PI)),
        ('1/(pi+phi)',        1.0 / (PI + PHI)),
        ('phi/(4*pi)',        PHI / (4 * PI)),
        ('ln(phi)/pi',       math.log(PHI) / PI),
        ('1/ln(10^2)',       1.0 / math.log(100)),
        ('Omega/ln(10)',     Ω / ln10),                # tautological
        ('(pi-phi)/pi^2',   (PI - PHI) / PI**2),
        ('sqrt(5)/20',      math.sqrt(5) / 20),
        ('1/(2*e)',          1.0 / (2 * math.e)),
        ('ln(2)/(pi+1)',    math.log(2) / (PI + 1)),
        # Two-loop Yang-Mills Lambert W path (Addendum IV §VI, 2026-05-07)
        # α_ρ = 2/W(32Ω/m) at domain floor — m sets absolute scale, not ratio
        # Candidate: if gap = m/Ω, need m = 0.00070 · Ω ≈ 0.000397
        # Not yet reducible to elementary constant expression
        ('gap/Omega (scale ratio)', GAP / Ω),
    ]
    for name, val in exprs:
        gap_val = abs(Ω - val * ln10)
        candidates.append({
            'expression': name,
            'value'     : val,
            'x_ln10'    : val * ln10,
            'gap'       : gap_val,
            'better'    : gap_val < GAP,
        })

    candidates.sort(key=lambda c: c['gap'])
    return candidates


# ── H_NN candidate operator ────────────────────────────────────────────────────

def h_nn_eigenvalues(hbar_nn: float, n_max: int = 10) -> Dict[str, Any]:
    """
    RETRACTED 2026-11-29 (ACA-007): the spectrum below is a harmonic-oscillator ladder. The symmetric xp operator is the
    dilation generator, whose spectrum on the line is continuous (eigenfunctions x^(−1/2 + iE/ħ)); use dilation_spectrum().
    The returned mean spacing is ħ by construction and is unrelated to the spacing of the zeros (see count_comparison()).

    H_NN = -i·ħ_NN·(x·∂_x + ∂_x·x)/2   symmetric xp operator.

    Eigenvalues (harmonic oscillator approximation)::

      E_n = ħ_NN · (n + 1/2)   for n = 0, 1, 2, ...

    The Riemann zeros are conjectured to be eigenvalues of an operator
    of this form (Berry-Keating conjecture).

    :param hbar_nn: ħ_NN
    :param n_max: number of levels
    :returns: dict with E_n = ħ_NN·(n + ½) for n < n_max
    """
    eigenvalues = [hbar_nn * (n + 0.5) for n in range(n_max + 1)]
    # Spacing between consecutive eigenvalues (should relate to Riemann zeros)
    spacings = [eigenvalues[i+1] - eigenvalues[i] for i in range(len(eigenvalues)-1)]
    mean_spacing = sum(spacings) / len(spacings) if spacings else 0.0

    return {
        'hbar_nn'    : hbar_nn,
        'eigenvalues': eigenvalues,
        'spacings'   : spacings,
        'mean_spacing': mean_spacing,
        'n_max'      : n_max,
        'note'       : 'Harmonic oscillator approx — full xp spectrum is open',
        'retracted'  : 'ACA-007: the xp (dilation) operator has a continuous spectrum; this ladder is not its spectrum. See dilation_spectrum().',
        'latex'      : r'H_{NN}=-i\hbar_{NN}\frac{x\partial_x+\partial_x x}{2},\quad E_n=\hbar_{NN}(n+\tfrac{1}{2})',
    }


def xp_spectrum_discrete(hbar_nn: float, x_min: float = 0.1,
                           x_max: float = 10.0, n_pts: int = 64) -> Dict[str, Any]:
    """
    Discrete evaluation of xp = x·p potential landscape.

    H_xp(x) = x · p(x)  where p(x) = -i·ħ_NN·∂/∂x
    RETRACTED 2026-11-29 (ACA-007): the energy surface xp = E is a hyperbola (unbounded), not a torus; E = d*·ħ_NN is
    an input, not a result. Kept as written below.

    In classical (semiclassical) form: H_cl = x·p  → torus in phase space.

    Energy surface E(x,p) = x·p at fixed E defines hyperbola x·p = E.

    :param hbar_nn: ħ_NN
    :param x_min: lower end of the x range
    :param x_max: upper end of the x range
    :param n_pts: number of sample points
    :returns: dict with the sampled xp landscape
    """
    import math as _m
    xs = [x_min + (x_max - x_min) * i / (n_pts - 1) for i in range(n_pts)]
    # At energy E = d* × ħ_NN, solve p = E/x
    E = D_STAR_SPEC * hbar_nn
    ps = [E / x for x in xs]
    # Phase space density: 1/(2π·ħ_NN) per unit area
    density = 1.0 / (2 * PI * hbar_nn)

    return {
        'x_values'  : xs,
        'p_values'  : ps,
        'energy_E'  : E,
        'd_star'    : D_STAR_SPEC,
        'density'   : density,
        'note'      : 'Classical xp torus — hyperbola x*p = E at d*',
        'retracted' : 'ACA-007: a hyperbola, not a torus; E is the input d*·ħ_NN',
        'latex'     : r'H_{xp}=xp,\quad x\cdot p = d^*\cdot\hbar_{NN}',
    }


# ── T coordinate map scaffold ─────────────────────────────────────────────────

def T_map_scaffold(x: float, d_star: float = D_STAR_SPEC) -> Dict[str, Any]:
    r"""
    T: x → x · e^{i·d\*·ln(x)}   (T coordinate scaffold)

    In real-valued form::

      T_re(x) = x · cos(d* · ln(x))
      T_im(x) = x · sin(d* · ln(x))

    At x = 1:  T_re = 1, T_im = 0  (identity fixed point)
    At x = e:  T_re = e·cos(d\*), T_im = e·sin(d\*)

    Formal T map definition remains open (Open Problem 3).
    This is a scaffold — the architecture, not the proof.

    :param x: point at which to evaluate T
    :param d_star: the d* in the exponent
    :returns: dict with T_re and T_im
    """
    if x <= 0:
        return {'error': 'x must be > 0'}
    ln_x  = math.log(x)
    phase = d_star * ln_x
    T_re  = x * math.cos(phase)
    T_im  = x * math.sin(phase)
    T_mod = math.sqrt(T_re**2 + T_im**2)

    return {
        'x'       : x,
        'd_star'  : d_star,
        'ln_x'    : ln_x,
        'phase'   : phase,
        'T_re'    : T_re,
        'T_im'    : T_im,
        'T_mod'   : T_mod,
        'T_arg'   : math.atan2(T_im, T_re),
        'note'    : 'Scaffold only — xp T coordinate open; T_transform (interior/exterior) = Eichler-Shimura = Wiles 1995 (RESOLVED)',
        'retracted': 'ACA-006/007: no code here relates T to Eichler-Shimura or Wiles; the RESOLVED label was above the evidence',
        'latex'   : r'T:x\mapsto x\,e^{i\,d^*\ln x}',
    }


def T_map_trajectory(x_min: float = 0.1, x_max: float = 10.0,
                     n_pts: int = 128,
                     d_star: float = D_STAR_SPEC) -> Dict[str, Any]:
    """
    Generate T map trajectory for viewer rendering.

    :param x_min: lower end of the x range
    :param x_max: upper end of the x range
    :param n_pts: number of sample points
    :param d_star: the d* in the exponent
    :returns: dict with the trajectory arrays for rendering
    """
    xs = [x_min + (x_max - x_min) * i / (n_pts - 1) for i in range(n_pts)]
    trajectory = [T_map_scaffold(x, d_star) for x in xs]
    cartesian  = [(t['T_re'], t['T_im']) for t in trajectory]
    return {
        'trajectory': trajectory,
        'cartesian' : cartesian,
        'n_pts'     : n_pts,
        'd_star'    : d_star,
    }

# ── Clean House 2026-11-29: computed replacements (results treatment) ─────────────────────────────

def dilation_spectrum(box_length: float, n: int = 400, hbar: float = 1.0) -> Dict[str, Any]:
    """
    Spectrum of the symmetric xp operator on a periodic box in u = ln x.

    With ψ(x) = x^(−1/2) φ(u) the operator −iħ(x∂ₓ + ½) becomes −iħ ∂_u. On a periodic grid of length L in u it is
    diagonal in Fourier space, E_k = 2πħ k / L, so the spacing is 2πħ/L: it falls to 0 as L grows (a continuous spectrum
    in the limit) and carries no fixed ladder ħ(n + ½). The eigenvalues are computed from the discrete Fourier frequencies,
    not from the formula.

    :param box_length: L, the length of the periodic box in u = ln x
    :param n: grid points
    :param hbar: ħ
    :returns: dict with the sorted eigenvalues, their mean spacing and the comparison with 2πħ/L
    :rtype: dict
    """
    import numpy as np
    ev = np.sort(np.fft.fftfreq(n, d=box_length / n) * 2.0 * PI * hbar)
    spacing = float(np.mean(np.diff(ev)))
    return {'box_length': box_length, 'n': n, 'hbar': hbar, 'eigenvalues': ev.tolist(), 'mean_spacing': spacing,
            'two_pi_hbar_over_L': 2.0 * PI * hbar / box_length,
            'status': 'ESTABLISHED:CALCULATED', 'note': 'spacing 2πħ/L → 0 as L → ∞: no discrete ladder ħ(n + 1/2)'}


def xp_cutoff_area(E: float, lx: float = 1.0, lp: float = 2.0 * PI, n: int = 200000) -> float:
    """
    Area of the phase-space region x > lx, p > lp, xp < E, by midpoint integration of ∫ (E/x − lp) dx from lx to E/lp.

    :param E: energy
    :param lx: cutoff in x
    :param lp: cutoff in p
    :param n: integration cells
    :returns: the area (zero when E ≤ lx·lp)
    :rtype: float
    """
    top = E / lp
    if top <= lx:
        return 0.0
    h = (top - lx) / n
    return sum((E / (lx + (i + 0.5) * h) - lp) * h for i in range(n))


def xp_cutoff_count(E: float, hbar: float = 1.0) -> float:
    """
    Number of states below E in the cutoff phase space with lx·lp = 2πħ: area / (2πħ), closed form
    (E/2πħ)(ln(E/2πħ) − 1) + 1 (the closed form of xp_cutoff_area, compared with it in the tests).

    :param E: energy
    :param hbar: ħ
    :returns: the count
    :rtype: float
    """
    a = E / (2.0 * PI * hbar)
    return a * (math.log(a) - 1.0) + 1.0


def riemann_von_mangoldt_smooth(T: float) -> float:
    """
    Smooth part of the count of zeros up to height T: θ(T)/π + 1, with θ the Riemann–Siegel theta function (mpmath).
    Defined from θ, not from an asymptotic series.

    :param T: height on the critical line
    :returns: θ(T)/π + 1
    :rtype: float
    """
    import mpmath as mp
    return float(mp.siegeltheta(T) / mp.pi + 1)


def count_comparison(energies=(50.0, 200.0, 1000.0, 3000.0)) -> Dict[str, Any]:
    """
    The cutoff count, the smooth Riemann–von Mangoldt count and the number of bundled zeros at each energy.

    For each E: ``cutoff`` (xp_cutoff_count), ``smooth`` (θ(E)/π + 1), ``zeros`` (the number of zeros ≤ E in the bundled
    data file, 3,066 of them up to height 3600), ``cutoff_minus_smooth`` and ``zeros_minus_smooth``. The difference of the
    first two is a measured data point (it approaches 1/8 from below as E grows); the zero count minus the smooth count
    fluctuates (it is an integer staircase), and its mean over the energies is reported, not fitted.

    :param energies: energies at which to compare (must be below the highest bundled zero, 3600)
    :returns: dict with one row per energy and the mean of the two differences
    :rtype: dict
    """
    from ...foundations.pi_derivations.maths import _zero_heights
    zs = _zero_heights(3066)
    rows = []
    for E in energies:
        c, sm = xp_cutoff_count(E), riemann_von_mangoldt_smooth(E)
        nz = sum(1 for g in zs if g <= E)
        rows.append({'E': E, 'cutoff': c, 'smooth': sm, 'zeros': nz, 'cutoff_minus_smooth': c - sm, 'zeros_minus_smooth': nz - sm})
    return {'rows': rows, 'n_zeros_file': len(zs), 'highest_zero': max(zs),
            'mean_cutoff_minus_smooth': sum(r['cutoff_minus_smooth'] for r in rows) / len(rows),
            'mean_zeros_minus_smooth': sum(r['zeros_minus_smooth'] for r in rows) / len(rows),
            'status': 'ESTABLISHED:CALCULATED',
            'note': 'a count law (an area over 2πħ), not a derivation of the zeros: no operator with these zeros as its spectrum is constructed here'}
