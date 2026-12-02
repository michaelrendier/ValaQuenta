r"""
ValaQuenta.engines.operators.phase_operator.maths
=================================================
The Phase Operator: one object, two depictions.

The object is the one-parameter family  G(phi) = exp(phi J),  J^2 = -1.  Its two depictions are

* the OFFSET  phi  (a real number; the coordinate on the Lie algebra, additive), and
* the GATE    e^(i phi)  (a point of the unit circle; the group element, multiplicative).

Everything here is computed from definitions; nothing is read off a target.  Labels: ``:CALCULATED`` is appended to ESTABLISHED / THEORETICAL / OPEN for a result this
file's own code produces; ``ASSIGNED`` marks an input; ``CITED`` a statement taken from a source and not recomputed.

What the engine measures (all with the numbers in :func:`phase_operator`):

1. offset and gate:  the gate is the offset modulo 2 pi; the integer winding is what it loses; a sampled path is recovered from its gates only while each step is below pi.
2. Reading A (the repository's records, ``tier8_sedenion``: "V_n IS the Lagrangian phase offset at the n-th CD stratum"): offset(n) = V_n, the unit n-ball volume; gate = exp(i V_n).
   V_2 = pi gives the SIGN gate -1; V_3 gives a primitive cube root of unity; the ratios V_2/V_1 = V_4/V_2 = pi/2 exactly.
3. Reading B (standard geometry): a triangle accumulates its angle sum (pi flat; pi + area on the unit sphere; pi - deficit hyperbolic: CITED, not computed).
4. Reading C: the n-ball volume continued to complex dimension s = sigma + it.  Its scaling V(lambda r) = lambda^s V(r) has modulus lambda^sigma and phase t ln(lambda): the SCALAR PHASE
   SCALING FUNCTION.  On the critical line arg V_(1/2+it) = -theta(t) - arctan(2t) (theta = Riemann-Siegel theta) and arg zeta(1/2+it) = -theta(t) + (n+1) pi after n zeros.
5. Lineage: in log-polar coordinates (u = ln r, theta) the gate is ADD(phi) on theta, the arena change is ADD(ln lambda) on u, and the circle inversion is SIGN o ADD on u:
   tier 0 (``engines.foundations.add_scale_sign``).  The gate is the arena change turned by the quarter turn J of the log plane (J A_lambda J^-1 = G_(ln lambda), J^2 = -1).
6. Tower: left multiplication by cos(phi) + sin(phi) u in the Cayley-Dickson algebras.  L_u is skew-symmetric for a pure imaginary unit u, so  G^T G = I + sin^2(phi) (L_u^T L_u - I)
   and  sv(G)^2 = 1 + sin^2(phi) (s^2 - 1), s the singular values of L_u.  Orthogonal where |xy| = |x||y| (R, C, H, O); not so for a zero divisor (s in {0, 1, sqrt 2}):
   the 4-dimensional annihilator is contracted by |cos phi|.  The SIGN gate (phi = pi, G = -I) is orthogonal in every algebra.  The Hilbert-Schmidt product tr(L_a^T L_b)/16 = cos(a - b) holds in all
   of them (tr L^T L = 16 for every unit u), so it cannot see the defect.

Pure Python (math, cmath, random) except where a function says otherwise: complex Gamma, zeta and the Riemann-Siegel theta use mpmath (30 digits; a declared dependency of the repository),
and singular values use numpy.  Seeds are fixed.

Version: 0.1 (2026-12-02, Full Engine Protocol)
"""

import cmath
import math
import random
from typing import Any, Dict, List, Sequence

from ...foundations.add_scale_sign.maths import ASS
from ...sedenion_algebra.box_kite import maths as BK

TWO_PI = 2.0 * math.pi
HALF_PI = math.pi / 2.0

# the objects of Reading A: dimension -> name
OBJECTS = {0: "point", 1: "line (segment [-1, 1])", 2: "disk (plane circle)", 3: "3-ball", 4: "4-ball (quaternion)",
           5: "5-ball (the peak of V_n)", 6: "6-ball", 8: "8-ball (octonion)", 16: "16-ball (sedenion)", 24: "24-ball (Leech)"}


def _mp():
    import mpmath as mp
    mp.mp.dps = 30
    return mp


# ── 1. offset and gate ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

