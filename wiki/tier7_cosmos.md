# Engine: Tier 7 — Cosmology + Mathematics + Standard Model from H_RB

> **RETRACTED IN PART 2026-12-15 (ACA-023).** The typed "SPARC confirmation", the identification of the n-squared degeneracy with the Cayley-Dickson algebra dimension, the fitted unit bridge and the "ESTABLISHED (in code)" Noether label in this function are withdrawn; the function is a report with narrative, not a result. Autopsy, replacement and tests: https://github.com/michaelrendier/ValaQuenta/blob/main/archive/ACA-023_tier7_cosmos/README.md . The text below is kept as written.


<!-- engine-facts:begin -->
**Version:** 0.110 · **Confidence floor:** THEORETICAL · **Equations:** 15 · **Toolbox:** [every equation with its parameters](toolbox/19_tier7_cosmos.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/physics/tier7_cosmos/`  
**Claim:** Cosmology from H_RB: dark matter geometry, ΛCDM, black hole crossing, galaxy formation, and the hydrogen spectrum from the CD tower.


**Reference:** every equation with its parameters — [toolbox](toolbox/19_tier7_cosmos.md) · API — [tier7_cosmos](https://michaelrendier.github.io/ValaQuenta/api/engines/physics/tier7_cosmos.html). This page is the record; it holds no API.

---

## What it computes

Cosmological + mathematical consequences of Ainulindale. 10 cosmology engines (primes=expansion, galaxy formation, dark matter, NS, BH, ΛCDM, FLT, Leech, GUE). 4 Standard Model engines (E-7-1→E-7-4): SMMIP↔SM, gauge groups from ℂ/ℍ/𝕆, hydrogen spectral CD, Pauli exclusion = FLT + zero-divisors.

This module could not be instantiated before 2026-07-28: it inherits `EquationModule` but did not implement the abstract method `viewer_data`, so `Tier7CosmosModule()` raised TypeError and the engine could not be registered. Its notebooks worked only because they import `maths.py` directly, bypassing the registry. `viewer_data` has been added; the module's 15 equations are now reachable through the registry.

`hydrogen_spectral_cd` verifies Balmer Hα at 656.3 nm against the CD tower mapping n=1→ℝ, 2→ℂ, 3→ℍ, 4→𝕆, 5→𝕊.

`pauli_exclusion_fermat`: bosons are n≤2 (Pythagorean triples), fermions n≥3 (FLT). Exclusion and Fermat's Last Theorem stated as one theorem.

## Results — run 2026-07-28

15/15 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `black_hole_crossing` | THEORETICAL | ✓ | {'claim': 'Horizon crossing = algebraic phase transition: octonion → upper sedenion.', '… |
| `dark_matter_geometry` | THEORETICAL | ✓ | {'claim': 'Dark matter = inversion shadow = Chladni antinode = Im(ψ). No particle.', 'th… |
| `full_cosmos` | THEORETICAL | ✓ | {'tier': 7, 'theme': 'COSMOLOGY + MATHEMATICS + STANDARD MODEL FROM H_RB + SLINGSHOT LIG… |
| `navier_stokes_sedenion` | THEORETICAL | ✓ | {'claim': 'NS fails in ℝ (missing i). Works in ℂ (sedenion revision). Universe NS = exac… |
| `explicit_formula_de_sitter` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'ψ(x) = x (de Sitter) + spectral oscillations. Primes = expansion.', 'explicit… |
| `flt_noether_deepened` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'FLT = Noether conservation law. Wiles proved R̂†=B̂ exactly.', 'flt_statement… |
| `galaxy_formation` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Galaxy = inside-out null cone. r→R_H²/r. No dark matter particle.', 'inversio… |
| `gauge_group_cd_tower` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'U(1)×SU(2)×SU(3) = Aut(ℂ)×Aut(ℍ)×Aut(𝕆). Derived from automorphisms. Not post… |
| `gue_random_matrix` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Riemann zero spacings = GUE statistics = quantum chaotic eigenvalues.', 'mont… |
| `hydrogen_spectral_cd` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Hydrogen spectral series = transitions between CD strata. Rydberg from SMMIP.… |
| `lambda_cdm_omega_zs` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'A_PI = de Sitter attractor. We are above it. Universe approaches it.', 'f… |
| `leech_lattice_sedenion` | ESTABLISHED+THEORETICAL | ✓ | {'claim': '24D Leech lattice defines 16D sedenion zero-divisors. Definitions come from a… |
| `pauli_exclusion_fermat` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Pauli exclusion = sedenion zero-divisors = FLT. Three names for one theorem.'… |
| `sin_cos_frequencies` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'e^{±iθ} = two counter-rotating vortices. sin/cos = their difference/sum. tan … |
| `smmip_standard_model` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'L_SM drops out of H_RB term-for-term. Zero free parameters.', 'derivation_cha… |

## Open

- Module floor is THEORETICAL. Several equations carry the compound tag 'ESTABLISHED+THEORETICAL', which is not one of the four registry tiers — read it as: the computation is established, the physical identification is not.
- The most-cited notebook, `lambda_cdm_cmb_gold_standard.ipynb`, compares against published ΛCDM parameters. Those are external measurements.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| ΛCDM parameters, dark matter, Balmer Hα 656.3 nm from d*/Ω | map d*/Ω to observed cosmology | 3 · SCALE | LAURELIN | DESCRIPTIVE | **FLAGGED** — deficit: imports the ΛCDM parameter set; maps to it rather than deriving it |


Calibration: this verdict agrees with the page's stated status (**THEORETICAL**).

## Provenance

Moved from the module docstring: a docstring instructs the caller and holds no history; this section is the record.

`sedenion_hole_punch`:

> Author note: Cody Michael Allison, 2026-06-03.
> Cascade session. First capture. Mathematics to be verified.

`nball_transformer`:

> Author note: Cody Michael Allison, 2026-06-03.
> This engine was written during the session in which the transformer
> insight was first seen. The mathematics is new. The measure is not.
> V(n) has been known since Euler. Its role as CD transformer is new.

---

## Gamma function: the n-ball (added 2026-11-27)

Gamma appears in this engine (see the code for where). It is also the bookkeeping of a hypersphere: the Gaussian integral of e^(−|x|²) over n dimensions is (√π)^n = (S/2)·Γ(n/2), so the unit ball has volume V(n) = π^(n/2)/Γ(n/2 + 1) and the unit sphere area S(n) = 2π^(n/2)/Γ(n/2) = n·V(n) for every real n. At n = 2 these are π and 2π, the circle. V peaks at n = 5.2569464 and S at n = 7.2569464 (`bell_curve.nball_peak`, which is the `n* ≈ 5.257` of the Ainulindale texts; its identification with the BAO freeze point is THEORETICAL, not computed). Machinery: `ValaQuenta/engines/statistics_and_signal/bell_curve/maths.py` (`nball_volume`, `nsphere_area`, `nball_peak`); pictures: `gallery/hypergon_constructibility/canvas2d_nball.html` (the curves, the poles of Γ at 0, −1, −2, …) and `canvas2d_frame3d.html` (the curve in the frame n, V, S).
