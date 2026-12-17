"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.structure
===============================================================
Assessors, box-kites and everything inside one box-kite, derived from the multiplication table.

Nothing printed by de Marrais is read here. His labels and conventions are applied to what the table produces;
printed.py holds his tables and the tests compare the two.

Notation (de Marrais): an assessor is the plane spanned by e_L and e_U, L in 1..7 and U in 9..15. Its two
diagonals are (L, U, +1) = e_L + e_U, "/", and (L, U, -1) = e_L - e_U, "\\".

Sources: "The 42 Assessors" (math/0011260) sections I-III; "Placeholder Substructures I" (math/0703745v3)
Theorems 1-7; "Box-Kites III" (math/0403113v1); "Presto! Digitization I" (math/0603281v1) section 1.
"""
from functools import lru_cache
from itertools import combinations, permutations

from .cdp import DIM, G, table, vec, mul, add, is_zero

LETTERS = 'ABCDEF'
OPPOSITE = {'A': 'F', 'F': 'A', 'B': 'E', 'E': 'B', 'C': 'D', 'D': 'C'}
STRUTS = ('AF', 'BE', 'CD')
CATAMARANS = {'AF': 'BCED', 'BE': 'ACFD', 'CD': 'ABFE'}      # named for the strut orthogonal to the square


def diag_vec(d):
    """:returns: the element e_L + sign e_U of a diagonal (L, U, sign)"""
    L, U, s = d
    return vec((1, L), (s, U))


def diag_name(d):
    """:returns: e.g. '3+10'"""
    return '%d%s%d' % (d[0], '+' if d[2] > 0 else '-', d[1])


def product_is_zero(d1, d2, tab=None):
    """:returns: True if the two diagonals multiply to zero"""
    return is_zero(mul(diag_vec(d1), diag_vec(d2), tab))


@lru_cache(maxsize=None)
def _default_tab():
    return tuple(table().items())


def _tab(tab):
    return dict(_default_tab()) if tab is None else tab


def zero_pairs(tab=None):
    """
    Search every plane spanned by two imaginary units (105 planes) for diagonals that make zero with another.
    Nothing is assumed about which planes qualify.

    :returns: list of (d1, d2) unordered pairs of diagonals (i, j, sign) with d1 d2 = 0
    """
    tab = _tab(tab)
    diags = [(i, j, s) for i, j in combinations(range(1, DIM), 2) for s in (1, -1)]
    return [(a, b) for a, b in combinations(diags, 2) if product_is_zero(a, b, tab)]


def assessors(tab=None):
    """:returns: the sorted planes (L, U) whose diagonals zero-divide something"""
    return sorted({d[:2] for pair in zero_pairs(tab) for d in pair})


def strut_constant(assessor):
    """:returns: s = L ^ U ^ 8, the lower index missing from the assessor's box-kite"""
    return assessor[0] ^ assessor[1] ^ G


def edge_sign(P, Q, tab=None):
    """
    The sign on the edge between two assessors.

    :returns: '+' if same-slope diagonals make zero, '-' if opposite-slope diagonals do, None if neither does
    """
    tab = _tab(tab)
    hit = {a * b for a in (1, -1) for b in (1, -1) if product_is_zero((*P, a), (*Q, b), tab)}
    if not hit:
        return None
    if len(hit) == 2:
        raise ArithmeticError("edge %s %s zero-divides on both slopes" % (P, Q))
    return '+' if hit == {1} else '-'


def _cpo(a, b, c, tab):
    """:returns: True if a b = +c, b c = +a, c a = +b (cyclically positive order)"""
    return tab[a, b] == (1, c) and tab[b, c] == (1, a) and tab[c, a] == (1, b)


