"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.atlas
===========================================================
Every part of the structure with an address, its parts and its parents, so a reader can go up or down in scale:

  atlas -> kite -> strut / sail / vent / catamaran -> assessor -> diagonal -> unit -> bits
"""
from functools import lru_cache

from .cdp import G
from .structure import box_kites, diag_name, STRUTS


@lru_cache(maxsize=None)
def tree():
    """:returns: {address: {'kind', 'parts': [addresses], 'parents': [addresses], 'data'}}"""
    nodes = {}

    def node(addr, kind, data=None):
        return nodes.setdefault(addr, {'kind': kind, 'parts': [], 'parents': [], 'data': data})

    def link(p, c):
        if c not in nodes[p]['parts']:
            nodes[p]['parts'].append(c)
        if p not in nodes[c]['parents']:
            nodes[c]['parents'].append(p)

    node('atlas', 'atlas')
    for i in range(16):
        u = 'e%d' % i
        node(u, 'unit', {'index': i})
        node(u + '/bits', 'bits', {'bits': format(i, '04b'), 'on': [b for b in (1, 2, 4, 8) if i & b]})
        link(u, u + '/bits')
    for s, kite in box_kites().items():
        k = 'kite%d' % s
        node(k, 'box-kite', {'strut_constant': s, 'eight_ball': kite['eight_ball']})
        link('atlas', k)
        V = kite['vertices']
        an = {c: 'assessor%d,%d' % v for c, v in V.items()}
        for c, (L, U) in V.items():
            node(an[c], 'assessor', {'L': L, 'U': U, 'letter': c, 's': s})
            for sg in (1, -1):
                d = 'diagonal' + diag_name((L, U, sg))
                node(d, 'diagonal', {'L': L, 'U': U, 'sign': sg})
                link(an[c], d)
                link(d, 'e%d' % L)
                link(d, 'e%d' % U)
        groups = [('strut', n) for n in STRUTS] + [('sail', n) for n in kite['sails']] + \
                 [('vent', n) for n in kite['vents']]
        for kind, n in groups:
            a = '%s/%s%s' % (k, kind, n)
            node(a, kind, {'s': s, 'name': n})
            link(k, a)
            for c in n:
                link(a, an[c])
        for st, sq in kite['catamarans'].items():
            a = '%s/catamaran%s' % (k, sq)
            node(a, 'catamaran', {'s': s, 'name': sq, 'mast': st})
            link(k, a)
            for c in sq:
                link(a, an[c])
    return nodes


def node(address):
    """
    :returns: one node of the tree
    :raises KeyError: unknown address
    """
    nodes = tree()
    if address not in nodes:
        raise KeyError("atlas: no part has the address %r" % address)
    return nodes[address]


def path_to_top(address):
    """:returns: one chain of addresses from this node up to 'atlas' (units and bits have many parents)"""
    out = [address]
    while node(out[-1])['parents']:
        out.append(node(out[-1])['parents'][0])
    return out
