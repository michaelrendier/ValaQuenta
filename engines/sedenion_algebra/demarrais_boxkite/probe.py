"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.probe
===========================================================
Put in any element, or any two, and read everything the multiplication does with them.

Zero tests and null spaces are exact (int or Fraction input). Lengths and singular values are floating point, with the
tolerance stated in the output.
"""
import math
from fractions import Fraction

from .cdp import DIM, mul, sub, add, conj, is_zero, norm2, associator
from .composites import left_matrix, right_matrix, nullspace
from .structure import box_kites, diag_vec, diag_name

TOL = 1e-10


def _check(x):
    if len(x) != DIM:
        raise ValueError("a sedenion has 16 components")
    return tuple(x)


def pair(x, y, tab=None):
    """
    Two elements in, both products out.

    :returns: dict: 'xy', 'yx', 'xy_is_zero', 'yx_is_zero', 'length_x', 'length_y', 'length_xy', 'length_ratio'
              (length of xy over the product of lengths; 1 wherever the length rule holds), 'commutator'
    """
    x, y = _check(x), _check(y)
    xy, yx = mul(x, y, tab), mul(y, x, tab)
    nx, ny, nxy = (math.sqrt(norm2(v)) for v in (x, y, xy))
    return {'xy': xy, 'yx': yx, 'xy_is_zero': is_zero(xy), 'yx_is_zero': is_zero(yx), 'length_x': nx,
            'length_y': ny, 'length_xy': nxy, 'length_ratio': nxy / (nx * ny) if nx and ny else None,
            'commutator': sub(xy, yx)}


def triple(x, y, z, tab=None):
    """:returns: both groupings of three elements and their difference"""
    x, y, z = map(_check, (x, y, z))
    return {'(xy)z': mul(mul(x, y, tab), z, tab), 'x(yz)': mul(x, mul(y, z, tab), tab),
            'associator': associator(x, y, z, tab)}


def eigen_symmetric(M, sweeps=60, tol=1e-13):
    """:returns: ascending eigenvalues of a real symmetric matrix (cyclic Jacobi)"""
    A = [[float(a) for a in r] for r in M]
    n = len(A)
    for _ in range(sweeps):
        if math.sqrt(sum(A[i][j] ** 2 for i in range(n) for j in range(n) if i != j)) < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(A[p][q]) < tol:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = math.copysign(1.0, th) / (abs(th) + math.hypot(th, 1.0))
                c = 1 / math.hypot(t, 1.0)
                s = t * c
                for k in range(n):
                    a, b = A[k][p], A[k][q]
                    A[k][p], A[k][q] = c * a - s * b, s * a + c * b
                for k in range(n):
                    a, b = A[p][k], A[q][k]
                    A[p][k], A[q][k] = c * a - s * b, s * a + c * b
    return sorted(A[i][i] for i in range(n))


def single(x, tab=None):
    """
    One element in: what multiplying by it does to every direction, and how it sits against the 84 diagonals.

    :returns: dict: 'square', 'length', 'kills' (exact basis of {y : x y = 0}), 'gains' (the 16 stretch factors of
              y -> x y divided by the length of x, ascending), 'diagonals' (for each of 84: 'alignment' = cosine of the
              angle between x and the diagonal line, 'product_length' = |x d| / (|x||d|), 0 where x makes zero with it)
    """
    x = _check(x)
    nx = math.sqrt(norm2(x))
    L = left_matrix(x, tab)
    gram = [[sum(L[k][i] * L[k][j] for k in range(DIM)) for j in range(DIM)] for i in range(DIM)]
    gains = [math.sqrt(max(0.0, e)) / nx if nx else 0.0 for e in eigen_symmetric(gram)]
    ds = {}
    for s, kite in box_kites().items():
        for letter, a in kite['vertices'].items():
            for sg in (1, -1):
                d = diag_vec((*a, sg))
                p = mul(x, d, tab)
                nd = math.sqrt(2)
                ds[diag_name((*a, sg))] = {
                    'kite': s, 'letter': letter,
                    'alignment': sum(float(u) * v for u, v in zip(x, d)) / (nx * nd) if nx else 0.0,
                    'product_length': math.sqrt(norm2(p)) / (nx * nd) if nx else 0.0, 'zero': is_zero(p)}
    return {'square': mul(x, x, tab), 'length': nx, 'kills': nullspace(L), 'gains': gains, 'diagonals': ds,
            'tolerance': TOL}


def rotate_off(d, other_axis, radians):
    """
    A diagonal turned by an angle towards another unit direction, as a floating-point element of the same length.

    :param d: diagonal (L, U, sign)
    :param other_axis: the element turned towards (any 16-vector; its part along the diagonal is removed)
    """
    x = [float(a) for a in diag_vec(d)]
    n2 = sum(a * a for a in x)
    k = sum(a * b for a, b in zip(x, other_axis)) / n2
    w = [float(b) - k * a for a, b in zip(x, other_axis)]
    nw = math.sqrt(sum(a * a for a in w))
    if not nw:
        raise ValueError("rotate_off: the other direction lies along the diagonal")
    w = [a * math.sqrt(n2) / nw for a in w]
    return tuple(math.cos(radians) * a + math.sin(radians) * b for a, b in zip(x, w))