def gate(phi: float) -> complex:
    """The gate of an offset: exp(i phi).

    :param phi: the offset (radians)
    :returns: the unit complex number exp(i phi)
    """
    return cmath.exp(1j * phi)


def offset_gate(phi: float) -> Dict[str, Any]:
    """Offset, gate, principal offset, integer winding, and the round trip log(gate) - principal (0: the gate keeps phi mod 2 pi).

    :param phi: the offset (radians)
    """
    n = round(phi / TWO_PI)
    principal = phi - TWO_PI * n
    g = gate(phi)
    return {"offset": phi, "gate": [g.real, g.imag], "modulus": abs(g), "winding": n, "principal_offset": principal,
            "log_roundtrip_error": abs(cmath.log(g).imag - principal) if abs(abs(principal) - math.pi) > 1e-9 else 0.0,
            "label": "ESTABLISHED:CALCULATED"}


def unwrap_path(step: float, n: int = 400) -> Dict[str, Any]:
    """Recover a sampled path from its gates by unwrapping.  Error is 0 (to rounding) while every step is below pi and large when it exceeds pi (aliasing).

    :param step: the offset step per sample (radians)
    :param n: number of samples
    """
    phi = [k * step for k in range(n)]
    ang = [cmath.phase(gate(p)) for p in phi]
    un = [ang[0]]
    for a in ang[1:]:
        # bring the new angle within pi of the previous unwrapped value
        k = round((un[-1] - a) / TWO_PI)
        un.append(a + TWO_PI * k)
    err = max(abs((u - un[0]) - (p - phi[0])) for u, p in zip(un, phi))
    return {"step": step, "samples": n, "max_error": err, "aliased": err > 1.0, "label": "ESTABLISHED:CALCULATED"}


def gate_characters(nmax: int = 5, samples: int = 4000) -> Dict[str, Any]:
    """<e^(i n phi), e^(i m phi)> = 2 pi delta_nm on the circle (the gates' powers are orthogonal) and the integral of cos * sin is 0 (rectangle rule).

    :param nmax: powers -nmax..nmax
    :param samples: quadrature points
    """
    dx = TWO_PI / samples
    xs = [k * dx for k in range(samples)]
    worst = 0.0
    for n in range(-nmax, nmax + 1):
        for m in range(-nmax, nmax + 1):
            ip = sum(cmath.exp(1j * (n - m) * x) for x in xs) * dx
            worst = max(worst, abs(ip - (TWO_PI if n == m else 0.0)))
    cs = sum(math.cos(x) * math.sin(x) for x in xs) * dx
    return {"max_error_vs_2pi_delta": worst, "integral_cos_sin": cs, "label": "ESTABLISHED:CALCULATED"}


# ── 2. Reading A: the unit n-ball as offset ──────────────────────────────────────────────────────────────────────────────────────────────────

def ball_volume(n: float) -> float:
    """Volume of the unit n-ball, V_n = pi^(n/2) / Gamma(n/2 + 1).  V_0 = 1 (point), V_1 = 2 (segment [-1, 1]), V_2 = pi, V_3 = 4 pi / 3.

    :param n: the dimension (real; Gamma continues it between integers)
    :returns: the volume V_n
    """
    return math.pi ** (n / 2.0) / math.gamma(n / 2.0 + 1.0)


def sphere_area(n: float) -> float:
    """Area of the unit (n-1)-sphere in R^n: n V_n (S^0 = 2, S^1 = 2 pi, S^2 = 4 pi).

    :param n: the dimension of the embedding space R^n
    :returns: the area n V_n
    """
    return n * ball_volume(n)


def ball_phase_table() -> Dict[str, Any]:
    """Reading A: offset = V_n, gate = exp(i V_n), for the point, line, disk and balls, with the spheres and the named gates.

    ASSIGNED (a reading from the repository's records, not a theorem): the volume is used as an angle in radians.
    """
    rows = []
    for n, name in OBJECTS.items():
        v = ball_volume(n)
        g = gate(v)
        rows.append({"n": n, "object": name, "offset": v, "gate": [g.real, g.imag]})
    g2 = gate(ball_volume(2))
    g3 = gate(ball_volume(3))
    spheres = [{"sphere": f"S^{n - 1}", "area": sphere_area(n), "gate": [gate(sphere_area(n)).real, gate(sphere_area(n)).imag]} for n in (1, 2, 3, 4, 5)]
    return {"rows": rows, "spheres": spheres,
            "disk_gate_is_minus_one_error": abs(g2 + 1),
            "ball3_gate_cubed_minus_one": abs(g3 ** 3 - 1), "ball3_gate_is_not_one": abs(g3 - 1) > 0.1,
            "circle_gate_is_one_error": abs(gate(sphere_area(2)) - 1), "two_sphere_gate_is_one_error": abs(gate(sphere_area(3)) - 1),
            "label": "THEORETICAL:CALCULATED (reading ASSIGNED)"}


