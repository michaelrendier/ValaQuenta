"""Orthogonality and the emergence of i (Cody 2026-12-02: "the orthogonality needs a method to rotate between the two orthogonal relationships ... that's why more meaning is found in i").

Each test says what the computation returns if the hypothesis is FALSE (Prime Directive #5).  The two stated hypotheses of the author are kept as written; where the
measurement disagrees the test records the disagreement (Prime Directive #2), it is not tuned away.  Numbers are computed here; the statement under test is in the docstring.

    PYTHONPATH=/home/rendier/Projects/ThePlace /home/rendier/Projects/ThePlace/ValaQuenta/.venv/bin/python -m pytest Testing/test_orthogonality_and_i.py -p no:cacheprovider -s
"""
import cmath
import math

import numpy as np
from scipy.optimize import minimize

RNG = np.random.default_rng(20261202)


def rot(theta):
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c, -s], [s, c]])


# ---------------------------------------------------------------------------------------------- H1: a rotation between two orthogonal directions forces i
def test_H1_a_real_quarter_turn_exists_only_in_even_dimension():
    """HYPOTHESIS: to move between two orthogonal relations you need J with J v orthogonal to v for every v and |J v| = |v| (an orthogonal map).
    Such a J is orthogonal AND antisymmetric, so J^2 = -I (an operator that squares to -1: i).  det(J)^2 = det(-I) = (-1)^n, so n must be EVEN.
    IF FALSE: a minimiser of |J^T J - I| + |J^2 + I| would reach ~0 for odd n as well."""
    def residual(n):
        best = 1e9
        for _ in range(12):
            x0 = RNG.normal(size=n * n)
            f = lambda x: (lambda J: np.linalg.norm(J.T @ J - np.eye(n)) ** 2 + np.linalg.norm(J @ J + np.eye(n)) ** 2)(x.reshape(n, n))
            best = min(best, minimize(f, x0, method="BFGS", options={"gtol": 1e-12, "maxiter": 4000}).fun)
        return best
    res = {n: residual(n) for n in (2, 3, 4, 5, 6)}
    print("H1 best residual of  |J^T J - I|^2 + |J^2 + I|^2  by dimension:", {n: f"{v:.2e}" for n, v in res.items()})
    for n in (2, 4, 6):
        assert res[n] < 1e-9, n                       # exists
    for n in (3, 5):
        assert res[n] > 0.1, n                        # does not (the odd-n residual stays far from 0)
    J = rot(math.pi / 2)
    v = RNG.normal(size=(1000, 2))
    assert np.allclose(np.einsum("ij,ij->i", v @ J.T, v), 0) and np.allclose(J @ J, -np.eye(2))


def test_H1b_the_rotation_group_is_generated_by_J_and_euler_is_the_solution():
    """HYPOTHESIS: the one-parameter group that carries e1 to e2 is exp(theta J) = cos(theta) I + sin(theta) J (the generator squares to -1).
    IF FALSE: a REAL scalar generator a (a^2 > 0) would also reach e2 from e1: exp(theta a) e1 stays on the e1 axis for every theta."""
    from scipy.linalg import expm
    J = rot(math.pi / 2)
    for th in np.linspace(-6, 6, 25):
        assert np.allclose(expm(th * J), math.cos(th) * np.eye(2) + math.sin(th) * J, atol=1e-12)
    e1, e2 = np.array([1.0, 0]), np.array([0, 1.0])
    reach = [abs(float(e2 @ (math.exp(th * a) * e1))) for a in (0.5, 1, -1, 2) for th in np.linspace(-5, 5, 41)]
    assert max(reach) == 0.0                           # a real scalar never leaves the axis
    assert np.allclose(expm((math.pi / 2) * J) @ e1, e2)   # i does it in a quarter turn


# ---------------------------------------------------------------------------------------------- H2: dot and cross are the real and imaginary parts; i carries the direction
def test_H2_dot_is_Re_and_cross_is_Im_of_conj_z_w_and_only_Im_knows_the_order():
    """HYPOTHESIS: conj(z) w = dot + i cross.  Exchanging the two vectors (R->B versus B->R) leaves the dot and FLIPS the cross.
    IF FALSE: the real part would change with the order, or the imaginary part would not."""
    z = RNG.normal(size=100000) + 1j * RNG.normal(size=100000); w = RNG.normal(size=100000) + 1j * RNG.normal(size=100000)
    dot = z.real * w.real + z.imag * w.imag; cross = z.real * w.imag - z.imag * w.real
    assert np.allclose((np.conj(z) * w).real, dot, atol=1e-12) and np.allclose((np.conj(z) * w).imag, cross, atol=1e-12)
    assert np.allclose((np.conj(w) * z).real, dot, atol=1e-12) and np.allclose((np.conj(w) * z).imag, -cross, atol=1e-12)
    # information: with the lengths fixed, the dot leaves TWO angles (+-theta); dot and cross together leave ONE
    th = RNG.uniform(-math.pi, math.pi, 20000)
    cands_dot = [np.sum(np.isclose(np.cos(np.array([t, -t])), math.cos(t))) for t in th[:2000]]
    assert set(cands_dot) == {2}                       # cos t = cos(-t): the order is invisible to the real part
    ok = sum(1 for t in th[:2000] if len({round(math.atan2(math.sin(a), math.cos(a)), 9) for a in (t, -t) if math.isclose(math.cos(a), math.cos(t)) and math.isclose(math.sin(a), math.sin(t))}) == 1)
    assert ok == 2000                                  # cos AND sin fix it


