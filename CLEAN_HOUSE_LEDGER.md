# Clean House ledger (ValaQuenta)

One line per claim: where, outcome, evidence path, date. Outcomes (Clean House protocol, step 5): **HOLDS** (reproduced), **HOLDS-WITH-CHANGE** (reproduced, wording or number corrected), **FAILS** (does not reproduce: withdrawn and kept as a retraction), **UNRUNNABLE**, **NO-MACHINERY** (a claim with no engine: a to-do, labelled). Failures are also in `Ainulindale/wiki/135_engine_findings_ledger.md`; removed wording in `ContextPlease/INFRACTIONS.md`.

## circle_atlas (pass of 2026-11-28 / 2026-11-29)

The viewport rows below are generated from the engine (`python3 -c "…M.atlas()…"` over `modules/circle_atlas`), not typed.

| where | outcome | evidence | date |
|---|---|---|---|
| circle_atlas viewport `waveform` | TO: HOLDS (residual 7.4e-14); FROM: HOLDS (computed); π: cos_zero (emergent; error 8.9e-16) | `ValaQuenta/modules/circle_atlas/maths.py` `v_waveform`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `hamiltonian` | TO: HOLDS (residual 6.2e-15); FROM: HOLDS (computed); π: oscillator_period (emergent; error 3.2e-13) | `ValaQuenta/modules/circle_atlas/maths.py` `v_hamiltonian`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `lagrangian` | TO: HOLDS (residual 8.9e-06); FROM: HOLDS (computed); π: jacobi_conjugate_point (emergent; error 8.0e-06) | `ValaQuenta/modules/circle_atlas/maths.py` `v_lagrangian`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `berry_keating` | TO: HOLDS (recorded failure: raw xp is not a circle; Wick-rotated it is; tested) (residual 6.4e+00); FROM: NO-MACHINERY (STATED, not computed); π: zero_density (emergent, measured; error 5.9e-07) | `ValaQuenta/modules/circle_atlas/maths.py` `v_berry_keating`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `cardioid` | TO: HOLDS-WITH-CHANGE (residual 3.3e-16); FROM: HOLDS (computed); π: cardioid_area (constructed; error 1.0e-07) | `ValaQuenta/modules/circle_atlas/maths.py` `v_cardioid`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `epicycles` | TO: HOLDS (residual 2.4e-16); FROM: HOLDS (computed); π: basel (emergent; error 0.0e+00) | `ValaQuenta/modules/circle_atlas/maths.py` `v_epicycles`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `smith` | TO: HOLDS (residual 4.4e-16); FROM: HOLDS (computed); π: smith_arc_length (emergent; error 7.9e-05) | `ValaQuenta/modules/circle_atlas/maths.py` `v_smith`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `apollonian` | TO: HOLDS-WITH-CHANGE (residual 9.1e-11); FROM: HOLDS (computed); π: no route (reason in pi_derivations.NON_ROUTES) | `ValaQuenta/modules/circle_atlas/maths.py` `v_apollonian`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `inversion` | TO: HOLDS-WITH-CHANGE (residual 2.7e-15); FROM: HOLDS (computed); π: residue_inversion (emergent; error 3.3e-09) | `ValaQuenta/modules/circle_atlas/maths.py` `v_inversion`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `hopf` | TO: HOLDS-WITH-CHANGE (residual 4.4e-16); FROM: HOLDS (computed); π: hopf_fibre_period (emergent; error 6.6e-13) | `ValaQuenta/modules/circle_atlas/maths.py` `v_hopf`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `roots_of_unity` | TO: HOLDS-WITH-CHANGE (residual 1.7e-14); FROM: HOLDS (computed); π: archimedes (constructed; error 1.3e-13) | `ValaQuenta/modules/circle_atlas/maths.py` `v_roots_of_unity`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `sedenion` | TO: HOLDS (residual 2.2e-16); FROM: HOLDS (computed); π: sedenion_exp_period (emergent; error 1.8e-14) | `ValaQuenta/modules/circle_atlas/maths.py` `v_sedenion`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `add_scale_sign` | TO: HOLDS (residual 3.7e-15); FROM: HOLDS (computed); π: sign_half_turn (emergent; error 0.0e+00) | `ValaQuenta/modules/circle_atlas/maths.py` `v_add_scale_sign`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `prime_wheels` | TO: HOLDS (residual 2.2e-16); FROM: HOLDS (computed); π: euler_product (emergent; error 5.1e-08) | `ValaQuenta/modules/circle_atlas/maths.py` `v_prime_wheels`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `ring` | TO: HOLDS-WITH-CHANGE (residual 3.0e-04); FROM: HOLDS (computed); π: ring_eigenvalue (constructed; error 1.3e-06) | `ValaQuenta/modules/circle_atlas/maths.py` `v_ring`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `bao_ring` | TO: HOLDS-WITH-CHANGE (residual 2.4e-02); FROM: HOLDS (computed); π: no route (reason in pi_derivations.NON_ROUTES) | `ValaQuenta/modules/circle_atlas/maths.py` `v_bao_ring`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `polygon` | TO: HOLDS-WITH-CHANGE (residual 3.3e-08); FROM: HOLDS (computed); π: archimedes (constructed; error 1.3e-13) | `ValaQuenta/modules/circle_atlas/maths.py` `v_polygon`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `retraction` | TO: HOLDS (residual 4.7e-16); FROM: HOLDS (computed); π: no route (reason in pi_derivations.NON_ROUTES) | `ValaQuenta/modules/circle_atlas/maths.py` `v_retraction`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `sphere` | TO: HOLDS-WITH-CHANGE (residual 1.2e-15); FROM: HOLDS (computed); π: ball_slices_sphere (constructed; error 2.4e-14) | `ValaQuenta/modules/circle_atlas/maths.py` `v_sphere`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `hypersphere` | TO: HOLDS-WITH-CHANGE (residual 1.8e-13); FROM: HOLDS (computed); π: ball_slices_even (constructed; error 3.5e-14) | `ValaQuenta/modules/circle_atlas/maths.py` `v_hypersphere`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `field_axis` | TO: HOLDS-WITH-CHANGE (residual 1.9e-14); FROM: HOLDS (computed); π: field_axis_period (emergent; error 1.8e-14) | `ValaQuenta/modules/circle_atlas/maths.py` `v_field_axis`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `native_units` | TO: HOLDS-WITH-CHANGE (residual 8.9e-16); FROM: HOLDS (computed); π: heegner_163 (emergent; error 0.0e+00) | `ValaQuenta/modules/circle_atlas/maths.py` `v_native_units`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `kite_spectrum` | TO: HOLDS (residual 1.1e-16); FROM: HOLDS (computed); π: zero_divisor_circle (emergent; error 1.8e-14) | `ValaQuenta/modules/circle_atlas/maths.py` `v_kite_spectrum`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `photon_sphere` | TO: HOLDS-WITH-CHANGE (residual 1.1e-03); FROM: NO-MACHINERY (STATED, not computed); π: schwarzschild_sweep_limit (emergent; error 7.0e-10) | `ValaQuenta/modules/circle_atlas/maths.py` `v_photon_sphere`; `tests/test_circle_atlas.py` | 2026-11-29 |
| circle_atlas viewport `winding` | TO: HOLDS-WITH-CHANGE (residual 4.4e-16); FROM: HOLDS (computed); π: residue_square (emergent; error 3.3e-09) | `ValaQuenta/modules/circle_atlas/maths.py` `v_winding`; `tests/test_circle_atlas.py` | 2026-11-29 |

