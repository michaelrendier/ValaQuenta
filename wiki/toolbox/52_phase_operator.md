# The Phase Operator: the offset and the gate of one object

**Module:** `ValaQuenta.modules.phase_operator`
**Import:** `from ValaQuenta.modules.phase_operator.tools import PhaseOperatorModule`
**Theory page:** [phase_operator.md](../phase_operator.md)

---

`phase_operator` · v0.1 · confidence floor **THEORETICAL**

G(phi) = exp(phi J), J^2 = -1: the offset phi (additive) and the gate e^(i phi) (multiplicative) are two coordinates on one object. The gate is the offset mod 2 pi (the winding is lost); powers of the gate and the gates a quarter turn apart are orthogonal; the unit n-ball volume read as an offset gives the disk the SIGN gate -1 and the 3-ball a cube root of unity, with the strata ratios V_2/V_1 = V_4/V_2 = pi/2 exactly; a triangle's offset is its angle sum; the n-ball volume at complex dimension has the scalar phase scaling function t ln(lambda), and on the critical line the offset -theta(t) - arctan(2t). In log-polar coordinates the gate, the arena change and the circle inversion are tier-0 maps, the gate being the arena change turned by the quarter turn. In the Cayley-Dickson tower the gate is an isometry in R, C, H, O and not in the sedenions: the defect is sin^2(phi)(L_u^T L_u - I), with the 4-dimensional annihilator of a zero divisor contracted by |cos phi|; the SIGN gate and the Hilbert-Schmidt product do not see it. Reading the volume as an angle is an assigned reading from the records.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`phase_operator`** — The Phase Operator: the record, nine labelled steps and every computed check
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `()`
```python
>>> module.run('phase_operator', {})['result']
{'claim': 'One object, two depictions: the offset (additive) and the gate (multiplicative) of G(phi) = exp(phi J). They are orthogonal where the algebra composes (R, C, H ...
```

**`offset_gate`** — Offset, gate, principal offset and integer winding; the gate keeps the offset mod 2 pi
  params: `phi`  ·  confidence: `ESTABLISHED`  ·  signature: `(phi=5.0)`
```python
>>> module.run('offset_gate', {})['result']
{'offset': 5.0, 'gate': [0.28366218546322625, -0.9589242746631385], 'modulus': 1.0, 'winding': 1, 'principal_offset': -1.2831853071795862, 'log_roundtrip_error': 2.220446 ...
```

**`unwrap_path`** — A sampled path recovered from its gates: exact while each step is below pi, aliased above
  params: `step`, `n`  ·  confidence: `ESTABLISHED`  ·  signature: `(step=0.5, n=400)`
```python
>>> module.run('unwrap_path', {})['result']
{'step': 0.5, 'samples': 400, 'max_error': 2.842170943040401e-14, 'aliased': False, 'label': 'ESTABLISHED:CALCULATED'}
```

**`gate_characters`** — The powers of the gate are orthogonal on the circle; cos and sin are orthogonal
  params: `nmax`, `samples`  ·  confidence: `ESTABLISHED`  ·  signature: `(nmax=5, samples=4000)`
```python
>>> module.run('gate_characters', {})['result']
{'max_error_vs_2pi_delta': 1.220715096321705e-15, 'integral_cos_sin': -3.8237908857078385e-18, 'label': 'ESTABLISHED:CALCULATED'}
```

**`ball_phase_table`** — Reading A: the unit n-ball volume as offset and its gate, for point, line, disk, balls and spheres
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `()`
```python
>>> module.run('ball_phase_table', {})['result']
{'rows': [{'n': 0, 'object': 'point', 'offset': 1.0, 'gate': [0.5403023058681398, 0.8414709848078965]}, {'n': 1, 'object': 'line (segment [-1, 1])', 'offset': 1.999999999 ...
```

**`step_ratios`** — The ratios between strata: V_2/V_1 = V_4/V_2 = pi/2, V_8/V_4 = pi^2/12, V_n/V_(n-2) = 2 pi / n
  params: `max_n`  ·  confidence: `ESTABLISHED`  ·  signature: `(max_n=24)`
```python
>>> module.run('step_ratios', {})['result']
{'ratios': [{'from': 0, 'to': 1, 'ratio': 1.9999999999999998}, {'from': 1, 'to': 2, 'ratio': 1.5707963267948968}, {'from': 2, 'to': 4, 'ratio': 1.5707963267948966}, {'fro ...
```

**`triangle_phase`** — Reading B: the angle sum of a triangle (flat pi, spherical pi + area; hyperbolic CITED)
  params: `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(seed=3)`