def test_H2b_multiplying_by_i_swaps_dot_and_cross_which_is_the_theta_plus_pi_over_2_of_J_N():
    """HYPOTHESIS: the angle shift theta -> theta + pi/2 of the inversion J_N is multiplication by i, and it exchanges dot and cross: Re(i conj(z) w) = -Im(conj(z) w).
    IF FALSE: a shift by any other angle than pi/2 would swap them too; the swap is exact only at pi/2 (mod pi)."""
    z = RNG.normal(size=50000) + 1j * RNG.normal(size=50000); w = RNG.normal(size=50000) + 1j * RNG.normal(size=50000)
    p = np.conj(z) * w
    assert np.allclose((1j * p).real, -p.imag, atol=1e-12) and np.allclose((1j * p).imag, p.real, atol=1e-12)
    for a in (math.pi / 3, math.pi / 4, 0.1):          # negative control: other angles mix them, they do not swap
        q = cmath.exp(1j * a) * p
        assert not np.allclose(q.real, -p.imag, atol=1e-3)


# ---------------------------------------------------------------------------------------------- H3: the forward and the return operator are orthogonal, necessitating the minus
def hs(A, B):                                          # the REAL Hilbert-Schmidt product Re tr(A^dagger B)
    return float(np.real(np.trace(A.conj().T @ B)))


def herm_parts(X):
    return (X + X.conj().T) / 2, (X - X.conj().T) / 2   # dot (Hermitian) and cross (anti-Hermitian)


def test_H3a_the_dot_and_cross_parts_of_any_operator_are_orthogonal():
    """FACT TO CONFIRM (it is what makes 'the minus sign build in both products'): Re tr(H^dagger K) = 0 for H Hermitian and K anti-Hermitian, for every X = H + K.
    IF FALSE: random complex matrices would show a nonzero product."""
    worst = 0.0
    for n in (2, 3, 8, 16):
        for _ in range(200):
            X = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); H, K = herm_parts(X)
            worst = max(worst, abs(hs(H, K)))
    print("H3a worst |Re tr(H^dag K)| over 800 random complex matrices:", f"{worst:.2e}")
    assert worst < 1e-11


def test_H3b_forward_and_return_operators_X_and_Xdag_are_NOT_orthogonal_in_general():
    """AUTHOR'S EXPECTATION: H_RB (forward term X) is orthogonal to H_BR (return term X^dagger).  EXACT RESULT: <X, X^dagger> = |H|^2 - |K|^2, so they are orthogonal
    only when the dot part and the cross part have EQUAL norm; for a random X they are not.  IF the expectation were generally true this would be ~0 for random X."""
    worst_identity, vals = 0.0, []
    for _ in range(500):
        n = int(RNG.integers(2, 12)); X = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); H, K = herm_parts(X)
        lhs = hs(X, X.conj().T); rhs = np.linalg.norm(H) ** 2 - np.linalg.norm(K) ** 2
        worst_identity = max(worst_identity, abs(lhs - rhs) / max(1.0, abs(rhs))); vals.append(abs(lhs) / np.linalg.norm(X) ** 2)
    print(f"H3b identity <X,X^dag> = |H|^2-|K|^2 holds to {worst_identity:.1e}; median |<X,X^dag>|/|X|^2 for random X = {np.median(vals):.3f} (0 would be orthogonal)")
    assert worst_identity < 1e-10
    assert np.median(vals) > 0.01                      # generically NOT orthogonal: the expectation does not hold for a generic operator


def test_H3c_they_are_orthogonal_exactly_when_the_two_parts_balance_and_then_plus_and_minus_have_equal_length():
    """RESULT: X perp X^dagger  <=>  |H| = |K|  <=>  |X + X^dag| = |X - X^dag| (Pythagoras).  Construction: normalise H and K to equal norm.
    IF FALSE: the balanced construction would not be orthogonal, or the sum and difference would differ in length."""
    for _ in range(100):
        n = int(RNG.integers(2, 12)); X = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); H, K = herm_parts(X)
        Xb = H / np.linalg.norm(H) + K / np.linalg.norm(K)
        assert abs(hs(Xb, Xb.conj().T)) < 1e-10
        assert abs(np.linalg.norm(Xb + Xb.conj().T) - np.linalg.norm(Xb - Xb.conj().T)) < 1e-10
        assert abs(np.linalg.norm(X + X.conj().T) - np.linalg.norm(X - X.conj().T)) > 1e-6     # an unbalanced X: sum and difference differ


