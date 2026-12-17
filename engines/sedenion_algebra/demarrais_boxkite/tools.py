"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.tools
===========================================================
EquationModule contract for the de Marrais box-kite engine. Version: 1.0
"""
from typing import Any, Dict, List

from ....engine.registry import EquationModule, Equation
from . import maths as M

_PARSE = lambda x: tuple(int(c) if isinstance(c, str) and c.lstrip('-').isdigit() else c for c in x)


def _diag(d):
    """'3+10' or (3, 10, 1) -> (3, 10, 1)"""
    if isinstance(d, str):
        sg = 1 if '+' in d else -1
        L, U = d.replace('-', '+').split('+')
        return (int(L), int(U), sg)
    return tuple(int(x) for x in d)


# name, display, params, compute, process
_EQUATIONS = (
    ('table', 'Cayley-Dickson multiplication table', ['dim'], lambda dim=16: M.table(int(dim)),
     'Given a power of two, doubles the reals up to that dimension and returns every signed unit product.'),
    ('skeleton', '15 points, 35 triplets, 15 planes', [], M.skeleton,
     'Given the table, lists the index triplets and the planes they lie in.'),
    ('counts', 'Sizes of everything derived', [], M.counts,
     'Counts the assessors, box-kites and their parts found by searching the table.'),
    ('zero_pairs', 'Every pair of diagonals that multiplies to zero', [], M.zero_pairs,
     'Searches all 105 planes of two imaginary units for diagonals with a zero product.'),
    ('box_kite', 'One box-kite', ['s'], lambda s: M.box_kite(int(s)),
     'Given a strut constant, letters the six assessors and lists struts, edge signs, sails, vents and squares.'),
    ('sail', 'One sail or vent', ['s', 'name'], lambda s, name: M.sail(int(s), name),
     'Given three vertex letters, returns edge signs and, for a sail, its four quaternion copies.'),
    ('strut', 'Inside one strut', ['s', 'name'], lambda s, name: M.strut(int(s), name),
     'Given a strut, returns both ends, every product between them and the three index identities.'),
    ('assessor', 'One assessor', ['L', 'U'], lambda L, U: M.assessor(int(L), int(U)),
     'Given an assessor, returns its diagonals, their partners, its sails and its strut opposite.'),
    ('emanation', 'Third assessor of a zero pair', ['d1', 'd2'], lambda d1, d2: M.emanation(_diag(d1), _diag(d2)),
     'Given two diagonals with a zero product, returns the cancelling copies of the third assessor.'),
    ('emanation_table', 'Emanation table', ['s'], lambda s: M.emanation_table(int(s)),
     'Given a strut constant, tabulates which assessor each pair of the kite emanates and the edge sign.'),
    ('product_classes', 'All 144 products inside a kite', ['s'], lambda s: M.product_classes(int(s)),
     'Sorts every product of two diagonals of a kite by relation, zero or not, inside the zero-free quaternion or not.'),
    ('classify', 'All closed zero-product chains', ['s'], lambda s: M.classify(int(s)),
     'Enumerates every simple closed chain of the 12 diagonals and groups them by length and signs.'),
    ('named_lanyards', 'Named lanyards', ['s'], lambda s: M.named(int(s)),
     'Picks the named chains out of the full enumeration by their definitions.'),
    ('annihilator', 'Everything an element makes zero with', ['x'], lambda x: M.annihilator(_PARSE(x)),
     'Given an element, solves exactly for every element whose product with it is zero.'),
    ('seinfeld', 'Zero-dividing planes and solids', ['s'], lambda s: M.seinfeld(int(s)),
     'Tests each printed case of a sum of diagonals annihilating another sum.'),
    ('mock_octonions', 'Mock Octonion lariat', ['s', 'strut'], lambda s, strut='AF': M.mock_octonions(int(s), strut),
     'Multiplies the eight oriented lines of a strut and the zero-free quaternion.'),
    ('switching_yard', '16x16 switching yard', ['s'], lambda s: M.switching_yard(int(s)),
     'Multiplies the sixteen oriented lines belonging to one box-kite.'),
    ('twist', 'Twist product', ['d1', 'd2'], lambda d1, d2: M.twist(_diag(d1), _diag(d2)),
     'Given a zero pair, swaps lower indices to get a zero pair in another box-kite.'),
    ('brocade', 'All 42 assessors on one kite', ['s'], lambda s: M.brocade(int(s)),
     'Reaches every assessor from one box-kite by twisting its edges and its centre.'),
    ('goto_listing', 'GoTo listing', ['n'], lambda n: M.goto_listing(int(n)),
     'For one octonion triplet, lists its twelve assessors and four zero-dividing trios.'),
    ('psl27', 'The 168 relabellings', [], M.symmetry.psl27,
     'Finds every permutation of the seven lower indices that keeps the seven triplet lines.'),
    ('conjugacy_classes', 'Classes of PSL(2,7)', [], M.symmetry.conjugacy_classes,
     'Sorts the 168 relabellings into conjugacy classes with the box-kites each leaves in place.'),
    ('probe_pair', 'Two elements in', ['x', 'y'], lambda x, y: M.probe.pair(_PARSE(x), _PARSE(y)),
     'Given two elements, returns both products and how far each is from zero.'),
    ('probe_single', 'One element in', ['x'], lambda x: M.probe.single(_PARSE(x)),
     'Given one element, returns what multiplying by it does to every direction and to the 84 diagonals.'),
    ('node', 'One part and its neighbours in scale', ['address'], M.atlas.node,
     'Given an address, returns what the part contains and what contains it.'),
)


class DeMarraisBoxKiteModule(EquationModule):
    """The de Marrais box-kite engine."""

    name = property(lambda self: "demarrais_boxkite")
    display_name = property(lambda self: "De Marrais Box-Kites (sedenion zero-divisors)")
    version = property(lambda self: "1.0")
    confidence_floor = property(lambda self: "ESTABLISHED")
    description = property(lambda self: (
        "Derives the sedenion box-kites from the Cayley-Dickson doubling rule and exposes every part of them at every "
        "scale, with PSL(2,7) acting on them and a probe for any element. Checked against de Marrais's printed tables."))

    def formulary(self) -> List[Equation]:
        return [Equation(name=n, display=d, latex=d, radian_form='no angles: exact integer arithmetic',
                         confidence='ESTABLISHED', code_verified=True, params=p, compute=c, display_options=['text'],
                         process=proc) for n, d, p, c, proc in _EQUATIONS]

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError("Equation '%s' not found in %s" % (equation_name, self.name))
        return {'equation': eq, 'params': params, 'module': self.name,
                'result': eq.compute(**params) if params else eq.compute()}

    def viewer_data(self, equation_name, params, display_mode):
        return {'text': repr(self.run(equation_name, params)['result'])}

    def shell_commands(self) -> Dict[str, Any]:
        return {n: c for n, _, _, c, _ in _EQUATIONS}

    def on_register(self, registry) -> None:
        pass