def step_ratios(max_n: int = 24) -> Dict[str, Any]:
    """The ratios between strata: V_2/V_1 = V_4/V_2 = pi/2 exactly; V_8/V_4 = pi^2/12; V_n/V_(n-2) = 2 pi / n.

    :param max_n: the largest n for the law V_n / V_(n-2) = 2 pi / n
    """
    pairs = [(0, 1), (1, 2), (2, 4), (4, 8), (8, 16), (16, 24)]
    ratios = [{"from": a, "to": b, "ratio": ball_volume(b) / ball_volume(a)} for a, b in pairs]
    law = max(abs(ball_volume(n) / ball_volume(n - 2) - TWO_PI / n) for n in range(2, max_n + 1))
    return {"ratios": ratios,
            "V2_over_V1_minus_pi_half": abs(ball_volume(2) / ball_volume(1) - HALF_PI),
            "V4_over_V2_minus_pi_half": abs(ball_volume(4) / ball_volume(2) - HALF_PI),
            "V8_over_V4_minus_pi2_over_12": abs(ball_volume(8) / ball_volume(4) - math.pi ** 2 / 12.0),
            "V8_over_V4_is_not_pi_half": abs(ball_volume(8) / ball_volume(4) - HALF_PI) > 0.5,
            "law_V_n_over_V_n_minus_2": law,
            "phi_ZD": ball_volume(24) - ball_volume(16), "phi_ZD_gate": [gate(ball_volume(24) - ball_volume(16)).real, gate(ball_volume(24) - ball_volume(16)).imag],
            "label": "ESTABLISHED:CALCULATED"}


# ── 3. Reading B: triangles ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────

def _unit(v: Sequence[float]) -> List[float]:
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v]


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _angle_at(p: Sequence[float], q: Sequence[float], r: Sequence[float]) -> float:
    t1 = [qi - _dot(p, q) * pi for qi, pi in zip(q, p)]
    t2 = [ri - _dot(p, r) * pi for ri, pi in zip(r, p)]
    return math.acos(max(-1.0, min(1.0, _dot(t1, t2) / (math.sqrt(_dot(t1, t1)) * math.sqrt(_dot(t2, t2))))))


def triangle_phase(seed: int = 3) -> Dict[str, Any]:
    """Reading B: the angle sum of a triangle as its phase offset.  Euclidean: pi (gate -1).  Spherical (unit sphere): pi + area, area from L'Huilier's theorem.
    The octant (three right angles): 3 pi/2, excess pi/2 = 4 pi / 8, gate -i.  Hyperbolic (ideal triangle): angle sum 0, deficit pi, gate 1 -- CITED (Lambert), not computed.

    :param seed: seed of the random triangles
    """
    rng = random.Random(seed)
    pts = [complex(rng.random(), rng.random()) for _ in range(3)]
    ang = lambda a, b, c: abs(cmath.phase((c - a) / (b - a)))
    eu = ang(pts[0], pts[1], pts[2]) + ang(pts[1], pts[2], pts[0]) + ang(pts[2], pts[0], pts[1])
    A, B, C = (_unit([rng.gauss(0, 1) for _ in range(3)]) for _ in range(3))
    tot = _angle_at(A, B, C) + _angle_at(B, C, A) + _angle_at(C, A, B)
    a, b, c = math.acos(_dot(B, C)), math.acos(_dot(C, A)), math.acos(_dot(A, B))
    s = (a + b + c) / 2.0
    area = 4.0 * math.atan(math.sqrt(max(0.0, math.tan(s / 2) * math.tan((s - a) / 2) * math.tan((s - b) / 2) * math.tan((s - c) / 2))))
    ex, ey, ez = [1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]
    to = _angle_at(ex, ey, ez) + _angle_at(ey, ez, ex) + _angle_at(ez, ex, ey)
    return {"euclid_angle_sum_minus_pi": eu - math.pi, "euclid_gate": [gate(eu).real, gate(eu).imag],
            "sphere_angle_sum": tot, "sphere_pi_plus_area": math.pi + area, "sphere_difference": abs(tot - math.pi - area),
            "octant_angle_sum": to, "octant_excess": to - math.pi, "octant_four_pi_over_8": 4 * math.pi / 8, "octant_gate": [gate(to).real, gate(to).imag],
            "hyperbolic_ideal": {"angle_sum": 0.0, "deficit": math.pi, "gate": [1.0, 0.0], "label": "CITED (Lambert), not computed"},
            "label": "ESTABLISHED:CALCULATED"}