def test_H3d_pure_rotations_forward_theta_and_back_minus_theta():
    """The forward pass as a rotation R(theta) and the return pass R(-theta) = R(theta)^T: <R(t), R(-t)> = n cos(2t).  Orthogonal at t = pi/4 (an eighth turn each; the
    two differ by a QUARTER turn = i); ANTIPARALLEL at t = pi/2 (J and -J = J^T: the minus sign IS the relation); parallel at t = 0.
    IF FALSE: the product would not follow n cos 2t."""
    for n in (2, 4, 16):
        # block-diagonal planar rotations: the n-dimensional case is n/2 copies of the plane
        R = lambda t: np.kron(np.eye(n // 2), rot(t))
        for t in np.linspace(-3, 3, 41):
            assert abs(hs(R(t), R(-t)) - n * math.cos(2 * t)) < 1e-10
        assert abs(hs(R(math.pi / 4), R(-math.pi / 4))) < 1e-10
        assert abs(hs(R(math.pi / 2), R(-math.pi / 2)) + n) < 1e-10 and abs(hs(R(0), R(0)) - n) < 1e-10
    J = rot(math.pi / 2); assert np.allclose(J.T, -J)
    print("H3d forward/return rotations: orthogonal at +-pi/4, antiparallel at +-pi/2 (J^T = -J), parallel at 0")


# ---------------------------------------------------------------------------------------------- H4: the actual J_red / J_blue of ptol.c (project() read from ptol.c lines 280-296)
P = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]       # ptol.c P[16], line 170 (printed by the run)
BLUE = {4, 5, 6, 7, 12, 13, 14, 15}


def project(text, sig):
    b = np.frombuffer(text.encode("utf-8", "ignore"), dtype=np.uint8).astype(float); i = np.arange(1, len(b) + 1)
    v = np.zeros(16)
    for k in range(16):
        ph = 2 * np.pi * i / P[k]; w = np.sin(ph) if k in BLUE else np.cos(ph)
        v[k] = np.sum(b * i ** (-sig) * w)
    return v


def test_H4_ptol_J_red_and_J_blue_are_orthogonal_by_disjoint_support_but_their_basis_functions_are_not():
    """MEASUREMENT on the code's own projection.  (a) J_red uses shells {0-3,8-11}, J_blue {4-7,12-15}: disjoint coordinates, so J_red perp J_blue in R^16 exactly, and
    |J_red + J_blue| = |J_red - J_blue| exactly (the minus costs no length).  (b) The generating FUNCTIONS are not orthogonal: sum_i i^(-2 sigma) cos(2 pi i/p_k) sin(2 pi i/p_m)
    is not 0 for the paired shells (k, k xor 4) (they carry DIFFERENT primes, so they are not one complex number cos + i sin).  IF the pairing were a complex structure at one
    frequency, the two sums at the same prime would vanish over full periods."""
    text = "The response is the shadow of the geometry. These scalars are the geometry. The words are the shadow." * 3
    for sig in (0.25, 0.5, 1.0):
        v = project(text, sig); red = v.copy(); blue = v.copy()
        for k in range(16):
            (blue if k not in BLUE else red)[k] = 0.0
        assert abs(red @ blue) < 1e-9
        assert abs(np.linalg.norm(red + blue) - np.linalg.norm(red - blue)) < 1e-9
    n = np.arange(1, 4001)
    resid = {}
    for sig in (0.5, 1.0):
        resid[sig] = [float(np.sum(n ** (-2.0 * sig) * np.cos(2 * np.pi * n / P[k]) * np.sin(2 * np.pi * n / P[k ^ 4])) / math.sqrt(np.sum(n ** (-2.0 * sig) * np.cos(2 * np.pi * n / P[k]) ** 2) * np.sum(n ** (-2.0 * sig) * np.sin(2 * np.pi * n / P[k ^ 4]) ** 2))) for k in range(16) if k not in BLUE]
    print("H4 normalised <cos_k, sin_(k^4)> for the 8 red shells, sigma=0.5:", [f"{x:+.3f}" for x in resid[0.5]])
    print("H4 normalised <cos_k, sin_(k^4)> for the 8 red shells, sigma=1.0:", [f"{x:+.3f}" for x in resid[1.0]])
    assert max(abs(x) for x in resid[0.5]) > 0.01      # the basis FUNCTIONS are not orthogonal: what is missing is a common period (full-period sums over a shared prime)
    same = [float(np.sum(np.cos(2 * np.pi * np.arange(p) / p) * np.sin(2 * np.pi * np.arange(p) / p))) for p in (5, 7, 11, 13)]
    assert max(abs(x) for x in same) < 1e-9            # control: over one FULL period at ONE prime, cos and sin ARE orthogonal (the complex structure is there when the period is shared)


# ---------------------------------------------------------------------------------------------- H5: the Inside-Out inversion J_N (the engine's own code)
def test_H5_J_N_is_z_to_i_over_conj_z_and_reverses_handedness_while_keeping_the_dot():
    """The engine's InversionMap.apply: (r, theta) -> (1/r, theta + pi/2).  In complex form J_N(z) = i / conj(z)  (the inversion r -> 1/r is conj-linear, so J_N is
    ANTI-conformal; the quarter turn is the factor i).  Consequences tested on the engine's own function:  J_N^2 = -z (a half turn), J_N^4 = identity;  the Jacobian determinant is
    NEGATIVE (handedness reverses) and the conformal factor is 1/r^4:  a pair of tangent vectors (u, v) maps to a pair whose DOT is scaled by 1/r^4 and whose CROSS is scaled by -1/r^4.
    IF FALSE: the cross would not change sign, or the determinant would be positive (an ordinary conformal map like z -> 1/z keeps handedness: negative control)."""
    from ValaQuenta.engines.operators.inversion.maths import InversionMap
    M = InversionMap()
    for _ in range(500):
        z = complex(RNG.normal(), RNG.normal())
        if abs(z) < 0.1:
            continue
        r, th = abs(z), cmath.phase(z); r2, th2 = M.apply(r, th)
        assert abs(r2 * cmath.exp(1j * th2) - 1j / z.conjugate()) < 1e-10
        assert abs(1j / (1j / z.conjugate()).conjugate() - (-z)) < 1e-10                  # J_N^2 = -z
    assert all(abs(M.apply_n(1.7, 0.3, 4)[-1][0] - 1.7) < 1e-12 for _ in range(1)) and abs((M.apply_n(1.7, 0.3, 4)[-1][1] - 0.3) - 2 * math.pi) < 1e-12   # four strokes: a full turn
    f = lambda z_: 1j / np.conj(z_)
    g = lambda z_: 1 / z_                                                                   # negative control: an ordinary conformal map (holomorphic)
    def jac(fn, z0, h=1e-6):
        a = (fn(z0 + h) - fn(z0 - h)) / (2 * h); b = (fn(z0 + 1j * h) - fn(z0 - 1j * h)) / (2 * h)
        return np.array([[a.real, b.real], [a.imag, b.imag]])
    for _ in range(200):
        z0 = complex(RNG.normal(), RNG.normal())
        if abs(z0) < 0.3:
            continue
        Jf, Jg = jac(f, z0), jac(g, z0); r = abs(z0)
        assert np.linalg.det(Jf) < 0 and np.linalg.det(Jg) > 0                              # J_N reverses handedness, 1/z does not
        u, v = RNG.normal(size=2), RNG.normal(size=2)
        dot0, cr0 = u @ v, u[0] * v[1] - u[1] * v[0]; du, dv = Jf @ u, Jf @ v
        assert abs(du @ dv - dot0 / r ** 4) < 1e-4 * (1 + abs(dot0)) and abs((du[0] * dv[1] - du[1] * dv[0]) + cr0 / r ** 4) < 1e-4 * (1 + abs(cr0))
    print("H5 J_N: dot scaled by +1/r^4, cross by -1/r^4, det<0; 1/z keeps the sign (control)")


def test_H5b_the_unit_circle_is_invariant_not_pointwise_fixed():
    """ANOMALY CHASED: the engine docstring says 'Fixed points of J_N: r = 1 for any theta'.  r is fixed, but J_N moves every point of the circle by a quarter turn
    (theta + pi/2), so the circle is INVARIANT as a set and no point of it is fixed; the pointwise fixed set of J_N is EMPTY.  IF the docstring were literal, some z with |z|=1
    would satisfy i/conj(z) = z, i.e. i = |z|^2 = 1: impossible."""
    from ValaQuenta.engines.operators.inversion.maths import InversionMap
    M = InversionMap()
    for th in np.linspace(0, 2 * math.pi, 37):
        r2, t2 = M.apply(1.0, th)
        assert abs(r2 - 1.0) < 1e-12 and abs(((t2 - th) % (2 * math.pi)) - math.pi / 2) < 1e-12


def test_H3e_if_red_is_the_dot_part_and_blue_the_cross_part_then_the_Smith_gamma_is_the_cosine_between_forward_and_return():
    """EXACT ALGEBRA, with ONE ASSIGNED READING (marked INPUT, not derived): J_red := the Hermitian (dot) part H of an operator X, J_blue := its anti-Hermitian (cross) part K.
    Then ptol.c's Gamma = (P_red - P_blue)/(P_red + P_blue) = (|H|^2 - |K|^2)/(|H|^2 + |K|^2) = <X, X^dagger>/<X, X>  = cos(angle between the forward operator and its return operator).
    So Gamma = 0 (sigma_self = 1/2, the Noether balance) is EXACTLY the condition for the forward and return operators to be orthogonal.  What the test does NOT show: that ptol.c's
    J_red/J_blue ARE the Hermitian and anti-Hermitian parts of one operator (H4 shows they are disjoint coordinates of the projection of a string).
    IF FALSE: Gamma and the cosine would differ for random operators."""
    for _ in range(300):
        n = int(RNG.integers(2, 10)); X = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); H, K = herm_parts(X)
        gamma = (np.linalg.norm(H) ** 2 - np.linalg.norm(K) ** 2) / (np.linalg.norm(H) ** 2 + np.linalg.norm(K) ** 2)
        cosang = hs(X, X.conj().T) / hs(X, X)
        assert abs(gamma - cosang) < 1e-12


