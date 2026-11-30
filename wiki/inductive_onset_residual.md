# Engine: Inductive onset residual

<!-- engine-facts:begin -->
**Version:** 0.3 · **Confidence floor:** OPEN · **Equations:** 13 · **Paper:** [section 20 of the engineering paper (engine 17)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Toolbox:** [every equation with its parameters](toolbox/11_inductive_onset_residual.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

## In plain words
Take the number W(1) = 0.5671… (the value x with x = e^(−x)). Starting anywhere and repeatedly pressing "e to the minus", you home in on it, gaining a fixed number of correct digits per press: 0.24631 digits per press. That rate, which is −log₁₀ W(1), is what this repository calls d* (the Boundary face), so the first part of the engine just shows that the rate really is Ω/ln 10. The rest compares that exact rate with the 3-digit value 0.246 the code actually runs with: the difference, Δ = 0.000707…, is the rounding of the typed d*, and the engine tracks it. The other pieces (the 0_RB hub weight, the couplings p^(−σ), the explicit formula for ψ, the census of where 0.246 is written, the symbol record) are side tables that share the constants but not the computation. It is a small explainer of one rounding, not a derivation of anything.

> **Clean House 2026-11-29 (ACA-011).** Measured and corrected below, nothing removed: the residual is the rounding of the typed d* (it follows the typed value); four of the ten `validate()` checks are definitional or self-comparisons; the explicit-formula check is one point at a loose tolerance; the near match to 1/(1000√2) is inside the input uncertainty; the census counts and one source path were stale. Tests: `tests/test_inductive_onset_residual.py` (19; 8 before), notebook `notebooks/core/19_inductive_onset_residual.ipynb` (13 cells, executed).

**Module:** `ValaQuenta/engines/operators/inductive_onset_residual` · `maths.py` + `tools.py` · **Registry name:** `inductive_onset_residual` · **Version:** 0.3 · **Equations:** 13 · **Status:** OPEN (floor); the arithmetic is ESTABLISHED:CALCULATED
**Replaces:** `bao_mass_gap` (2026-11-21). The old name is retired because no BAO data, scale or measurement enters the residual.
**Name:** from the Inductive Self-Adjoint Geometric Coupling Hamiltonian (Ĥ_RB); the primes are its inductive base cases, and the construction below is also an induction.

## What it computes (all of it runs)

1. **`induction`**: iterate x → e^(−x). The error shrinks by W(1) per step, so the iteration gains −log₁₀ W(1) digits per step; because ln W(1) = −W(1), that rate is W(1)/ln 10 = **0.2463072015**, the Boundary face of d*. Measured from five starting values: 0.24630720 to about seven digits.
2. **`running_value`**: the d* the code runs with, `engine.constants.D_STAR = 0.24600`, beside the induced rate.
3. **`onset_residual`**: Δ = W(1) − D_STAR·ln 10 = **0.000707357533** = ln 10 · (d*_induced − d*_running); the two d* agree on 3 decimals; Δ · 10³ = 0.70736. *[2026-11-29: Δ follows the typed d* one for one (0.2463 → 1.7e-5; 0.24631 → −6.4e-6); half a unit of the last typed digit moves it by 1.15e-3.]*
4. **`hub_fiber`**: 0_RB is pure e₀; `box_kite.fixed_point_weight` gives 1 − depth² for a fiber; the depth at which the weight equals W(1), d*, ½.
5. **`couplings`**: G_p(σ) = p^(−σ) of Ĥ_RB at the σ facets; G₂(½) = 2^(−½).
6. **`explicit_formula`**: ψ(x) from the zeros (each γ > 0 counted with its conjugate) against the exact Chebyshev ψ. At x = 10.5 with 20 zeros the error is −0.248.
7. **`census`**: a live scan of the sibling repositories for the files that write each d* value (2026-11-29 live: 267 files write 0.246/0.24600, 54 write 0.2463x, 16 write 0.2468x, over 17 repositories; the earlier "about 120 / about 15" was stale).
8. **`symbols`**: which symbol names which constant, by source. The sources disagree (the codebase: Ω_ζΣ = W(1), A_π = 1/137.036; the RHP measurement: d* on the Riemann/entropy side, W(1) on the Fermat/inertia side; the author, 2026-11-21: Ω_RZ = d*, A_Fermat = W(1)). Recorded, not settled.
9. **`validate`**: ten checks. *[RETRACTED 2026-11-29, ACA-011: "each comparing two independently computed quantities (no check compares a constant to itself)". Five are independent; two are definitional (the hub weight), two are self-comparisons (the running value against its own copy; G₂(½) against the same expression), one is loose (tolerance 0.5). `validate()['kinds']` labels each.]*

## Readings (not computed; see `maths.interpretations()`)
The first three readings (BAO residual, Yang–Mills mass gap, M-theory compactification scale) are **RETRACTED (ACA-001)**: they came from the retired `bao_mass_gap` engine, whose result was built from its inputs (archive: `archive/ACA-001_bao_mass_gap/`). "A point becomes a circle" and G₂(½) = 1/√2 remain `CONJECTURE`, each with what it would take to test it.

## Record
- `experiments/inductive_onset_tests.py`: both readings of "inductive" tested against the numbers (predictions registered first).
- Note on the Higgs VEV, the first-day near-identity and Ĥ_RB: `engines/operators/h_rb_hat/NOTES_2026-11-21_d_star_and_the_vev.md`.
- The previous engine's text is kept in `engines/operators/inductive_onset_residual/NOTES_2026-08-31_bao_mass_gap_original.md`.

## Use
```python
from ValaQuenta.engines.operators.inductive_onset_residual import maths as m
m.summary(); m.induction(); m.onset_residual(); m.census(); m.validate()
```

## Labels removed 2026-11-21 (tested, then stripped)
`BAO` and `Yang–Mills mass gap` were names for Δ = A_π − d*·ln 10 in the wiki, notebooks and docstrings. `FourthAgePapers/DStar/bao_test.py` registered the prediction that no expression of {A_π, Ω_ζΣ, φ, π, e, ln 10, Δ} reproduces z_drag, z_*, θ_* or ℓ_A within Planck's errors more often than chance, and it held (0 hits on each target, against 0.05–0.13 expected). No engine line computes a BAO quantity. The names are removed from the wiki, notebooks and docstrings. `telperion.py` keeps `BAO_MPC = 150 Mpc` because that is the measured physical scale used for the watch-second calculation. The tier-7/8 statements "zeros = BAO frequencies" and "Hermite zeros = BAO timing marks" are separate claims, not covered by this test; they are listed in `wiki/STALENESS_CATALOG.md`.


## Clean House 2026-11-29 (ACA-011)

Census script and output: `ContextPlease/claude/scratchpad/2026-11-29_inductive_onset_residual/`. Conditioning (T10): the 2026-11-21 retraction of `bao_mass_gap` (ACA-001) already removed the BAO / Yang–Mills / compactification readings; nothing in this pass came from a request naming an answer.

| claim | outcome | evidence |
|---|---|---|
| iterating x → e^(−x) gains −log₁₀ W(1) = W(1)/ln 10 digits per step; the error ratio tends to W(1) | **HOLDS** | mpmath 40-digit route: W(1) agrees with `A_PI` to 3e-17; successive error ratios 0.5671433 — `test_the_error_ratio_of_the_iteration_is_omega_by_an_independent_mpmath_route` |
| "that rate is d* (Boundary)" | **DEFINITIONAL** | d* (Boundary) is defined as Ω/ln 10; the identity ln W = −W makes −log₁₀ W equal it |
| Δ = 0.000707357533, the residual between the induced rate and the running d* | **HOLDS-WITH-CHANGE** | it is the rounding of the typed 0.246 and follows it: Δ(0.2455) = 1.9e-3, Δ(0.2463) = 1.7e-5, Δ(0.24631) = −6.4e-6; Δ(0.246) is 0.61 of its own input uncertainty — `delta_vs_typed_d_star`, `test_specimen_delta_follows_the_typed_d_star_one_for_one` |
| Δ = 1/(1000√2) | **FAILS** as an equality | relative gap 3.5e-4, absolute gap 2.5e-7; the movement of Δ under half a unit of the last typed digit is 1.15e-3, 4,600 times the gap; a family of 36 mantissas (a/√b, a/b, a, b ≤ 9) fixed in advance matches about 1.4% of log-spaced targets at that tolerance — `gap_vs_inverse_sqrt2` (the registered tests of 2026-11-21 in `experiments/` agree) |
| `validate()`: "each check compares two independently computed quantities" | **FAILS** | 5 of 10 independent; hub weight ×2 definitional; running value and G₂(½) self-comparisons; the explicit-formula check loose |
| explicit formula, ESTABLISHED, "within 0.5 of exact ψ at x = 10.5, 20 zeros" | **HOLDS-WITH-CHANGE** | the formula is a theorem; the check is one point away from the jumps of ψ. Over 30 non-integer x in 5.5..31.6 the rms error is 0.62 / 0.50 / 0.40 / 0.37 for 10 / 20 / 40 / 60 zeros, the maximum about 1.5 near prime powers; at x = 50.5 with 20 zeros the error is already 0.503 — `explicit_formula_convergence` |
| the code's zero table | **HOLDS** | matches mpmath's first 20 zeros to 7e-7 |
| census "about 120 / about 15 files" | **HOLDS-WITH-CHANGE** | live 267 / 54 / 16 over 17 repositories |
| `symbols()`: first code 2026-04-15, `code/core/smnnip_lagrangian_pure.py` | **HOLDS-WITH-CHANGE** | that path does not exist; the file is `PtolemyDesktop/Archive/ainulindale_smip_core/smnnip_lagrangian_pure.py` (read: ALPHA = 1/137.035999084, OMEGA = 0.56714329040978384) |
| 0_RB hub weight 1 − depth²; couplings p^(−σ), G₂(½) = 2^(−½) | **DEFINITIONAL** | identities of the constructions, not results |
| BAO / Yang–Mills / compactification readings | **RETRACTED** (ACA-001), kept in `interpretations()` | |
| "the point becomes a circle" and "G₂(½) = 1/√2 in 1/(1000√2)" | **CONJECTURE / NO-MACHINERY** | stated, no computation |
| the "first motion of recombination" frame in `NOTES_2026-08-31_bao_mass_gap_original.md` | **RETRACTED** (banner added above the kept text) | |

### Overlap with other engines (for the author's decision, nothing removed)
`hub_fiber` calls `box_kite.fixed_point_weight` (an e₀ share); `couplings` restates p^(−σ) of `h_rb_hat`; `explicit_formula` overlaps `berry_keating` / `spectral_primes`; `census` and `symbols` are records of where d* is written and named, near `derivation_chain`'s `d_star_rounding`. What is particular to this engine is only the induction and the residual.
