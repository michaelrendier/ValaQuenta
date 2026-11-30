# Derivation Chain — Tiers 1–5

**Module:** `ValaQuenta.engines.riemann_and_primes.derivation_chain`
**Import:** `from ValaQuenta.engines.riemann_and_primes.derivation_chain.tools import DerivationChainModule`
**Theory page:** [derivation_chain.md](../derivation_chain.md)

---

`derivation_chain` · v0.2 · confidence floor **OPEN**

The author's derivation chain, Tiers 1–5, as a chain of claims (DC-1 … DC-14) with computed checks. T1: Riemann=Fermat (R̂†=B̂, a CLAIM; ξ(s)=ξ(1−s) computed). T2: Yang-Mills, BK, Noether, NS, Langlands, BSD "drop-outs": retracted or NO-MACHINERY, each labelled. T3: H_RB assembly (a definition). T4: geometries, Geometric Observer (CLAIMS). T5: ln unit, d* tower → ln(10) [OPEN], ħ↔ln. Computed 2026-11-29: functional equations, rounding of d*, scale invariants, PARI ranks, explicit formula, Planck constants, look-elsewhere count.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`full_derivation_chain`** — Full chain T1→T5: the author's chain of claims, with the outcome of each tier (2026-11-29)
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('full_derivation_chain', {})['result']
{'chain': 'Alpha_F + A_PI → d* → Riemann=Fermat → dropouts → H_RB → Geometries → Observer → ln', 'claims': {'DC-1': {'claim': 'R̂_p† = B̂_p is the functional equation sta ...
```

**`riemann_equals_fermat`** — T1 — Riemann = Fermat: R̂†=B̂, both Euler products
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('riemann_equals_fermat', {})['result']
{'retracted': 'ACA-008: see the module header; computed in functional_equation_census()', 'tier': 1, 'claim': 'Riemann = Fermat. R̂†=B̂. Both are Euler products from oppo ...
```

**`yang_mills_dropout`** — T2 — "Yang-Mills gap" δ = A_PI − d*·ln10: RETRACTED (ACA-008), the rounding of d*
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('yang_mills_dropout', {})['result']
{'retracted': 'ACA-001 family: the gap is the rounding of d* = 0.246; see d_star_rounding()', 'tier': 2, 'drops_out': 'onset residual δ = A_PI − d*·ln10 = 0.000707', 'mec ...
```

**`berry_keating_dropout`** — T2 — Berry-Keating "unique H=xp": RETRACTED (ACA-008), any f(xp) is scale invariant
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('berry_keating_dropout', {})['result']
{'retracted': 'ACA-008/ACA-007: xp is not unique under scale invariance; the ladder is not the xp spectrum', 'tier': 2, 'drops_out': 'H = xp (Berry-Keating Hamiltonian)', ...
```

**`noether_dropout`** — T2 — Noether balance: RETRACTED (ACA-008), zero by the definition of J_G
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('noether_dropout', {})['result']
{'retracted': 'ACA-008: balance zero by definition of J_G; no extremum at sigma = 1/2', 'tier': 2, 'drops_out': 'J_R + J_G + J_B = 0 (Noether current conservation)', 'mec ...
```

**`navier_stokes_dropout`** — T2 — NS: H_RB|_{Im=0}, missing i causes apparent singularity
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('navier_stokes_dropout', {})['result']
{'retracted': 'ACA-008: |psi| = 1 everywhere; claims DC-5, DC-6 have no machinery', 'tier': 2, 'drops_out': 'Navier-Stokes = H_RB|_{Im=0} (Yang-Mills minus i)', 'mechanis ...
```

**`langlands_dropout`** — T2 — Langlands: J^μ at σ=1 = sedenion decomposition
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('langlands_dropout', {})['result']
{'retracted': 'ACA-008: literal verified flag; claim DC-7 has no machinery', 'tier': 2, 'drops_out': 'Langlands programme = J^μ at σ=1 over sedenion strata', 'mechanism': ...
```

**`bsd_dropout`** — T2 — BSD: rank(E) = Blue eigenspace dim at s=1
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('bsd_dropout', {})['result']
{'retracted': 'ACA-008: one typed rank is wrong; blue energies do not take the curve', 'tier': 2, 'drops_out': 'BSD conjecture = rank(E) = ord_{s=1} L(E,s)', 'mechanism': ...
```

**`h_rb_emergence`** — T3 — H_RB emergence: what remains after all drop-outs
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('h_rb_emergence', {})['result']
{'retracted': 'ACA-008: literal not_postulated flag; R_vals are 1 by construction', 'tier': 3, 'emergence': 'H_RB = Σ_p p^{-σ}[R̂_p ⊗ ∂̂_{∂M} + ∂̂†_{∂M} ⊗ B̂_p]', 'not_po ...
```

**`geometry_definition`** — T4 — σ=½ is the equatorial node, not a convention
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('geometry_definition', {})['result']
{'retracted': 'ACA-008: equidistance computed; the equator/Chladni reading is claim DC-9', 'tier': 4, 'claim': 'σ=½ is not a convention. It is the equatorial node in the  ...
```

**`geometric_observer`** — T4 — Geometric Observer (CLAIM DC-10, DC-11); "spec = {γ_n}" RETRACTED (ACA-008)
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('geometric_observer', {})['result']
{'retracted': 'ACA-008: the spectrum is the input list; claims DC-10, DC-11', 'tier': 4, 'claim': '∂̂_{∂M} IS a Hamiltonian — the Geometric Observer.', 'discovery': '"The ...
```

**`ln_natural_unit`** — T5 — ln = Hubble constant of ℕ = BK time coordinate
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('ln_natural_unit', {})['result']
{'retracted': 'ACA-008: decade = ln 10 time units; BAO line from ACA-001', 'tier': 5, 'claim': 'ln(x) is the natural unit — Hubble constant of ℕ = BK time coordinate', 'b ...
```

**`d_star_tower_ln10`** — T5 — d* tower → ln(10)  [OPEN — highest priority]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('d_star_tower_ln10', {})['result']
{'retracted': 'ACA-008: closest hypothesis was misreported; gap signal retracted; see tower_weight_null()', 'tier': 5, 'claim': 'd*_ℝ + d*_ℂ + d*_ℍ + d*_𝕆 = ln(10)  [OPEN ...
```

**`planck_ln_connection`** — T5 — ħ ↔ ln: quantum of action vs quantum of information
  params: —  ·  confidence: `CONJECTURE`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('planck_ln_connection', {})['result']
{'retracted': 'ACA-008: ratio is ln2 by construction; hbar/d* mixes units', 'tier': 5, 'claim': 'ħ (quantum of action) ↔ ln (quantum of information)', 'landauer': {'princ ...
```

**`functional_equation_census`** — Functional equations: ξ(s) = ξ(1−s), conjugate symmetry, PARI centres  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('functional_equation_census', {})['result']
{'xi_residual': 9.013741080844683e-20, 'conjugate_symmetry': 0.0, 'truncated_euler_at_gamma1': 0.10257914068661238, 'zeta_abs_at_gamma1': 1.1241835020461372e-07, 'pari':  ...
```

**`d_star_rounding`** — The "gap" is the rounding of d*  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('d_star_rounding', {})['result']
{'rows': [{'d_star': 0.246, 'gap': 0.000707357533248576}, {'d_star': 0.2461, 'gap': 0.0004770990239491013}, {'d_star': 0.24631, 'gap': -6.443845579573448e-06}, {'d_star': ...
```

**`scale_invariant_candidates`** — Scale-invariant functions of (x, p)  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(trials: int = 25) -> Dict[str, Any]`
```python
>>> module.run('scale_invariant_candidates', {})['result']
{'invariant': {'xp': True, '(xp)^2': True, 'sin(xp)': True, 'ln(xp)': True, 'xp + 1/(xp)': True, 'x^2': False, 'p^2': False, 'x + p': False, 'x/p': False}, 'n_invariant': ...
```

**`noether_by_construction`** — Noether balance by construction, σ scan unrounded  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(seed: int = 5) -> Dict[str, Any]`
```python
>>> module.run('noether_by_construction', {})['result']
{'max_balance_random': 0.0, 'scan': [{'sigma': 0.2, 'J_R': 6.4598816445595, 'J_B': 355298.930255007, 'ratio': 1.8181539809092812e-05}, {'sigma': 0.3, 'J_R': 5.25196907229 ...
```

**`phase_wave_has_no_node`** — The "standing wave" has no node  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('phase_wave_has_no_node', {})['result']
{'min_modulus_phase_wave': 0.9999999999999999, 'max_modulus_phase_wave': 1.0, 'min_modulus_real_standing_wave': 1.7879550761452554e-18, 'galaxy_round_trip_yr': 100000.0,  ...
```

**`bsd_curve_table`** — Ranks of four curves from PARI  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('bsd_curve_table', {})['result']
{'rows': [{'curve': 'y²=x³−x', 'conductor': 32, 'rank_lower': 0, 'rank_upper': 0, 'analytic_rank': 0, 'leading_coefficient': 0.6555143885730299, 'typed_rank': 0, 'typed_r ...
```

**`explicit_formula_check`** — Explicit formula for ψ(x) with the bundled zeros  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(xs=(50.5, 100.5, 300.5), n_zeros: int = 3066) -> Dict[str, Any]`
```python
>>> module.run('explicit_formula_check', {})['result']
{'rows': [{'x': 50.5, 'psi': 49.48538079241837, 'explicit': 49.48477245320684, 'difference': 0.0006083392115314723}, {'x': 100.5, 'psi': 94.0453112293574, 'explicit': 94. ...
```

**`decade_in_hubble_times`** — A decade in BK time units  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('decade_in_hubble_times', {})['result']
{'time_for_factor_10': 2.302585092994046, 'equals_one_hubble_time': False, 'd_ln_x_dt': 1.0}
```

**`tower_weight_null`** — d* tower: look-elsewhere count  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(n_random: int = 20000, seed: int = 3) -> Dict[str, Any]`
```python
>>> module.run('tower_weight_null', {})['result']
{'values': {'d': 3.69, 'd²': 20.91, '√d': 1.7816896090313443, 'ln(d+1)': 1.3772118019136002, 'log₂(d+1)': 1.9868966368745042, 'log₂ d': 1.476, 'ln d': 1.0230852385064793, ...
```

**`planck_checks`** — Planck energy, temperature, Landauer ratio  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('planck_checks', {})['result']
{'E_planck_J': 1956081636.698373, 'T_planck_K': 1.4167841621573426e+32, 'E_planck_typed_constants_J': 1956081636.0991087, 'relative_difference_typed_vs_scipy': 3.06359597 ...
```

**`observer_spectrum`** — "Spectrum of H_obs" is the list given  [computed]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(zeros=None) -> List[Dict[str, Any]]`
```python
>>> module.run('observer_spectrum', {})['result']
[{'n': 1, 'E_obs': 14.134725}, {'n': 2, 'E_obs': 21.02204}, {'n': 3, 'E_obs': 25.010858}, {'n': 4, 'E_obs': 30.424876}, {'n': 5, 'E_obs': 32.935062}, {'n': 6, 'E_obs': 37 ...
```


---

*Theory page: [`derivation_chain.md`](../derivation_chain.md).*