# ── 4. lineage: the maps in log-polar coordinates (u = ln r, theta) ─────────────────────────────────────────────────────────────────────────

def arena_lineage(points: int = 2000, seed: int = 5, phi: float = 0.7, lam: float = 3.0, radius: float = 1.0 / math.sqrt(2.0)) -> Dict[str, Any]:
    """The gate, the arena change and the circle inversion as tier-0 maps (``ASS``) on (u, theta), against the same maps on the complex plane, and the relations among them.

    gate G_phi: theta -> theta + phi (ADD).  arena change A_lam: z -> lam z, i.e. u -> u + ln lam (ADD).  circle inversion I_R: z -> R^2 / conj(z): u -> 2 ln R - u (SIGN o ADD), theta unchanged.
    Relations: G A = A G; I G I = G; I A_lam I = A_(1/lam); the holomorphic inversion z -> R^2 / z maps G_phi to G_(-phi).

    :param points: number of random points
    :param seed: seed
    :param phi: the offset used
    :param lam: the arena factor used
    :param radius: R of the inversion (R_H = 1/sqrt 2 in the records)
    """
    rng = random.Random(seed)
    inv_u = ASS(add=2 * math.log(radius), scale=1.0, sign=-1)
    G = lambda z, p: cmath.exp(1j * p) * z
    A = lambda z, s: s * z
    I = lambda z: radius * radius / z.conjugate()
    IH = lambda z: radius * radius / z

    def lp(z, gate_=0.0, arena=1.0, inv=False):
        u, th = math.log(abs(z)), cmath.phase(z)
        if inv:
            u = inv_u(u)
        return cmath.exp(ASS.ADD(math.log(arena))(u) + 1j * ASS.ADD(gate_)(th))

    zs = [complex(rng.gauss(0, 1.5), rng.gauss(0, 1.5)) for _ in range(points)]
    e_gate = max(abs(lp(z, gate_=phi) - G(z, phi)) for z in zs)
    e_arena = max(abs(lp(z, arena=lam) - A(z, lam)) for z in zs)
    e_inv = max(abs(lp(z, inv=True) - I(z)) for z in zs)
    wrong = max(abs(lp(z, inv=True) - IH(z)) for z in zs)
    return {"points": points, "gate_vs_plane": e_gate, "arena_vs_plane": e_arena, "inversion_vs_plane": e_inv, "control_wrong_inversion_differs_by": wrong,
            "I_G_I_equals_G": max(abs(I(G(I(z), phi)) - G(z, phi)) for z in zs), "G_A_commute": max(abs(G(A(z, lam), phi) - A(G(z, phi), lam)) for z in zs),
            "I_A_I_equals_A_inverse": max(abs(I(A(I(z), lam)) - A(z, 1.0 / lam)) for z in zs), "holomorphic_inversion_flips_gate": max(abs(IH(G(IH(z), phi)) - G(z, -phi)) for z in zs),
            "label": "THEORETICAL:CALCULATED (lineage ASSIGNED: the tier of each map is the reading under test)"}


def quarter_turn_lineage(lam: float = 2.5, points: int = 1000, seed: int = 7) -> Dict[str, Any]:
    """In the log plane w = ln z: A_lam is w -> w + ln lam, G_phi is w -> w + i phi, J is w -> i w.  J A_lam J^-1 = G_(ln lam) and J^2 = -1 (the point reflection, SIGN).

    :param lam: the arena factor
    :param points: number of random points
    :param seed: seed
    """
    rng = random.Random(seed)
    w = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(points)]
    J = lambda x: 1j * x
    Ji = lambda x: -1j * x
    A = lambda x: x + math.log(lam)                 # the arena change in the log plane
    G = lambda x, p: x + 1j * p                      # the gate in the log plane
    return {"J_A_Jinv_equals_gate_of_ln_lambda": max(abs(J(A(Ji(x))) - G(x, math.log(lam))) for x in w),
            "J_squared_plus_identity": max(abs(J(J(x)) + x) for x in w), "label": "ESTABLISHED:CALCULATED"}


