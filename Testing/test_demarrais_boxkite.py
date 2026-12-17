"""
Tests for engines/sedenion_algebra/demarrais_boxkite.

Every test compares something the engine computes from the doubling rule with something obtained independently: a
table de Marrais printed (printed.py), a second construction, or an altered table that must break it.
"""
import os
import random
import sys
from fractions import Fraction

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import maths as M          # noqa: E402
from ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import printed as P        # noqa: E402

TAB = M.table()
KITES = range(1, 8)


def rot(t):
    k = t.index(min(t))
    return tuple(t[k:]) + tuple(t[:k])


def diag(text):
    sg = 1 if '+' in text else -1
    L, U = text.replace('-', '+').split('+')
    return (int(L), int(U), sg)


def test_table_equals_printed():
    for i, row in enumerate(P.MULTIPLICATION.split('\n')[1:-1]):
        for j, cell in enumerate(row.split()):
            assert TAB[i, j] == (-1 if cell.startswith('-') else 1, abs(int(cell))), (i, j, cell)


def test_table_equals_demarrais_own_routine():
    bad = [(i, j, TAB[i, j], M.demarrais_product(i, j)) for i in range(16) for j in range(16)
           if TAB[i, j] != M.demarrais_product(i, j)]
    assert not bad, bad[:10]


def test_three_rules_build_the_same_triplets():
    mine = {rot(t) for t in M.skeleton()['lines']}
    assert mine == M.rule_triplets()
    assert mine == {rot(t) for t in P.O_TRIPS + P.S_TRIPS}


def test_counts():
    c = M.counts()
    assert (c['triplets'], c['octonion_trips'], c['sedenion_trips'], c['planes']) == (35, 7, 28, 15)
    assert (c['diagonals'], c['zero_dividing_diagonal_pairs'], c['assessors'], c['box_kites']) == (84, 168, 42, 7)
    assert (c['struts'], c['edges'], c['sails'], c['vents'], c['catamarans']) == (21, 84, 28, 28, 21)


@pytest.mark.parametrize('s', KITES)
def test_strut_table(s):
    assert tuple(M.box_kite(s)['vertices'].values()) == P.STRUT_TABLE[s]


@pytest.mark.parametrize('s', KITES)
def test_edge_signs(s):
    for e, sg in M.box_kite(s)['edges'].items():
        assert sg == ('-' if e in ('AB', 'AC', 'BC', 'DE', 'DF', 'EF') else '+'), e


def test_goto_pairs_make_zero_and_close():
    for n, text in P.GOTO.items():
        pairs = [tuple(map(diag, p.split(','))) for p in text.split()]
        assert len(pairs) == 12
        for a, b in pairs:
            assert M.product_is_zero(a, b), (n, a, b)
        listed = {d[:2] for p in pairs for d in p}
        mine = M.goto_listing(n)
        assert listed == set(mine['assessors']) and len(mine['trios']) == 4
        assert mine['o_trip'] == P.O_TRIPS[n - 1]


@pytest.mark.parametrize('s', KITES)
def test_sync_table_and_trip_sync(s):
    kite = M.box_kite(s)
    for name, row in zip(('ABC', 'ADE', 'FCE', 'FDB'), P.SYNC[s]):
        words = row.split()
        printed = [frozenset(int(c) for c in words[0])] + [frozenset(map(int, w.split(','))) for w in words[1:]]
        sail = M.sail(s, name)
        assert {frozenset(t) for t in sail['quaternion_copies']} == set(printed), (s, name)
        # positional substitution of upper for lower keeps the orientation in the zigzag, reverses two elsewhere
        lows = sail['L_trip']
        up = {a[0]: a[1] for a in sail['assessors']}
        reversed_count = 0
        for keep in range(3):
            t = [lows[i] if i == keep else up[lows[i]] for i in range(3)]
            reversed_count += TAB[t[0], t[1]] != (1, t[2])
        assert reversed_count == (0 if name == kite['zigzag'] else 2), (s, name)


@pytest.mark.parametrize('s', KITES)
def test_three_viziers(s):
    for st in ('AF', 'BE', 'CD'):
        x = M.strut(s, st)
        v = {k: i for k, (_, i) in x['viziers'].items()}
        assert v['VZ1 v.z'] == v['VZ1 V.Z'] == s
        assert v['VZ2 Z.v'] == v['VZ2 V.z'] == 8
        assert v['VZ3 V.v'] == v['VZ3 z.Z'] == 8 ^ s
        assert all(x['viziers'][k][0] == 1 for k in x['viziers']), x['viziers']
        assert not any(M.is_zero(p) for p in x['diagonal_products'].values())


