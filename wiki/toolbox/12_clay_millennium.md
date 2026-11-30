# Clay Millennium Problems — Σ_RB derivations

**Module:** `ValaQuenta.engines.riemann_and_primes.clay_millennium`
**Import:** `from ValaQuenta.engines.riemann_and_primes.clay_millennium.tools import ClayMillenniumModule`
**Theory page:** [clay_millennium.md](../clay_millennium.md)

---

`clay_millennium` · v0.2 · confidence floor **OPEN**

All 7 Clay Millennium Problems derived from Σ_RB. RH engine: two independent proofs (Stone / Wiles conjugate), Noether balance scan, spectral decomposition + onset residual. Poincaré (SOLVED) and FLT (Wiles 1995) validate the framework. 6 open problems: RH, Yang-Mills, NS, P/NP, Hodge, BSD.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`clay_summary`** — All 7 Clay Millennium Problems — Σ_RB summary
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('clay_summary', {})['result']
{'total': 7, 'open': 6, 'solved': 1, 'problems': [{'number': 1, 'name': 'Riemann Hypothesis', 'status': 'OPEN', 'confidence': 'OPEN', 'sigma': 'varies', 'h_rb_key': 'The  ...
```

**`riemann_hypothesis`** — RH — the statement, the label of each step, what the code computes  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('riemann_hypothesis', {})['result']
{'problem': 'Riemann Hypothesis', 'clay_number': 1, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'All non-trivial zeros of zeta(s) have Re(s) = 1/2.', 'what_it_i ...
```

**`rh_proof_stone`** — [RETRACTED, ACA-012] RH Proof I — Stone's theorem on self-adjoint Σ_RB
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('rh_proof_stone', {})['result']
{'proof': "I — Stone's theorem", 'template': 'Poincaré (SOLVED): trivial Σ_RB → S³. RH: self-adjoint Σ_RB → Re(s)=½.', 'hilbert_space': 'L²(ℝ₊, dx/x)  — Mellin transform  ...
```

**`rh_proof_wiles_conjugate`** — [RETRACTED, ACA-012] RH Proof II — conjugate via Wiles; Frey curve impossible
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('rh_proof_wiles_conjugate', {})['result']
{'proof': 'II — Wiles Modularity Theorem (conjugate)', 'two_solved_certs': ['Poincaré (Perelman 2003): Σ_RB geometry validated.', 'FLT (Wiles 1995): R̂†=B̂ exactness cert ...
```

**`rh_noether_balance_scan`** — [RETRACTED as a derivation, ACA-012] RH Numerical — σ=½ from the Noether balance (definitional)
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('rh_noether_balance_scan', {})['result']
{'test_A_method': 'G_p(σ)/G_p(1−σ) = p^{1−2σ}; ratio = 1 iff σ=½', 'scan_A': [{'sigma': 0.1, 'ratio_G_fwd/G_bwd': 1.741101, 'distance_from_unity': 0.741101}, {'sigma': 0. ...
```

**`rh_spectral_decomposition`** — RH Spectral — explicit formula, onset residual
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('rh_spectral_decomposition', {})['result']
{'explicit_formula': 'ψ(x) = x − Σ_ρ x^ρ/ρ − ln(2π) − ½ln(1−x⁻²)', 'x_value': 10.0, 'psi_ground_state': 10.0, 'psi_spectral_sum': 0.131085, 'psi_correction': 1.837877, 'p ...
```

**`rh_pi_factor_symmetry`** — Pi centres the functional equation: |Xi(s)-Xi(1-s)| with and without pi^(-s/2)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(points: tuple = ((0.3, 7.1), (0.8, 2.5), (0.25, 14.0), (0.62, 0.4))) -> Dict[str, Any]`
```python
>>> module.run('rh_pi_factor_symmetry', {})['result']
{'rows': [{'s': (0.3, 7.1), 'with_pi': 2.5037089277034066e-33, 'without_pi': 0.012434473703341917, 'theta_deg': 54.0}, {'s': (0.8, 2.5), 'with_pi': 3.0814879110195774e-32 ...
```

**`rh_zero_phase`** — Hardy phase at the zeros: theta(gamma_n)/pi - (n-1) about -1/2
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(n_zeros: int = 30) -> Dict[str, Any]`
```python
>>> module.run('rh_zero_phase', {})['result']
{'rows': [{'n': 1, 'gamma': 14.134725141734695, 'theta_over_pi': -0.5502528294686911, 'offset': -0.5502528294686911}, {'n': 2, 'gamma': 21.022039638771556, 'theta_over_pi ...
```

**`rh_gram_points`** — Gram points and the failures of Gram law
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(t_max: float = 300.0) -> Dict[str, Any]`
```python
>>> module.run('rh_gram_points', {})['result']
{'n_points': 137, 'failures': [{'n': 126, 'g': 282.4547208234622, 'Z': -0.027629498857141634}, {'n': 134, 'g': 295.58390697422817, 'Z': -0.016900390903382304}], 'first_fa ...
```

**`rh_flow_sign`** — Flow of xi prime over xi: parity under sigma -> 1-sigma and u(sigma-1/2) > 0 on a grid
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `(sigmas: tuple = (0.1, 0.2, 0.3, 0.4, 0.45), t_max: float = 30.0, dt: float = 0.5) -> Dict[str, Any]`
```python
>>> module.run('rh_flow_sign', {})['result']
{'parity_residual': 1.7763568394002505e-14, 'grid_points': 600, 'violations': 0, 'min_u_over_sigma_minus_half': 0.04625383190290877, 'label': 'OURS-CALCULATED (a picture  ...
```

**`rh_hadamard_heartbeat`** — Zero circles: sum 1/rho against 1 + gamma_E/2 - ln(4 pi)/2
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(n_zeros: int = 100) -> Dict[str, Any]`
```python
>>> module.run('rh_hadamard_heartbeat', {})['result']
{'n_zeros': 100, 'partial_sum': 0.019984852403923805, 'tail_estimate': 0.0031142547422975957, 'closed_form': 0.02309570896612101, 'difference': 3.3981801003911405e-06, 'f ...
```

**`rh_cayley_equator`** — Critical line = unit circle under w = (s-1)/s
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(n_zeros: int = 50) -> Dict[str, Any]`
```python
>>> module.run('rh_cayley_equator', {})['result']
{'max_abs_w_minus_1_on_zeros': 2.220446049250313e-16, 'abs_w_sigma_0p4': 1.0004999988941636, 'abs_w_sigma_0p6': 0.9995002509797938, 'label': 'ESTABLISHED (Cayley map); a  ...
```

**`rh_ledger`** — RiemannHypothesisProof executable ledger (14 identities)
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('rh_ledger', {})['result']
{'status': 'ran', 'source': 'RiemannHypothesisProof/rhp/ledger.py', 'rows': [{'name': 'Ω_ζΣ: four independent routes agree (closed form, contraction, Newton, bisection on ...
```

**`riemann_hypothesis_before_2026_11_29`** — [RETRACTED, ACA-012] the earlier RH master function (two proofs)
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('riemann_hypothesis_before_2026_11_29', {})['result']
{'problem': 'Riemann Hypothesis', 'clay_number': 1, 'prize': '$1,000,000', 'status': 'OPEN — two independent proofs, numerical verification', 'statement': 'All non-trivia ...
```

**`yang_mills_mass_gap`** — Yang-Mills existence and mass gap — the statement, the label of each step, the computed gauge theory  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('yang_mills_mass_gap', {})['result']
{'problem': 'Yang-Mills Existence and Mass Gap', 'clay_number': 2, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'For any compact simple gauge group G, a non-triv ...
```

**`ym_instanton`** — BPST instanton: F from A = closed form, self-dual, action 8 pi^2, charge 1
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(rho: float = 1.0) -> Dict[str, Any]`
```python
>>> module.run('ym_instanton', {})['result']
{'field_strength_residual': 5.915046230597909e-11, 'self_duality_residual': 0.0, 'action': 78.95683520871486, 'eight_pi_squared': 78.95683520871486, 'charge': 1.0, 'F_squ ...
```

**`ym_running_coupling`** — One-loop running coupling, b0 = 11N/(48 pi^2), Lambda invariant
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(N: int = 3, g2_ref: float = 1.0, mu_ref: float = 1.0) -> Dict[str, Any]`
```python
>>> module.run('ym_running_coupling', {})['result']
{'N': 3, 'b0': 0.06965831375410722, 'Lambda': 0.0007632735210301798, 'flow': [(1.0, 1.0), (2.0, 0.9119370417480146), (5.0, 0.8168456696131893), (10.0, 0.7571235542297021) ...
```

**`ym_u1_2d`** — 2D U(1) Wilson loops: exact (I1/I0)^(RT) against Monte Carlo
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(beta: float = 1.5, L: int = 8, sweeps: int = 3000, therm: int = 300, seed: int = 2) -> Dict[str, Any]`
```python
>>> module.run('ym_u1_2d', {})['result']
{'beta': 1.5, 'plaquette_exact': 0.5961332388312907, 'string_tension_exact': 0.5172910818154438, 'loops': {(1, 1): {'exact': 0.5961332388312907, 'measured': 0.59453878422 ...
```

**`ym_su2_lattice`** — SU(2) lattice Metropolis: plaquette, Wilson loops, Creutz ratio (d = 2 exact check, d = 4)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(beta: float = 1.0, L: int = 4, sweeps: int = 40, therm: int = 20, seed: int = 5, step: float = 0.6, d: int = 4, rmax: int = 2) -> Dict[str, Any]`
```python
>>> module.run('ym_su2_lattice', {})['result']
{'beta': 1.0, 'L': 4, 'd': 4, 'plaquette': (0.2458470578550802, 0.004357826395600894), 'loops': {(1, 1): (0.2458470578550802, 0.004357826395600894), (1, 2): (0.0651892374 ...
```

**`ym_strong_coupling`** — Leading strong-coupling SU(2): plaquette beta/4, string tension -ln(beta/4)
  params: `beta`  ·  confidence: `ESTABLISHED`  ·  signature: `(beta: float) -> Dict[str, Any]`
```python
>>> module.run('ym_strong_coupling', {...})['result']      # needs its arguments: ym_strong_coupling() missing 1 required positional argument: 'beta'
```

**`yang_mills_mass_gap_before_2026_11_29`** — [RETRACTED, ACA-013] the earlier derivation of a gap from G_p(1) = 1/p
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('yang_mills_mass_gap_before_2026_11_29', {})['result']
{'problem': 'Yang-Mills Existence and Mass Gap', 'clay_number': 2, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'Yang-Mills theory exists on ℝ⁴ with mass gap Δ > ...
```

**`navier_stokes`** — Navier-Stokes existence and smoothness — the statement, the label of each step, the fluid computations  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('navier_stokes', {})['result']
{'problem': 'Navier-Stokes Existence and Smoothness', 'clay_number': 3, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'For smooth, divergence-free initial data on ...
```

**`ns_taylor_green_2d`** — 2D Taylor-Green vortex: an exact solution; residual of the equations and the energy decay rate 4 nu
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(nu: float = 0.1, t: float = 0.7) -> Dict[str, Any]`
```python
>>> module.run('ns_taylor_green_2d', {})['result']
{'residual': 5.172174133427632e-09, 'divergence': 1.5265566588595902e-12, 'energy_decay_rate_measured': 0.4000000000000001, 'energy_decay_rate_exact': 0.4, 'label': 'ESTA ...
```

**`ns_burgers`** — Viscous Burgers: spectral solver against the exact Cole-Hopf solution; shock time 1
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(nu: float = 0.05, N: int = 256, T: float = 1.5, dt: float = 0.0005) -> Dict[str, Any]`
```python
>>> module.run('ns_burgers', {})['result']
{'nu': 0.05, 'max_error_vs_exact': 2.2149679951288803e-07, 'inviscid_shock_time': 1.0, 'max_slope': 7.952677747862053, 'time_of_max_slope': 1.4955, 'label': 'ESTABLISHED  ...
```

**`ns_tg3d`** — 3D Taylor-Green by pseudo-spectral RK4: energy identity dE/dt = -2 nu Z, nonlinear transfer 0, divergence
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(nu: float = 0.01, N: int = 32, T: float = 6.0, dt: float = 0.02, every: int = 5, spec_every: int = 0) -> Dict[str, Any]`
```python
>>> module.run('ns_tg3d', {})['result']
{'nu': 0.01, 'N': 32, 't': [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7000000000000001, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4000000000000001, 1.5, 1.6, 1.7, 1.8, 1.900000000000000 ...
```

**`ns_vorticity_2d`** — 2D decaying turbulence: snapshots, energy and enstrophy (non-increasing)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `(nu: float = 0.002, N: int = 64, times: tuple = (0.0, 2.0, 5.0, 10.0, 20.0, 40.0), dt: float = 0.01, seed: int = 7) -> Dict[str, Any]`
```python
>>> module.run('ns_vorticity_2d', {})['result']
{'nu': 0.002, 'N': 64, 'snapshots': {0.0: [[0.05064, 0.0298, 0.04529, 0.07043, 0.07988, 0.05544, -0.00994, -0.11066, -0.22932, -0.33993, -0.413, -0.42197, -0.34973, -0.19 ...
```

**`ns_scaling`** — Navier-Stokes scaling: the exponent 1 - 3/p of the L^p norm; the energy is supercritical
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('ns_scaling', {})['result']
{'L_p_exponents': {2: '-1/2', 3: '0', 4: '1/4', 6: '1/2', 12: '3/4'}, 'H_s_exponents': {'0': '-1/2', '1/2': '0', '1': '1/2', '3/2': '1'}, 'critical_L_p': [3], 'critical_H ...
```

**`navier_stokes_existence_before_2026_11_29`** — [RETRACTED, ACA-014] the earlier derivation of blow-up from Yang-Mills minus i
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('navier_stokes_existence_before_2026_11_29', {})['result']
{'problem': 'Navier-Stokes Existence and Smoothness', 'clay_number': 3, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'Do smooth NS solutions exist globally in ℝ³ ...
```

**`p_vs_np`** — P vs NP — the statement, the label of each step, the complexity computations  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('p_vs_np', {})['result']
{'problem': 'P vs NP', 'clay_number': 4, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'Is every decision problem whose solutions can be checked in polynomial tim ...
```

**`sat_phase_transition`** — Random 3-SAT: satisfiable fraction and DPLL effort against the clause density
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sat_phase_transition', {})['result']
{'n': 12, 'trials': 10, 'rows': [{'alpha': 2.0, 'm': 24, 'p_sat': 1.0, 'median_nodes': 7, 'mean_nodes': 7.8}, {'alpha': 4.26, 'm': 51, 'p_sat': 0.7, 'median_nodes': 12, ' ...
```

**`sat_count_models`** — Model count by enumeration and by counting DPLL (two routes)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sat_count_models', {})['result']
{'enumerated': 21, 'counted': 21, 'agree': True}
```

**`sat_landscape`** — Unsatisfied clauses at every assignment of the hypercube (energy landscape)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('sat_landscape', {})['result']
{'minimum': 0, 'global_minima': 21, 'local_minima': 29}
```

**`p_vs_np_before_2026_11_29`** — [RETRACTED, ACA-015] the earlier Red/Blue definition of P and NP
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('p_vs_np_before_2026_11_29', {})['result']
{'problem': 'P vs NP', 'clay_number': 4, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'Does P = NP?', 'what_it_is': 'Red channel (xp): analytic, O(1) per step —  ...
```

**`hodge_conjecture`** — Hodge conjecture — the statement, the label of each step, computed Hodge numbers and Hodge classes  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('hodge_conjecture', {})['result']
{'problem': 'Hodge Conjecture', 'clay_number': 5, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'On a non-singular complex projective algebraic variety, every Hod ...
```

**`hodge_hypersurface`** — Hodge numbers of a smooth hypersurface by the Jacobian ring, against the Euler characteristic
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('hodge_hypersurface', {})['result']
{'n': 2, 'd': 4, 'hodge': {'0,0': 1, '0,2': 1, '1,1': 20, '2,0': 1, '2,2': 1}, 'euler_from_hodge_numbers': 24, 'euler_from_chern_classes': 24, 'agree': True, 'symmetric': ...
```

**`hodge_fermat_classes`** — Rational Hodge classes of a Fermat hypersurface by counting Galois orbits of characters
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('hodge_fermat_classes', {})['result']
{'n': 2, 'd': 5, 'characters': 52, 'type_kk': 44, 'rational_hodge_primitive': 36, 'hodge_rank_total': 37, 'h_kk': 45, 'transcendental_kk': 8, 'label': 'ESTABLISHED (Shiod ...
```

**`hodge_conjecture_before_2026_11_29`** — [RETRACTED, ACA-016] the earlier derivation from one algebraic cycle per prime
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('hodge_conjecture_before_2026_11_29', {})['result']
{'problem': 'Hodge Conjecture', 'clay_number': 5, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'Every Hodge class on a projective complex algebraic variety is al ...
```

**`birch_swinnerton_dyer`** — Birch and Swinnerton-Dyer — the statement, the label of each step, four curves with computed traces  [OPEN]
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('birch_swinnerton_dyer', {})['result']
{'problem': 'Birch and Swinnerton-Dyer Conjecture', 'clay_number': 6, 'prize': '$1,000,000', 'status': 'OPEN', 'statement': 'For an elliptic curve E over Q, the rank of t ...
```

**`ec_ap`** — Trace of Frobenius a_p = p + 1 - #E(F_p) of an elliptic curve
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('ec_ap', {})['result']
[-2, -3, -2, -1, -5, -2]
```

**`ec_analytic_rank`** — Order of vanishing of L(E, s) at s = 1 and the leading coefficient, from the approximate functional equation
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('ec_analytic_rank', {})['result']
{'w': 1, 'taylor': [0.25384186085591065, 0.30870853396317227, 0.011328054217920195, -0.03670687762043531, 0.008856179853078055], 'order': 0, 'leading': 0.2538418608559106 ...
```

**`ec_bsd`** — BSD quotient L^(r)(1)/r! |tors|^2 / (Omega Reg prod c_p) of one curve from computed quantities
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('ec_bsd', {})['result']
{'label': '37a1', 'ainv': [0, 0, 1, -1, 0], 'conductor': 37, 'discriminant': 37, 'root_number': -1, 'analytic_rank': 1, 'leading_coefficient': 0.3059997738340538, 'points ...
```

**`ec_np_growth`** — Growth of prod N_p/p over good primes and its slope against log log x (the 1965 experiment)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('ec_np_growth', {})['result']
{'primes': 429, 'slope': 1.1234251872188483, 'series': [(2, 0.9162907318741551), (3, 1.7635885922613588), (5, 2.2335922215070942), (7, 2.4849066497880004), (11, 2.9202247 ...
```

**`birch_swinnerton_dyer_before_2026_11_29`** — [RETRACTED, ACA-017] the earlier derivation from a Blue Euler product
  params: —  ·  confidence: `OPEN`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('birch_swinnerton_dyer_before_2026_11_29', {})['result']
{'problem': 'Birch and Swinnerton-Dyer', 'clay_number': 6, 'prize': '$1,000,000', 'status': 'OPEN (proved for rank 0, 1)', 'statement': 'rank(E) = ord_{s=1} L(E,s) for al ...
```

**`poincare_conjecture`** — Poincaré conjecture — the statement (a theorem), the label of each step, computed groups, homology and Ricci flow  [SOLVED, cited]
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('poincare_conjecture', {})['result']
{'problem': 'Poincare Conjecture', 'clay_number': 7, 'prize': '$1,000,000 (awarded 2010 to G. Perelman, who declined it)', 'status': 'SOLVED (Perelman 2002-2003; cited)', ...
```

**`pc_todd_coxeter`** — Order of a group from generators and relators by Todd-Coxeter coset enumeration
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('pc_todd_coxeter', {})['result']
120
```

**`pc_abelianization`** — H_1 of a presentation by Smith normal form
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('pc_abelianization', {})['result']
{'factors': [], 'trivial': True}
```

**`pc_round_sphere`** — Ricci flow of the round 3-sphere in closed form with Hamilton volume identity
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('pc_round_sphere', {})['result']
{'radius': 0.7745966692414834, 'volume': 9.173955234977882, 'scalar_curvature': 9.999999999999998, 'singular_time': 0.25, 'dV_dt': -91.73955235297626, 'minus_R_V': -91.73 ...
```

**`pc_ricci_flow`** — Ricci flow of a rotationally symmetric metric on S^2 x S^1: a neckpinch
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('pc_ricci_flow', {})['result']
{'profile': 'neck', 'N': 48, 'x': [0.0, 0.1308996938995747, 0.2617993877991494, 0.39269908169872414, 0.5235987755982988, 0.6544984694978735, 0.7853981633974483, 0.9162978 ...
```

**`poincare_conjecture_before_2026_11_29`** — [RETRACTED, ACA-018] the earlier derivation from the Sigma_RB coupling flow
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `() -> Dict[str, Any]`
```python
>>> module.run('poincare_conjecture_before_2026_11_29', {})['result']
{'problem': 'Poincaré Conjecture', 'clay_number': 7, 'prize': '$1,000,000 (declined)', 'status': 'SOLVED — Perelman 2003–2006', 'statement': 'Every simply-connected compa ...
```


---

*Theory page: [`clay_millennium.md`](../clay_millennium.md).*
