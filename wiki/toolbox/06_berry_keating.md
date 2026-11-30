# H_NN  Berry-Keating Operator

**Module:** `ValaQuenta.engines.riemann_and_primes.berry_keating`
**Import:** `from ValaQuenta.engines.riemann_and_primes.berry_keating.tools import BerryKeatingModule`
**Theory page:** [berry_keating.md](../berry_keating.md)

---

`berry_keating` · v0.2 · confidence floor **OPEN**

H_NN candidate xp operator. d* gap workbench (gap=0.000707). T coordinate map scaffold. Open Problems 2 & 3.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`d_star_gap_report`** — d* gap workbench  [gap = 0.000707  OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('d_star_gap_report', {})['result']
{'d_star_spec': 0.246, 'd_star_taut': 0.24630720147342253, 'ln_10': 2.302585092994046, 'omega_zs': 0.5671432904097838, 'd_star_x_ln10': 0.5664359328765353, 'gap': 0.00070 ...
```

**`gap_candidates`** — Gap candidate expressions — sorted by proximity to Ω
  params: —  ·  confidence: `OPEN`  ·  signature: `(d_star: float = 0.246) -> List[Dict[str, Any]]`
```python
>>> module.run('gap_candidates', {})['result']
[{'expression': 'Omega/ln(10)', 'value': 0.24630720147342253, 'x_ln10': 0.5671432904097838, 'gap': 0.0, 'better': True}, {'expression': '1/ln(10^2)', 'value': 0.217147240 ...
```

**`h_nn_eigenvalues`** — H_NN eigenvalues — harmonic oscillator approximation
  params: `hbar_nn`, `n_max`  ·  confidence: `OPEN`  ·  signature: `(hbar_nn=0.1, n_max=10)`
```python
>>> module.run('h_nn_eigenvalues', {})['result']
{'hbar_nn': 0.1, 'eigenvalues': [0.05, 0.15000000000000002, 0.25, 0.35000000000000003, 0.45, 0.55, 0.65, 0.75, 0.8500000000000001, 0.9500000000000001, 1.05], 'spacings':  ...
```

**`xp_spectrum`** — Classical xp torus  x·p = d*·ħ_NN
  params: `hbar_nn`  ·  confidence: `OPEN`  ·  signature: `(hbar_nn=0.1)`
```python
>>> module.run('xp_spectrum', {})['result']
{'x_values': [0.1, 0.2571428571428571, 0.41428571428571426, 0.5714285714285715, 0.7285714285714285, 0.8857142857142857, 1.042857142857143, 1.2, 1.3571428571428572, 1.5142 ...
```

**`dilation_spectrum`** — xp (dilation) spectrum on a periodic log-box  [computed: spacing 2πħ/L]
  params: `box_length`  ·  confidence: `ESTABLISHED`  ·  signature: `(box_length=20.0)`
```python
>>> module.run('dilation_spectrum', {})['result']
{'box_length': 20.0, 'n': 400, 'hbar': 1.0, 'eigenvalues': [-62.83185307179586, -62.51769380643689, -62.20353454107791, -61.88937527571893, -61.57521601035995, -61.261056 ...
```

**`count_comparison`** — cutoff phase-space count vs Riemann-von Mangoldt smooth count vs the bundled zeros
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(energies=(50.0, 200.0, 1000.0, 3000.0)) -> Dict[str, Any]`
```python
>>> module.run('count_comparison', {})['result']
{'rows': [{'E': 50.0, 'cutoff': 9.547781789846384, 'smooth': 9.422914422060698, 'zeros': 10, 'cutoff_minus_smooth': 0.12486736778568641, 'zeros_minus_smooth': 0.577085577 ...
```

**`T_map`** — T coordinate map at single x  [Open Problem 3]
  params: `x`  ·  confidence: `OPEN`  ·  signature: `(x=1.0)`
```python
>>> module.run('T_map', {})['result']
{'x': 1.0, 'd_star': 0.246, 'ln_x': 0.0, 'phase': 0.0, 'T_re': 1.0, 'T_im': 0.0, 'T_mod': 1.0, 'T_arg': 0.0, 'note': 'Scaffold only — xp T coordinate open; T_transform (i ...
```

**`T_map_trajectory`** — T map curve  x ∈ [x_min, x_max]
  params: `x_min`, `x_max`  ·  confidence: `OPEN`  ·  signature: `(x_min=0.1, x_max=10.0)`
```python
>>> module.run('T_map_trajectory', {})['result']
{'trajectory': [{'x': 0.1, 'd_star': 0.246, 'ln_x': -2.3025850929940455, 'phase': -0.5664359328765352, 'T_re': 0.08438189087849014, 'T_im': -0.053662803614520395, 'T_mod' ...
```

### Shell commands

`bk_gap` · `T_map` · `H_nn`


---

*Theory page: [`berry_keating.md`](../berry_keating.md).*