@pytest.mark.parametrize('s', KITES)
def test_assessor_products_and_eight_ball(s):
    ball = set(M.box_kite(s)['eight_ball'])
    for L, U in M.box_kite(s)['vertices'].values():
        a = M.assessor(L, U)
        assert a['square_plus'] == M.scale(2, M.vec((-1, 0))) == a['square_minus']
        assert [i for i, c in enumerate(a['slash_product']) if c] == [8 ^ s]
        assert [len(v) for v in a['partners'].values()] == [4, 4]
    classes = M.product_classes(s)
    assert {k: (v['pairs'], v['zero'], v['outside_eight_ball']) for k, v in classes.items()} == {
        'same assessor': (24, 0, 0), 'strut opposites': (24, 0, 0), 'edge': (96, 48, 48)}


@pytest.mark.parametrize('s', KITES)
def test_printed_lemma_fails_on_edges_recorded(s):
    """
    math/0011260 p.33, Lemma: "All non-zero Assessor products within a box-kite are contained within the 8-Ball".
    FALSE as stated: the 48 non-zero products across edges land on the sail's third assessor (which is what his own
    "Box-Kites III" uses, kA kB = 2k^2 C). True for products within an assessor and between strut opposites.
    """
    V = M.box_kite(s)['vertices']
    for f in M.box_kite(s)['sails']:
        for i in range(3):
            a, b, c = (V[f[i]], V[f[(i + 1) % 3]], V[f[(i + 2) % 3]])
            for sa in (1, -1):
                for sb in (1, -1):
                    p = M.mul(M.diag_vec((*a, sa)), M.diag_vec((*b, sb)))
                    if not M.is_zero(p):
                        assert {k for k, x in enumerate(p) if x} == set(c)


def test_brocade_table():
    grid = M.brocade_grid()
    for U, row in P.BROCADE.items():
        assert [grid[U][L] or '.' for L in range(1, 8)] == row.split(), U


@pytest.mark.parametrize('s', KITES)
def test_brocade_reaches_all_42(s):
    assert M.brocade(s)['total_distinct'] == 42
    V = M.box_kite(s)['vertices']
    for x in M.brocade(s)['centre_twists'].values():
        assert set(x) <= set(M.assessors())


def test_every_zero_pair_twists_into_another_kite():
    seen = 0
    for a, b in M.zero_pairs():
        t1, t2, to = M.twist(a, b)
        assert M.product_is_zero(t1, t2) and M.strut_constant(t2[:2]) == to != M.strut_constant(a[:2])
        seen += 1
    assert seen == 168


def test_recombinant_results_are_struts():
    for s, (x, y) in P.RECOMBINANT_III.items():
        struts = set()
        V = M.box_kite(s)['vertices']
        back = {v: k for k, v in V.items()}
        for text in (x, y):
            a, b = map(diag, text.split())
            struts.add(''.join(sorted(back[a[:2]] + back[b[:2]])))
        assert len(struts) == 2 and struts <= {'AF', 'BE', 'CD'}, (s, struts)


def test_emanation_table_s1():
    t = M.emanation_table(1)
    assert tuple(t['labels']) == P.EMANATION_S1[0]
    for row, text in zip(t['cells'], P.EMANATION_S1[1:]):
        assert ['.' if c is None else str(c) for c in row] == text.split()


@pytest.mark.parametrize('s', KITES)
def test_emanation_from_every_zero_pair(s):
    for d, partners in M.diagonal_graph(s).items():
        for e in partners:
            x = M.emanation(d, e)
            assert x['third'] == M.third_assessor(d, e) and x['third'] in M.box_kite(s)['vertices'].values()


def rows(text):
    return [r.split() for r in text.split('\n')[1:-1]]


@pytest.mark.parametrize('s', KITES)
def test_mock_octonions(s):
    for st in ('AF', 'BE', 'CD'):
        t = M.mock_octonions(s, st)
        ren = dict(zip(['F', 'a', 'f', 'A'], t['order'][4:]))
        want = [[c.replace(c.lstrip('-'), ren.get(c.lstrip('-'), c.lstrip('-'))) for c in r] for r in rows(P.MOCK_OCTONION)]
        assert t['table'] == want, (s, st)


def test_switching_yard():
    want = rows(P.SWITCHING_YARD)
    for s in KITES:
        t = M.switching_yard(s)
        assert t['order'] == want[0]
        bad = [(t['order'][i], t['order'][j], t['table'][i][j], want[i][j]) for i in range(16) for j in range(16)
               if t['table'][i][j] != want[i][j]]
        assert not bad, (s, len(bad), bad[:8])
        assert sum(r.count('0') for r in t['table']) == 48


@pytest.mark.parametrize('s', KITES)
def test_seinfeld_cases(s):
    bad = [(x['case'], x['right'], x['nonzero_pairs']) for x in M.seinfeld(s) if not x['all_zero']]
    assert not bad, bad


@pytest.mark.parametrize('s', KITES)
def test_annihilators_are_the_edges(s):
    for d, partners in M.diagonal_graph(s).items():
        ann = M.annihilator(M.diag_vec(d))
        assert len(ann) == 4
        for p in partners:
            assert len(M.nullspace([list(r) for r in zip(*(ann + [tuple(map(Fraction, M.diag_vec(p)))]))])) == 1