# ---------------------------------------------------------------------------------------------- H6/H7: two orthogonal rotations on the sphere (about the axis; of the axis)
def stereo(z):                                         # complex plane -> unit sphere; |z| = 1 is the EQUATOR, 0 the south pole, infinity the north pole
    d = 1 + abs(z) ** 2
    return np.array([2 * z.real / d, 2 * z.imag / d, (abs(z) ** 2 - 1) / d])


def test_H6_J_N_is_a_quarter_turn_about_the_polar_axis_after_a_reflection_through_the_equator():
    """The Inside-Out map J_N(z) = i / conj(z), seen on the Riemann sphere, is S4: reflection through the equatorial plane (inside <-> outside, the inversion r -> 1/r) followed by a
    QUARTER TURN ABOUT THE POLAR AXIS (theta + pi/2).  An improper rotation (det = -1), order 4, S4^2 = a half turn about the axis.
    IF FALSE: the sphere images would not satisfy (x, y, h) -> (-y, x, -h)."""
    S4 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, -1.0]])
    for _ in range(500):
        z = complex(RNG.normal(), RNG.normal())
        if abs(z) < 0.05:
            continue
        assert np.allclose(stereo(1j / z.conjugate()), S4 @ stereo(z), atol=1e-12)
    assert abs(np.linalg.det(S4) + 1) < 1e-12 and np.allclose(np.linalg.matrix_power(S4, 4), np.eye(3))
    assert np.allclose(S4 @ S4, np.diag([-1, -1, 1.0]))                                    # a half turn about the axis
    assert not np.allclose(stereo(1 / z), S4 @ stereo(z))                                  # control: 1/z is not S4


