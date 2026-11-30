# Pi Derivations (every route to π, labelled by what of the circle it already holds)

**Module:** `ValaQuenta.engines.foundations.pi_derivations`
**Import:** `from ValaQuenta.engines.foundations.pi_derivations.tools import PiDerivationsModule`
**Theory page:** [pi_derivations.md](../pi_derivations.md)

---

`pi_derivations` · v0.2 · confidence floor **ESTABLISHED**

Every route to π the project meets, each computed without reading math.pi: the emergent π (first zero of the cosine series), the orbit routes (x'' = -x, the Lagrangian conjugate point), polygons, series, products, Basel and the Euler product, integrals, AGM, Ramanujan/Chudnovsky/BBP, the Cauchy residue around a square, the Smith chart, the cardioid, the sedenion exponential, the ring eigenvalue, the Planck integral, even zeta values from exact Bernoulli numbers, balls built from slices, the Hopf fibre, the zero-divisor circle, ray sweeps in flat and Schwarzschild space, the inversion residue, the zero density (MEASURED), and the project's U(1) normalisation (an identity, not a derivation). Each route carries circle_in (what of the circle its inputs already contain) and kind (emergent, or constructed from a circle, polygon or ball).

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`verify`** — VERIFY: every route lands within its stated tolerance
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('verify', {})['result']
{'cos_zero: error ≤ 1e-13': True, 'oscillator_period: error ≤ 1e-06': True, 'archimedes: error ≤ 1e-09': True, 'gregory_leibniz: error ≤ 1e-05': True, 'machin: error ≤ 1e ...
```

**`all_routes`** — ALL ROUTES: value, error, circle_in
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('all_routes', {})['result']
[{'id': 'cos_zero', 'name': 'First zero of the cosine power series (π/2)', 'value': 3.141592653589794, 'error': 8.881784197001252e-16, 'circle_in': 'none', 'kind': 'emerg ...
```

**`derive`** — ONE ROUTE
  params: `name`  ·  confidence: `ESTABLISHED`  ·  signature: `(name='cos_zero')`
```python
>>> module.run('derive', {})['result']
{'id': 'cos_zero', 'name': 'First zero of the cosine power series (π/2)', 'value': 3.141592653589794, 'error': 8.881784197001252e-16, 'circle_in': 'none', 'kind': 'emerge ...
```

**`emergent`** — THE EMERGENT π: twice the first zero of the cosine power series
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('emergent', {})['result']
{'id': 'cos_zero', 'name': 'First zero of the cosine power series (π/2)', 'value': 3.141592653589794, 'error': 8.881784197001252e-16, 'circle_in': 'none', 'kind': 'emerge ...
```

**`circle_audit`** — CIRCLE AUDIT: routes grouped by what of the circle their inputs hold
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('circle_audit', {})['result']
{'none': ['cos_zero', 'gregory_leibniz', 'machin', 'madhava', 'wallis', 'gaussian_integral', 'stirling_ratio', 'gauss_legendre', 'ramanujan', 'chudnovsky', 'bbp', 'sedeni ...
```

### Shell commands

`pi_emergent` · `pi_all` · `pi_audit`


---

*Theory page: [`pi_derivations.md`](../pi_derivations.md).*