@lru_cache(maxsize=None)
def _box_kite_cached(s, items):
    tab = dict(items)
    verts = [a for a in assessors(tab) if strut_constant(a) == s]
    if len(verts) != 6:
        raise ArithmeticError("strut constant %d has %d assessors" % (s, len(verts)))
    signs = {(P, Q): edge_sign(P, Q, tab) for P, Q in combinations(verts, 2)}
    get = lambda P, Q: signs[(P, Q)] if (P, Q) in signs else signs[(Q, P)]
    struts = [pq for pq, v in signs.items() if v is None]
    faces = [t for t in combinations(verts, 3) if all(get(P, Q) for P, Q in combinations(t, 2))]
    # zigzag: the all-minus face whose lower indices form a triplet, lettered A,B,C in cyclic order, smallest first
    zig = None
    for face in faces:
        if all(get(P, Q) == '-' for P, Q in combinations(face, 2)) and face[0][0] ^ face[1][0] == face[2][0]:
            for p in permutations(face):
                if p[0][0] == min(x[0] for x in face) and _cpo(p[0][0], p[1][0], p[2][0], tab):
                    zig = p
                    break
        if zig:
            break
    if zig is None:                                     # happens only for altered tables
        zig = next(f for f in faces if f[0][0] ^ f[1][0] == f[2][0])
    opp = {P: Q for pq in struts for P, Q in (pq, pq[::-1])}
    lab = dict(zip('ABC', zig))
    lab.update({'F': opp[zig[0]], 'E': opp[zig[1]], 'D': opp[zig[2]]})
    return lab, signs


def box_kite(s, tab=None):
    """
    One box-kite, lettered as de Marrais letters it.

    :param s: strut constant, 1..7
    :returns: dict: 's', 'vertices' {letter: (L, U)}, 'struts', 'edges' {'AB': '-'}, 'sails', 'vents', 'zigzag',
              'trefoils', 'catamarans', 'eight_ball'
    :raises ValueError: s outside 1..7
    """
    if s not in range(1, 8):
        raise ValueError("box_kite: strut constant must be 1..7")
    tab = _tab(tab)
    lab, signs = _box_kite_cached(s, tuple(sorted(tab.items())))
    rev = {v: k for k, v in lab.items()}
    edges = {}
    for (P, Q), v in signs.items():
        if v:
            edges[''.join(sorted(rev[P] + rev[Q]))] = v
    faces = [''.join(t) for t in combinations(LETTERS, 3)
             if all(''.join(sorted(p)) in edges for p in combinations(t, 2))]
    is_sail = lambda f: lab[f[0]][0] ^ lab[f[1]][0] == lab[f[2]][0]
    order = {'ABC': 'ABC', 'ADE': 'ADE', 'BDF': 'FDB', 'CEF': 'FCE', 'DEF': 'DEF'}
    sails = [order.get(f, f) for f in faces if is_sail(f)]
    vents = [order.get(f, f) for f in faces if not is_sail(f)]
    return {'s': s, 'vertices': {k: lab[k] for k in LETTERS}, 'struts': list(STRUTS),
            'edges': dict(sorted(edges.items())), 'sails': sails, 'vents': vents, 'zigzag': 'ABC',
            'trefoils': [f for f in sails if f != 'ABC'], 'catamarans': dict(CATAMARANS),
            'eight_ball': (0, s, G, G ^ s)}


def box_kites(tab=None):
    """:returns: {s: box_kite(s)} for s = 1..7"""
    return {s: box_kite(s, tab) for s in range(1, 8)}


def diagonal_graph(s, tab=None):
    """
    The 12 diagonals of a box-kite and, for each, the 4 it makes zero with.

    :returns: {diagonal: [diagonals]}
    """
    tab = _tab(tab)
    ds = [(*a, sg) for a in box_kite(s, tab)['vertices'].values() for sg in (1, -1)]
    return {d: [e for e in ds if e != d and product_is_zero(d, e, tab)] for d in ds}


def product_classes(s, tab=None):
    """
    All 144 ordered products of the 12 diagonals of box-kite s, sorted by how the two assessors are related, with how
    many are zero and how many non-zero ones leave the zero-free quaternion {1, s, 8, 8+s} (the "8-ball").

    :returns: {relation: {'pairs', 'zero', 'outside_eight_ball'}}
    """
    tab = _tab(tab)
    kite = box_kite(s, tab)
    ball = set(kite['eight_ball'])
    ds = [(letter, (*a, g)) for letter, a in kite['vertices'].items() for g in (1, -1)]
    out = {}
    for a, d in ds:
        for b, e in ds:
            rel = 'same assessor' if a == b else 'strut opposites' if OPPOSITE[a] == b else 'edge'
            p = mul(diag_vec(d), diag_vec(e), tab)
            c = out.setdefault(rel, {'pairs': 0, 'zero': 0, 'outside_eight_ball': 0})
            c['pairs'] += 1
            c['zero'] += is_zero(p)
            c['outside_eight_ball'] += bool({k for k, x in enumerate(p) if x} - ball)
    return out


