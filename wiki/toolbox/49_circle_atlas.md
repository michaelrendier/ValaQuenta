# The Circle Atlas (H_hat_RB and the Complete Shape of Mathematics)

**Module:** `ValaQuenta.engines.foundations.circle_atlas`
**Import:** `from ValaQuenta.engines.foundations.circle_atlas.tools import CircleAtlasModule`
**Theory page:** [circle_atlas.md](../circle_atlas.md)

---

`circle_atlas` · v0.2 · confidence floor **THEORETICAL**

A map of every way the project's mathematics meets a circle. Each viewport (waveform, Hamiltonian, Lagrangian, Berry-Keating, cardioid, epicycles, Smith chart, Apollonian gasket, inversion, Hopf fibre, roots of unity, the sedenion's 15 circles and zero-divisor circles, ADD:SCALE:SIGN, prime wheels, ring, BAO ring, polygons, the normalising retraction, winding, sphere and hypersphere, recursive field axes, the native units ln 10 and π, the box-kite spectrum) is run as TO (the transformation that enters fixed-point space and whether the result closes on the circle) and FROM (the transformation out, with the fibre of choices it needs). Each carries its pi route (module pi_derivations). A census counts circle-bearing tokens over the repositories and an import probe records which modules do not load.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`verify`** — VERIFY: every viewport closes (or fails as recorded)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('verify', {})['result']
{'waveform: TO closes': True, 'waveform: FROM ok or marked STATED': True, 'waveform: a FROM that says ok was computed (checked)': True, 'hamiltonian: TO closes': True, 'h ...
```

**`atlas`** — ATLAS: every viewport, TO and FROM
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('atlas', {})['result']
[{'id': 'waveform', 'name': 'Waveform (sinusoid)', 'source': 'ValaQuenta/engines/statistics_and_signal/sonification; angular_rank', 'tier': 'ESTABLISHED', 'to': {'ok': True, 'residual': 7.3607 ...
```

**`entry`** — ONE VIEWPORT
  params: `name`  ·  confidence: `ESTABLISHED`  ·  signature: `(name='waveform')`
```python
>>> module.run('entry', {})['result']
{'id': 'waveform', 'name': 'Waveform (sinusoid)', 'source': 'ValaQuenta/engines/statistics_and_signal/sonification; angular_rank', 'tier': 'ESTABLISHED', 'to': {'ok': True, 'residual': 7.36077 ...
```

**`signposts`** — SIGN-POSTS: the road in, the road out, the pi route
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('signposts', {})['result']
[{'id': 'waveform', 'enters': 'YES: add the Hilbert partner x → x + iH[x] (a quarter-turn copy of the same wave)', 'exits': 'YES: projection angle ψ (a phase) and amplitu ...
```

**`gaps`** — GAPS: what is not yet mapped
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('gaps', {})['result']
{'no_pi_route': ['apollonian', 'bao_ring', 'retraction'], 'to_fails_raw': ['berry_keating'], 'from_stated_not_computed': ['berry_keating', 'photon_sphere'], 'no_pi_route_ ...
```

**`sign_carriers`** — SIGN: which sedenion axes carry it
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sign_carriers', {})['result']
{'carriers': [8, 9, 10, 11, 12, 13, 14, 15], 'failing_counts': {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 0, 9: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0}}
```

**`ball_table`** — N-BALL: volume, surface area, peak dimension
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('ball_table', {})['result']
{'rows': [{'n': 1, 'V': 2.0000000000000004, 'S_{n-1}': 2.0000000000000004, 'ball/cube': 1.0000000000000002}, {'n': 2, 'V': 3.141592653589794, 'S_{n-1}': 6.283185307179588 ...
```

**`kite_spectrum`** — BOX-KITE SPECTRUM: emit and interpret
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('kite_spectrum', {})['result']
{'zd_diagonals': 84, 'kites': 7, 'kite_sizes': [12, 12, 12, 12, 12, 12, 12], 'skew_residual_LT_plus_L': 0.0, 'zd_line_signatures': [{'count': 84, 'lines': {0.0: 4, 1.4142 ...
```

**`anchored_readings`** — BOX-KITE FROM AN ANCHOR (the string)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('anchored_readings', {})['result']
{'anchors': 84, 'classes_from_an_anchor_vs_1_bare': [7], 'class_sizes': [(2, 2, 4, 4, 8, 32, 32)], 'same_for_every_anchor': True, 'classes_inside_anchor_kite': [(2, 2, 4, ...
```

**`real_component_effect`** — THE 15 AXES ON THE REAL COMPONENT
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('real_component_effect', {})['result']
{'rows': [{'axis': 1, 'real_part_law_residual': 0.0, 'L_squared_plus_1': 0.0, 'planes': [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15)]}, {'axis':  ...
```

**`census`** — CENSUS: circle-bearing tokens over the repositories
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('census', {})['result']
{'GenerationalLineage': {'files': 102, 'lines': 18526, 'files_with_hits': 52, 'tokens': {'pi': 200, 'trig': 80, 'phase': 113, 'circle': 328, 'wave': 300}, 'top': [('Gener ...
```

**`import_probe`** — IMPORT PROBE: which modules load
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('import_probe', {})['result']
{'ok': ['ValaQuenta.engines.foundations.add_scale_sign', 'ValaQuenta.engines.number_theory_and_crypto.addition_matrix', 'ValaQuenta.engines.riemann_and_primes.aizawa_attractor', 'ValaQuenta.engines.sedenion_algebra.angular_rank', 'ValaQuenta.m ...
```

### Shell commands

`atlas_run` · `atlas_signposts` · `atlas_gaps` · `atlas_census` · `atlas_ball_table` · `atlas_kite_spectrum`


---

*Theory page: [`circle_atlas.md`](../circle_atlas.md).*
