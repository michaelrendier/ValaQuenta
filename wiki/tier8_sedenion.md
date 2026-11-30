# Engine: Tier 8 — D-CS: Sedenion Self-Organisation Paper

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** THEORETICAL · **Equations:** 10 · **Paper:** [section 12 of the engineering paper (engine 9)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [4 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/tier8_sedenion/index.html) · **Toolbox:** [every equation with its parameters](toolbox/20_tier8_sedenion.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/sedenion_algebra/tier8_sedenion/`  
**Claim as first written (claude.ai era, June 2026):** Sixteen SMMIP operators self-organise to d*, σ=½ and D*=1 by prime hash alone — zero free parameters. **Oops: this claim FAILS when measured (see Clean House 2026-11-28 below); it is kept as the record of what was claimed.**


**Reference:** every equation with its parameters — [toolbox](toolbox/20_tier8_sedenion.md) · API — [tier8_sedenion](https://michaelrendier.github.io/ValaQuenta/api/engines/sedenion_algebra/tier8_sedenion.html). This page is the record; it holds no API.

---

## What it computes

D-CS first paper: sedenion engine as zero-free-parameter prime-hash architecture. 5 engines: self-organisation (16 ops → d*/σ½/D*=1), gnarl validation, A_PI 6-family, Hermite timing wheel, orbit trap Hyperwebster address.

`omega_zs_6_family` was written as the load-bearing result: A_PI = W(1) in six independent domains. **Oops:** only W(1) = Ω is a computation; two of the other entries are contradicted by measurement and the rest are written values (see C3 below).

`gnarl_validation`: written as: the gnarl is the zero-divisor boundary in 𝕊 and its mean value is A_PI. **Oops:** measured exactly, neither holds (C2).

`leech_divergence_inversion` reframes zero divisors as divergence-inverted sources rather than permanent sinks — the claim that the tower can be climbed back out of.

## Results — run 2026-07-28

8/8 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `full_sedenion` | THEORETICAL | ✓ | {'tier': 8, 'theme': 'D-CS: THE SEDENION ENGINE — Zero-free-parameter prime hash archite… |
| `causality_lattice_packing` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Lattice packing (Leech) = atemporal phase space. Causality = H_BK trajectory … |
| `gnarl_validation` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Gnarl = zero-divisor boundary in 𝕊. Mean g = A_PI. Fractal at dim 14+d*.'… |
| `hermite_timing_wheel` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Hermite polynomials = BAO timing wheel. n zeros = n modes. Riemann zeros = BK… |
| `leech_divergence_inversion` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Zero-divisors are divergence-inverted sources, not permanent sinks. φ_ZD = V_… |
| `omega_zs_6_family` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'A_PI = W(1) appears in 6 independent domains simultaneously. It is the σ=… |
| `orbit_trap_address` | ESTABLISHED+THEORETICAL | ✓ | {'claim': 'Orbit trap = Hyperwebster address. Mandelbrot boundary = gnarl. c=-¾ ↔ σ=½.',… |
| `sedenion_self_organisation` | ESTABLISHED+THEORETICAL | ✓ | {'claim': '16 SMMIP operators self-organise to d*/σ½/D*=1 via prime hash. Zero free para… |

## Open

- Module floor is THEORETICAL and `full_sedenion` — the unification — is THEORETICAL. The seven component results are each ESTABLISHED.
- `notebooks/leech_divergence/` is an empty directory. The Leech material lives in `notebooks/tier8/leech_divergence_inversion.ipynb`.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| A_π in 6 independent formula domains | collect each family's fixed point; check convergence | 2 · SCALE | MINGLING | DESCRIPTIVE | **DESCRIPTIVE-OK** |


Calibration: this verdict agrees with the page's stated status (**THEORETICAL**).

---

## Clean House 2026-11-28 (engine 9): the claims, measured

The engine was written in claude.ai sessions as a set of "zero-free-parameter" demonstrations. Every headline claim was re-measured against an independent computation or a cited reference; `claim_census()` runs them (it computes each call). Nothing above was deleted: the original functions and their output stay (Prime Directive 2), with `Oops:` labels in the code, and the failures are pinned by `tests/test_tier8_sedenion.py` (16 tests).

| id | claim | measured | outcome |
|---|---|---|---|
| C1 | sixteen operators self-organise to σ = ½ by prime hash, zero free parameters | σ = hash/(10⁹+7) of a short name: mean 1.2×10⁻⁵, 10 of 16 dimensions covered; d\* is the hard-coded 0.246 | **FAILS** |
| C2 | the gnarl {a : max‖ab‖ < 1} is the zero-divisor locus and its mean gain is A_PI | exact (SVD of L_a): max gain is above 1 for every unit sedenion (mean 1.32, minimum 1.13), so that locus is empty; the minimum gain, 0 on a zero divisor, has mean 0.47; neither is 0.567. Octonions: both gains are exactly 1. The sedenions are not normed (the docstring said ‖ab‖ ≤ ‖a‖‖b‖) | **FAILS** |
| C3a | mean of ‖ζ(½+it)‖² on the critical line = A_PI | 2.32 at T = 50, 3.68 at T = 200: grows like ln(T/2π) + 2γ − 1 (Ingham 1926; the numbers: 2.92 predicted at T = 100, 2.96 measured) | **FAILS** |
| C3b | Ω_Λ → A_PI in the far de Sitter future | flat ΛCDM, Planck 2018: 0.6889 today, 0.9995 at a = 10, → 1 | **FAILS** |
| C3c | A_PI² equals the Planck Ω_m | 0.32165 against 0.3111 ± 0.0056: 1.9σ above (0.315 ± 0.007 without BAO: 0.9σ); no mechanism | OPEN |
| C4a | H_n has exactly n real zeros | n = 1…8 | HOLDS |
| C4b | the scaled zeros of H_n lie on the unit circle | H₂: ±0.316 (real, inside the unit interval) | **FAILS** |
| C4c | the CMB acoustic peaks sit at ℓ = n(n+1) | ℓ = 2, 6, 12, 20; Planck 2018 VI: 100θ\* = 1.0411 gives ℓ_A = π/θ\* = 301.8 | **FAILS** |
| C5 | GAP = A_PI − d\*·ln 10 = 0.000707 | arithmetic with the working d\* = 0.246; with d\*_taut it is exactly 0 | definitional |
| C6 | 196,560 = 1104 + 97,152 + 98,304; 1104/196,560 = 23/4095 | exact | HOLDS |
| C7 | Golay code [24, 12, 8], 4096 codewords | exact | HOLDS |
| C8 | backward x-affinities, the phase gate exp(i(V₂₄ − V₁₆)), causality as 23/4095 of the packing | the numbers are arithmetic; the reading is not tested | UNRUNNABLE |
| C9 | (e₁+e₁₀)/√2 and (e₄+e₇)/√2 are a zero-divisor pair | ‖ab‖ = 1.0 (the code printed it); the partners of e₁+e₁₀ are e₄−e₁₅, e₅+e₁₄, e₆−e₁₃, e₇+e₁₂ | **FAILS**, pair corrected |
| C10 | c = −¾ is a Misiurewicz point and HD(J₋₃⁄₄) = 1 + d\* | c = −¾ is the parabolic point between the cardioid and the period-2 bulb; the dimension is an assigned value, never computed | UNRUNNABLE |

Sources: Planck 2018 results VI (Planck Collaboration, A&A 641, A6, arXiv:1807.06209: Ω_m = 0.3111 ± 0.0056, Ω_Λ = 0.6889 ± 0.0056, 100θ\* = 1.0411 ± 0.0003; PDF in `ContextPlease/claude/references/`); Ingham (1926), "Mean-value theorems in the theory of the Riemann zeta-function"; de Marrais, arXiv:math/0011260 (the zero-divisor pairs); Conway and Sloane, *Sphere Packings, Lattices and Groups*, ch. 4.

### Defects found and fixed

- **X-74** `hermite_timing_wheel`: the zero-finding bisection used `f(m)·f(a) < 0`; when the midpoint is itself a zero (x = 0 for odd n) the product is 0, `a` moved to it and the root slid to `b`. H₁ reported 0.004089 and H₃ 0.003165 instead of 0. Fixed (an exact zero ends the search) and tested.
- **X-75** `orbit_trap_address`: the "zero-divisor pair" b = (e₄+e₇)/√2 is not a partner of a = (e₁+e₁₀)/√2 (‖ab‖ = 1, printed by the code itself beside the claim a·b = 0). The corrected pair (e₄−e₁₅)/√2 is used; the original is kept in the output as `claimed_pair`. The same pair appears in `engines/physics/tier6_physics/maths.py:287`, to be corrected in that engine's own pass.

### What survives

The machinery is sound where it is arithmetic or a cited theorem: the Cayley–Dickson product, the Lambert W fixed point, the Hermite orthogonality, the Leech and Golay counts. What does not survive is every statement that a number *self-organises* or *appears in six domains*: those were written values, not results. The tier's floor stays THEORETICAL, and `full_sedenion` is a bundle of these runs, not a unification.
