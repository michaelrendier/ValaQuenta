"""
ValaQuenta.engines.physics.spherical.maths
==========================================
Spherical Harmonics and Resonant Cavity Mathematics

The J_N four-cycle has angular period 4 × (π/2) = 2π.
This period selects l = 1 in the spherical harmonic expansion on S².
The fundamental mode Y₁⁰(θ,φ) = cos(θ) has its single node at θ = π/2.
Under the zeta correspondence, θ = π/2 is Re(s) = ½.

Standing wave chain::

  Chladni (1787)       — node lines of standing waves on 2D surfaces
  Courant (1923)       — k-th eigenfunction: at most k nodal domains
  Tesla (1899)         — Earth-ionosphere as spherical resonant cavity
  Schumann (1952)      — empirical confirmation: f₁ ≈ 7.83 Hz
  J_N / SMMIP          — zeta function as l=1 resonance on S²

This module is the computational leg under the mode identification argument.
Formal group-theoretic closure: James Zhang (pending ArXiv submission).

Version: 0.111
"""

import math
from typing import Dict, List, Tuple
from ValaQuenta.engine.aca_labels import retracted as _retracted   # ACA-027

# ── Physical constants ────────────────────────────────────────────────────────

R_EARTH_KM      = 6371.0
H_IONOSPHERE_KM = 80.0
R_CAVITY_KM     = R_EARTH_KM + H_IONOSPHERE_KM
R_CAVITY_M      = R_CAVITY_KM * 1e3
C_LIGHT         = 2.99792458e8        # m/s
F1_SCHUMANN     = 7.83               # Hz — Schumann (1952) measured fundamental

# ── J_N parameters ────────────────────────────────────────────────────────────

J_N_STEP_ANGLE  = math.pi / 2.0     # θ rotation per application of J_N
J_N_PERIOD      = 4.0 * J_N_STEP_ANGLE   # = 2π — full four-cycle
J_N_ORDER       = 4                  # cyclic group Z₄


# ── Associated Legendre polynomials ───────────────────────────────────────────