@pytest.mark.parametrize('s', KITES)
def test_lanyards(s):
    n = {k: len(v) for k, v in M.named(s).items()}
    assert (n['zigzag'], n['trefoil'], n['vent'], n['catamaran'], n['blues']) == (1, 3, 4, 6, 2)
    assert n['box_kite'] and n['quincunx'] and n['bow_tie']
    V = M.box_kite(s)['vertices']
    for c in M.all_cycles(s):
        for a, b in zip(c, c[1:] + c[:1]):
            assert M.product_is_zero(a, b)
    z = M.walk(s, 'ABC')
    assert len(z) == 6 and ''.join('/' if d[2] > 0 else '\\' for d in z) == '/\\/\\/\\'
    t = M.walk(s, 'ADE')
    word = ''.join('/' if d[2] > 0 else '\\' for d in t)
    assert len(t) == 6 and word in ('///\\\\\\' * 2)          # the printed word, from any starting point
    assert len(M.walk(s, 'BCED')) == 4 and len(V) == 6


def test_altered_table_changes_the_structure():
    """math/0011260 p.44: flipping units 3,6,5 (or 10,15,12) makes every trio of box-kite I a triple zigzag."""
    for units in ({3, 6, 5}, {10, 15, 12}):
        t = M.flip_units(TAB, units)
        k = M.box_kite(1, t)
        for f in k['sails']:
            assert {k['edges'][''.join(sorted(f[i] + f[(i + 1) % 3]))] for i in range(3)} == {'-'}, (units, f)
    assert M.box_kite(1)['edges']['AD'] == '+'


def test_control_an_altered_table_fails_the_checks():
    t = M.flip_units(TAB, {3})
    assert t != TAB
    assert any(M.box_kite(s, t)['edges'] != M.box_kite(s)['edges'] for s in KITES)


def test_psl27():
    g = M.symmetry.psl27()
    assert len(g) == 168
    assert sorted(c['size'] for c in M.symmetry.conjugacy_classes()) == [1, 21, 24, 24, 42, 56]
    assert all(len(M.symmetry.sign_lifts(p)) == 8 for p in g)
    zp = M.zero_pairs()
    for p in random.Random(7).sample(g, 20):
        for eta in M.symmetry.sign_lifts(p):
            for a, b in zp[::7]:
                assert M.product_is_zero(M.symmetry.act_diagonal(p, a, eta), M.symmetry.act_diagonal(p, b, eta))
    assert [len(o) for o in M.symmetry.assessor_orbits()] == [42]
    assert all(len(M.symmetry.stabilizer(s)) == 24 for s in KITES)


def test_probe():
    d = M.diag_vec((3, 10, 1))
    r = M.probe.single(d)
    assert len(r['kills']) == 4 and sum(v['zero'] for v in r['diagonals'].values()) == 4
    assert [round(x * x, 9) for x in r['gains']] == [0] * 4 + [1] * 8 + [2] * 4
    e1 = M.probe.single(M.vec((1, 1)))
    assert not e1['kills'] and all(abs(x - 1) < 1e-9 for x in e1['gains'])
    y = M.probe.rotate_off((3, 10, 1), M.vec((1, 3), (-1, 10)), 0.0)
    assert M.probe.pair(y, M.diag_vec((6, 15, -1)))['length_xy'] < 1e-12
    y = M.probe.rotate_off((3, 10, 1), M.vec((1, 3), (-1, 10)), 0.3)
    assert M.probe.pair(y, M.diag_vec((6, 15, -1)))['length_xy'] > 0.1


def test_alternativity_remark():
    """Placeholder I says the sedenions display alternativity. On basis units: yes. On general elements: no."""
    c = M.alternativity_census()
    assert c['basis_unit_failures'] == 0 and c['two_unit_sum_failures'] > 0


def test_stub_above_sixteen():
    assert len(M.table(32)) == 1024
    with pytest.raises(NotImplementedError):
        M.require_sedenions(32)


def test_tree():
    t = M.atlas.tree()
    assert sum(n['kind'] == 'box-kite' for n in t.values()) == 7
    assert sum(n['kind'] == 'assessor' for n in t.values()) == 42
    assert sum(n['kind'] == 'diagonal' for n in t.values()) == 84
    for a, n in t.items():
        for c in n['parts']:
            assert a in t[c]['parents']
    assert M.atlas.path_to_top('diagonal3+10')[-1] == 'atlas'


def test_no_other_engine_is_imported():
    here = os.path.dirname(M.__file__)
    for f in os.listdir(here):
        if f.endswith('.py') and f not in ('tools.py', '__init__.py'):
            src = open(os.path.join(here, f)).read()
            assert 'box_kite.maths' not in src and 'engines.sedenion_algebra.box_kite' not in src, f
