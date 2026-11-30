r"""
ValaQuenta.engines.operators.inversion.maths
============================================
Inside-Out Inversion Engine — Mathematics

The (I\|O) inversion map J_N: (r, theta) -> (1/r, theta + pi/2)

This is the 2-stroke engine of the SMMIP framework::

    Compression stroke: r -> 1/r  (exterior folds inside)
    Expansion stroke:   1/r -> r  (interior releases)
    Top dead center:    r = 1     (the fixed point, the horizon)

The sedenion is where the compression stroke completes but the
expansion stroke fails. Zero-divisors = the engine seized.

Status of claims (corrected 2026-11-29, Clean House pass; ACA-006 in ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md)::

    J_N(z) = i/conj(z), as (r, theta) -> (1/r, theta + pi/2): DEFINITION. Computed here: J_N has ORDER 4
        (J_N∘J_N(z) = -z, so r closes after two strokes and theta has moved by pi), it is NOT an involution,
        and it has NO fixed point (the unit circle is INVARIANT, rotated by a quarter turn, not fixed).
        The pointwise-fixed unit circle belongs to the inversion WITHOUT the quarter turn, z -> 1/conj(z)
        (the circle_atlas viewport `inversion`). Test: tests/test_inversion.py.
    Unification of 4 physical horizons: CLAIM, UNTESTED as written. The Schwarzschild interior swap of t and r is
        standard GR (relativity.schwarzschild_interior, test_interior_swap); that J_N is that swap, or the others, is not computed.
    d* = 0.24600: the working value (the Higgs VEV in TeV, three digits); d* x ln(10) vs A_PI: a ROUNDING RESIDUE
        (ACA-001), no longer an open derivation.
    phi as recursion attractor (r -> 1 + 1/r): ESTABLISHED (computed, tested).
    phi crossing step H/4 = (pi/2) hbar_NN: an IDENTITY of the definition hbar_NN = H_NN / 2pi (ACA-006, T2).
    derive_horizon_rotation(): RETRACTED as a derivation (ACA-006, T1/T2/T9). The rotation phi = pi/2 is an ASSIGNED INPUT:
        the "4" (Hurwitz) only becomes the order of J_N if the order is REQUIRED to be 4, which is the assumption
        that yields pi/2. The 2026-07-22 "fix" replaced an honest "bare input" by a false derivation. Kept, labelled, tested.

Version: 0.2 (2026-11-29: Clean House pass; claims corrected, tests added)
Ported from: smnnip_inversion_engine_patched.py (archived)
Author: O Captain My Captain + Claude (Anthropic)
"""

import math
from typing import List, Tuple, Dict, Any

from ....engine import constants as C
from ....engine.units import inversion_transform, inversion_involution


# ── Horizon rotation, derived not assumed (fixed 2026-07-22) ────────────────
#
# The map J_N: (r,theta) -> (1/r, theta+phi) previously used phi = C.PI/2.0
# as a bare input with no derivation ("proof open," honestly flagged but
# never closed). This function derives phi instead of assuming it, from two
# independently-established facts, neither of which references a circle:
#
#   1. Hurwitz's theorem (1898): there are EXACTLY 4 normed division
#      algebras (R, C, H, O) -- proven algebra, nothing to do with circles.
#      This framework's own CD tower already depends on this fact elsewhere.
#      It is the reason J_N is required to have order EXACTLY 4 (return to
#      identity after 4 applications, and not fewer) -- matching the CD
#      tower's own 4 levels, not an arbitrary period picked for this map.
#
#   2. The Basel/Euler-product derivation of pi (constants.py's derive_pi,
#      "Derivation II"): zeta(2) = sum(1/n^2) computed from bare integers,
#      pi = sqrt(6*zeta(2)). No circle anywhere in that computation.
#
# An order-exactly-4 rotation divides one full turn (2*pi, from #2) into 4
# equal steps (from #1): phi = 2*pi/4 = pi/2. This is NOT a third
# independent derivation of pi's value -- it reuses Basel's pi and explains
# why the horizon's OWN rotation increment has to be pi/2 rather than some
# other, unjustified angle. Do not double-count this alongside Basel.