# ── 5. Reading C: the n-ball volume at complex dimension; the scalar phase scaling function ────────────────────────────────────────────────

def ball_volume_complex(s: complex) -> complex:
    """V_s = pi^(s/2) / Gamma(s/2 + 1) at complex dimension s (mpmath, 30 digits).

    :param s: the complex dimension sigma + i t
    :returns: the complex volume V_s
    """
    mp = _mp()
    sc = mp.mpc(s.real, s.imag)
    return complex(mp.pi ** (sc / 2) / mp.gamma(sc / 2 + 1))


def phase_scaling(sigma: float = 0.5, t: float = 14.134725141734693, lam: float = 2.5, r: float = 3.0) -> Dict[str, Any]:
    """The scalar phase scaling function.  V(lam r) = lam^s V(r) at s = sigma + it has modulus lam^sigma and phase t ln(lam) (mod 2 pi); the arena change at dimension s equals
    lam^sigma times the gate G_(t ln lam).

    :param sigma: real part of the dimension
    :param t: imaginary part
    :param lam: the arena factor
    :param r: the radius
    """
    mp = _mp()
    s = mp.mpc(sigma, t)
    V = lambda rr: mp.pi ** (s / 2) / mp.gamma(s / 2 + 1) * mp.mpf(rr) ** s
    ratio = V(lam * r) / V(r)
    want = (t * math.log(lam))
    d = (float(mp.arg(ratio)) - want + math.pi) % TWO_PI - math.pi
    return {"s": [sigma, t], "lambda": lam, "modulus": float(abs(ratio)), "modulus_lambda_sigma": lam ** sigma, "phase": float(mp.arg(ratio)),
            "phase_t_ln_lambda_mod_2pi": want % TWO_PI, "phase_difference": abs(d),
            "arena_equals_modulus_times_gate": abs(complex(ratio) - lam ** sigma * cmath.exp(1j * want)), "label": "ESTABLISHED:CALCULATED"}


def critical_line_offset(t: float = 14.134725141734693) -> Dict[str, Any]:
    """arg V_(1/2+it) = -theta(t) - arctan(2 t), theta the Riemann-Siegel theta (arg Gamma(1/4 + it/2) - (t/2) ln pi).  The pi/2 of the large-t limit comes from the factor s/2 in Gamma(s/2 + 1) = (s/2) Gamma(s/2).

    :param t: the height on the critical line
    """
    mp = _mp()
    s = mp.mpc(0.5, t)
    V = mp.pi ** (s / 2) / mp.gamma(s / 2 + 1)
    off = mp.arg(V)
    pred = -mp.siegeltheta(t) - mp.atan(2 * mp.mpf(t))
    d = (off - pred + mp.pi) % (2 * mp.pi) - mp.pi
    return {"t": t, "modulus": float(abs(V)), "offset": float(off), "minus_theta_minus_arctan_2t": float(pred), "difference": float(abs(d)),
            "gate": [float(mp.cos(off)), float(mp.sin(off))], "pi_half_minus_arctan_2t": float(mp.pi / 2 - mp.atan(2 * mp.mpf(t))), "label": "ESTABLISHED:CALCULATED"}


def critical_line_zero_count(n_max: int = 8) -> Dict[str, Any]:
    """At the midpoint t_n between zero n and zero n+1: arg zeta(1/2 + i t_n) = -theta(t_n) + (n + 1) pi (mod 2 pi).  (zeta(1/2) = -1.46 < 0, so Z(t) < 0 before the first zero.)  The gate sees the zero
    count; the smooth offset -theta does not.  Zeros from mpmath.zetazero.

    :param n_max: how many midpoints (n = 1 .. n_max)
    """
    mp = _mp()
    zs = [mp.zetazero(k).imag for k in range(1, n_max + 2)]
    worst = mp.mpf(0)
    for n in range(1, n_max + 1):
        t = (zs[n - 1] + zs[n]) / 2
        d = (mp.arg(mp.zeta(mp.mpc(0.5, t))) + mp.siegeltheta(t) - (n + 1) * mp.pi + mp.pi) % (2 * mp.pi) - mp.pi
        worst = max(worst, abs(d))
    return {"midpoints": n_max, "max_error": float(worst), "first_zero": float(zs[0]), "label": "ESTABLISHED:CALCULATED"}