def test_H7a_rotation_about_the_axis_and_rotation_of_the_axis_do_not_commute_and_their_commutator_is_the_third_axis():
    """Rotation about the polar axis (Jz) and rotation of the axis in a meridian plane (Jx) are generators about two ORTHOGONAL axes.  [Jx, Jy] = Jz: the third direction is the
    CROSS of the first two (so(3) is the cross product).  IF FALSE: they would commute and no third axis would appear."""
    Jx = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0.0]]); Jy = np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0.0]]); Jz = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0.0]])
    assert np.allclose(Jx @ Jy - Jy @ Jx, Jz) and np.allclose(Jy @ Jz - Jz @ Jy, Jx) and np.allclose(Jz @ Jx - Jx @ Jz, Jy)
    from scipy.linalg import expm
    a, b = 0.7, 1.1
    assert not np.allclose(expm(a * Jz) @ expm(b * Jx), expm(b * Jx) @ expm(a * Jz))
    assert np.allclose(expm(a * Jz) @ expm(b * Jz), expm(b * Jz) @ expm(a * Jz))            # control: rotations about the SAME axis commute


def test_H7b_a_full_turn_of_the_axis_in_the_circle_it_is_a_diameter_of_costs_a_minus_sign():
    """The axis swings through the meridian circle (the circle of which the axis is a diameter).  After a FULL turn (2 pi) the axis is back but a spin-1/2 state has acquired a factor
    -1; after 4 pi it is back.  U(t) = exp(-i t sigma_y / 2): U(2 pi) = -I, U(4 pi) = +I.  The same minus appears as the geometric (Berry) phase of carrying the axis once round ANY great circle:
    phase = (1/2) x (solid angle) = pi; for a small circle at colatitude theta0 it is pi (1 - cos theta0) (control: not pi).
    IF FALSE: the full turn would return +1, and the small circle would also give pi."""
    from scipy.linalg import expm
    sy = np.array([[0, -1j], [1j, 0]])
    assert np.allclose(expm(-1j * 2 * math.pi * sy / 2), -np.eye(2)) and np.allclose(expm(-1j * 4 * math.pi * sy / 2), np.eye(2))
    def berry(theta0, n=4000):                        # Pancharatnam product round the circle of colatitude theta0 (gauge invariant)
        ps = [np.array([math.cos(theta0 / 2), cmath.exp(1j * f) * math.sin(theta0 / 2)]) for f in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        prod = 1 + 0j
        for k in range(n):
            prod *= np.vdot(ps[k], ps[(k + 1) % n])
        return -cmath.phase(prod)                       # = (1/2) solid angle up to the sign convention of the orientation
    great = berry(math.pi / 2); small = berry(math.pi / 3)
    print(f"H7b Berry phase: great circle {great:+.6f} (pi = {math.pi:.6f}); circle at colatitude 60 deg {small:+.6f} (pi(1-cos) = {math.pi * (1 - math.cos(math.pi / 3)):.6f})")
    assert abs(abs(great) - math.pi) < 1e-3
    assert abs(abs(small) - math.pi * (1 - math.cos(math.pi / 3))) < 1e-3 and abs(abs(small) - math.pi) > 0.5


# ---------------------------------------------------------------------------------------------- Hilbert-Schmidt: the inner product on operators, used on moving pivots and on the sedenions
def test_H8_hilbert_schmidt_is_the_entrywise_dot_product_and_its_norm_is_the_sum_of_squared_singular_values():
    """<A,B> = tr(A^dagger B) = sum_ij conj(a_ij) b_ij (the dot product of two matrices read as long vectors); |A|^2 = sum of squared singular values = sum |a_ij|^2; unitarily invariant:
    <UAV, UBV> = <A,B>.  Pauli matrices / sqrt(2) are an orthonormal basis of the 2x2 matrices.  IF FALSE: these would differ."""
    for _ in range(200):
        n = int(RNG.integers(2, 9)); A = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)); B = RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n))
        assert abs(np.trace(A.conj().T @ B) - np.sum(A.conj() * B)) < 1e-10
        assert abs(np.linalg.norm(A) ** 2 - np.sum(np.linalg.svd(A, compute_uv=False) ** 2)) < 1e-9
        U = np.linalg.qr(RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)))[0]; V = np.linalg.qr(RNG.normal(size=(n, n)) + 1j * RNG.normal(size=(n, n)))[0]
        assert abs(np.trace((U @ A @ V).conj().T @ (U @ B @ V)) - np.trace(A.conj().T @ B)) < 1e-9
    I2 = np.eye(2); sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]])
    basis = [m / math.sqrt(2) for m in (I2, sx, sy, sz)]
    G = np.array([[np.trace(a.conj().T @ b) for b in basis] for a in basis])
    assert np.allclose(G, np.eye(4), atol=1e-12)
    X = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2)); coef = [np.trace(b.conj().T @ X) for b in basis]
    assert np.allclose(sum(c * b for c, b in zip(coef, basis)), X, atol=1e-12)


