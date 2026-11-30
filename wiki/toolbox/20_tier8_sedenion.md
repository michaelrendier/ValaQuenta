# Tier 8 — D-CS: Sedenion Self-Organisation Paper

**Module:** `ValaQuenta.engines.sedenion_algebra.tier8_sedenion`
**Import:** `from ValaQuenta.engines.sedenion_algebra.tier8_sedenion.tools import Tier8SedenionModule`
**Theory page:** [tier8_sedenion.md](../tier8_sedenion.md)

---

`tier8_sedenion` · v0.2 · confidence floor **THEORETICAL**

D-CS first paper: sedenion engine as zero-free-parameter prime-hash architecture. 5 engines: self-organisation (16 ops → d*/σ½/D*=1), gnarl validation, A_PI 6-family, Hermite timing wheel, orbit trap Hyperwebster address.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`full_sedenion`** — Tier 8 — all 5 D-CS engines
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('full_sedenion', {})['result']
{'tier': 8, 'theme': 'D-CS: THE SEDENION ENGINE — Zero-free-parameter prime hash architecture', 'sedenion_self_org': {'claim': '16 SMMIP operators self-organise to d*/σ½/ ...
```

**`sedenion_self_organisation`** — 16 operator names → d*/σ½/D*=1 via prime hash. Zero free parameters.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('sedenion_self_organisation', {})['result']
{'claim': '16 SMMIP operators self-organise to d*/σ½/D*=1 via prime hash. Zero free parameters.', 'operators': [{'e_k': 0, 'name': 'IDENTITY', 'hash': 8697, 'sigma': 8.7e ...
```

**`gnarl_validation`** — Gnarl = sedenion zero-divisor boundary. Mean g = A_PI.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('gnarl_validation', {})['result']
{'claim': 'Gnarl = zero-divisor boundary in 𝕊. Mean g = A_PI. Fractal at dim 14+d*.', 'g_statistics': {'N': 500, 'mean': 1.153725, 'std': 0.0504, 'min': 1.045139, 'max':  ...
```

**`omega_zs_6_family`** — A_PI = W(1) appears in 6 independent domains simultaneously.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('omega_zs_6_family', {})['result']
{'claim': 'A_PI = W(1) appears in 6 independent domains simultaneously. It is the σ=½ signature.', 'lambert_w': {'W_1': 0.5671432904, 'verified': True, 'self_ref': True,  ...
```

**`hermite_timing_wheel`** — H_n has n zeros = n BAO timing marks. Riemann zeros = BK levels.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('hermite_timing_wheel', {})['result']
{'claim': 'Hermite polynomials = BAO timing wheel. n zeros = n modes. Riemann zeros = BK level.', 'wheel_data': [{'n': 1, 'zeros': [0.0], 'n_zeros': 1, 'correct_count': T ...
```

**`orbit_trap_address`** — Mandelbrot orbit trap = Hyperwebster sedenion address. c=-3/4 ↔ σ=½.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('orbit_trap_address', {})['result']
{'claim': 'Orbit trap = Hyperwebster address. Mandelbrot boundary = gnarl. c=-¾ ↔ σ=½.', 'critical_strip': {'c_sigma_half': -0.75, 'boundary_count': 2, 'total_points': 50 ...
```

**`leech_divergence_inversion`** — Zero-divisors are divergence-inverted sources. φ_ZD = V₂₄ - V₁₆.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('leech_divergence_inversion', {})['result']
{'claim': 'Zero-divisors are divergence-inverted sources, not permanent sinks. φ_ZD = V_24 - V_16 = π¹²/12! - π⁸/8! is the phase gate at each ZD firing.', 'ball_volumes': ...
```

**`causality_lattice_packing`** — Causal/total = 23/4095. Golay d=8 = octonion dim = time.
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('causality_lattice_packing', {})['result']
{'claim': 'Lattice packing (Leech) = atemporal phase space. Causality = H_BK trajectory through 23/4095 of it. Golay d=8 = octonion dim = time. Turbulence = acausal excur ...
```

**`gnarl_exact`** — The gnarl function measured exactly (largest and smallest gain of a unit sedenion)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(n: int = 16, samples: int = 400, seed: int = 20260601) -> Dict[str, Any]`
```python
>>> module.run('gnarl_exact', {})['result']
{'n': 16, 'samples': 400, 'seed': 20260601, 'max_gain': {'mean': 1.3232892286557405, 'std': 0.05636717466818717, 'min': 1.1263749943715033, 'max': 1.4088260049216625}, 'm ...
```

**`claim_census`** — Each headline claim of the Tier 8 paper against an independent measurement
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> List[Dict[str, Any]]`
```python
>>> module.run('claim_census', {})['result']
[{'id': 'C1', 'claim': '16 operators self-organise to sigma = 1/2 by prime hash alone, zero free parameters', 'measured': {'sigma_mean': 1.175e-05, 'sigma_std': 5.14e-06, ...
```


---

*Theory page: [`tier8_sedenion.md`](../tier8_sedenion.md).*