def derive_horizon_rotation(n_terms: int = 200000, n_division_algebras: int = 4) -> Dict[str, Any]:
    r"""
    RETRACTED AS A DERIVATION (ACA-006; the code and its output are kept, Prime Directive #2).

    Oops: 2026-07-22 "fix" claimed to derive the (I\|O) horizon's rotation angle phi = pi/2 from Hurwitz's 4-division-algebra theorem plus the Basel pi.
    What it computes: phi = 2*pi_Basel / n. The "4" does not come from Hurwitz: it is the order that J_N is REQUIRED to have, and requiring order 4 is the
    assumption that yields pi/2 (T1: the target is in the input). Perturbed, the output follows the input one for one (n = 3 gives 2*pi/3; see
    tests/test_inversion.py). The comparison `residual` / `matches` is against C.PI/2, built from the same pi (T2). Hurwitz's theorem says there are four
    normed division algebras; it says nothing about the order of this map. The honest status of phi = pi/2 is: ASSIGNED INPUT (the quarter turn).

    :param n_terms: number of Basel-series terms used for π
    :param n_division_algebras: the "4" (a parameter so that the perturbation can be run; the default is the original value)
    :returns: dict with phi = 2π/n and the original fields; `confidence` now says RETRACTED
    """
    zeta2 = sum(1.0 / (n * n) for n in range(1, n_terms + 1))
    pi_basel = math.sqrt(6.0 * zeta2)
    # n_division_algebras: Hurwitz 1898 -- R, C, H, O, exactly 4 (the original constant; now a parameter)
    full_turn = 2.0 * pi_basel       # period of e^{i*theta}, from Basel pi
    phi_derived = full_turn / n_division_algebras
    residual = abs(phi_derived - C.PI / 2.0)
    return {
        'pi_basel'            : pi_basel,
        'full_turn_derived'   : full_turn,
        'n_division_algebras' : n_division_algebras,
        'phi_derived'         : phi_derived,
        'phi_assumed'         : C.PI / 2.0,
        'residual'            : residual,
        'matches'             : residual < 1e-3,   # n_terms=200000 truncation; compares with C.PI/2, built from the same pi: a check of the Basel truncation only
        'comparison_is_independent': False,
        'confidence'          : 'RETRACTED as a derivation (ACA-006): phi = pi/2 is an ASSIGNED INPUT',
        'note'                : 'ORIGINAL TEXT, kept: phi = (Basel-derived 2*pi) / (Hurwitz-forced 4) '
                                 '-- reuses Basel\'s pi, does not independently '
                                 're-derive its value; closes the previously '
                                 'open proof that phi=pi/2 specifically.',
    }


# ── Observer singleton ───────────────────────────────────────────────────────