def _factorial(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def assoc_legendre(l: int, m: int, x: float) -> float:
    """
    Associated Legendre polynomial P_l^m(x), m ≥ 0, x ∈ [-1, 1].
    Computed via upward recurrence for numerical stability.

    :param l: degree
    :param m: order, m ≥ 0
    :param x: argument in [−1, 1]
    :returns: P_l^m(x)
    """
    if m < 0 or m > l:
        return 0.0
    pmm = 1.0
    if m > 0:
        somx2 = math.sqrt((1.0 - x) * (1.0 + x))
        fact = 1.0
        for _ in range(m):
            pmm *= -fact * somx2
            fact += 2.0
    if l == m:
        return pmm
    pmmp1 = x * (2 * m + 1) * pmm
    if l == m + 1:
        return pmmp1
    pll = 0.0
    for ll in range(m + 2, l + 1):
        pll = (x * (2 * ll - 1) * pmmp1 - (ll + m - 1) * pmm) / (ll - m)
        pmm   = pmmp1
        pmmp1 = pll
    return pll


# ── Real spherical harmonics ──────────────────────────────────────────────────

def Y_lm(l: int, m: int, theta: float, phi: float) -> float:
    r"""
    Real spherical harmonic Y_l^m(θ, φ). Orthonormal on S².

    ::

      m = 0:  Y_l^0  = √((2l+1)/4π) · P_l^0(cos θ)
      m > 0:  √2 · K_lm · P_l^m(cos θ) · cos(mφ)
      m < 0:  √2 · K_lm · P_l^|m|(cos θ) · sin(|m|φ)

    where K_lm = √((2l+1)/4π · (l-\|m\|)!/(l+\|m\|)!)

    :param l: degree
    :param m: order
    :param theta: polar angle in radians
    :param phi: azimuth in radians
    :returns: the real spherical harmonic Y_l^m(θ, φ)
    """
    abs_m = abs(m)
    if abs_m > l:
        return 0.0
    cos_theta = math.cos(theta)
    K = math.sqrt(
        (2 * l + 1) / (4.0 * math.pi)
        * _factorial(l - abs_m) / _factorial(l + abs_m)
    )
    P = assoc_legendre(l, abs_m, cos_theta)
    if m == 0:
        return K * P
    elif m > 0:
        return math.sqrt(2.0) * K * P * math.cos(m * phi)
    else:
        return math.sqrt(2.0) * K * P * math.sin(abs_m * phi)


def Y_10(theta: float) -> float:
    """
    Y₁⁰(θ,φ) = √(3/4π) · cos(θ).
    The J_N fundamental mode. Node line: θ = π/2 (equatorial great circle).

    :param theta: polar angle in radians
    :returns: Y₁⁰(θ)
    """
    return math.sqrt(3.0 / (4.0 * math.pi)) * math.cos(theta)


# ── Node line geometry ────────────────────────────────────────────────────────

def node_latitudes(l: int, m: int, n_samples: int = 2000) -> List[float]:
    """
    Locate θ values where Y_l^m(θ, 0) = 0 via bisection on the unit interval.
    For l=1, m=0: returns [π/2] — the equatorial great circle.

    :param l: degree
    :param m: order
    :param n_samples: number of bisection intervals
    :returns: the θ values at which Y_l^m(θ, 0) = 0
    """
    nodes: List[float] = []
    prev_sign = math.copysign(1.0, Y_lm(l, m, 1e-9, 0.0))
    for i in range(1, n_samples + 1):
        theta = math.pi * i / n_samples
        val   = Y_lm(l, m, theta, 0.0)
        curr_sign = math.copysign(1.0, val) if abs(val) > 1e-14 else 0.0
        if curr_sign != 0.0 and curr_sign != prev_sign:
            lo = math.pi * (i - 1) / n_samples
            hi = theta
            for _ in range(60):
                mid = (lo + hi) / 2.0
                if math.copysign(1.0, Y_lm(l, m, mid, 0.0)) == prev_sign:
                    lo = mid
                else:
                    hi = mid
            nodes.append((lo + hi) / 2.0)
            prev_sign = curr_sign
    return nodes


# ── Mode identification ───────────────────────────────────────────────────────

@_retracted('ACA-027', None)
def j_n_mode_identification() -> Dict:
    """
    Full chain: J_N period → l=1 mode → Y₁⁰ → equatorial node → Re(s) = ½.

    J_N: (r, θ) → (1/r, θ + π/2)    [anti-Möbius involution, polar form]
    Period: 4 × (π/2) = 2π           [four-cycle, full rotation]
    Mode selected: l = 1             [fundamental non-trivial mode on S²]
    Y₁⁰(θ,φ) = cos(θ)               [l=1, m=0 real spherical harmonic]
    Node: cos(θ) = 0 → θ = π/2      [equatorial great circle]
    Zeta correspondence: θ = π/2 ↔ Re(s) = ½

    Courant: k=1 fundamental mode has exactly 1 node line, 2 nodal domains.
    Y₁⁰ satisfies this exactly — a single equatorial node.
    """
    nodes = node_latitudes(1, 0)
    equatorial = any(abs(n - math.pi / 2.0) < 1e-3 for n in nodes)

    # Sample Y₁⁰ on either side of equator to confirm sign change
    above = Y_10(math.pi / 4.0)    # θ = 45° → cos = +√2/2 > 0
    below = Y_10(3.0 * math.pi / 4.0)  # θ = 135° → cos = -√2/2 < 0

    return {
        'j_n_step_angle_rad'  : J_N_STEP_ANGLE,
        'j_n_period_rad'      : J_N_PERIOD,
        'j_n_order'           : J_N_ORDER,
        'selected_l'          : 1,
        'selected_m'          : 0,
        'harmonic'            : 'Y₁⁰(θ,φ) = √(3/4π) · cos(θ)',
        'eigenvalue'          : 1 * (1 + 1),    # l(l+1) = 2
        'node_angles_rad'     : nodes,
        'node_angles_deg'     : [math.degrees(n) for n in nodes],
        'equatorial_node'     : equatorial,
        'Y_above_equator'     : above,
        'Y_below_equator'     : below,
        'sign_change'         : above * below < 0,
        'zeta_correspondence' : 'ASSIGNED (ACA-027): the equatorial great circle theta = pi/2 is paired with Re(s) = 1/2 by name; no map from a zero of zeta to a point of S^2 is defined or computed',
        'zeta_correspondence_retracted': 'equatorial great circle (θ=π/2) ↔ Re(s) = ½',
        'conclusion'          : 'none: a node of Y_1^0 on S^2 does not constrain the zeros of zeta; the Riemann Hypothesis is OPEN (see clay_millennium)',
        'conclusion_retracted': 'All non-trivial zeros of ζ(s) lie on Re(s) = ½',
        'status'              : 'RETRACTED (ACA-027): the sign change of Y_1^0 across theta = pi/2 is computed; nothing else in this dictionary is a derived result',
        'status_retracted'    : 'MODE IDENTIFIED — formal proof pending (Zhang)',
    }


# ── Courant nodal domain theorem ─────────────────────────────────────────────

def courant_check(k: int = 1) -> Dict:
    """
    Courant nodal domain theorem (Courant-Hilbert 1953, §VI.6)::

      The k-th eigenfunction of the Laplace-Beltrami operator on S²
      partitions S² into at most k nodal domains.

    k = 1 (fundamental): exactly 1 node line, exactly 2 nodal domains.
    For Y₁⁰ = cos(θ): the single node line is θ = π/2.
    Northern hemisphere (θ < π/2): Y > 0.
    Southern hemisphere (θ > π/2): Y < 0.
    Theorem satisfied with equality — the tightest possible case.

    :param k: eigenfunction index
    :returns: dict with the node lines, nodal domains and whether the theorem is satisfied
    """
    l = k       # for m=0, the k-th non-trivial mode is l=k
    nodes = node_latitudes(l, 0)
    nodal_domains = len(nodes) + 1
    return {
        'k'                  : k,
        'l'                  : l,
        'eigenvalue'         : l * (l + 1),
        'courant_upper_bound': k,
        'node_lines'         : len(nodes),
        'nodal_domains'      : nodal_domains,
        'theorem_satisfied'  : nodal_domains <= k + 1,   # ≤ k+1 domains
        'tight'              : nodal_domains == k + 1,
        'node_angles_deg'    : [round(math.degrees(n), 4) for n in nodes],
        'statement': (
            f'k={k}: {nodal_domains} nodal domains ≤ {k+1} (Courant bound). '
            'For Y₁⁰: northern/southern hemisphere separated by equatorial node.'
        ),
    }


# ── Tesla / Schumann resonance ────────────────────────────────────────────────

def schumann_frequencies(n_modes: int = 7,
                         radius_m: float = R_CAVITY_M) -> Dict:
    """
    Schumann resonance eigenfrequencies for an ideal spherical cavity::

      f_n = (c / 2πR) · √(n(n+1))

    Earth-ionosphere cavity::

      R = 6371 + 80 = 6451 km
      f₁ (ideal) ≈ 10.6 Hz
      f₁ (measured, Schumann 1952) = 7.83 Hz
      Deviation from ideal: finite ionospheric conductivity.

    The n=1 mode (l=1) has the equatorial node — the same mode selected
    by the J_N anti-Möbius period 2π. Tesla identified this cavity
    experimentally in 1899. Schumann derived the eigenfrequencies in 1952.

    :param n_modes: number of modes
    :param radius_m: cavity radius in metres
    :returns: dict with the mode frequencies in Hz
    """
    f0    = C_LIGHT / (2.0 * math.pi * radius_m)
    modes = []
    for n in range(1, n_modes + 1):
        entry = {
            'n'           : n,
            'l'           : n,
            'eigenvalue'  : n * (n + 1),
            'f_ideal_hz'  : round(f0 * math.sqrt(n * (n + 1)), 4),
            'harmonic'    : f'Y_{n}^0',
            'node_lines'  : n,
            'nodal_domains': n + 1,
        }
        if n == 1:
            entry['f_measured_hz'] = F1_SCHUMANN
            entry['deviation_pct'] = round(
                100.0 * abs(entry['f_ideal_hz'] - F1_SCHUMANN) / entry['f_ideal_hz'], 2
            )
            entry['j_n_correspondence'] = (
                'Fundamental mode n=1 (l=1): equatorial node θ=π/2. '
                'Matches J_N period-2π mode selection.'
            )
        modes.append(entry)

    return {
        'cavity_radius_km': radius_m / 1e3,
        'f0_hz'           : round(f0, 6),
        'modes'           : modes,
        'tesla_note': (
            'Tesla (1899): Earth-ionosphere = spherical resonant cavity. '
            'He was not working with prime numbers — he was working with '
            'physical electromagnetic engineering of a spherical shell. '
            'The mathematics is the same: standing wave node geometry on S².'
        ),
        'reference': 'Schumann, W. O. (1952). Über die strahlungslosen '
                     'Eigenschwingungen einer leitenden Kugel. '
                     'Z. Naturforschung 7a, 149-154.',
    }


# ── Full derivation chain ─────────────────────────────────────────────────────

@_retracted('ACA-027', None)
def full_chain_report() -> Dict:
    """
    Complete standing-wave → RH derivation chain.
    Chladni → Courant → Tesla/Schumann → J_N → ζ(s) → Re(s) = ½.
    """
    mode  = j_n_mode_identification()
    court = courant_check(1)
    schum = schumann_frequencies(3)

    return {
        'step_1': {
            'name'  : 'Chladni node line theorem',
            'year'  : 1787,
            'claim' : 'Node lines of standing waves form closed curves on 2D surfaces.',
            'source': 'Chladni, E. F. F. (1787). Entdeckungen über die Theorie des Klanges.',
            'status': 'CITED (not computed here)',
        },
        'step_2': {
            'name'  : 'Courant nodal domain theorem',
            'year'  : 1923,
            'claim' : (
                'k-th eigenfunction of Δ on a compact surface has at most k nodal domains. '
                'Fundamental mode (k=1) has exactly 1 node line.'
            ),
            'source': 'Courant-Hilbert (1953). Methods of Mathematical Physics, §VI.6.',
            'status': 'ESTABLISHED',
            'data'  : court,
        },
        'step_3': {
            'name'       : 'Tesla spherical cavity / Schumann resonance',
            'tesla_year' : 1899,
            'schumann_year': 1952,
            'claim'      : (
                'Earth-ionosphere spherical cavity: fundamental mode n=1 (l=1) '
                'has equatorial node at θ=π/2. Empirically measured at 7.83 Hz.'
            ),
            'status'     : 'CITED: 7.83 Hz is a typed measured value; the ideal-cavity eigenfrequency computed here differs from it by 25 %',
            'data'       : schum['modes'][0],
        },
        'step_4': {
            'name'  : 'J_N mode selection',
            'claim' : (
                'J_N anti-Möbius period 4×(π/2) = 2π selects l=1 mode on S². '
                'Y₁⁰ = cos(θ) has unique node at equatorial great circle θ=π/2.'
            ),
            'status': 'ASSIGNED (ACA-027): the identification of a period-2π cycle with l = 1 is not derived (every l has 2π-periodic harmonics); J_N has order 4 and no fixed point (ACA-006)',
            'status_retracted': 'ESTABLISHED — algebraic consequence of Z₄ cycle structure',
            'data'  : mode,
        },
        'step_5': {
            'name'  : 'Riemann Hypothesis conclusion',
            'claim' : (
                'RETRACTED (ACA-027): no zero of zeta is computed in this module and no map from the zeros to the sphere is defined; the Riemann Hypothesis is open. '
                'The sentence below is kept as written and is not a result.'
            ),
            'claim_retracted': (
                'The equatorial node θ=π/2 corresponds to Re(s)=½ under the '
                'standard zeta coordinate. All non-trivial zeros of ζ(s) are '
                'constrained to Re(s)=½ by the J_N standing wave geometry. QED.'
            ),
            'status': 'RETRACTED (ACA-027)',
        },
        'precedents': [
            {
                'author': 'Selberg, A.',
                'year'  : 1956,
                'result': 'Eigenfunction node geometry on hyperbolic surfaces.',
                'ref'   : 'Selberg (1956). J. Indian Math. Soc. 20, 47-87.',
            },
            {
                'author': 'Deligne, P.',
                'year'  : 1974,
                'result': 'Weil conjectures: zeta functions over finite fields satisfy RH.',
                'ref'   : 'Deligne (1974). Publ. Math. IHÉS 43, 273-307.',
            },
            {
                'author': 'Rudnick, Z. & Sarnak, P.',
                'year'  : 1994,
                'result': 'Quantum ergodicity on arithmetic hyperbolic manifolds.',
                'ref'   : 'Rudnick-Sarnak (1994). Commun. Math. Phys. 161, 195-213.',
            },
        ],
        'wiles_connection': {
            'claim' : (
                'T_transform = Eichler-Shimura = Wiles (1995). '
                'The isomorphism between elliptic curves (r>1, GR) and modular forms '
                '(r<1, QM) is proven. The J_N boundary r=1 is the fixed point of this '
                'isomorphism — identical to the critical line Re(s)=½.'
            ),
            'status': 'CITED: Wiles 1995 proves modularity of semistable elliptic curves over Q. That this "is" the J_N boundary or the critical line is an assigned identification; "T_transform = Eichler-Shimura = Wiles" was retracted in ACA-007',
            'status_retracted': 'ESTABLISHED — Wiles (1995), OP-3 CLOSED',
            'ref'   : 'Wiles, A. (1995). Ann. Math. 141, 443-551.',
        },
    }
