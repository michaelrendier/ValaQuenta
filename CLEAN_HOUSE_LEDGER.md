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

## berry_keating (engine 13; 2026-11-29; ACA-007)
| claim | outcome | evidence | date |
|---|---|---|---|
| `h_nn_eigenvalues`: E_n = ħ(n + ½) is the xp spectrum | FAILS (RETRACTED, kept, labelled): the dilation generator on a periodic ln x box has eigenvalues 2πħk/L, spacing 0.6283, 0.3142, 0.1571 at L = 10, 20, 40, and E = 0 belongs to it | `tests/test_berry_keating.py` (3 tests); `dilation_spectrum` | 2026-11-29 |
| `xp_spectrum_discrete`: xp = E is a "torus" at E = d*·ħ | FAILS (RETRACTED): a hyperbola, E an input | specimen test | 2026-11-29 |
| header and `T_map_scaffold`: "RESOLVED / CLOSED: T = Eichler–Shimura = Wiles 1995" | NO-MACHINERY (RETRACTED label; same family as ACA-006): no code relates T to either | specimen test | 2026-11-29 |
| `d_star_gap_report`, `gap_candidates`, `two_loop_mass_gap_candidate`, `lambert_tsallis_Wq_candidate`: the 0.000707 "open gap" | FAILS (RETRACTED): the rounding of d* = 0.246 (ACA-001); eleven candidates with no look-elsewhere count (T6) | specimen test; `INFRACTIONS.md` | 2026-11-29 |
| cutoff phase-space count vs the smooth zero count | HOLDS (computed; new): difference 0.12487, 0.12497, 0.124993, 0.124998 at E = 50, 200, 1000, 3000, tending to 1/8 from below; the cutoff product 2πħ is an INPUT (3 gives 117 at E = 1000) | `count_comparison`, 4 tests, notebook cell | 2026-11-29 |
| zeros ≤ E from the bundled data | HOLDS: 10, 79, 649, 2469 at E = 50, 200, 1000, 3000 (3,066 zeros, highest 3598.95) | `count_comparison` | 2026-11-29 |
| the reflection s → 1 − s̄ is the pure inversion z → 1/z̄ under the Cayley map; Re s = ½ ↔ |z| = 1; J_N moves every such point by √2 | HOLDS (computed by two routes, residual 1e-15; new, in `inversion`); places no zero | `inversion.critical_line_reflection`, 1 test | 2026-11-29 |
| my own threshold in that test (off-line points at distance > 1e-3 from the circle) | FAILS then HOLDS-WITH-CHANGE: the distance shrinks like 1/|t| (8.4e-5 at |t| = 77); test now asserts strictly positive | `tests/test_inversion.py` | 2026-11-29 |
| atlas `berry_keating` Wick circle | HOLDS-WITH-CHANGE: closes to 2e-16 BY CONSTRUCTION (|eⁱˢ| = 1 supplied by the substitution); raw hyperbola residual 6.39 kept as a data point; `by_construction` key added; wiki and gallery wording corrected | `circle_atlas` tests (35) | 2026-11-29 |
| wiki "d* = 0.24600 quoted from the BK spectral computation" | FAILS (RETRACTED): not computed by this engine (ACA-001) | `INFRACTIONS.md` | 2026-11-29 |
| the author's "clock built in" / cymatic nodal line text | NO-MACHINERY: labelled CLAIM in the wiki, kept as written | wiki | 2026-11-29 |
| notebook `07_berry_keating.ipynb` | HOLDS-WITH-CHANGE: re-executed clean; old headings carry retraction notes; three computed cells added | notebook | 2026-11-29 |
| tier6_physics / tier7_cosmos repeat "harmonic oscillator" phrases | NOT YET CHECKED: their own passes | `PROPAGATION_LEDGER.md` | 2026-11-29 |