```python
>>> module.run('triangle_phase', {})['result']
{'euclid_angle_sum_minus_pi': 4.440892098500626e-16, 'euclid_gate': [-1.0, -3.216245299353273e-16], 'sphere_angle_sum': 3.437484195017599, 'sphere_pi_plus_area': 3.437484 ...
```

**`arena_lineage`** — Gate, arena change and circle inversion as tier-0 ASS maps in log-polar coordinates, with their relations
  params: `points`, `seed`, `phi`, `lam`, `radius`  ·  confidence: `THEORETICAL`  ·  signature: `(points=2000, seed=5, phi=0.7, lam=3.0, radius=0.7071067811865476)`
```python
>>> module.run('arena_lineage', {})['result']
{'points': 2000, 'gate_vs_plane': 1.887379141862766e-15, 'arena_vs_plane': 7.105434980893438e-15, 'inversion_vs_plane': 5.3302268750589315e-15, 'control_wrong_inversion_d ...
```

**`quarter_turn_lineage`** — In the log plane the gate is the arena change turned by the quarter turn J (J A J^-1 = G_(ln lambda), J^2 = -1)
  params: `lam`, `points`, `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(lam=2.5, points=1000, seed=7)`
```python
>>> module.run('quarter_turn_lineage', {})['result']
{'J_A_Jinv_equals_gate_of_ln_lambda': 0.0, 'J_squared_plus_identity': 0.0, 'label': 'ESTABLISHED:CALCULATED'}
```

**`phase_scaling`** — The scalar phase scaling function: V(lambda r)/V(r) at s = sigma + it has modulus lambda^sigma and phase t ln(lambda)
  params: `sigma`, `t`, `lam`, `r`  ·  confidence: `ESTABLISHED`  ·  signature: `(sigma=0.5, t=14.134725141734693, lam=2.5, r=3.0)`
```python
>>> module.run('phase_scaling', {})['result']
{'s': [0.5, 14.134725141734693], 'lambda': 2.5, 'modulus': 1.5811388300841898, 'modulus_lambda_sigma': 1.5811388300841898, 'phase': 0.385147030600929, 'phase_t_ln_lambda_ ...
```

**`critical_line_offset`** — The n-ball volume on the critical line: arg V_(1/2+it) = -theta(t) - arctan(2t)
  params: `t`  ·  confidence: `ESTABLISHED`  ·  signature: `(t=14.134725141734693)`
```python
>>> module.run('critical_line_offset', {})['result']
{'t': 14.134725141734693, 'modulus': 8113.08450349152, 'offset': 0.19323305135240768, 'minus_theta_minus_arctan_2t': 0.19323305135240768, 'difference': 3.944304526105059e ...
```

**`critical_line_zero_count`** — arg zeta(1/2 + it_n) = -theta(t_n) + (n+1) pi at the midpoints between zeros: the gate sees the zero count
  params: `n_max`  ·  confidence: `ESTABLISHED`  ·  signature: `(n_max=8)`
```python
>>> module.run('critical_line_zero_count', {})['result']
{'midpoints': 8, 'max_error': 1.5777218104420236e-30, 'first_zero': 14.134725141734695, 'label': 'ESTABLISHED:CALCULATED'}
```

**`tower_gate`** — The gate in the sedenions: orthogonality defect, singular values, the defect law, Hilbert-Schmidt product, group laws
  params: `kind`, `phi`, `psi`, `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(kind='zero_divisor', phi=0.7, psi=0.5, seed=5)`
```python
>>> module.run('tower_gate', {})['result']
{'direction': 'zero_divisor', 'phi': 0.7, 'orthogonality_defect': 0.41501642854987936, 'singular_values_min': 0.7648421872844884, 'singular_values_max': 1.189544630751566 ...
```

**`tower_scan`** — The three directions (e1, random, zero divisor) over several offsets: law error, defect, HS error
  params: `phis`  ·  confidence: `ESTABLISHED`  ·  signature: `(phis=(0.3, 0.7, 1.2, 2.0))`
```python
>>> module.run('tower_scan', {})['result']
{'e1': {'max_law_error': 2.220446049250313e-16, 'max_defect': 1.1102230246251565e-16, 'max_hs_error': 1.1102230246251565e-16, 'trace_LuT_Lu': 16.0, 'Lu_skew_error': 0.0,  ...
```

### Shell commands

`record` · `gate` · `balls` · `scaling` · `tower`


---

*Theory page: [`phase_operator.md`](../phase_operator.md).*
