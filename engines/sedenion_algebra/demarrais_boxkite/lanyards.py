"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.lanyards
==============================================================
Lanyards: closed chains of diagonals in which each neighbouring pair multiplies to zero (math/0011260 section III;
math/0703745v3 section 6; math/0603281v1 section 4).

Every simple closed chain in a box-kite's 12 diagonals is enumerated, not only the ones de Marrais names; the named
ones are then picked out of the full list by their definitions.
"""
from functools import lru_cache

from .structure import box_kite, diagonal_graph, diag_name, edge_sign, OPPOSITE


def walk(s, letters, slope=1, tab=None):
    """
    Follow edge signs round a sequence of box-kite vertices until the walk closes.

    :param s: strut constant
    :param letters: vertex letters in order, e.g. 'ABC' (sail) or 'BCED' (square)
    :param slope: +1 to start on '/', -1 on '\\'
    :returns: list of diagonals; its length is the cycle length
    :raises ValueError: two successive vertices are strut opposites
    """
    kite = box_kite(s, tab)
    out, sg, i = [], slope, 0
    while True:
        a, b = letters[i % len(letters)], letters[(i + 1) % len(letters)]
        e = kite['edges'].get(''.join(sorted(a + b)))
        if e is None:
            raise ValueError("walk: %s and %s do not share an edge" % (a, b))
        out.append((*kite['vertices'][a], sg))
        sg = sg if e == '+' else -sg
        i += 1
        if i % len(letters) == 0 and sg == slope:
            return out


@lru_cache(maxsize=None)
def _cycles(items):
    g = {d: list(n) for d, n in items}
    order = {d: k for k, d in enumerate(sorted(g))}
    found = []

    def dfs(start, path, seen):
        for n in g[path[-1]]:
            if n == start and len(path) > 2 and order[path[1]] < order[path[-1]]:
                found.append(tuple(path))
            elif order[n] > order[start] and n not in seen:
                seen.add(n)
                path.append(n)
                dfs(start, path, seen)
                path.pop()
                seen.discard(n)
    for d in sorted(g):
        dfs(d, [d], {d})
    return found


def all_cycles(s, tab=None):
    """:returns: every simple closed zero-dividing chain of box-kite s, each once (no rotations or reversals)"""
    g = diagonal_graph(s, tab)
    return _cycles(tuple((d, tuple(n)) for d, n in sorted(g.items())))


def describe(s, cycle, tab=None):
    """
    One chain in the kite's own letters.

    :returns: dict: length, 'letters', 'slopes' (/ and \\), 'signs' (edge sign of each step), 'assessors' visited
    """
    kite = box_kite(s, tab)
    rev = {v: k for k, v in kite['vertices'].items()}
    letters = ''.join(rev[d[:2]] for d in cycle)
    n = len(cycle)
    return {'length': n, 'letters': letters, 'slopes': ''.join('/' if d[2] > 0 else '\\' for d in cycle),
            'signs': ''.join('+' if cycle[i][2] == cycle[(i + 1) % n][2] else '-' for i in range(n)),
            'assessors': ''.join(sorted(set(letters))), 'diagonals': [diag_name(d) for d in cycle]}


def classify(s, tab=None):
    """
    All chains of box-kite s grouped by (length, how many assessors, number of '-' steps).

    :returns: list of dicts: 'length', 'assessors', 'minus', 'count', 'example'
    """
    groups = {}
    for c in all_cycles(s, tab):
        d = describe(s, c, tab)
        groups.setdefault((d['length'], len(d['assessors']), d['signs'].count('-')), []).append(d)
    return [{'length': k[0], 'assessors': k[1], 'minus': k[2], 'count': len(v), 'example': v[0]}
            for k, v in sorted(groups.items())]


def named(s, tab=None):
    """
    de Marrais's named lanyards, selected from the full enumeration by their definitions.

    zigzag, trefoil: both diagonals of a sail's three assessors in one 6-chain
    vent: the same on a vent (his vents carry zero products too)
    catamaran (tray-rack): 4-chain on the square orthogonal to a strut; each square has two
    blues: 6-chains on all six assessors using '+' edges only
    box_kite: chains through all 12 diagonals
    quincunx: 10-chains threading both diagonals of five assessors
    bow_tie: 6-chains of 5 assessors, two sails joined, passing twice through a zigzag vertex

    :returns: {name: [description, ...]}
    """
    kite = box_kite(s, tab)
    ds = [describe(s, c, tab) for c in all_cycles(s, tab)]
    faces = kite['sails'] + kite['vents']
    out = {'zigzag': [], 'trefoil': [], 'vent': [], 'catamaran': [], 'blues': [], 'box_kite': [], 'quincunx': [],
           'bow_tie': []}
    for d in ds:
        n, a = d['length'], d['assessors']
        face = next((f for f in faces if sorted(f) == list(a)), None)
        three_periodic = d['letters'][:3] == d['letters'][3:]
        if n == 6 and len(a) == 3 and face and three_periodic:
            out['zigzag' if face == 'ABC' else 'trefoil' if face in kite['sails'] else 'vent'].append(d)
        if n == 4 and a in ('BCDE', 'ACDF', 'ABEF'):      # the three squares; other 4-loops stay in the full list
            out['catamaran'].append(d)
        if n == 6 and len(a) == 6 and '-' not in d['signs']:
            out['blues'].append(d)
        if n == 12:
            out['box_kite'].append(d)
        if n == 10 and len(a) == 5 and all(d['letters'].count(x) == 2 for x in a):
            out['quincunx'].append(d)
        if n == 6 and len(a) == 5:
            twice = [x for x in a if d['letters'].count(x) == 2]
            if len(twice) == 1 and twice[0] in 'ABC':
                out['bow_tie'].append(d)
    return out