class _ObserverSingleton:
    """
    The Observer: the r=0 destination point.
    Holds only alpha (ALPHA_FS) and Omega (A_PI).
    Cannot accumulate state — breaking gauge invariance.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self.alpha = C.ALPHA_FS
        self.omega = C.A_PI
        self._initialized = True

    def is_in_domain(self, coupling):
        return self.alpha <= coupling <= self.omega

    def domain_fraction(self, coupling):
        span = self.omega - self.alpha
        return (coupling - self.alpha) / span if span > 0 else 0.0

    def __repr__(self):
        return (
            f"Observer(singleton)\n"
            f"  alpha  = {self.alpha:.15f}  [BK floor, fine structure constant]\n"
            f"  omega  = {self.omega:.15f}  [BK ceiling, Lambert W]\n"
            f"  domain = [{self.alpha:.6e}, {self.omega:.6f}]"
        )


def get_observer() -> _ObserverSingleton:
    """
    Return the observer singleton.

    :returns: the shared observer
    """
    return _ObserverSingleton()


# ── Inversion map ────────────────────────────────────────────────────────────

class InversionMap:
    r"""
    J_N: (r, theta) -> (1/r, theta + pi/2)

    The (I\|O) map. Single source of all horizon physics in the framework.

    Fixed points of J_N::

        r = 1 for any theta  (unit circle)
        These are the BK domain boundary points at ALPHA_FS and A_PI.

    The recursion attractor (separate from the inversion fixed point)::

        phi = (1 + sqrt(5)) / 2  ~= 1.6180
        d*  = 0.24600  (spectral fixed point)
    """

    def apply(self, r: float, theta: float) -> Tuple[float, float]:
        """
        Apply one compression stroke: (r, θ) → (1/r, θ + π/2).

        :param r: radius; must be nonzero
        :param theta: angle in radians
        :returns: (r_new, theta_new)
        """
        return inversion_transform(r, theta)

    def apply_n(self, r: float, theta: float, n: int) -> List[Tuple[float, float]]:
        """
        Apply J_N n times.

        :param r: starting radius
        :param theta: starting angle in radians
        :param n: number of applications
        :returns: the trajectory [(r₀, θ₀), …, (rₙ, θₙ)]
        """
        trajectory = [(r, theta)]
        for _ in range(n):
            r, theta = inversion_transform(r, theta)
            trajectory.append((r, theta))
        return trajectory

    def is_involution(self, r: float, theta: float,
                      tol: float = 1e-12) -> Tuple[bool, float, float]:
        """
        Despite the name this checks only that r closes: applying J_N twice returns r to its start but moves θ by π (J_N∘J_N(z) = −z), so J_N is NOT an involution
        (ACA-006; the name is kept). Use :meth:`order` for the computed order (4).

        :param r: starting radius
        :param theta: starting angle in radians
        :param tol: tolerance on r
        :returns: (r_closes, r_after_2, theta_after_2)
        """
        (r2, t2), r_closes = inversion_involution(r, theta)
        return r_closes, r2, t2

    def fixed_points_on_unit_circle(self) -> List[Tuple[float, float]]:
        """
        Oops (ACA-006): these are NOT fixed points of J_N. r = 1/r gives r = 1, but J_N also adds π/2 to θ, so every point of the unit circle moves by a quarter turn
        (displacement √2 on the circle). The list is the four points of one orbit of J_N on the unit circle. Kept as written; see :meth:`fixed_set` for the computed
        statement (no fixed point; the circle is invariant). The pointwise-fixed unit circle belongs to the inversion without the quarter turn, z → 1/z̄.
        """
        return [
            (1.0, 0.0),
            (1.0, C.PI / 2.0),
            (1.0, C.PI),
            (1.0, 3.0 * C.PI / 2.0),
        ]

    def order(self, r: float = 1.3, theta: float = 0.4, max_order: int = 12, tol: float = 1e-9) -> int:
        """
        The COMPUTED order of J_N: the smallest n with J_N^n = identity on a test point (and on a second one, so that a coincidence is not mistaken for the order).

        :param r: test radius
        :param theta: test angle
        :param max_order: largest n tried
        :param tol: closing tolerance on the complex position
        :returns: the order, or 0 if none up to max_order
        """
        z0 = [complex(r * math.cos(theta), r * math.sin(theta)), complex(0.37 * math.cos(2.1), 0.37 * math.sin(2.1))]
        z = list(z0)
        for n in range(1, max_order + 1):
            nz = []
            for w in z:
                rr, tt = inversion_transform(abs(w), math.atan2(w.imag, w.real)); nz.append(complex(rr * math.cos(tt), rr * math.sin(tt)))
            z = nz
            if all(abs(a - b) < tol for a, b in zip(z, z0)):
                return n
        return 0

    def fixed_set(self, n: int = 720) -> Dict[str, Any]:
        """
        The COMPUTED fixed set of J_N: the smallest displacement |J_N(z) − z| over r in [1/4, 4] and θ on a full circle, and over the unit circle alone (which J_N maps to itself).
        No point is fixed (the minimum is positive); the unit circle is invariant, moved by a quarter turn.

        :param n: grid size in θ and in log r
        :returns: dict with the minima and the verdict
        """
        best = float('inf'); circle = float('inf')
        for i in range(n):
            th = 2.0 * C.PI * i / n
            for j in range(n):
                r = math.exp(math.log(0.25) + (math.log(16.0)) * j / (n - 1))
                r2, t2 = inversion_transform(r, th)
                d = abs(complex(r2 * math.cos(t2), r2 * math.sin(t2)) - complex(r * math.cos(th), r * math.sin(th)))
                best = min(best, d)
            r2, t2 = inversion_transform(1.0, th)
            circle = min(circle, abs(complex(r2 * math.cos(t2), r2 * math.sin(t2)) - complex(math.cos(th), math.sin(th))))
        return {'min_displacement': best, 'min_displacement_on_unit_circle': circle, 'fixed_points': 0 if best > 1e-6 else None,
                'unit_circle_invariant': True, 'verdict': 'no fixed point; the unit circle is invariant (rotated by pi/2), not fixed'}

    def coordinate_regime_original(self, r: float) -> str:
        """
        Oops (ACA-006): the original classifier, kept as written. After `r < 1.0` and the horizon test every remaining r is at least 1, so the branches `r <= A_PI`
        (0.567) and `r <= D_STAR` (0.246) can never be reached: two of its labels are unreachable (pinned by tests/test_inversion.py). See :meth:`coordinate_regime`.

        :param r: radius
        :returns: the label of the original code
        """
        if r < C.ALPHA_FS:
            return "sub-BK-floor (unphysical)"
        elif r < 1.0:
            return "interior (Contractor primary, r < 1)"
        elif abs(r - 1.0) < 1e-10:
            return "horizon (r = 1, fixed point)"
        elif r <= C.A_PI:
            return "BK domain interior"
        elif r <= C.D_STAR:
            return "d* zone"
        elif r <= C.PHI:
            return "approach to phi attractor"
        elif r <= C.OMEGA_H:
            return "Hagedorn zone (below e^pi)"
        else:
            return "exterior (Dilator primary, r > Omega_H)"

    def coordinate_regime(self, r: float) -> str:
        """
        Classify which side of the horizon r is on, with the breakpoints in increasing order α < d* < A_π < 1 < φ < Ω_H so that every label is reachable.

        :param r: radius
        :returns: the zone of r
        """
        if r < C.ALPHA_FS:
            return "sub-BK-floor (unphysical)"
        elif r < C.D_STAR:
            return "BK domain, below d*"
        elif r < C.A_PI:
            return "d* zone (between d* and A_pi)"
        elif r < 1.0 - 1e-10:
            return "interior (Contractor primary, A_pi <= r < 1)"
        elif abs(r - 1.0) < 1e-10:
            return "horizon (r = 1, the invariant circle)"
        elif r <= C.PHI:
            return "approach to phi attractor"
        elif r <= C.OMEGA_H:
            return "Hagedorn zone (below e^pi)"
        else:
            return "exterior (Dilator primary, r > Omega_H)"

    def four_horizons(self) -> List[Dict[str, str]]:
        r"""
        The four physical instances of (I\|O) the project reads as J_N (a table of claims: see each `status`; none is computed here).
        """
        return [
            {
                'name': 'Schwarzschild horizon',
                'mechanism': 'r < r_s: (t,r) coordinates exchange roles',
                'coordinate_shift': '(t,r) -> (r,t)',
                'preservation': 'Spacetime interval',
                'status': 'ESTABLISHED (standard GR: relativity.schwarzschild_interior, test_interior_swap); that J_N IS this swap: CLAIM, UNTESTED',
            },
            {
                'name': 'Hawking pair production',
                'mechanism': 'Conjugate pair (r_N, 1/r_N) at horizon',
                'coordinate_shift': '(r_N, 1/r_N)',
                'preservation': 'Action integral S_N',
                'status': 'THEORETICAL',
            },
            {
                'name': 'Dirac sea / antimatter',
                'mechanism': 'r_N < 1 -> negative energy state',
                'coordinate_shift': 'r_N < 1 -> -E',
                'preservation': 'Vacuum stability',
                'status': 'standard physics, no computation here; that J_N is this: CLAIM, UNTESTED (ESTABLISHED was written with no code behind it)',
            },
            {
                'name': 'J_N anti-Möbius involution / Riemann zeta',
                'mechanism': 'J_N(z)=i/z̄ maps r->1/r with pi/2 rotation; fixed set r=1 is the critical line',
                'coordinate_shift': 'spectral node at theta=pi/2 <-> Re(s)=1/2',
                'preservation': 'Spectral structure; T_transform = Eichler-Shimura = Wiles 1995 (CLOSED)',
                'status': 'CLAIM, UNTESTED, and the stated mechanism is false for J_N as defined (ACA-006): J_N has no fixed set, so r = 1 is not fixed pointwise; no code here relates it to Re(s) = 1/2 or to Wiles',
            },
        ]


# ── Recursion attractor ──────────────────────────────────────────────────────

class RecursionAttractor:
    """
    The phi attractor: the fixed point of (J_N composed with recursion).

    J_N has fixed point r=1.
    The recursion has attractor phi.
    These are different. The gradient flow from r=1 to phi is the
    open derivation connecting the inversion boundary to the recursion.

    The phi-crossing step::

        H/4 = (pi/2) * hbar_NN holds for ANY H_NN: hbar_NN is DEFINED as H_NN / 2pi (engine.constants), so the "confirmation" is an identity (ACA-006, T2).
        No derivation is open here because nothing is claimed beyond the definition.
    """

    PHI        = C.PHI
    D_STAR     = C.D_STAR
    A_PI   = C.A_PI
    D_STAR_GAP = C.D_STAR_GAP

    def iterate(self, r0: float, steps: int = 50) -> List[float]:
        """
        Iterate r → 1 + 1/r from r0. Converges to φ from any r0 > 0.

        :param r0: starting value; must be positive
        :param steps: number of iterations
        :returns: the sequence of values, r0 first
        """
        trajectory = [r0]
        r = r0
        for _ in range(steps):
            r = 1.0 + 1.0 / r
            trajectory.append(r)
        return trajectory

    def phi_crossing_step(self) -> Dict[str, float]:
        r"""
        The step size at the phi fixed point crossing.
        H/4 = (pi/2) \* hbar_NN: an identity of the definition hbar_NN = H_NN / 2pi, true for every H_NN (tests/test_inversion.py perturbs H_NN).
        """
        step_h4 = C.H_NN / 4.0
        step_pi2_hbar = (C.PI / 2.0) * C.HBAR_NN
        match = abs(step_h4 - step_pi2_hbar) < 1e-12
        return {
            'H_NN_over_4':          step_h4,
            'pi_over_2_times_hbar': step_pi2_hbar,
            'match':                match,
            'status':               'IDENTITY of the definition hbar_NN = H_NN/2pi (ACA-006): true for any H_NN; not a finding',
        }

    def d_star_gap(self) -> Dict[str, float]:
        r"""
        The gap between d\* x ln(10) and A_PI: 0.000707, the ROUNDING of d* to three digits (ln 10 × (0.2463072 − 0.246)); not an open derivation (ACA-001).
        """
        d_star_log = self.D_STAR * math.log(10.0)
        gap = abs(self.A_PI - d_star_log)
        return {
            'd_star':          self.D_STAR,
            'd_star_x_ln10':   d_star_log,
            'A_PI':        self.A_PI,
            'gap':             gap,
            'status':          'a rounding residue of d* = 0.246 (ACA-001), not an open derivation',
        }


# ── Gradient flow ────────────────────────────────────────────────────────────

class GradientFlow:
    """
    The recursion r -> 1 + 1/r from r0 toward the phi attractor. Oops (ACA-006): the original docstring said this was a gradient flow using the Noether-conserved action
    along the gradient of an inversion potential; the code has no gradient, no potential and no action (identical to RecursionAttractor.iterate, pinned by
    tests/test_inversion.py), and r = 1 is not a fixed point of J_N. The convergence to phi is ESTABLISHED (the fixed point of r = 1 + 1/r); the name is kept.
    """

    def __init__(self):
        self.inv = InversionMap()
        self.att = RecursionAttractor()

    def step(self, r: float, hbar: float = None) -> float:
        r"""
        Step toward φ by the recursion r → 1 + 1/r (not a gradient step: there is no potential).

        The fixed point r\* = 1 + 1/r\* is φ exactly, reached from any r > 0 in
        O(log(1/ε)) steps.

        :param r: current value; must be positive
        :param hbar: unused; accepted for interface symmetry
        :returns: the next value
        """
        if r == 0.0:
            r = 1e-9
        return 1.0 + 1.0 / r

    def flow(self, r0: float = 1.0, max_steps: int = 1000,
             tol: float = 1e-8) -> Dict[str, Any]:
        """
        Run the gradient flow from r0 to the φ attractor.

        :param r0: starting value
        :param max_steps: iteration limit
        :param tol: convergence tolerance
        :returns: dict with the trajectory and convergence information
        """
        r = r0
        trajectory = [r]
        for i in range(max_steps):
            r_new = self.step(r)
            trajectory.append(r_new)
            if abs(r_new - C.PHI) < tol:
                return {
                    'converged':   True,
                    'steps':       i + 1,
                    'final_r':     r_new,
                    'phi':         C.PHI,
                    'error':       abs(r_new - C.PHI),
                    'trajectory':  trajectory,
                }
            r = r_new
        return {
            'converged':  False,
            'steps':      max_steps,
            'final_r':    r,
            'phi':        C.PHI,
            'error':      abs(r - C.PHI),
            'trajectory': trajectory,
        }


# ── Clean House 2026-11-29: the correct critical-line statement (computed; ESTABLISHED:CALCULATED) ──────────────

def critical_line_reflection(samples=None) -> Dict[str, Any]:
    """
    The functional equation's reflection s → 1 − s̄ is, under the Cayley map z = (u − 1)/(u + 1) with u = s − ½, the pure
    inversion z → 1/z̄, and its fixed set Re s = ½ is the unit circle |z| = 1.

    Computed by two independent routes on every sample s: (A) reflect, then map; (B) map, then invert. The residual
    |A − B| is reported, with the distance of Re s = ½ points from the unit circle and the displacement of J_N (the
    quarter-turn map) at the same points. This is a statement about two maps of the plane. It places no zero anywhere:
    a point put on Re s = ½ lands on |z| = 1 by the definition of the line, and whether the nontrivial zeros are on that
    line is the Riemann hypothesis, which this engine does not decide. The pure inversion fixes the circle pointwise;
    J_N (order 4, no fixed point) does not, which is why the quarter turn breaks the correspondence.

    :param samples: points s = σ + it as complex numbers; default is a fixed grid with σ in {−1, 0.25, 0.5, 0.75, 2}
    :returns: dict with the residuals and the labels
    :rtype: dict
    """
    if samples is None:
        samples = [complex(sg, t) for sg in (-1.0, 0.25, 0.5, 0.75, 2.0) for t in (-30.0, -2.5, 0.3, 14.134725, 77.0)]

    def cayley(s):
        u = s - 0.5
        return (u - 1.0) / (u + 1.0)

    route_gap = max(abs(cayley(1.0 - s.conjugate()) - 1.0 / cayley(s).conjugate()) for s in samples)
    on_line = [s for s in samples if s.real == 0.5]
    circle_gap = max(abs(abs(cayley(s)) - 1.0) for s in on_line)
    off_line = min(abs(abs(cayley(s)) - 1.0) for s in samples if s.real != 0.5)
    j_move = min(abs(1j / cayley(s).conjugate() - cayley(s)) for s in on_line)
    return {'n_samples': len(samples), 'reflection_vs_inversion_residual': route_gap,
            'line_points_distance_from_unit_circle': circle_gap, 'off_line_min_distance_from_unit_circle': off_line,
            'J_N_min_displacement_on_the_line_images': j_move,
            'status': 'ESTABLISHED:CALCULATED',
            'note': 'two maps of the plane agree; no statement about where the zeros are (that is the Riemann hypothesis)'}