# ── 6. the tower: the phase operator through the Cayley-Dickson algebras ────────────────────────────────────────────────────────────────────

def _mul(x, y):
    return BK.multiply(list(x), list(y))


def _left_matrix(x):
    cols = []
    for j in range(16):
        e = [0.0] * 16
        e[j] = 1.0
        cols.append(_mul(x, e))
    return [[cols[j][i] for j in range(16)] for i in range(16)]       # column j = x * e_j


def tower_direction(kind: str, seed: int = 5) -> List[float]:
    """A unit pure-imaginary sedenion: 'e1' (an octonion unit: control), 'random' (seeded), or 'zero_divisor' (a unit diagonal e_1 + e_10 over sqrt 2, u^2 = -1).

    :param kind: 'e1', 'random' or 'zero_divisor'
    :param seed: seed for 'random'
    """
    if kind == "e1":
        v = [0.0] * 16
        v[1] = 1.0
        return v
    if kind == "random":
        rng = random.Random(seed)
        v = [0.0] + [rng.gauss(0, 1) for _ in range(15)]
        return _unit(v)
    if kind == "zero_divisor":
        return _unit([float(x) for x in BK.diagonals(1, 2)[0]])
    raise KeyError(kind)


def tower_gate(kind: str = "zero_divisor", phi: float = 0.7, psi: float = 0.5, seed: int = 5) -> Dict[str, Any]:
    """The phase operator G(phi) = L_(cos phi + sin phi u) on the 16-component sedenions (numpy for the singular values).

    Returns the orthogonality defect max|G^T G - I|, the singular values, the law error | sv(G)^2 - (1 + sin^2 phi (s^2 - 1)) | (s: singular values of L_u), the skew-symmetry of L_u, tr(L_u^T L_u),
    the Hilbert-Schmidt value tr(G(phi)^T G(psi))/16 against cos(phi - psi), the operator group-law defect |G(phi) G(psi) - G(phi + psi)| and the element-level law |e^(phi u) e^(psi u) - e^((phi+psi) u)|.

    :param kind: 'e1', 'random' or 'zero_divisor'
    :param phi: the offset
    :param psi: a second offset (group law, Hilbert-Schmidt)
    :param seed: seed for 'random'
    """
    import numpy as np
    u = tower_direction(kind, seed)
    one = [1.0] + [0.0] * 15
    ex = lambda p: [math.cos(p) * a + math.sin(p) * b for a, b in zip(one, u)]
    L = lambda x: np.array(_left_matrix(x))
    Lu, G, G2, G12 = L(u), L(ex(phi)), L(ex(psi)), L(ex(phi + psi))
    su = np.linalg.svd(Lu, compute_uv=False)
    sg = np.sort(np.linalg.svd(G, compute_uv=False) ** 2)
    pred = np.sort(1 + math.sin(phi) ** 2 * (su ** 2 - 1))
    uu = _mul(u, u)
    return {"direction": kind, "phi": phi,
            "orthogonality_defect": float(np.abs(G.T @ G - np.eye(16)).max()),
            "singular_values_min": float(np.sqrt(sg.min())), "singular_values_max": float(np.sqrt(sg.max())),
            "abs_cos_phi": abs(math.cos(phi)), "singular_values_equal_abs_cos_phi": int(np.sum(np.abs(np.sqrt(sg) - abs(math.cos(phi))) < 1e-9)),
            "law_error": float(np.abs(sg - pred).max()), "Lu_skew_error": float(np.abs(Lu.T + Lu).max()), "trace_LuT_Lu": float(np.trace(Lu.T @ Lu)),
            "hilbert_schmidt": float(np.trace(G.T @ G2) / 16), "cos_phi_minus_psi": math.cos(phi - psi),
            "operator_group_law_defect": float(np.abs(G @ G2 - G12).max()),
            "element_law_error": max(abs(a - b) for a, b in zip(_mul(ex(phi), ex(psi)), ex(phi + psi))),
            "u_squared_plus_one": max(abs(a - b) for a, b in zip(uu, [-1.0] + [0.0] * 15)),
            "rank_at_quarter_turn": int(np.sum(np.linalg.svd(L(ex(HALF_PI)), compute_uv=False) > 1e-9)),
            "sign_gate_defect": float(np.abs(L(ex(math.pi)).T @ L(ex(math.pi)) - np.eye(16)).max()),
            "label": "ESTABLISHED:CALCULATED"}