def emanation(d1, d2, tab=None):
    """
    What two mutually zero-dividing diagonals "emanate": the third assessor of their sail
    (Production rule #1; Placeholder I Theorem 5). The product d1 d2 is zero because two copies of the third
    assessor's terms cancel; this returns those copies.

    :returns: dict: 'third' (L, U) and 'terms' [(coefficient, index), ...] before cancellation
    :raises ValueError: d1 d2 is not zero
    """
    tab = _tab(tab)
    if not product_is_zero(d1, d2, tab):
        raise ValueError("emanation: the two diagonals do not make zero")
    terms = []
    for c1, i in ((1, d1[0]), (d1[2], d1[1])):
        for c2, j in ((1, d2[0]), (d2[2], d2[1])):
            sg, k = tab[i, j]
            terms.append((sg * c1 * c2, k))
    ks = sorted({k for _, k in terms})
    return {'third': (ks[0], ks[1]), 'terms': terms}


def sail(s, name, tab=None):
    """
    One sail or vent in full.

    :param name: three letters, e.g. 'ABC', 'ADE', 'FDB', 'FCE', 'DEF'
    :returns: dict: 'assessors', 'edge_signs', 'kind' (zigzag / trefoil / vent / vent opposite zigzag), 'L_trip',
              'quaternion_copies' (the L trip and its three U trips)
    """
    tab = _tab(tab)
    kite = box_kite(s, tab)
    A = [kite['vertices'][c] for c in name]
    signs = [kite['edges'][''.join(sorted(name[i] + name[(i + 1) % 3]))] for i in range(3)]
    is_sail = A[0][0] ^ A[1][0] == A[2][0]
    kind = ('zigzag' if name == 'ABC' else 'trefoil') if is_sail else ('zigzag vent' if signs == ['-'] * 3 else 'vent')
    copies = []
    if is_sail:
        lows, ups = [a[0] for a in A], [a[1] for a in A]
        for keep in (None, 0, 1, 2):
            t = [lows[i] if keep is None or i == keep else ups[i] for i in range(3)]
            if not _cpo(*t, tab):
                t = [t[0], t[2], t[1]]
            copies.append(tuple(t))
    return {'name': name, 's': s, 'assessors': A, 'edge_signs': signs, 'kind': kind,
            'L_trip': copies[0] if copies else None, 'quaternion_copies': copies}


def strut(s, name, tab=None):
    """
    Everything inside one strut: the two assessors, their units, all the products between them, and the identities
    de Marrais calls the Three Viziers (Placeholder I section 6).

    :param name: 'AF', 'BE' or 'CD'
    :returns: dict: 'ends', 'units' (lower z, upper Z of the zigzag end; v, V of the vent end), 'viziers', 'generator',
              'X', 'diagonal_products' (16 ordered-end products, none zero), 'square' (the catamaran orthogonal to it)
    """
    tab = _tab(tab)
    kite = box_kite(s, tab)
    a, b = name
    (z, Z), (v, V) = kite['vertices'][a], kite['vertices'][b]
    p = lambda i, j: tab[i, j]
    viz = {'VZ1 v.z': p(v, z), 'VZ1 V.Z': p(V, Z), 'VZ2 Z.v': p(Z, v), 'VZ2 V.z': p(V, z),
           'VZ3 V.v': p(V, v), 'VZ3 z.Z': p(z, Z)}
    prods = {}
    for s1 in (1, -1):
        for s2 in (1, -1):
            for d1, d2 in (((z, Z, s1), (v, V, s2)), ((v, V, s2), (z, Z, s1))):
                prods[diag_name(d1) + ' * ' + diag_name(d2)] = mul(diag_vec(d1), diag_vec(d2), tab)
    return {'s': s, 'name': name, 'ends': {a: (z, Z), b: (v, V)}, 'units': {'z': z, 'Z': Z, 'v': v, 'V': V},
            'generator': G, 'X': G ^ s, 'viziers': viz, 'diagonal_products': prods,
            'square': CATAMARANS[name]}