def affine(Q, p):
    """rotation (or any linear map) Q about the pivot p:  x -> Q (x - p) + p = Q x + (I - Q) p.  Returned as the n x (n+1) matrix [Q | t], t = (I - Q) p."""
    n = len(p); return np.hstack([Q, ((np.eye(n) - Q) @ p).reshape(n, 1)])


def test_H9_moving_the_pivot_changes_the_output_by_a_constant_equal_to_the_hilbert_schmidt_distance():
    """Q about pivot p versus the same Q about pivot q.  Every point moves by the SAME vector (I - Q)(p - q), of length 2 sin(theta/2)|p - q| in a plane; that length is exactly the
    Hilbert-Schmidt distance |[Q|t_p] - [Q|t_q]| (only the translation column differs).  At theta = pi the shift is 2|p - q|.  A moved pivot is also a change of the matrix's orthogonality:
    the n x (n+1) matrix [Q|t] has orthonormal rows only when t = 0.  IF FALSE: the shift would depend on the point or differ from the HS distance."""
    for theta in (0.3, math.pi / 4, math.pi / 2, math.pi):
        Q = rot(theta)
        for _ in range(100):
            p, q = RNG.normal(size=2), RNG.normal(size=2); x = RNG.normal(size=2)
            shift = (affine(Q, p) @ np.append(x, 1)) - (affine(Q, q) @ np.append(x, 1))
            assert np.allclose(shift, (np.eye(2) - Q) @ (p - q), atol=1e-12)
            assert abs(np.linalg.norm(shift) - 2 * abs(math.sin(theta / 2)) * np.linalg.norm(p - q)) < 1e-10
            assert abs(np.linalg.norm(affine(Q, p) - affine(Q, q)) - np.linalg.norm(shift)) < 1e-10
    p = np.array([1.0, 2.0]); T = affine(rot(0.7), p)
    assert not np.allclose(T @ T.T, np.eye(2))                                  # the affine matrix is not orthogonal-rowed when the pivot is off the origin ...
    assert np.allclose(affine(rot(0.7), np.zeros(2)) @ affine(rot(0.7), np.zeros(2)).T, np.eye(2))   # ... and is when the pivot IS the origin (the 0 of the axes)
    x, y = RNG.normal(size=2), RNG.normal(size=2); assert abs(np.linalg.norm(T @ np.append(x, 1) - T @ np.append(y, 1)) - np.linalg.norm(x - y)) < 1e-12     # but it is still an isometry (distances kept)


