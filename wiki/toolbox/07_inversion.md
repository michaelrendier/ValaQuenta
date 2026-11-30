# Inside-Out Inversion Engine  (I|O)

**Module:** `ValaQuenta.engines.operators.inversion`
**Import:** `from ValaQuenta.engines.operators.inversion.tools import InversionModule`
**Theory page:** [inversion.md](../inversion.md)

---

`inversion` · v0.2 · confidence floor **THEORETICAL**

The (I|O) inversion map J_N: (r, theta) -> (1/r, theta + pi/2). The 2-stroke engine of the SMNNIP framework: compression stroke (r -> 1/r) and expansion stroke (1/r -> r). Unifies Schwarzschild, Hawking, Dirac sea, and Ptolemy inversion as the same map at different recursion depths (a table of CLAIMS, untested as written). J_N has order 4 and no fixed point; the unit circle is invariant (a quarter turn per stroke), not fixed (ACA-006). Recursion attractor is phi. The sedenion is where the expansion stroke fails: top dead center, one-way ratchet.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`inversion_map`** — (I|O) Inversion Map J_N
  params: `r`, `theta_rad`  ·  confidence: `ESTABLISHED`  ·  signature: `(r, theta_rad)`
```python
>>> module.run('inversion_map', {...})['result']      # needs its arguments: InversionModule.formulary.<locals>.<lambda>() missing 2 required positional arguments: 'r' and 'theta_rad'
```

**`derive_horizon_rotation`** — Horizon rotation pi/2: ASSIGNED, not derived (RETRACTED derivation, ACA-006)
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('derive_horizon_rotation', {})['result']
{'pi_basel': 3.141587878949809, 'full_turn_derived': 6.283175757899618, 'n_division_algebras': 4, 'phi_derived': 1.5707939394749044, 'phi_assumed': 1.5707963267948966, 'r ...
```

**`involution_check`** — J_N applied twice: r closes, theta moves by pi (J_N has order 4: NOT an involution)
  params: `r`, `theta_rad`  ·  confidence: `ESTABLISHED`  ·  signature: `(r, theta_rad)`
```python
>>> module.run('involution_check', {...})['result']      # needs its arguments: InversionModule.formulary.<locals>.<lambda>() missing 2 required positional arguments: 'r' and 'theta_rad'
```

**`gradient_flow`** — Recursion r -> 1 + 1/r to the phi attractor (named a gradient flow; it is not one)
  params: `r0`, `max_steps`  ·  confidence: `ESTABLISHED`  ·  signature: `(r0, max_steps=1000)`
```python
>>> module.run('gradient_flow', {...})['result']      # needs its arguments: InversionModule.formulary.<locals>.<lambda>() missing 1 required positional argument: 'r0'
```

**`phi_crossing_step`** — H/4 = (pi/2) hbar_NN: an identity of the definition hbar_NN = H_NN/2pi (ACA-006)
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `()`
```python
>>> module.run('phi_crossing_step', {})['result']
{'H_NN_over_4': 0.025, 'pi_over_2_times_hbar': 0.024999999999999998, 'match': True, 'status': 'IDENTITY of the definition hbar_NN = H_NN/2pi (ACA-006): true for any H_NN; ...
```

**`d_star_gap`** — d* x ln(10) vs A_PI: gap = 0.000707, the rounding of d* (ACA-001)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('d_star_gap', {})['result']
{'d_star': 0.246, 'd_star_x_ln10': 0.5664359328765353, 'A_PI': 0.5671432904097838, 'gap': 0.000707357533248576, 'status': 'a rounding residue of d* = 0.246 (ACA-001), not ...
```

**`four_horizons`** — (I|O) read as four physical horizons: a table of CLAIMS (untested as written)
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `()`
```python
>>> module.run('four_horizons', {})['result']
[{'name': 'Schwarzschild horizon', 'mechanism': 'r < r_s: (t,r) coordinates exchange roles', 'coordinate_shift': '(t,r) -> (r,t)', 'preservation': 'Spacetime interval', ' ...
```

### Shell commands

`io` · `flow` · `phi_step` · `gap` · `observer` · `horizons`


---

*Theory page: [`inversion.md`](../inversion.md).*
