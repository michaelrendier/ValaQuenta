"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.symmetry
==============================================================
PSL(2,7), order 168: the relabellings of the seven lower indices that keep the seven triplet lines
(math/0011260 pp.45-47; math/0804.3416v2 Lemma 4), and their action on everything built above.

A relabelling pi acts on a lower index L as pi(L), on the upper index U = 8 ^ L' as 8 ^ pi(L'), and so on strut
constants as pi(s). To preserve the multiplication table itself some units must also change sign; all such sign
choices are found.
"""
from functools import lru_cache
from itertools import permutations, product

from .cdp import DIM, G, table
from .structure import assessors, box_kites

LINES = ((1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6))


@lru_cache(maxsize=None)
def psl27():
    """:returns: the 168 line-preserving permutations, each a tuple p with p[0] = 0 and p[i] the image of i"""
    lines = {frozenset(t) for t in LINES}
    out = []
    for q in permutations(range(1, 8)):
        p = (0,) + q
        if all(frozenset(p[i] for i in t) in lines for t in LINES):
            out.append(p)
    return tuple(out)


def compose(p, q):
    """:returns: the relabelling 'q then p'"""
    return tuple(p[q[i]] for i in range(8))


def inverse(p):
    """:returns: the inverse relabelling"""
    out = [0] * 8
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def order(p):
    """:returns: how many times p must be applied to return to the start"""
    ident, q, n = tuple(range(8)), p, 1
    while q != ident:
        q, n = compose(p, q), n + 1
    return n


def extend(p):
    """:returns: the permutation of all 16 indices: i -> p(i), 8+i -> 8+p(i)"""
    return tuple(p[i] if i < G else G + p[i - G] for i in range(DIM))


@lru_cache(maxsize=None)
def sign_lifts(p):
    """
    The sign choices eta (one per lower unit, the same on its upper partner) for which e_i -> eta_i e_p(i) preserves
    all 256 products.

    :returns: tuple of sign tuples of length 16
    """
    tab, P, out = table(), extend(p), []
    for q in product((1, -1), repeat=7):
        eta = (1,) + q
        E = eta + eta
        ok = True
        for (i, j), (s, k) in tab.items():
            s2, k2 = tab[P[i], P[j]]
            if k2 != P[k] or E[i] * E[j] * s2 != s * E[k]:
                ok = False
                break
        if ok:
            out.append(E)
    return tuple(out)


def act_assessor(p, a):
    """:returns: the image of assessor (L, U)"""
    P = extend(p)
    return (P[a[0]], P[a[1]])


def act_diagonal(p, d, eta=None):
    """:returns: the image of a diagonal, using the sign lift eta (default: the first)"""
    eta = sign_lifts(p)[0] if eta is None else eta
    P = extend(p)
    return (P[d[0]], P[d[1]], d[2] * eta[d[0]] * eta[d[1]])


def act_kite(p, s):
    """:returns: the strut constant the box-kite s is sent to"""
    return p[s]


def letter_map(p, s):
    """:returns: {letter in box-kite s: letter it lands on in box-kite p(s)}"""
    ks = box_kites()
    back = {v: k for k, v in ks[p[s]]['vertices'].items()}
    return {k: back[act_assessor(p, v)] for k, v in ks[s]['vertices'].items()}


def conjugacy_classes():
    """:returns: list of {'order', 'size', 'representative', 'fixed_kites'}"""
    left, out = set(psl27()), []
    while left:
        p = min(left)
        cls = {compose(compose(g, p), inverse(g)) for g in psl27()}
        left -= cls
        out.append({'order': order(p), 'size': len(cls), 'representative': p,
                    'fixed_kites': [s for s in range(1, 8) if p[s] == s]})
    return sorted(out, key=lambda c: (c['order'], c['size'], c['representative']))


def stabilizer(s):
    """:returns: the relabellings that keep box-kite s in place"""
    return [p for p in psl27() if p[s] == s]


def generators():
    """:returns: a pair (order 2, order 7) that generates all 168"""
    for b in (p for p in psl27() if order(p) == 7):
        for a in (p for p in psl27() if order(p) == 2):
            seen = {tuple(range(8))}
            front = list(seen)
            while front:
                front = [y for x in front for g in (a, b) for y in [compose(g, x)] if y not in seen and not seen.add(y)]
            if len(seen) == 168:
                return a, b
    raise ArithmeticError("no generating pair found")


def assessor_orbits():
    """:returns: the orbits of the 42 assessors under the 168"""
    left, out = set(assessors()), []
    while left:
        a = min(left)
        orb = {act_assessor(p, a) for p in psl27()}
        left -= orb
        out.append(sorted(orb))
    return out
