# Universal Native Space: the arena

**Module:** `ValaQuenta.modules.uns`
**Import:** `from ValaQuenta.modules.uns.tools import UnsModule`
**Theory page:** [uns.md](../uns.md)

---

`uns` · v0.1 · confidence floor **ESTABLISHED**

A point of the arena is a depth u = log_base(rho/unit) and two angles (polar from +z, azimuth). The maps to and from Cartesian coordinates are exact; the n-dimensional form (a distance and n-1 angles) agrees with it at n = 3. A flat curve is placed on the equatorial plane (theta = pi/2, phi = arg z) and is not lifted into a third axis. The base and the unit are parameters: changing them multiplies the depth by a constant and moves no angle (tested, not assumed). The ten curves of the author's graph (eight functions and y = 0, y = 1) are placed this way and their crossings are given with native coordinates. The engine does not classify equations and does not decide what an equation means.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`roundtrip_error`** — Cartesian to native and back: the largest errors, including the centre, the poles and the axes
  params: `n_points`, `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(n_points=2000, seed=1)`
```python
>>> module.run('roundtrip_error', {})['result']
{'cartesian_relative': 2.7693185349075345e-15, 'u': 8.881784197001252e-16, 'theta': 3.551979131828642e-13, 'phi': 1.1102230246251565e-16, 'points': 2007}
```

**`hyperspherical_roundtrip`** — The n-dimensional construction (a distance and n-1 angles): round-trip error for n = 2 .. max_n
  params: `max_n`, `n_points`, `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(max_n=8, n_points=500, seed=2)`
```python
>>> module.run('hyperspherical_roundtrip', {})['result']
{2: 3.319133972826893e-16, 3: 1.4549298328889715e-15, 4: 3.4244554246879563e-15, 5: 8.597368801101669e-16, 6: 9.362598350965368e-16, 7: 1.0024120426268529e-15, 8: 1.72019 ...
```

**`flat_curves`** — The ten curves of the author's graph as flat curves on the equatorial plane of the arena
  params: `base`, `unit`, `n`  ·  confidence: `ESTABLISHED`  ·  signature: `(base=10.0, unit=1.0, n=2400)`
```python
>>> module.run('flat_curves', {})['result']
{'e^x': {'segments': 1, 'points': 1440, 'equatorial': True}, 'ln x': {'segments': 1, 'points': 1587, 'equatorial': True}, 'x^2': {'segments': 1, 'points': 1685, 'equatori ...
```

**`crossings`** — Every crossing and tangent touch of two curves inside the window, with native coordinates
  params: `base`, `unit`  ·  confidence: `ESTABLISHED`  ·  signature: `(base=10.0, unit=1.0)`
```python
>>> module.run('crossings', {})['result']
[{'a': 'sin x', 'b': '1/x', 'x': -2.772604708265991, 'y': -0.36067168068303845, 'residual': 1.6653345369377348e-16, 'u': 0.44653174860086553, 'theta': 1.5707963267948966, ...
```

**`base_invariance`** — Change the base and the unit: the angles and the placement do not move, the depth scales by ln(10)/ln(base)
  params: `n`  ·  confidence: `ESTABLISHED`  ·  signature: `(n=600)`
```python
>>> module.run('base_invariance', {})['result']
{'bases': [10.0, 2.718281828459045, 2.0, 3.141592653589793, 1.618033988749895], 'largest_difference': {'theta': 0.0, 'phi': 0.0, 'xy': 0.0, 'u_scale': 3.552713678800501e- ...
```

**`shells`** — The radial shells at integer depths
  params: `base`, `unit`, `u_min`, `u_max`  ·  confidence: `ESTABLISHED`  ·  signature: `(base=10.0, unit=1.0, u_min=-3, u_max=1)`
```python
>>> module.run('shells', {})['result']
[{'u': -3.0, 'rho': 0.001}, {'u': -2.0, 'rho': 0.01}, {'u': -1.0, 'rho': 0.1}, {'u': 0.0, 'rho': 1.0}, {'u': 1.0, 'rho': 10.0}]
```

### Shell commands

`roundtrip` · `crossings` · `invariance`


---

*Theory page: [`uns.md`](../uns.md).*
