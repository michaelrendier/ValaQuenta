# Engine: The Phase Operator: the offset and the gate of one object

<!-- engine-facts:begin -->
**Version:** 0.1 · **Confidence floor:** THEORETICAL · **Equations:** 14 · **Gallery:** [6 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/phase_operator/index.html) · **Toolbox:** [every equation with its parameters](toolbox/52_phase_operator.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/operators/phase_operator/` (`maths.py`, `tools.py`)
**Class:** `PhaseOperatorModule`
**Claim:** the phase operator G(phi) = exp(phi J), J^2 = -1, has two depictions: the OFFSET phi (additive) and the GATE e^(i phi) (multiplicative). They are orthogonal in several senses where the algebra composes (R, C, H, O) and not pointwise in the sedenions; the arena change (scaling) is the phase operator turned by the quarter turn in log space; and the unit n-ball volume, read as an offset, gives the disk the SIGN gate -1.

> **Where this came from (2026-12-02).** The author asked for the generational lineage of the phase operator and the arena changer, then to flesh out the operator ("offset and gate ... both describing one object from different perspectives"). The measurements, with their predictions registered before each run, are in `VAPMIP/docs/wiki/Phase-Operator-Lineage/`; this engine recomputes them. Reading A (the volume as an angle) is taken from the records of `singularity_null` and `tier8_sedenion` and is ASSIGNED.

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

## Assigned inputs (not findings)

Reading A: the unit n-ball volume V_n used as an offset in radians (`ball_phase_table`, labelled `THEORETICAL:CALCULATED`, reading ASSIGNED): the same number in turns would give a different gate. The tier of each lineage map (`arena_lineage`) is the reading under test. The directions of the tower (e1, a seeded random unit imaginary, the diagonal (e1 + e10)/sqrt 2) and the offsets are inputs.

## Not built (`OPEN` / to do)

- The identification of the pi/2 in arctan(2t) with the `H/4 = pi/2` step of the Phase 8 page (the arithmetic V_2/V_1 = V_4/V_2 = pi/2 is computed; the identification is not).
- The hyperbolic triangle row (cited from Lambert, not computed here).
- Cayley-Dickson algebras above 16 dimensions; a drive of the Box-Kite by the phase operator (`VAPMIP/docs/wiki/Driving-the-Boxkite.md` registers it; not run).
- The multiplicative (primon-gas) Hamiltonian with the arena translations as a symmetry (Part F of the derivation chain; open).

## Sources

`VAPMIP/docs/wiki/Phase-Operator-Lineage/` (registered predictions and results); `ValaQuenta/engines/operators/singularity_null`, `tier8_sedenion` (the phase gate and the volume as offset); `engines/foundations/add_scale_sign` (the tier-0 maps); `engines/sedenion_algebra/box_kite` (the Cayley-Dickson product); `GenerationalLineage/engine/toolsets/circle.py` (the unit-circle arenas). Hardy (1914) (Z real on the critical line), Lambert (1766) and Hurwitz (1898): cited, not re-read.