## derivation_chain (engine 14; 2026-11-29; ACA-008)
Predictions were written before any run (scratchpad `dc_predictions.md`, 18 items); all 18 were confirmed; two further findings were not predicted (the typed BSD rank, the "closest hypothesis" line).
| claim | outcome | evidence | date |
|---|---|---|---|
| T1 `riemann_equals_fermat`: "R̂†=B̂ verified" (`R†=B_verified`) | FAILS (RETRACTED, T2): compares \|E(½+iγ)\| with \|E(½−iγ)\|, complex conjugates; 0.0 for any real Dirichlet series; the real ξ(s) = ξ(1−s) was not computed and holds to 9e-20 | `::test_the_conjugate_check_holds_for_any_real_series…`, `::test_xi_functional_equation_is_reproduced_independently` | 2026-11-29 |
| T1 the 15-prime Euler product sees the zeros | FAILS: 0.1026 at γ₁ against \|ζ\| = 1.1e-7 (no convergence on the line) | same | 2026-11-29 |
| T1 "functional equations of ζ and L(E,s) coincide at the critical line" | FAILS as stated (T8): ζ symmetric under s ↔ 1−s (centre ½), y² = x³ − x under s ↔ 2−s (centre 1), Λ_E(s) ≠ Λ_E(1−s); PARI | `::test_functional_equations_of_zeta_and_an_elliptic_curve_have_different_centres` | 2026-11-29 |
| T1 "Frey curve forbidden" (`frey_smooth`) | FAILS (T4): Δ(g₂=1, g₃=0) = 1 takes no Fermat input | module header; labelled | 2026-11-29 |
| T1 Wiles 1995: semistable E/ℚ are modular; L(E,s) = L(f,s) | HOLDS (cited theorem; full modularity is Breuil–Conrad–Diamond–Taylor 2001); R̂†=B̂ is CLAIM DC-1 | wiki | 2026-11-29 |
| T2 `yang_mills_dropout`: "mass gap derived constructively, not fitted" | FAILS (RETRACTED, ACA-001 family): the rounding of d*; ΔGAP = −ln10·Δd* exactly; 0 at d* = Ω/ln10; "GAP > 0 proven" is true only below 0.24631 | `::test_the_gap_is_ln10_times_the_rounding…`, `::test_specimen_the_yang_mills_gap_follows_the_typed_d_star` | 2026-11-29 |
| T2 `berry_keating_dropout`: H = xp "the unique solution" | FAILS (RETRACTED, T4): xp, (xp)², sin(xp), ln(xp), xp + 1/xp are all scale invariant; the uniqueness table is literals; the ħ(n+½) ladder is ACA-007 | `::test_scale_invariance_does_not_single_out_xp` | 2026-11-29 |
| T2 `noether_dropout`: J_R + J_G + J_B = 0 "falls out" | FAILS (RETRACTED, T2): J_G is defined as −(J_R+J_B); zero for random pairs | `::test_noether_balance_is_zero_for_any_pair…` | 2026-11-29 |
| T2 Noether: "balance minimum at σ = ½" | FAILS (T5): J_B ≈ 10⁵·J_R; the ratio rises monotonically (1.8e-5 → 5.9e-5); 4-decimal rounding printed 0.0 | same | 2026-11-29 |
| T2 `navier_stokes_dropout`: standing wave with a node; NS = H_RB\|Im=0; dark matter = Im ψ | FAILS (RETRACTED, T5) for the wave: \|ψ\| = 1 everywhere; DC-5, DC-6 NO-MACHINERY; T = 2L/c = 100,000 yr HOLDS (arithmetic) | `::test_the_phase_wave_has_no_node…` | 2026-11-29 |
| T2 NS "consistent with Tao 2016" | HOLDS-WITH-CHANGE: Tao (JAMS 29, 601–674, DOI 10.1090/jams/838) constructs finite-time blow-up for an AVERAGED equation, not for Navier–Stokes | source checked 2026-11-29 | 2026-11-29 |
| T2 `langlands_dropout`: "verified: True"; e_k ↔ GL(k+1) | FAILS (T4): a literal and a label table; DC-7 NO-MACHINERY; "GL(2) = the modularity theorem" is one instance of Langlands for GL(2)/ℚ | `::test_literal_flags_are_still_there_and_labelled` | 2026-11-29 |
| T2 `bsd_dropout`: y² = x³ − x² − 2x is rank 1 (Gross–Zagier–Kolyvagin) | FAILS (T7/T8): PARI gives conductor 96, rank 0, analytic rank 0 (L(E,1) = 1.001); rank 1 is y² + y = x³ − x (conductor 37, LMFDB 37.a1); row replaced, typed row kept in `retracted_rows` | `::test_curve_ranks_from_pari_and_the_typed_rank_that_was_wrong`, `::test_the_bsd_row_was_corrected…` | 2026-11-29 |
| T2 BSD: rank = analytic rank on y² = x³ − x (32), 37a1, 5077a1 (3) | HOLDS (computed instances: 0, 1, 3); not a proof; the blue energies take no curve (g₂ = 1, g₃ = 0 for every call) | `::test_the_bsd_blue_values_use_fixed_invariants…` | 2026-11-29 |
| T3 `h_rb_emergence`: "not postulated" | FAILS (T4): a literal; R_vals are x·(1/x) = 1; the assembly is a definition (DC-3) | `::test_literal_flags_are_still_there_and_labelled` | 2026-11-29 |
| T4 `geometry_definition`: \|s\| = \|s−1\| ⇔ Re s = ½ | HOLDS (computed) | `::test_the_equidistance_statement_holds…` | 2026-11-29 |
| T4 "the zeros settle at σ = ½ because it is the equator" | NO-MACHINERY (DC-9); it is the statement of the Riemann hypothesis, which this engine does not decide; the symmetry quadruple of an off-line point closes with equal \|ξ\| (1e-15), so the symmetry alone places no zero | same | 2026-11-29 |
| T4 `geometric_observer`: spec(H_obs) = {γ_n} | FAILS (RETRACTED, T1): the output is the list given; shifted zeros shift it; DC-10, DC-11 NO-MACHINERY | `::test_specimen_the_observer_spectrum_is_the_list_it_is_given` | 2026-11-29 |
| T5 `ln_natural_unit`: d ln x/dt = 1 | HOLDS (identity); "H_BK = H_de Sitter, the same object" NO-MACHINERY (DC-12; any exponential growth has constant ȧ/a) | `decade_in_hubble_times` | 2026-11-29 |
| T5 "one decade = one Hubble time" | FAILS (T5/T8): a decade is ln 10 = 2.3026 time units; corrected live, original in `INFRACTIONS.md` | `::test_a_decade_is_ln10_time_units_not_one` | 2026-11-29 |
| T5 "d*·ln10 = 0.56644 = first BAO acoustic peak" | FAILS (ACA-001): a dimensionless number against a length (r_drag ≈ 147 Mpc) | wiki | 2026-11-29 |
| T5 explicit formula ψ(x) = x − Σρ x^ρ/ρ − ln 2π − ½ ln(1−x⁻²) | HOLDS (computed, new): ψ(50.5) = 49.4854 against 49.4848; \|diff\| ≤ 0.0685 at x ≤ 300.5 with 3,066 zeros | `::test_the_explicit_formula_agrees…` | 2026-11-29 |
| T5 `d_star_tower_ln10`: "linear dim is closest" | FAILS (T5): the printed residuals say log₂(dim+1) (0.316) against linear (1.387) and ln(dim+1) (0.925); line corrected, original in `INFRACTIONS.md` | `::test_specimen_the_closest_tower_hypothesis_is_log2…` | 2026-11-29 |
| T5 tower sum = ln 10 | OPEN (DC-13), no weight function; target in the search (T10); look-elsewhere count (new): 13 weights, closest 0.1574; 59% of random targets in [1, 4] as close: no evidence | `::test_the_tower_search_gives_no_evidence_for_ln10` | 2026-11-29 |
| T5 "gap signal from the higher strata" | FAILS (RETRACTED): the gap is a rounding (ACA-001) | wiki | 2026-11-29 |
| T5 `planck_ln_connection`: E_Planck = 1.956e9 J, T_Planck; Landauer | HOLDS (computed against scipy.constants: relative difference of the typed constants 3.1e-10) | `::test_planck_checks_ratio_is_ln2…` | 2026-11-29 |
| T5 Landauer ratio 0.693147 as a result; "ħ × ln 2 = one Planck energy"; ħ/d* = 4.3e-34 | FAILS (T2/T5/T8): the ratio is ln 2 for any k_B; ħ×ω×ln 2 = E_P·ln 2; ħ/d* is a J·s over a number; ħ_NN = d* is DC-14 (ladder retracted in ACA-007); T_Planck docstring formula corrected | same | 2026-11-29 |
| α = 1/137.035999084 in the engine | HOLDS-WITH-CHANGE: the CODATA 2018 value; scipy carries 1/137.035999177; `engine/constants.py` owns it (its own pass) | `planck_checks` | 2026-11-29 |
| registry: `code_verified=True` on 14 equations; six equations labelled ESTABLISHED | FAILS (T4/T9): relabelled (CONJECTURE / OPEN); `code_verified` False where the claim failed; no retired result registers as established | `::test_module_registers_the_computed_equations_and_labels_the_claims` | 2026-11-29 |
| the engine itself: tests | NO-MACHINERY → 31 tests added | `tests/test_derivation_chain.py` | 2026-11-29 |
| notebook `02_derivation_chain.ipynb` | HOLDS-WITH-CHANGE: re-executed clean (29 cells, 0 errors); retraction notes above the old headings; six computed cells added | notebook | 2026-11-29 |
| README and Ainulindale `01_overview.md` engine tables | FAILS (stale): twenty rows differed from the registry, including `berry_keating` (6 equations, 0.111) which I left stale in the last pass (caught by the new tool); `tools/sync_engine_tables.py` reads the registry and rewrites the cells | `tools/sync_engine_tables.py` (dry run: 0 rows differ) | 2026-11-29 |
| `gallery/derivation_chain/` (five pages; the author asked for the four listed visuals and the ln 10 landscape) | HOLDS: 30-value self-check on every page (headless Firefox); landscape is the author's reading (first draft), it computes only the identities among the four values (Ω = d*_taut·ln 10, X* = e^Ω with log₁₀ X* = d*_taut and ln X* = Ω, 4.0600 steps per decade) and the spiral x^(1+i d*); d*_RG has no number and none is drawn; the tower null on the page uses a deterministic 3,000-point grid (0.585) beside the engine's random draw (0.590) | `gallery/derivation_chain/dc.js` `selfCheck` | 2026-11-29 |
| my own first renders of the landscape page | FAILS then HOLDS-WITH-CHANGE: scene clipped at the bottom, gizmo labels overlapping, legend colours not matching the picture, spiral ignoring the terrace count, tower target slider rounding ln 10 to 2.3030 (58.4% against the engine's 58.5%); all corrected after looking at the screenshots | `gallery/derivation_chain/build_pages.py` | 2026-11-29 |

## oblique_gear (engine 15; 2026-11-29; ACA-009)
| claim | outcome | evidence | date |
|---|---|---|---|
| θ_crank = arctan(d*) = 13.8203° ("ESTABLISHED, the Witches Hat half-angle, not a tuning parameter") | HOLDS-WITH-CHANGE: arithmetic on the typed d* (13.8369° at Ω/ln 10; half a unit of the last digit moves it 0.027°); the half-angle reading is CLAIM; status relabelled, original kept with `retracted` | `::test_crank_angle_is_arctan…`, `::test_the_report_carries_the_retractions…` | 2026-11-29 |
| galaxy tangent at r_t = arctan(1/π) = 17.6568° | HOLDS (three routes: closed form, sympy, central difference, 1e-11) | `::test_tangent_angle_at_r_t_by_three_routes` | 2026-11-29 |
| "REFUTED AS STATED" for the 3.836° difference | HOLDS-WITH-CHANGE (wording): a DATA POINT, 142 times the tolerance that the rounding of d* gives; old wording kept as `verdict_before_2026_11_29` | `::test_the_two_angles_differ_by_3_836…` | 2026-11-29 |
| matching radius 1.26011; nearest constant cbrt 2, "not significant" | HOLDS; and computed why: the gap 1.9e-4 is inside the movement of x under the rounding of d* (2.1e-3) | `::test_the_near_match_to_cbrt2_is_inside…`, `::test_specimen_the_matching_radius_follows_the_typed_d_star` | 2026-11-29 |
| galaxy side "ESTABLISHED, confirmed against SPARC, mean 0.249 vs 0.246, p = 0.794, 175 galaxies" | FAILS as stated (RETRACTED, kept): the number reproduces (N = 97, mean 0.24900, sd 0.11259, p = 0.794) but is the P2 baryonic fraction, not r_t = d*·R; follows the assumed M/L (0.154, 0.249, 0.407 at 0.2, 0.5, 1.0; 0.246 at 0.4905); 95% interval [0.226, 0.272] holds 1/4 and 1/φ³; Q = 2 gives 0.299, all 175 give 0.298; the prediction's form was changed after the data (T1, T5, T6, T9, T10) | `::test_the_cited_sparc_number_reproduces…`, `::test_specimen_the_mean_fraction_follows_the_assumed_stellar_ml`, `::test_the_interval_is_not_specific_to_d_star`, `::test_the_fraction_depends_on_the_quality_subsample` | 2026-11-29 |
| operational SPARC tests of 2026-11-14 (witches-hat branch) | CITED, not re-run here: median r_t/R200 = 0.028 and V_flat/V_max,bar = 1.66 against targets 0.246 and 0.567; arctan profile beats NFW by BIC in 153 of 175 (04_sparc_retest, 2026-11-15) | `FourthAgePapers` witches-hat, `DM_GalacticCavity/results/` | 2026-11-29 |
| "175 galaxies" in the module docstring against "97-galaxy sample" in `galactic_cavity.py` | FAILS (T5): the two statements disagree; 97 is the Q = 1 subsample with at least 8 points, 175 the whole sample; labelled | wiki | 2026-11-29 |
| real-world example: Wankel gear ratio 1/3 (ring 3E on pinion 2E) | HOLDS (computed from equal arcs; independent check by moving the mechanism: contact speed 1.6e-10 at 1/3, 0.5 at 1/2). My first version compared two routes that were the same algebra (E defined as R − r): replaced | `::test_wankel_ratio_from_equal_arcs_is_checked_by_moving_the_mechanism` | 2026-11-29 |
| helix angle from lead (tan β = π d/L) and the tolerance form of an inspection | HOLDS (round trip); repair or replacement practice: NOT FOUND in the searches, nothing claimed | `::test_helix_angle_from_lead_round_trip` | 2026-11-29 |
| my own test of the missing-data path | FAILS then HOLDS-WITH-CHANGE: it had `or True` and could not fail; it exposed a real bug (a nonexistent `sparc_dir` raised); both fixed | `::test_sparc_functions_report_unrunnable…` | 2026-11-29 |
| the engine itself: tests, notebook | NO-MACHINERY → 18 tests; notebook `engines/31_oblique_gear` (12 cells, executed) | `tests/test_oblique_gear.py` | 2026-11-29 |

