"""Export everything the gallery draws from the demarrais_boxkite engine to dm_data.js. Run with the ValaQuenta venv."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from ValaQuenta.engines.sedenion_algebra.demarrais_boxkite import maths as M   # noqa: E402

tab = M.table()
kites = M.box_kites()
D = {'table': [[tab[i, j][0] * 1 if False else [tab[i, j][0], tab[i, j][1]] for j in range(16)] for i in range(16)],
     'counts': M.counts(), 'skeleton': M.skeleton(), 'kites': {}, 'brocade': M.brocade_grid(),
     'twists': M.twist_graph(), 'goto': {n: M.goto_listing(n) for n in range(1, 8)}, 'tree': M.atlas.tree()}
for s, k in kites.items():
    g = M.diagonal_graph(s)
    ds = [(*a, sg) for a in k['vertices'].values() for sg in (1, -1)]
    ix = {d: i for i, d in enumerate(ds)}
    names = M.named(s)
    cyc = M.all_cycles(s)
    tag = {}
    for name, items in names.items():
        for d in items:
            tag.setdefault(tuple(d['diagonals']), []).append(name)
    D['kites'][s] = dict(k, diagonals=ds, graph=[[ix[e] for e in g[d]] for d in ds],
                         cycles=[[[ix[d] for d in c], tag.get(tuple(M.diag_name(d) for d in c), [])] for c in cyc],
                         sail_data={f: M.sail(s, f) for f in k['sails'] + k['vents']},
                         strut_data={t: M.strut(s, t) for t in k['struts']},
                         emanation=M.emanation_table(s), yard=M.switching_yard(s), mock=M.mock_octonions(s),
                         brocade=M.brocade(s), seinfeld=M.seinfeld(s), products=M.product_classes(s),
                         hyperplane={c: M.hyperplane(s, c)['dimension'] for c in 'ABCDEF'})
G = []
for p in M.symmetry.psl27():
    eta = M.symmetry.sign_lifts(p)[0]
    G.append({'p': p, 'order': M.symmetry.order(p), 'eta': eta,
              'letters': {s: M.symmetry.letter_map(p, s) for s in range(1, 8)}})
D['psl'] = G
D['classes'] = M.symmetry.conjugacy_classes()
text = 'window.DM=' + json.dumps(D, separators=(',', ':'), default=str) + ';\n'
open(os.path.join(HERE, 'dm_data.js'), 'w').write(text)
print('dm_data.js', len(text), 'bytes')