def assessor(L, U, tab=None):
    """
    One assessor in full.

    :returns: dict: strut constant, letter, its two diagonals with their four partners each, the squares of the
              diagonals, the slash product (L+U)(L-U), the two automorphemes (GoTo listings) holding it, the two
              sails holding it, its strut opposite
    :raises ValueError: (L, U) is not an assessor
    """
    tab = _tab(tab)
    if (L, U) not in assessors(tab):
        raise ValueError("assessor: (%d, %d) is not an assessor" % (L, U))
    s = strut_constant((L, U))
    kite = box_kite(s, tab)
    letter = next(k for k, v in kite['vertices'].items() if v == (L, U))
    graph = diagonal_graph(s, tab)
    plus, minus = diag_vec((L, U, 1)), diag_vec((L, U, -1))
    return {'assessor': (L, U), 's': s, 'letter': letter, 'opposite': kite['vertices'][OPPOSITE[letter]],
            'partners': {diag_name(d): [diag_name(e) for e in graph[d]] for d in graph if d[:2] == (L, U)},
            'square_plus': mul(plus, plus, tab), 'square_minus': mul(minus, minus, tab),
            'slash_product': mul(plus, minus, tab), 'sails': [f for f in kite['sails'] if letter in f]}


def emanation_table(s, tab=None):
    """
    The 6x6 emanation table (Placeholder II section 2): rows and columns are lower indices in nested strut-opposite
    order; a filled cell holds the lower index of the emanated assessor, negated on a '+' edge (the dash).

    :returns: {'labels': [...], 'cells': [[int or None]]}
    """
    tab = _tab(tab)
    lows = [i for i in range(1, 8) if i != s]
    first = []
    for i in lows:
        if i not in first and i ^ s not in first:
            first.append(i)
    labels = first + [i ^ s for i in reversed(first)]
    up = lambda L: L ^ (G ^ s)
    cells = []
    for r in labels:
        row = []
        for c in labels:
            sg = edge_sign((r, up(r)), (c, up(c)), tab) if r != c and r ^ c != s else None
            row.append(None if sg is None else (-(r ^ c) if sg == '+' else r ^ c))
        cells.append(row)
    return {'s': s, 'labels': labels, 'cells': cells}


def skeleton(tab=None):
    """
    The projective tetrahedron under the structure: 15 points, 35 lines (triplets), 15 planes.

    :returns: dict: 'points', 'lines' (triplets in cyclically positive order), 'planes', 'octonion_trips',
              'sedenion_trips'
    """
    tab = _tab(tab)
    lines = []
    for a, b in combinations(range(1, DIM), 2):
        c = a ^ b
        if c > b:
            t = (a, b, c) if tab[a, b] == (1, c) else (a, c, b)
            lines.append(t)
    planes = [tuple(x for x in range(1, DIM) if bin(x & f).count('1') % 2 == 0) for f in range(1, DIM)]
    return {'points': list(range(1, DIM)), 'lines': lines, 'planes': planes,
            'octonion_trips': [t for t in lines if max(t) < G], 'sedenion_trips': [t for t in lines if max(t) >= G]}


def counts(tab=None):
    """:returns: the sizes of everything derived above"""
    tab = _tab(tab)
    zp = zero_pairs(tab)
    ks = box_kites(tab)
    sk = skeleton(tab)
    return {'units': DIM, 'triplets': len(sk['lines']), 'octonion_trips': len(sk['octonion_trips']),
            'sedenion_trips': len(sk['sedenion_trips']), 'planes': len(sk['planes']),
            'diagonals': len({d for p in zp for d in p}), 'zero_dividing_diagonal_pairs': len(zp),
            'assessors': len(assessors(tab)), 'box_kites': len(ks),
            'struts': sum(len(k['struts']) for k in ks.values()), 'edges': sum(len(k['edges']) for k in ks.values()),
            'sails': sum(len(k['sails']) for k in ks.values()), 'vents': sum(len(k['vents']) for k in ks.values()),
            'catamarans': sum(len(k['catamarans']) for k in ks.values())}
