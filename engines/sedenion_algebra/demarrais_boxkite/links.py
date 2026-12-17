"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.links
===========================================================
What joins one box-kite to another: the production rules, twists, the brocade, the GoTo listings.

Sources: math/0011260 section II and pp.39-43; math/0703745v3 Theorem 6; math/0804.3416v2 section 1.
"""
from itertools import combinations

from .cdp import G, table
from .structure import (assessors, box_kite, box_kites, diag_vec, diag_name, edge_sign, product_is_zero,
                        strut_constant, zero_pairs, OPPOSITE, CATAMARANS, STRUTS)

O_TRIPS = ((1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 6, 5))


def twist(d1, d2, tab=None):
    """
    Production rule #2 / Theorem 6: if (U + s1 u) and (V + s2 v) make zero, so do (U + s2 v) and (V - s1 u).

    :param d1: diagonal (u, U, s1)
    :param d2: diagonal (v, V, s2)
    :returns: the two twisted diagonals (v, U, s2), (u, V, -s1), and the strut constant of the box-kite they live in
    :raises ValueError: d1 d2 is not zero
    """
    if not product_is_zero(d1, d2, dict(table()) if tab is None else tab):
        raise ValueError("twist: the two diagonals do not make zero")
    t1, t2 = (d2[0], d1[1], d2[2]), (d1[0], d2[1], -d1[2])
    return t1, t2, strut_constant(t1[:2])


def square_twists(s, strut, tab=None):
    """
    All twists of the four edges of the catamaran orthogonal to a strut.

    :returns: list of dicts: 'edge', 'pair', 'twisted', 'to_s'
    """
    V = box_kite(s, tab)['vertices']
    sq = CATAMARANS[strut]
    out = []
    for i in range(4):
        a, b = sq[i], sq[(i + 1) % 4]
        for sa in (1, -1):
            d1 = (*V[a], sa)
            d2 = (*V[b], sa if edge_sign(V[a], V[b], tab) == '+' else -sa)
            t1, t2, to = twist(d1, d2, tab)
            out.append({'edge': a + b, 'sign': edge_sign(V[a], V[b], tab), 'pair': (d1, d2), 'twisted': (t1, t2),
                        'to_s': to})
    return out


def brocade_grid(tab=None):
    """
    The sedenion brocade (math/0804.3416v2 Table 1): for every upper index U (row) and lower index L (column), the
    box-kite and vertex letter of the assessor, or None.

    :returns: {U: {L: 's+letter' or None}}
    """
    where = {v: '%d%s' % (s, k) for s, kite in box_kites(tab).items() for k, v in kite['vertices'].items()}
    return {U: {L: where.get((L, U)) for L in range(1, 8)} for U in range(9, 16)}


def brocade(s, tab=None):
    """
    All 42 assessors reached from box-kite s: its own 6, 24 by twisting its 12 edges, 12 by twisting each of its
    assessors with the pair (S, X) at the centre.

    :returns: dict: 'own', 'edge_twists' {edge: two assessors}, 'centre_twists' {letter: two assessors}, 'total_distinct'
    """
    kite = box_kite(s, tab)
    V = kite['vertices']
    edges = {}
    for e, sg in kite['edges'].items():
        a, b = e
        d1 = (*V[a], 1)
        d2 = (*V[b], 1 if sg == '+' else -1)
        t1, t2, to = twist(d1, d2, tab)
        edges[e] = {'to_s': to, 'assessors': [t1[:2], t2[:2]]}
    centre = {k: [(L, G ^ s), (s, U)] for k, (L, U) in V.items()}
    seen = set(V.values())
    for x in edges.values():
        seen.update(x['assessors'])
    for x in centre.values():
        seen.update(x)
    return {'s': s, 'own': dict(V), 'edge_twists': edges, 'centre_twists': centre, 'total_distinct': len(seen)}


def twist_graph(tab=None):
    """:returns: {s: {edge: s'}} : which box-kite each edge of each box-kite twists into"""
    return {s: {e: x['to_s'] for e, x in brocade(s, tab)['edge_twists'].items()} for s in range(1, 8)}


def goto_listing(n, tab=None):
    """
    GoTo listing n (1..7): the 12 assessors of the n-th octonion triplet and the 4 zero-dividing trios among them,
    with the 7 unit indices they use (the "automorpheme").

    :returns: dict: 'o_trip', 'automorpheme', 'assessors', 'trios' (each: letters' kite s, sail name, assessors)
    """
    trip = O_TRIPS[n - 1]
    mine = [a for a in assessors(tab) if a[0] in trip]
    mine = [a for a in mine if a[1] ^ G not in trip]
    ups = tuple(sorted({a[1] for a in mine}))
    trios = []
    for s, kite in box_kites(tab).items():
        for f in kite['sails']:
            As = [kite['vertices'][c] for c in f]
            if all(a in mine for a in As):
                trios.append({'s': s, 'sail': f, 'assessors': As})
    return {'n': n, 'o_trip': trip, 'automorpheme': trip + ups, 'assessors': mine, 'trios': trios}


def third_assessor(d1, d2, tab=None):
    """
    Production rule #1: the assessor whose indices are the two XORs of a zero-dividing pair.

    :returns: (L, U)
    """
    a, b = d1[0] ^ d2[0], d1[0] ^ d2[1]
    return (min(a, b), max(a, b))


def strut_jump(s, tab=None):
    """
    Which box-kites the twists of box-kite s reach, strut by strut (math/0011260 pp.39-43).

    :returns: {strut name: sorted strut constants reached by twisting the square orthogonal to it}
    """
    return {st: sorted({t['to_s'] for t in square_twists(s, st, tab)}) for st in STRUTS}