### Other circle_atlas claims

| where | outcome | evidence | date |
|---|---|---|---|
| circle_atlas header: "no math.pi is read in this module" | HOLDS-WITH-CHANGE (it was false: four reads, found by the perturbation test; now true) | `test_no_viewport_reads_math_pi`; `INFRACTIONS.md` | 2026-11-29 |
| wiki / README / manifest: "25 viewports" | HOLDS (`len(M.VIEWPORTS)` = 25) | `tests/test_circle_atlas.py` | 2026-11-29 |
| wiki, paper §13, gallery: test counts "22" and "25" | HOLDS-WITH-CHANGE (never counted; now 19 and 35) | `INFRACTIONS.md` | 2026-11-29 |
| circle_atlas FROM results "ok: True, residual 0.0" (14) | FAILS (hard-coded success, T4): 12 now computed, 2 marked STATED | `INFRACTIONS.md`; `gaps()` | 2026-11-29 |
| bao_ring TO (constructed Gaussian ring checked against itself) | FAILS (T1/T2): replaced by CAMB 2.0.5 numbers (r_drag 147.059 Mpc, r²ξ peak 150.5 Mpc) | `modules/circle_atlas/data/bao_camb.json` | 2026-11-28 |
| photon_sphere "drift" test (equilibrium orbit, could not fail) | FAILS (T2): replaced by a measured critical orbit (5.196152423) and controls | `v_photon_sphere` | 2026-11-28 |
| native_units: "ln 10/π transcendental (Baker, after Gelfond)" | HOLDS-WITH-CHANGE (attribution corrected to Gelfond–Schneider, argument written out) | `_from_native_units` | 2026-11-29 |
| pi_derivations `zero_density` read sibling-repo data, failed on CI | FAILS then HOLDS-WITH-CHANGE (data bundled, test) | `modules/pi_derivations/data/`; `test_zero_density_uses_the_bundled_zeros_not_a_fallback` | 2026-11-29 |