def test_H10_forward_and_return_are_orthogonal_only_if_they_share_the_origin_and_otherwise_the_return_does_not_come_back():
    """Forward R(theta) about pivot A, return R(-theta) about pivot B.  (a) Hilbert-Schmidt product of [Q|t] and [Q'|t'] = n cos(2 theta) + A^T (I - Q^T)^2 B: orthogonal at theta = pi/4 ONLY if the
    translation term vanishes (a pivot at the origin, A or B = 0); otherwise the 'orthogonal at pi/4' result of H3d is moved.  (b) Doing the forward pass and then the return pass about a
    DIFFERENT pivot leaves a net translation of length 2 sin(theta/2)|A - B|; with a shared pivot the return comes back exactly (zero).  IF FALSE: the shared-pivot and shifted-pivot cases would agree."""
    th = math.pi / 4; Q, Qr = rot(th), rot(-th)
    for _ in range(100):
        A, B = RNG.normal(size=2), RNG.normal(size=2)
        lhs = float(np.sum(affine(Q, A) * affine(Qr, B))); rhs = 2 * math.cos(2 * th) + float(A @ (np.eye(2) - Qr) @ (np.eye(2) - Qr) @ B)
        assert abs(lhs - rhs) < 1e-10
        x = RNG.normal(size=2); go = affine(Q, A) @ np.append(x, 1); back = affine(Qr, B) @ np.append(go, 1)
        assert abs(np.linalg.norm(back - x) - 2 * abs(math.sin(th / 2)) * np.linalg.norm(A - B)) < 1e-10
        assert np.allclose(affine(Qr, A) @ np.append(affine(Q, A) @ np.append(x, 1), 1), x, atol=1e-12)       # same pivot: the return comes back
    assert abs(float(np.sum(affine(Q, np.zeros(2)) * affine(Qr, np.zeros(2))))) < 1e-12                      # pivot at the origin: orthogonal at pi/4 as before
    A = np.array([1.0, 0.0]); assert abs(float(np.sum(affine(Q, A) * affine(Qr, A)))) > 0.05                  # pivot off the origin: no longer orthogonal at pi/4
    print("H10 HS(forward, return) at theta = pi/4: pivot at origin = 0; pivot (1,0) for both =", f"{float(np.sum(affine(Q, A) * affine(Qr, A))):+.4f}")


# the sedenions by the Cayley-Dickson doubling: (a,b)(c,d) = (ac - d* b, da + b c*)
def cd_conj(v):
    out = -v.copy(); out[0] = v[0]; return out


def cd_mul(x, y):
    if len(x) == 1:
        return x * y
    h = len(x) // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([cd_mul(a, c) - cd_mul(cd_conj(d), b), cd_mul(d, a) + cd_mul(b, cd_conj(c))])


def L(a):
    n = len(a); return np.stack([cd_mul(a, np.eye(n)[k]) for k in range(n)], axis=1)


def test_H11_sedenion_left_multiplication_is_a_hilbert_schmidt_isometry_but_not_an_orthogonal_matrix():
    """TWO KINDS OF ORTHOGONALITY ON ONE OBJECT.  (1) <L_a, L_b>_HS = 16 <a, b> exactly, for sedenions too (each basis unit multiplies by a signed permutation, which is orthogonal): orthogonal ELEMENTS
    give orthogonal OPERATORS.  (2) L_a itself is an orthogonal matrix (L^T L = |a|^2 I) for the real, octonion and basis elements, and NOT for a generic sedenion: the defect |L^T L/|a|^2 - I|_HS
    is the measurable 'what is missing' (the composition property |ab| = |a||b|).  (3) 84 combinations e_i +- e_j are zero divisors (L singular), the extreme case.
    IF FALSE: the defect would vanish for random sedenions, or the isometry would fail."""
    assert np.allclose(L(np.eye(16)[0]), np.eye(16))
    for _ in range(100):
        a, b = RNG.normal(size=16), RNG.normal(size=16)
        assert abs(float(np.sum(L(a) * L(b))) - 16 * float(a @ b)) < 1e-9
    # (2) the defect
    defect = lambda a: np.linalg.norm(L(a).T @ L(a) / (a @ a) - np.eye(16))
    octa = [np.concatenate([RNG.normal(size=8), np.zeros(8)]) for _ in range(50)]
    gen = [RNG.normal(size=16) for _ in range(50)]
    d_oct = max(defect(a) for a in octa); d_gen = [defect(a) for a in gen]
    assert max(defect(np.eye(16)[k]) for k in range(16)) < 1e-12 and d_oct < 1e-12
    assert min(d_gen) > 0.1
    # (3) zero divisors: count e_i +- e_j with a singular L_a
    zd = 0
    for i in range(1, 16):
        for j in range(i + 1, 16):
            for s in (1, -1):
                a = np.zeros(16); a[i] = 1; a[j] = s
                if np.linalg.svd(L(a), compute_uv=False)[-1] < 1e-9:
                    zd += 1
    print(f"H11 HS isometry exact; orthogonality defect: basis/octonion elements {d_oct:.1e}, random sedenions min {min(d_gen):.2f} mean {np.mean(d_gen):.2f}; zero-divisor combinations e_i +- e_j found: {zd}")
    assert zd == 84                                                                    # the repo's count (Ainulindale wiki 63/25): 84 zero divisors over 42 index pairs


