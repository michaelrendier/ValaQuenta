# De Marrais Box-Kites (sedenion zero-divisors)

**Module:** `ValaQuenta.engines.sedenion_algebra.demarrais_boxkite`
**Import:** `from ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.tools import DeMarraisBoxKiteModule`
**Theory page:** [demarrais_boxkite.md](../demarrais_boxkite.md)

---

`demarrais_boxkite` · v1.0 · confidence floor **ESTABLISHED**

Derives the sedenion box-kites from the Cayley-Dickson doubling rule and exposes every part of them at every scale, with PSL(2,7) acting on them and a probe for any element. Checked against de Marrais's printed tables.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`table`** — Cayley-Dickson multiplication table
  params: `dim`  ·  confidence: `ESTABLISHED`  ·  signature: `(dim=16)`
```python
>>> module.run('table', {})['result']
{(0, 0): (1, 0), (0, 8): (1, 8), (8, 0): (1, 8), (8, 8): (-1, 0), (0, 1): (1, 1), (0, 9): (1, 9), (8, 1): (-1, 9), (8, 9): (1, 1), (0, 2): (1, 2), (0, 10): (1, 10), (8, 2 ...
```

**`skeleton`** — 15 points, 35 triplets, 15 planes
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(tab=None)`
```python
>>> module.run('skeleton', {})['result']
{'points': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 'lines': [(1, 2, 3), (1, 4, 5), (1, 7, 6), (1, 8, 9), (1, 11, 10), (1, 13, 12), (1, 14, 15), (2, 4, 6), (2 ...
```

**`counts`** — Sizes of everything derived
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(tab=None)`
```python
>>> module.run('counts', {})['result']
{'units': 16, 'triplets': 35, 'octonion_trips': 7, 'sedenion_trips': 28, 'planes': 15, 'diagonals': 84, 'zero_dividing_diagonal_pairs': 168, 'assessors': 42, 'box_kites': ...
```

**`zero_pairs`** — Every pair of diagonals that multiplies to zero
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(tab=None)`
```python
>>> module.run('zero_pairs', {})['result']
[((1, 10, 1), (4, 15, -1)), ((1, 10, 1), (5, 14, 1)), ((1, 10, 1), (6, 13, -1)), ((1, 10, 1), (7, 12, 1)), ((1, 10, -1), (4, 15, 1)), ((1, 10, -1), (5, 14, -1)), ((1, 10, ...
```

**`box_kite`** — One box-kite
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('box_kite', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`sail`** — One sail or vent
  params: `s`, `name`  ·  confidence: `ESTABLISHED`  ·  signature: `(s, name)`
```python
>>> module.run('sail', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 's' and 'name'
```

**`strut`** — Inside one strut
  params: `s`, `name`  ·  confidence: `ESTABLISHED`  ·  signature: `(s, name)`
```python
>>> module.run('strut', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 's' and 'name'
```

**`assessor`** — One assessor
  params: `L`, `U`  ·  confidence: `ESTABLISHED`  ·  signature: `(L, U)`
```python
>>> module.run('assessor', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 'L' and 'U'
```

**`emanation`** — Third assessor of a zero pair
  params: `d1`, `d2`  ·  confidence: `ESTABLISHED`  ·  signature: `(d1, d2)`
```python
>>> module.run('emanation', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 'd1' and 'd2'
```

**`emanation_table`** — Emanation table
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('emanation_table', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`product_classes`** — All 144 products inside a kite
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('product_classes', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`classify`** — All closed zero-product chains
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('classify', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`named_lanyards`** — Named lanyards
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('named_lanyards', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`annihilator`** — Everything an element makes zero with
  params: `x`  ·  confidence: `ESTABLISHED`  ·  signature: `(x)`
```python
>>> module.run('annihilator', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 'x'
```

**`seinfeld`** — Zero-dividing planes and solids
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('seinfeld', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`mock_octonions`** — Mock Octonion lariat
  params: `s`, `strut`  ·  confidence: `ESTABLISHED`  ·  signature: `(s, strut='AF')`
```python
>>> module.run('mock_octonions', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`switching_yard`** — 16x16 switching yard
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('switching_yard', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`twist`** — Twist product
  params: `d1`, `d2`  ·  confidence: `ESTABLISHED`  ·  signature: `(d1, d2)`
```python
>>> module.run('twist', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 'd1' and 'd2'
```

**`brocade`** — All 42 assessors on one kite
  params: `s`  ·  confidence: `ESTABLISHED`  ·  signature: `(s)`
```python
>>> module.run('brocade', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 's'
```

**`goto_listing`** — GoTo listing
  params: `n`  ·  confidence: `ESTABLISHED`  ·  signature: `(n)`
```python
>>> module.run('goto_listing', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 'n'
```

**`psl27`** — The 168 relabellings
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('psl27', {})['result']
((0, 1, 2, 3, 4, 5, 6, 7), (0, 1, 2, 3, 5, 4, 7, 6), (0, 1, 2, 3, 6, 7, 4, 5), (0, 1, 2, 3, 7, 6, 5, 4), (0, 1, 3, 2, 4, 5, 7, 6), (0, 1, 3, 2, 5, 4, 6, 7), (0, 1, 3, 2,  ...
```

**`conjugacy_classes`** — Classes of PSL(2,7)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('conjugacy_classes', {})['result']
[{'order': 1, 'size': 1, 'representative': (0, 1, 2, 3, 4, 5, 6, 7), 'fixed_kites': [1, 2, 3, 4, 5, 6, 7]}, {'order': 2, 'size': 21, 'representative': (0, 1, 2, 3, 5, 4,  ...
```

**`probe_pair`** — Two elements in
  params: `x`, `y`  ·  confidence: `ESTABLISHED`  ·  signature: `(x, y)`
```python
>>> module.run('probe_pair', {...})['result']      # needs its arguments: <lambda>() missing 2 required positional arguments: 'x' and 'y'
```

**`probe_single`** — One element in
  params: `x`  ·  confidence: `ESTABLISHED`  ·  signature: `(x)`
```python
>>> module.run('probe_single', {...})['result']      # needs its arguments: <lambda>() missing 1 required positional argument: 'x'
```

**`node`** — One part and its neighbours in scale
  params: `address`  ·  confidence: `ESTABLISHED`  ·  signature: `(address)`
```python
>>> module.run('node', {...})['result']      # needs its arguments: node() missing 1 required positional argument: 'address'
```

### Shell commands

`table` · `skeleton` · `counts` · `zero_pairs` · `box_kite` · `sail` · `strut` · `assessor` · `emanation` · `emanation_table` · `product_classes` · `classify` · `named_lanyards` · `annihilator` · `seinfeld` · `mock_octonions` · `switching_yard` · `twist` · `brocade` · `goto_listing` · `psl27` · `conjugacy_classes` · `probe_pair` · `probe_single` · `node`


---

*Theory page: [`demarrais_boxkite.md`](../demarrais_boxkite.md).*
