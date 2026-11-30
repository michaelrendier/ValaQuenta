# Inductive onset residual

**Module:** `ValaQuenta.engines.operators.inductive_onset_residual`
**Import:** `from ValaQuenta.engines.operators.inductive_onset_residual.tools import InductiveOnsetResidualModule`
**Theory page:** [inductive_onset_residual.md](../inductive_onset_residual.md)

---

`inductive_onset_residual` · v0.3 · confidence floor **OPEN**

The onset residual of the inductive geometric coupling Hamiltonian: W(1) by induction, the digits gained per step (d*), the d* the code runs with, the residual between them, the 0_RB hub weight, the couplings p^(-sigma), and a live census of where each d* value is written.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`summary`** — Inductive onset residual: summary
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('summary', {})['result']
{'title': 'Inductive onset residual', 'headline': 0.000707357533248576, 'derivation': ['Induction on x → e^(−x): Ω = 0.567143290410, 0.2463072015 digits per step.', 'That ...
```

**`induction`** — W(1) by induction: digits per step = d*
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(starts: tuple = (0.0, 0.3, 0.9, 1.7, 3.0), steps: int = 200) -> Dict[str, Any]`
```python
>>> module.run('induction', {})['result']
{'derivation': ['Iterate x → e^{-x} from 0.5 in 80-digit decimal arithmetic: the orbit converges to W(1).', 'W(1) by induction = 0.5671432904097838.', 'The derivative of  ...
```

**`running_value`** — The d* the code runs with
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('running_value', {})['result']
{'d_star_running': 0.246, 'd_star_boundary': 0.24630720147342253, 'running_minus_boundary': -0.00030720147342253035, 'source': 'ValaQuenta/engine/constants.py :: D_STAR', ...
```

**`onset_residual`** — Residual between the running d* and the induced d*
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('onset_residual', {})['result']
{'derivation': ['Ω = 0.567143290410; d* running = 0.246; d* by induction = 0.246307201473.', 'Δ = Ω − d*_running·ln 10 = 0.000707357533.', 'ln 10·(d*_induced − d*_running ...
```

**`hub_fiber`** — 0_RB fixed-point weight of a fiber
  params: `depth`  ·  confidence: `ESTABLISHED`  ·  signature: `(depth: float = 0.6) -> Dict[str, Any]`
```python
>>> module.run('hub_fiber', {})['result']
{'depth': 0.6, 'fixed_point_weight': 0.6400000000000001, 'weight_expected': 0.64, 'depth_at_weight': {'Omega': 0.6579184672816353, 'd_star_running': 0.8683317338436964, ' ...
```

**`couplings`** — Geometric couplings G_p(sigma) = p^(-sigma)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('couplings', {})['result']
{'table': {2: {'0': 1.0, '1/2': 0.7071067811865476, '1': 0.5, '2': 0.25}, 3: {'0': 1.0, '1/2': 0.5773502691896257, '1': 0.3333333333333333, '2': 0.1111111111111111}, 5: { ...
```

**`explicit_formula`** — Explicit formula against exact psi
  params: `x`, `n_zeros`  ·  confidence: `ESTABLISHED`  ·  signature: `(x: float = 10.5, n_zeros: int = 20) -> Dict[str, Any]`
```python
>>> module.run('explicit_formula', {})['result']
{'x': 10.5, 'zeros_used': 20, 'psi_formula': 7.584083311030508, 'psi_exact': 7.832014180505469, 'error': -0.24793086947496157, 'note': 'each γ>0 is counted with its conju ...
```

**`census`** — Where each d* value is written
  params: —  ·  confidence: `COMPUTATIONAL`  ·  signature: `(root: Optional[str] = None, exts: tuple = ('.py', '.c', '.h', '.sh')) -> Dict[str, Any]`
```python
>>> module.run('census', {})['result']
{'base': '/home/rendier/Projects/ThePlace', 'repos': {'AbrikosovTree': {'running 0.246(0)': 1, 'boundary 0.2463x': 0, 'rg estimate 0.2468x': 0}, 'Ainulindale': {'running  ...
```

**`symbols`** — Which symbol names which constant
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('symbols', {})['result']
{'values': {'d_star_boundary': 0.24630720147342253, 'lambert_w_fixed_point': 0.5671432904097838, 'inverse_137': 0.0072973525692838015}, 'author_2026_11_21': {'Omega_RZ':  ...
```

**`validate`** — Validation
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('validate', {})['result']
{'checks': {'omega_by_induction_equals_lambert_w1': True, 'omega_satisfies_w_exp_w_equals_1': True, 'ln_omega_equals_minus_omega': True, 'measured_rate_equals_omega_over_ ...
```

**`delta_vs_typed_d_star`** — The residual follows the typed d*
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(values: tuple = (0.2455, 0.246, 0.2461, 0.2463, 0.24631, 0.2465)) -> Dict[str, Any]`
```python
>>> module.run('delta_vs_typed_d_star', {})['result']
{'delta': {0.2455: 0.0018586500797456162, 0.246: 0.000707357533248576, 0.2461: 0.0004770990239491013, 0.2463: 1.658200535037402e-05, 0.24631: -6.443845579573448e-06, 0.24 ...
```

**`gap_vs_inverse_sqrt2`** — The near match to 1/(1000 sqrt 2)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(tolerance_factor: float = 1.01, grid: int = 20001) -> Dict[str, Any]`
```python
>>> module.run('gap_vs_inverse_sqrt2', {})['result']
{'delta': 0.000707357533248576, 'closed_form': 0.0007071067811865475, 'relative_gap': 0.00035461696691374556, 'absolute_gap': 2.50752062028463e-07, 'input_uncertainty': 0 ...
```

**`explicit_formula_convergence`** — Truncated explicit formula: error against zeros used
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(ns: tuple = (10, 20, 40, 60), n_x: int = 30) -> Dict[str, Any]`
```python
>>> module.run('explicit_formula_convergence', {})['result']
{'rows': [{'zeros': 10, 'rms': 0.6208093483791168, 'max': 1.7552643829176056}, {'zeros': 20, 'rms': 0.4979367468619079, 'max': 1.4686383402829115}, {'zeros': 40, 'rms': 0 ...
```

### Shell commands

`delta` · `rate` · `validate` · `census`


---

*Theory page: [`inductive_onset_residual.md`](../inductive_onset_residual.md).*
