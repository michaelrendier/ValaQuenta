# demarrais_boxkite: de Marrais's box-kites from the doubling rule up

<!-- engine-facts:begin -->
**Version:** 1.0 · **Confidence floor:** ESTABLISHED · **Equations:** 25 · **Gallery:** [10 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/demarrais_boxkite/index.html) · **Toolbox:** [every equation with its parameters](toolbox/54_demarrais_boxkite.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**File:** `engines/sedenion_algebra/demarrais_boxkite/`
**Class:** `DeMarraisBoxKiteModule`
**Notebook:** `notebooks/engines/35_demarrais_boxkite.ipynb`
**Gallery:** [interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/demarrais_boxkite/index.html)
**Narrative:** `Ainulindale/wiki/157_the_demarrais_box_kite_engine.md`
**Tests:** `Testing/test_demarrais_boxkite.py`

The engine imports no other engine and holds no drawing coordinates.

## Files

| file | holds |
|---|---|
| `cdp.py` | the multiplication table by doubling, element products, de Marrais's own signed-product routine as an oracle, the 32-D stub |
| `structure.py` | zero pairs, assessors, box-kites, sails, vents, struts, squares, emanation, skeleton, counts |
| `lanyards.py` | every simple closed zero-product chain; the named ones |
| `composites.py` | exact null spaces, the hyperplane cases, lariats, switching yard |
| `links.py` | twists, brocade, GoTo listings |
| `symmetry.py` | PSL(2,7), sign lifts, action, classes |
| `probe.py` | any one or two elements in, everything the product does with them out |
| `atlas.py` | every part with its address, parts and parents |
| `maths.py` | the single namespace over the above |
| `printed.py` | his published tables, read only by the tests |

## Results

| object | count |
|---|---|
| triplets (octonion, sedenion) | 35 (7, 28) |
| assessors / diagonals / zero-dividing diagonal pairs | 42 / 84 / 168 |
| box-kites / struts / edges | 7 / 21 / 84 |
| sails / vents / squares | 28 / 28 / 21 |
| simple closed chains per box-kite | 1,742 |

## Compared with the printed tables (all equal)

Multiplication table, strut table, GoTo listings, synchronisation table, sedenion brocade, emanation table (strut constant 1), Mock Octonion table, 16×16 switching yard, the worked cross-kite twist results, and his signed-product routine.

## Where a printed statement does not hold

| statement | computed |
|---|---|
| math/0011260 lemma: all non-zero assessor products in a box-kite lie in {1, s, 8, 8+s} | 48 per box-kite do not: products across edges land on the sail's third assessor (`product_classes`) |
| math/0703745 remark: the sedenions display alternativity | true on basis units, false on general elements (`alternativity_census`) |

## Not built

Structure above 16 dimensions (`require_sedenions` raises). The Twisted Sisters diagram. The waltz-band and bicycle-chain lanyards are in the full enumeration but not labelled by name.

## Confidence

| Item | Tier |
|---|---|
| Table, counts, structure, chains, links, group action | ESTABLISHED: computed from the doubling rule, compared with the printed tables |