# ---------------------------------------------------------------------------------------------- Q: is the balance / the product sigma_RB quadratic?
def test_Q1_the_balance_is_a_quadratic_form_of_signature_plus_minus_and_X_perp_Xdag_is_its_null_cone():
    """<X, X^dagger> = Re tr(X^2) = |H|^2 - |K|^2 (dot part minus cross part) is a QUADRATIC form on the real space of n x n complex matrices.  Its signature is (n^2, n^2): n^2 positive directions (the Hermitian
    matrices) and n^2 negative ones (the anti-Hermitian): the signature of Minkowski space.  X perp X^dagger is exactly its NULL CONE |H| = |K| (the light cone).  tr(X^2) is complex; X -> e^(i phi) X rotates it by 2 phi,
    so the quarter turn (phi = pi/2) flips the sign of the balance and the eighth turn (phi = pi/4) turns it into the imaginary part: the DOUBLE angle of H3d (n cos 2 theta).  IF FALSE: the form would be definite,
    or the angle would not double."""
    n = 2; basis = []
    for i in range(n):
        for j in range(n):
            for ph in (1, 1j):
                E = np.zeros((n, n), complex); E[i, j] = ph; basis.append(E)                    # a real basis of the 8-dimensional real space
    Qm = np.array([[np.real(np.trace(a @ b)) for b in basis] for a in basis])                  # the symmetric bilinear form Re tr(AB)
    ev = np.linalg.eigvalsh((Qm + Qm.T) / 2); assert (ev > 1e-9).sum() == 4 and (ev < -1e-9).sum() == 4
    for _ in range(300):
        m = int(RNG.integers(2, 8)); X = RNG.normal(size=(m, m)) + 1j * RNG.normal(size=(m, m)); H, K = herm_parts(X)
        assert abs(np.real(np.trace(X @ X)) - (np.linalg.norm(H) ** 2 - np.linalg.norm(K) ** 2)) < 1e-10
        ph = RNG.uniform(0, 2 * math.pi); assert abs(np.trace((cmath.exp(1j * ph) * X) @ (cmath.exp(1j * ph) * X)) - cmath.exp(2j * ph) * np.trace(X @ X)) < 1e-10
        Hs, Ks = herm_parts(1j * X); assert abs(np.linalg.norm(Hs) - np.linalg.norm(K)) < 1e-10 and abs(np.linalg.norm(Ks) - np.linalg.norm(H)) < 1e-10      # i X swaps dot and cross
    print("Q1 signature of Re tr(X^2) on 2x2 complex matrices: 4 positive, 4 negative eigenvalues (a Minkowski-type form); iX swaps |H| and |K|")


def test_Q2_the_red_times_blue_product_is_quadratic_in_the_input_and_blind_to_the_cross_part():
    """sigma_RB,k = (a . c)(b . c) with a the cosine channel, b the sine channel of the input c is a QUADRATIC form c^T (a b^T) c: only the symmetric part of a b^T counts, the antisymmetric part (the cross a ^ b)
    contributes exactly 0 on the diagonal.  The cross appears only when TWO different inputs are compared (prompt c, response c'): (a.c)(b.c') - (a.c')(b.c) = (a ^ b) . (c ^ c'), the forward-minus-return of the two orderings.
    IF FALSE: the antisymmetric part would change the value on one input."""
    for _ in range(200):
        a, b, c, d = (RNG.normal(size=16) for _ in range(4))
        A = np.outer(a, b); S = (A + A.T) / 2; N = (A - A.T) / 2
        assert abs(c @ A @ c - c @ S @ c) < 1e-9 and abs(c @ N @ c) < 1e-9                            # one input: the cross does not exist
        lhs = (a @ c) * (b @ d) - (a @ d) * (b @ c); rhs = float(np.sum((np.outer(a, b) - np.outer(b, a)) / 2 * (np.outer(c, d) - np.outer(d, c))))
        assert abs(lhs - rhs) < 1e-9                                                                      # two inputs: the cross is the whole difference