def tower_scan(phis: Sequence[float] = (0.3, 0.7, 1.2, 2.0)) -> Dict[str, Any]:
    """tower_gate for the three directions over several offsets: the defect law and the HS identity.

    :param phis: offsets
    """
    out = {}
    for kind in ("e1", "random", "zero_divisor"):
        rows = [tower_gate(kind, p) for p in phis]
        out[kind] = {"max_law_error": max(r["law_error"] for r in rows), "max_defect": max(r["orthogonality_defect"] for r in rows),
                     "max_hs_error": max(abs(r["hilbert_schmidt"] - r["cos_phi_minus_psi"]) for r in rows), "trace_LuT_Lu": rows[0]["trace_LuT_Lu"],
                     "Lu_skew_error": rows[0]["Lu_skew_error"], "max_element_law_error": max(r["element_law_error"] for r in rows),
                     "sign_gate_defect": rows[0]["sign_gate_defect"]}
    return out


# ── the record ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────

def phase_operator() -> Dict[str, Any]:
    """The record: nine labelled steps and every computed check (the engine's one-call summary)."""
    og = offset_gate(5.0)
    up = [unwrap_path(s) for s in (0.5, 3.0, 3.3)]
    bt = ball_phase_table()
    sr = step_ratios()
    tp = triangle_phase()
    lin = arena_lineage()
    ql = quarter_turn_lineage()
    ps = phase_scaling()
    cl = critical_line_offset()
    ts = tower_scan()
    return {
        "claim": ("One object, two depictions: the offset (additive) and the gate (multiplicative) of G(phi) = exp(phi J). They are orthogonal where the algebra composes (R, C, H, O) and not pointwise in the sedenions, "
                  "where the defect is sin^2(phi) (L_u^T L_u - I); the arena change is the phase operator turned by the quarter turn in log space."),
        "steps": [
            {"n": 1, "step": "offset and gate: the gate is the offset mod 2 pi; the winding is lost", "result": og, "label": "ESTABLISHED:CALCULATED"},
            {"n": 2, "step": "unwrapping a sampled path recovers the offset while each step is below pi", "result": up, "label": "ESTABLISHED:CALCULATED"},
            {"n": 3, "step": "Reading A: offset = unit n-ball volume V_n; the disk's gate is -1, the 3-ball's a cube root of unity", "result": bt["disk_gate_is_minus_one_error"], "label": bt["label"]},
            {"n": 4, "step": "the strata ratios V_2/V_1 = V_4/V_2 = pi/2 exactly, V_8/V_4 = pi^2/12", "result": {k: v for k, v in sr.items() if k.startswith("V")}, "label": sr["label"]},
            {"n": 5, "step": "Reading B: triangle angle sums (flat pi, spherical pi + area)", "result": {"euclid": tp["euclid_angle_sum_minus_pi"], "sphere": tp["sphere_difference"]}, "label": tp["label"]},
            {"n": 6, "step": "lineage: gate = ADD on theta, arena = ADD on u, inversion = SIGN o ADD on u (tier 0, log-polar)", "result": lin, "label": lin["label"]},
            {"n": 7, "step": "the scalar phase scaling function t ln(lambda): the arena change at imaginary dimension is a gate", "result": {"phase_difference": ps["phase_difference"], "J_A_Jinv_equals_gate": ql["J_A_Jinv_equals_gate_of_ln_lambda"]}, "label": "ESTABLISHED:CALCULATED"},
            {"n": 8, "step": "the critical line: arg V_(1/2+it) = -theta(t) - arctan(2t)", "result": cl["difference"], "label": cl["label"]},
            {"n": 9, "step": "the tower: defect law sv(G)^2 = 1 + sin^2(phi)(s^2 - 1); HS product blind to it", "result": ts, "label": "ESTABLISHED:CALCULATED"},
        ],
        "not_shown": ["that the volume V_n is an angle (Reading A is a reading from the records, ASSIGNED)", "the hyperbolic triangle row (CITED)",
                      "that the Phase 8 'H/4 = pi/2' step is the pi/2 of the arctan (the arithmetic V_2/V_1 = V_4/V_2 = pi/2 is shown; the identification is not)"],
        "label": "THEORETICAL:CALCULATED",
    }
