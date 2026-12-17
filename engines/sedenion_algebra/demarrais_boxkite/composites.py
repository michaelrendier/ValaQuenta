"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.composites
================================================================
Sums of diagonals: zero-dividing planes and solids (the "Seinfeld hyperplanes", math/0011260 pp.37-39), and the
sign-switched structures of "Box-Kites III" (math/0403113v1): lariats and the switching yard.

Exact rational linear algebra throughout.
"""
from fractions import Fraction
from itertools import combinations

from .cdp import DIM, G, vec, mul, add, scale, is_zero
from .structure import box_kite, diag_vec, OPPOSITE, STRUTS


def left_matrix(x, tab=None):
    """:returns: the 16x16 matrix of y -> x y (columns are x e_j)"""
    cols = [mul(x, vec((1, j)), tab) for j in range(DIM)]
    return [[cols[j][i] for j in range(DIM)] for i in range(DIM)]


def right_matrix(x, tab=None):
    """:returns: the 16x16 matrix of y -> y x"""
    cols = [mul(vec((1, j)), x, tab) for j in range(DIM)]
    return [[cols[j][i] for j in range(DIM)] for i in range(DIM)]


def nullspace(M):
    """:returns: an exact basis of {y : M y = 0}"""
    rows = [[Fraction(a) for a in r] for r in M]
    n, piv, r = len(rows[0]), [], 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [a / rows[r][c] for a in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    basis = []
    for free in (c for c in range(n) if c not in piv):
        v = [Fraction(0)] * n
        v[free] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -rows[i][free]
        basis.append(tuple(v))
    return basis


def annihilator(x, tab=None, side='right'):
    """
    Everything x makes zero with.

    :param side: 'right' for {y : x y = 0}, 'left' for {y : y x = 0}
    :returns: an exact basis (at most 4 vectors for a nonzero sedenion)
    """
    return nullspace((left_matrix if side == 'right' else right_matrix)(x, tab))


# The cases of math/0011260 pp.37-39. A factor is a list of (letter, slope); the claim is that every element of the
# span of the first factor times every element of the span of the second is zero.
SEINFELD_CASES = (
    ('1 strut plane x line', (('A', 1), ('F', -1)), (('B', -1),)),
    ('1 strut plane x line', (('A', 1), ('F', -1)), (('C', -1),)),
    ('1 strut plane x line', (('A', 1), ('F', -1)), (('D', 1),)),
    ('1 strut plane x line', (('A', 1), ('F', -1)), (('E', 1),)),
    ('2 mismatched +edge plane x line', (('B', 1), ('D', -1)), (('A', -1),)),
    ('2 mismatched +edge plane x line', (('B', 1), ('D', -1)), (('F', 1),)),
    ('2 mismatched -edge plane x line', (('B', 1), ('C', 1)), (('A', -1),)),
    ('2 mismatched -edge plane x line', (('B', 1), ('C', 1)), (('F', 1),)),
    ('3 strut plane x mismatched-edge plane', (('A', 1), ('F', -1)), (('B', -1), ('C', -1))),
    ('3 strut plane x mismatched-edge plane', (('A', 1), ('F', -1)), (('D', 1), ('E', 1))),
    ('4 strut plane x strut plane', (('A', 1), ('F', -1)), (('B', -1), ('E', 1))),
    ('4 strut plane x strut plane', (('A', 1), ('F', -1)), (('C', -1), ('D', 1))),
    ('6 line x tangled triad', (('A', 1),), (('B', -1), ('C', -1), ('D', 1))),
    ('7 strut plane x tangled triad', (('A', 1), ('F', -1)), (('B', -1), ('C', -1), ('D', 1))),
    ('8 line x 4-space', (('A', 1),), (('B', -1), ('E', 1), ('C', -1), ('D', 1))),
    ('9 strut plane x 4-space', (('A', 1), ('F', -1)), (('B', -1), ('E', 1), ('C', -1), ('D', 1))),
)


def seinfeld(s, tab=None):
    """
    Test every printed case on box-kite s by multiplying every basis pair of the two factors (bilinearity then gives
    every scalar multiple).

    :returns: list of dicts: 'case', 'left', 'right', 'all_zero', 'nonzero_pairs'
    """
    V = box_kite(s, tab)['vertices']
    out = []
    for name, left, right in SEINFELD_CASES:
        bad = [(a, b) for a in left for b in right
               if not is_zero(mul(diag_vec((*V[a[0]], a[1])), diag_vec((*V[b[0]], b[1])), tab))]
        out.append({'case': name, 'left': left, 'right': right, 'all_zero': not bad, 'nonzero_pairs': bad})
    return out


def hyperplane(s, letter, tab=None):
    """
    The largest space a strut-plane point pairing reaches: the annihilator of the diagonal sum at one end.

    :returns: dict: 'element' (the diagonal), 'annihilator' basis, 'dimension'
    """
    V = box_kite(s, tab)['vertices']
    x = diag_vec((*V[letter], 1))
    a = annihilator(x, tab)
    return {'element': (*V[letter], 1), 'annihilator': a, 'dimension': len(a)}


def lariat_symbols(s, strut='AF', tab=None):
    """
    The eight oriented lines of a "Mock Octonion" lariat: R, 8, X, S and the four diagonals of one strut
    (math/0403113v1 section 2). Upper case is '/', lower case '\\'.

    :returns: {symbol: element}
    """
    V = box_kite(s, tab)['vertices']
    a, b = strut
    d = lambda c, sg: diag_vec((*V[c], sg))
    return {'R': vec((1, 0)), '8': vec((1, G)), 'X': vec((1, G ^ s)), 'S': vec((1, s)),
            b: d(b, 1), a.lower(): d(a, -1), b.lower(): d(b, -1), a: d(a, 1)}


def line_product(x, y, symbols, tab=None):
    """
    The product of two lines written as a signed line: lengths are ignored, orientation is kept.

    :param symbols: {name: element}
    :returns: '0', or name / '-name' such that x y is a positive multiple of it (negative for '-')
    :raises ArithmeticError: x y lies on none of the lines
    """
    p = mul(x, y, tab)
    if is_zero(p):
        return '0'
    for name, v in symbols.items():
        i = next(k for k, a in enumerate(v) if a)
        k = Fraction(p[i], v[i])
        if k and scale(k, v) == p:
            return name if k > 0 else '-' + name
    raise ArithmeticError("line_product: product is on none of the lines")


def mock_octonions(s, strut='AF', tab=None):
    """:returns: {'order': symbols, 'table': 8x8 signed symbols} for one lariat"""
    sym = lariat_symbols(s, strut, tab)
    return {'order': list(sym), 'table': [[line_product(sym[a], sym[b], sym, tab) for b in sym] for a in sym]}


def switching_yard(s, tab=None):
    """:returns: {'order': 16 symbols, 'table': 16x16} : R, 8, X, S and the diagonals of all three struts"""
    sym = {}
    for st in STRUTS:
        sym.update(lariat_symbols(s, st, tab))
    return {'order': list(sym), 'table': [[line_product(sym[a], sym[b], sym, tab) for b in sym] for a in sym]}


def quizzical_quaternions(s, sail, tab=None):
    """
    A sail with its edge signs switched (math/0403113v1 section 2): the products that are NOT zero.

    :returns: {(diagonal slope pattern): products} for every slope choice whose three pairwise products are non-zero
    """
    V = box_kite(s, tab)['vertices']
    out = {}
    for sa in (1, -1):
        for sb in (1, -1):
            for sc in (1, -1):
                ds = [diag_vec((*V[c], sg)) for c, sg in zip(sail, (sa, sb, sc))]
                prods = [mul(ds[i], ds[(i + 1) % 3], tab) for i in range(3)]
                if not any(is_zero(p) for p in prods):
                    out[''.join('/' if g > 0 else '\\' for g in (sa, sb, sc))] = prods
    return out


def trigram(s, sail, tab=None):
    """:returns: the sail's edge signs as a 3-bit string ('-' is 0, '+' is 1) and its switched complement"""
    kite = box_kite(s, tab)
    bits = ''.join('1' if kite['edges'][''.join(sorted(sail[i] + sail[(i + 1) % 3]))] == '+' else '0' for i in range(3))
    return {'zero_dividing': bits, 'switched': ''.join('1' if b == '0' else '0' for b in bits)}