## inversion (pass of 2026-11-29; ACA-006)

| where | outcome | evidence | date |
|---|---|---|---|
| manifest, wiki, docstrings: "J_N is an involution" | FAILS (J∘J = −z; order exactly 4) | `tests/test_inversion.py::test_J_is_i_over_conjugate_and_has_order_four`, `::test_J_is_not_an_involution_and_r_closes_only` | 2026-11-29 |
| "fixed point r = 1 / `fixed_points_on_unit_circle`" | FAILS (no fixed point; the unit circle is invariant, rotated by a quarter turn; the listed points move by √2) | `::test_J_has_no_fixed_point_…`, `::test_specimen_the_listed_fixed_points_all_move`; the pointwise-fixed circle is z → 1/z̄ | 2026-11-29 |
| `derive_horizon_rotation`: φ = π/2 "derived, not assumed" (Hurwitz + Basel), ESTABLISHED | FAILS (T1, T2, T9): φ = 2π/n with n the required order; the output follows n; the check compares with C.PI/2 from the same π. φ = π/2 is an assigned input | `::test_specimen_derive_horizon_rotation_follows_its_input`, `::test_specimen_the_comparison_…` | 2026-11-29 |
| `phi_crossing_step`: "H/4 = (π/2)ħ_NN confirmed numerically; derivation OPEN" | HOLDS-WITH-CHANGE (an identity of the definition ħ = H/2π, true for every H_NN) | `::test_specimen_phi_crossing_step_is_an_identity_for_any_H` | 2026-11-29 |
| `d_star_gap`: "OPEN, highest priority derivation" | HOLDS-WITH-CHANGE (the rounding of d* to three digits, ACA-001; 0.000707357) | `::test_d_star_gap_is_the_rounding_of_d_star` | 2026-11-29 |
| `GradientFlow`: "gradient flow using the Noether-conserved action"; tool text r − ħ∇V | FAILS (T5): the code is r → 1 + 1/r, no gradient, potential or action | `::test_specimen_the_gradient_flow_is_the_recursion` | 2026-11-29 |
| r → 1 + 1/r converges to φ from every positive start | HOLDS | `::test_recursion_converges_to_phi_from_any_positive_start` | 2026-11-29 |
| `coordinate_regime` zones (BK domain, d* zone) | FAILS (two labels unreachable): corrected, original kept | `::test_coordinate_regime_reaches_every_label_and_the_original_does_not` | 2026-11-29 |
| `four_horizons`: Schwarzschild "ESTABLISHED" | HOLDS-WITH-CHANGE (the swap of t and r is standard GR, tested in `relativity`; that J_N is that swap: NO-MACHINERY, a claim) | `relativity.schwarzschild_interior`; `::test_four_horizons_are_claims_not_results` | 2026-11-29 |
| `four_horizons`: Hawking pairs, Dirac sea | NO-MACHINERY (labels with no code; Dirac's ESTABLISHED removed) | same | 2026-11-29 |
| `four_horizons`: "fixed set r = 1 is the critical line; Eichler–Shimura = Wiles (CLOSED)" | FAILS as stated (no fixed set) and NO-MACHINERY for the rest | same | 2026-11-29 |
| the engine itself: tests | NO-MACHINERY → 14 tests added | `tests/test_inversion.py` | 2026-11-29 |

| `gallery/inversion/` About-panel numbers (my first draft) | FAILS then HOLDS-WITH-CHANGE: the image radii for d = 2 and d = 1.05 and a Γ value were written before they were computed (wrong: 0.5…, 10.25 / 0.098, 0.0725); corrected to 1/|d² − 1| = 0.3333 and 9.7561 (curvature 3 and 0.1025) and Γ = 0.25 − 0.25j, found by computing them while checking the page | `gallery/inversion/build_pages.py`; self-check 29 of 29 | 2026-11-29 |
