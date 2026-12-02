# Engine: The Phase Operator: the offset and the gate of one object

<!-- engine-facts:begin -->
**Version:** 0.1 · **Confidence floor:** THEORETICAL · **Equations:** 14 · **Paper:** [section 23 of the engineering paper (engine 21)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [6 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/phase_operator/index.html) · **Toolbox:** [every equation with its parameters](toolbox/52_phase_operator.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/operators/phase_operator/` (`maths.py`, `tools.py`)
**Class:** `PhaseOperatorModule`
**Purpose:** computes the offset φ and the gate e^{iφ} of the phase operator G(φ) = exp(φJ), J² = −1, for three readings of an offset (n-ball volume, triangle angle sum, complex dimension), the log-polar tier-0 maps, and the Cayley–Dickson tower. Narrative and origin: `Ainulindale/wiki/152_the_phase_operator_engine.md`.

## API reference (`engines/operators/phase_operator/maths.py`)

Plain functions, no I/O, no GUI imports; mpmath and numpy are imported inside the functions that need them. Every function returns a plain value or a dict of plain values; `phase_operator()` runs the nine steps and returns the record.

| signature | what it computes | parameters | returns |
|---|---|---|---|
| `gate(phi: float) -> complex` | The gate of an offset: exp(i phi). | `phi` the offset (radians) | the unit complex number exp(i phi) |
| `offset_gate(phi: float) -> Dict[str, Any]` | Offset, gate, principal offset, integer winding, and the round trip log(gate) - principal (0: the gate keeps phi mod 2 pi). | `phi` the offset (radians) | a dict of the computed quantities |
| `unwrap_path(step: float, n: int=400) -> Dict[str, Any]` | Recover a sampled path from its gates by unwrapping.  Error is 0 (to rounding) while every step is below pi and large when it exceeds pi (aliasing). | `step` the offset step per sample (radians); `n` number of samples | a dict of the computed quantities |
| `gate_characters(nmax: int=5, samples: int=4000) -> Dict[str, Any]` | <e^(i n phi), e^(i m phi)> = 2 pi delta_nm on the circle (the gates' powers are orthogonal) and the integral of cos * sin is 0 (rectangle rule). | `nmax` powers -nmax..nmax; `samples` quadrature points | a dict of the computed quantities |
| `ball_volume(n: float) -> float` | Volume of the unit n-ball, V_n = pi^(n/2) / Gamma(n/2 + 1).  V_0 = 1 (point), V_1 = 2 (segment [-1, 1]), V_2 = pi, V_3 = 4 pi / 3. | `n` the dimension (real; Gamma continues it between integers) | the volume V_n |
| `sphere_area(n: float) -> float` | Area of the unit (n-1)-sphere in R^n: n V_n (S^0 = 2, S^1 = 2 pi, S^2 = 4 pi). | `n` the dimension of the embedding space R^n | the area n V_n |
| `ball_phase_table() -> Dict[str, Any]` | Reading A: offset = V_n, gate = exp(i V_n), for the point, line, disk and balls, with the spheres and the named gates. | none | a dict of the computed quantities |
| `step_ratios(max_n: int=24) -> Dict[str, Any]` | The ratios between strata: V_2/V_1 = V_4/V_2 = pi/2 exactly; V_8/V_4 = pi^2/12; V_n/V_(n-2) = 2 pi / n. | `max_n` the largest n for the law V_n / V_(n-2) = 2 pi / n | a dict of the computed quantities |
| `triangle_phase(seed: int=3) -> Dict[str, Any]` | Reading B: the angle sum of a triangle as its phase offset.  Euclidean: pi (gate -1).  Spherical (unit sphere): pi + area, area from L'Huilier's theorem. The octant (three right angles): 3 pi/2, excess pi/2 = 4 pi / 8, gate -i.  Hyperbolic (ideal triangle): angle sum 0, deficit pi, gate 1 -- CITED (Lambert), not computed. | `seed` seed of the random triangles | a dict of the computed quantities |
| `arena_lineage(points: int=2000, seed: int=5, phi: float=0.7, lam: float=3.0, radius: float=1.0 / math.sqrt(2.0)) -> Dict[str, Any]` | The gate, the arena change and the circle inversion as tier-0 maps (``ASS``) on (u, theta), against the same maps on the complex plane, and the relations among them. | `points` number of random points; `seed` seed; `phi` the offset used; `lam` the arena factor used; `radius` R of the inversion (R_H = 1/sqrt 2 in the records) | a dict of the computed quantities |
| `quarter_turn_lineage(lam: float=2.5, points: int=1000, seed: int=7) -> Dict[str, Any]` | In the log plane w = ln z: A_lam is w -> w + ln lam, G_phi is w -> w + i phi, J is w -> i w.  J A_lam J^-1 = G_(ln lam) and J^2 = -1 (the point reflection, SIGN). | `lam` the arena factor; `points` number of random points; `seed` seed | a dict of the computed quantities |
| `ball_volume_complex(s: complex) -> complex` | V_s = pi^(s/2) / Gamma(s/2 + 1) at complex dimension s (mpmath, 30 digits). | `s` the complex dimension sigma + i t | the complex volume V_s |
| `phase_scaling(sigma: float=0.5, t: float=14.134725141734693, lam: float=2.5, r: float=3.0) -> Dict[str, Any]` | The scalar phase scaling function.  V(lam r) = lam^s V(r) at s = sigma + it has modulus lam^sigma and phase t ln(lam) (mod 2 pi); the arena change at dimension s equals lam^sigma times the gate G_(t ln lam). | `sigma` real part of the dimension; `t` imaginary part; `lam` the arena factor; `r` the radius | a dict of the computed quantities |
| `critical_line_offset(t: float=14.134725141734693) -> Dict[str, Any]` | arg V_(1/2+it) = -theta(t) - arctan(2 t), theta the Riemann-Siegel theta (arg Gamma(1/4 + it/2) - (t/2) ln pi).  The pi/2 of the large-t limit comes from the factor s/2 in Gamma(s/2 + 1) = (s/2) Gamma(s/2). | `t` the height on the critical line | a dict of the computed quantities |
| `critical_line_zero_count(n_max: int=8) -> Dict[str, Any]` | At the midpoint t_n between zero n and zero n+1: arg zeta(1/2 + i t_n) = -theta(t_n) + (n + 1) pi (mod 2 pi).  (zeta(1/2) = -1.46 < 0, so Z(t) < 0 before the first zero.)  The gate sees the zero count; the smooth offset -theta does not.  Zeros from mpmath.zetazero. | `n_max` how many midpoints (n = 1 .. n_max) | a dict of the computed quantities |
| `tower_direction(kind: str, seed: int=5) -> List[float]` | A unit pure-imaginary sedenion: 'e1' (an octonion unit: control), 'random' (seeded), or 'zero_divisor' (a unit diagonal e_1 + e_10 over sqrt 2, u^2 = -1). | `kind` 'e1', 'random' or 'zero_divisor'; `seed` seed for 'random' | a dict of the computed quantities |
| `tower_gate(kind: str='zero_divisor', phi: float=0.7, psi: float=0.5, seed: int=5) -> Dict[str, Any]` | The phase operator G(phi) = L_(cos phi + sin phi u) on the 16-component sedenions (numpy for the singular values). | `kind` 'e1', 'random' or 'zero_divisor'; `phi` the offset; `psi` a second offset (group law, Hilbert-Schmidt); `seed` seed for 'random' | a dict of the computed quantities |
| `tower_scan(phis: Sequence[float]=(0.3, 0.7, 1.2, 2.0)) -> Dict[str, Any]` | tower_gate for the three directions over several offsets: the defect law and the HS identity. | `phis` offsets | a dict of the computed quantities |
| `phase_operator() -> Dict[str, Any]` | The record: nine labelled steps and every computed check (the engine's one-call summary). | none | a dict of the computed quantities |

`tools.py::PhaseOperatorModule` registers 14 equations, one per computation above (`formulary()`, `run(name, params)`, `viewer_data`, `shell_commands`); the name of each equation is the name of its function. Tier of each: `phase_operator` and `ball_phase_table` and `arena_lineage` THEORETICAL, the rest ESTABLISHED (each cites its test in `tests/test_phase_operator.py`). Reuses `engines.foundations.add_scale_sign.ASS` and `engines.sedenion_algebra.box_kite` (`multiply`, `diagonals`); no other engine is changed.

## Computed, 2026-12-02 `:CALCULATED`

| quantity | value | where |
|---|---|---|
| offset 5.0: winding, principal offset, log round trip | 1, -1.283185, 2.2e-16 (the gate keeps the offset mod 2 pi) | `offset_gate` |
| path recovery from gates: step 0.5 / 3.0 / 3.3 | max error 2.8e-14 / 2.3e-13 / 2507 (aliased above pi) | `unwrap_path` |
| powers of the gate, n, m in -5..5 | max error against 2 pi delta 1.2e-15; integral of cos sin 3.8e-18 | `gate_characters` |
| the disk's gate (V_2 = pi) / the 3-ball's gate cubed | -1 to 1.2e-16; cubed minus 1: 1.6e-15, not 1: True | `ball_phase_table` |
| circle S^1 (2 pi) and 2-sphere S^2 (4 pi) | gate 1 to 2.4e-16 and 4.9e-16 | same |
| strata ratios | V_2/V_1 and V_4/V_2 equal pi/2 to 2.2e-16, 0.0e+00; V_8/V_4 = pi^2/12 (not pi/2); V_n/V_(n-2) = 2 pi/n to 4.4e-16; phi_ZD = V_24 - V_16 = -0.233401056 | `step_ratios` |
| triangles | flat angle sum - pi = 4.4e-16; spherical sum = pi + area to 1.4e-15; octant 3 pi/2, excess pi/2; hyperbolic: CITED, not computed | `triangle_phase` |
| gate, arena change, circle inversion as tier-0 maps (log-polar) against the plane | 1.9e-15, 7.1e-15, 8.9e-15; the wrong (holomorphic) inversion differs by 22.4 | `arena_lineage` |
| relations | I G I = G 1.8e-15; G A = A G 4.0e-15; I A I = A^-1 4.7e-16; the holomorphic inversion flips the gate 1.3e-15 | same |
| the quarter turn in the log plane | J A J^-1 = G_(ln lambda) 0.0e+00; J^2 = -1 0.0e+00 | `quarter_turn_lineage` |
| scalar phase scaling at s = 1/2 + 14.1347i, lambda = 2.5 | modulus 1.581139 (lambda^(1/2) = 1.581139); phase 0.385147 = t ln(lambda) mod 2 pi, difference 0.0e+00 | `phase_scaling` |
| the critical line | arg V_(1/2+it) = -theta(t) - arctan(2t): difference 3.9e-31 at the first zero (offset 0.193233); arg zeta = -theta + (n+1) pi at the midpoints, first 8: 1.6e-30 | `critical_line_offset`, `critical_line_zero_count` |
| the tower at phi = 0.7: e1 (octonion unit) | orthogonality defect 2.1e-17; operator group law 1.1e-16 | `tower_gate` |
| the tower: random imaginary | defect 0.231; singular values 0.8109 to 1.1586 | same |
| the tower: zero divisor (e1 + e10)/sqrt 2 | defect 0.415; 4 singular values equal |cos phi| = 0.7648; rank 12 at pi/2; range 0.7648 to 1.1895 | same |
| the defect law sv(G)^2 = 1 + sin^2(phi)(s^2 - 1), L_u skew, tr L_u^T L_u = 16 | law error 1.3e-15; skew error 0.0e+00; trace 16.0 (all three directions) | `tower_scan` |
| Hilbert-Schmidt tr(G(a)^T G(b))/16 = cos(a - b) | max error 2.2e-16 in all three directions: it cannot see the defect | same |
| the SIGN gate (phi = pi, G = -I) | orthogonal in every direction: defect 1.5e-32 | same |

## Labels and assigned inputs

Reading A: the unit n-ball volume V_n used as an offset in radians (`ball_phase_table`, labelled `THEORETICAL:CALCULATED`, reading ASSIGNED): the same number in turns would give a different gate. The tier of each lineage map (`arena_lineage`) is the reading under test. The directions of the tower (e1, a seeded random unit imaginary, the diagonal (e1 + e10)/sqrt 2) and the offsets are inputs.

## Not implemented

- The identification of the pi/2 in arctan(2t) with the `H/4 = pi/2` step of the Phase 8 page (the arithmetic V_2/V_1 = V_4/V_2 = pi/2 is computed; the identification is not).
- The hyperbolic triangle row (cited from Lambert, not computed here).
- Cayley-Dickson algebras above 16 dimensions; a drive of the Box-Kite by the phase operator (`VAPMIP/docs/wiki/Driving-the-Boxkite.md` registers it; not run).
- The multiplicative (primon-gas) Hamiltonian with the arena translations as a symmetry (Part F of the derivation chain; open).

## See also

`VAPMIP/docs/wiki/Phase-Operator-Lineage/` (registered predictions and results); `ValaQuenta/engines/operators/singularity_null`, `tier8_sedenion` (the phase gate and the volume as offset); `engines/foundations/add_scale_sign` (the tier-0 maps); `engines/sedenion_algebra/box_kite` (the Cayley-Dickson product); `GenerationalLineage/engine/toolsets/circle.py` (the unit-circle arenas). Hardy (1914) (Z real on the critical line), Lambert (1766) and Hurwitz (1898): cited, not re-read.
