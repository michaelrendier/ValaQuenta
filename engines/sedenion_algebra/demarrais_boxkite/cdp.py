"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.cdp
=========================================================
Cayley-Dickson multiplication, exact integer arithmetic, from the doubling rule alone.

Source: (p,q)(r,s) = (p r - s* q, s p + q r*), the standard Cayley-Dickson process that de Marrais uses
("Flying Higher Than a Box-Kite", math/0207003v2, p.9, with every parameter -1).

The table is built for any power of two. Everything above this file is defined for 16 dimensions only:
32 and above are a STUB (see require_sedenions).
"""
from functools import lru_cache

DIM = 16            # the sedenions
G = 8               # de Marrais's generator for the sedenions (Placeholder I, p.3)


def require_sedenions(dim=DIM):
    """
    The 32-D stub: structure above 16 dimensions is not built.

    :param dim: algebra dimension requested
    :raises NotImplementedError: dim is not 16
    """
    if dim != DIM:
        raise NotImplementedError("demarrais_boxkite: structure in %d dimensions is not built (32D+ stub)" % dim)


@lru_cache(maxsize=None)
def table(dim=DIM):
    """
    Signed multiplication table by doubling from the reals.

    :param dim: a power of two
    :returns: dict (i, j) -> (sign, k) meaning e_i e_j = sign e_k
    :raises ValueError: dim is not a power of two
    """
    if dim < 1 or dim & (dim - 1):
        raise ValueError("table: dim must be a power of two")
    tab, n = {(0, 0): (1, 0)}, 1
    while n < dim:
        conj = lambda i: (1, 0) if i == 0 else (-1, i)
        new = {}
        for i in range(n):
            for j in range(n):
                new[i, j] = tab[i, j]                               # (p,0)(r,0) = (p r, 0)
                new[i, j + n] = (tab[j, i][0], tab[j, i][1] + n)    # (p,0)(0,s) = (0, s p)
                cs, cj = conj(j)
                s2, k2 = tab[i, cj]
                new[i + n, j] = (cs * s2, k2 + n)                   # (0,q)(r,0) = (0, q r*)
                s3, k3 = tab[cj, i]
                new[i + n, j + n] = (-cs * s3, k3)                  # (0,q)(0,s) = (-s* q, 0)
        tab, n = new, n * 2
    return tab


def flip_units(tab, units):
    """
    The same algebra relabelled with e_i replaced by -e_i for i in units (de Marrais 2000, p.20 and p.44:
    used to show what depends on the chosen table).

    :param tab: a multiplication table
    :param units: indices whose sign is flipped
    :returns: the new table
    """
    f = lambda i: -1 if i in units else 1
    return {(i, j): (s * f(i) * f(j) * f(k), k) for (i, j), (s, k) in tab.items()}


def vec(*terms, dim=DIM):
    """
    An element from (coefficient, index) terms.

    :param terms: pairs (coefficient, index)
    :returns: tuple of length dim
    """
    v = [0] * dim
    for c, i in terms:
        v[i] += c
    return tuple(v)


def mul(x, y, tab=None):
    """
    Product of two elements. Exact when the components are int or Fraction.

    :param x: 16 components
    :param y: 16 components
    :param tab: multiplication table (default: the standard one)
    :returns: tuple, x y
    """
    tab = table(len(x)) if tab is None else tab
    out = [0] * len(x)
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                if b:
                    s, k = tab[i, j]
                    out[k] += s * a * b
    return tuple(out)


def add(x, y):
    """:returns: x + y"""
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    """:returns: x - y"""
    return tuple(a - b for a, b in zip(x, y))


def scale(k, x):
    """:returns: k x"""
    return tuple(k * a for a in x)


def conj(x):
    """:returns: the conjugate of x"""
    return (x[0],) + tuple(-a for a in x[1:])


def is_zero(x):
    """:returns: True if every component is exactly 0"""
    return not any(x)


def norm2(x):
    """:returns: the squared length of x"""
    return sum(a * a for a in x)


def associator(x, y, z, tab=None):
    """:returns: (x y) z - x (y z)"""
    return sub(mul(mul(x, y, tab), z, tab), mul(x, mul(y, z, tab), tab))


def alternativity_census(tab=None):
    """
    Test de Marrais's remark "the Sedenions ... display alternativity: (aa)b = a(ab)" (Placeholder I, Theorem 5 caveat)
    on basis units and on the general elements e_i + e_j.

    :returns: dict with the number of failures on each
    """
    tab = table() if tab is None else tab
    units = [vec((1, i)) for i in range(DIM)]
    pairs = [vec((1, i), (1, j)) for i in range(1, DIM) for j in range(i + 1, DIM)]
    fail = lambda xs: sum(1 for a in xs for b in units if mul(mul(a, a, tab), b, tab) != mul(a, mul(a, b, tab), tab))
    return {'basis_units_tested': DIM * DIM, 'basis_unit_failures': fail(units),
            'two_unit_sums_tested': len(pairs) * DIM, 'two_unit_sum_failures': fail(pairs)}


def rule_triplets(n_doublings=4):
    """
    Triplets built by de Marrais's Rules 0, 1, 2 alone (Placeholder I, section 2), independently of table().
    Rule 0: a triplet persists. Rule 1: (L, G, G+L). Rule 2: (a,b,c) -> (a, c+G, b+G), for each rotation.

    :param n_doublings: 4 gives the 35 sedenion triplets
    :returns: set of triplets, each rotated so its smallest index is first
    """
    def least_first(t):
        k = t.index(min(t))
        return t[k:] + t[:k]
    trips = set()
    for n in range(1, n_doublings):
        g = 1 << n
        new = set(trips)
        for L in range(1, g):
            new.add(least_first((L, g, g + L)))
        for t in trips:
            for r in range(3):
                a, b, c = t[r:] + t[:r]
                new.add(least_first((a, c + g, b + g)))
        trips = new
    return trips


def demarrais_product(left, right):
    """
    de Marrais's own signed product of two unit indices, ported line for line from the LotusScript routine
    "Cayley-Dickson for Dummies" printed in "Presto! Digitization I" (math/0603281v1, appendix, pp.21-23).
    It is an independent oracle for table(); it is not used to build anything.

    :param left: unit index
    :param right: unit index
    :returns: (sign, index)
    """
    q = {(0, 0): 1}
    for i in range(1, 4):
        q[0, i], q[i, 0], q[i, i] = 1, 1, -1
    q[1, 2], q[2, 1], q[2, 3], q[3, 2], q[3, 1], q[1, 3] = 1, -1, 1, -1, 1, -1
    neg, li, ri = 1, left, right
    root = li ^ ri
    while True:
        lb, rb = li.bit_length(), ri.bit_length()
        if li == 0 or ri == 0:
            break
        if li == ri:
            neg = -neg
            break
        if lb < 3 and rb < 3:
            neg *= q[li, ri]
            break
        if lb == rb:
            g = 1 << (lb - 1)
            if li == g:
                break
            if ri == g:
                neg = -neg
                break
            if li ^ ri == g:
                if ri > li:
                    neg = -neg
                break
            neg, li, ri = -neg, li - g, ri - g
            continue
        if lb < rb:
            g = 1 << (rb - 1)
            if ri == g:
                break
            if li ^ ri == g:
                neg = -neg
                break
            neg, ri = -neg, ri - g
            continue
        g = 1 << (lb - 1)
        if li ^ ri == g:
            break
        neg = -neg
        if li == g:
            break
        li -= g
    return (neg, root)
