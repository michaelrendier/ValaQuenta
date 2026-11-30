# Engine: Inside-Out Inversion Engine  (I|O)

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** THEORETICAL · **Equations:** 7 · **Paper:** [section 15 of the engineering paper (engine 12)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [4 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/inversion/index.html) · **Toolbox:** [every equation with its parameters](toolbox/07_inversion.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

> **Retraction banner (2026-11-29, ACA-006).** The claims below that J_N is an involution with fixed point r = 1, that the rotation π/2 is *derived* (Hurwitz + Basel), that H/4 = (π/2)ħ_NN is a confirmed result, and that GradientFlow is a gradient flow with a Noether action are retracted. Computed instead (`ValaQuenta/tests/test_inversion.py`): J_N(z) = i/z̄ has **order 4** (J∘J = −z), **no fixed point** (the unit circle is invariant, rotated by a quarter turn, not fixed), H/4 = (π/2)ħ_NN is an identity of the definition ħ = H/2π, and φ = π/2 is an **assigned input**. Record: `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` ACA-006, `ContextPlease/INFRACTIONS.md`. The text below is kept as written.


**Module:** `engines/operators/inversion/`  
**Notebooks:** [core/03_inversion.ipynb](../notebooks/core/03_inversion.ipynb)  
**Claim as recorded (RETRACTED 2026-11-29, ACA-006):** The map J_N: (r,θ) → (1/r, θ+π/2) is an involution whose fixed point r=1 is simultaneously four physical horizons. **Computed:** J_N has order 4, no fixed point, and the four horizons are a table of claims.


**Reference:** every equation with its parameters — [toolbox](toolbox/07_inversion.md) · API — [inversion](https://michaelrendier.github.io/ValaQuenta/api/engines/operators/inversion.html). This page is the record; it holds no API.

---

## What it computes

The (I|O) inversion map J_N: (r, theta) -> (1/r, theta + pi/2). The 2-stroke engine of the SMNNIP framework: compression stroke (r -> 1/r) and expansion stroke (1/r -> r). Unifies Schwarzschild, Hawking, Dirac sea, and Ptolemy inversion as the same map at different recursion depths. Fixed point r=1 is the horizon. Recursion attractor is phi. The sedenion is where the expansion stroke fails: top dead center, one-way ratchet.

The two-stroke reading: r → 1/r is the compression stroke, 1/r → r the expansion stroke, r=1 top dead centre. The sedenion is where compression completes but expansion fails — zero divisors are the engine seized.

J_N generates Z₄: four applications of a π/2 rotation is 2π, one full turn.

## Results — run 2026-07-28

3/6 equations run argument-free; 3 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `gradient_flow` | ESTABLISHED | needs params |  |
| `inversion_map` | ESTABLISHED | needs params |  |
| `involution_check` | ESTABLISHED | needs params |  |
| `phi_crossing_step` | ESTABLISHED | ✓ | {'H_NN_over_4': 0.025, 'pi_over_2_times_hbar': 0.024999999999999998, 'match': True, 'sta… |
| `four_horizons` | THEORETICAL | ✓ | [{'name': 'Schwarzschild horizon', 'mechanism': 'r < r_s: (t,r) coordinates exchange rol… |
| `d_star_gap` | OPEN | ✓ | {'d_star': 0.246, 'd_star_x_ln10': 0.5664359328765353, 'A_PI': 0.5671432904097838, '… |

*"needs params" means the equation takes arguments and was not called, not that it is broken. The module's own `shell_commands()` exercise these with its author's defaults.*

## Open

- `d_star_gap` is tagged OPEN here as it is in berry_keating. Same open question.
- Of the four horizons, Case 2 (cosmological) is THEORETICAL; the other three are ESTABLISHED.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the (I|O) map J_N: (r,θ) → (1/r, θ+π/2); r=1 = four horizons | the J_N involution (Z₄) | 1 · SIGN | MINGLING | DEFINITIONAL | **CLEAN** |


Calibration: this verdict agrees with the page's stated status (**ESTABLISHED**).


## Clean House 2026-11-29 (version 0.2)

- **Computed (new functions, 14 tests):** `InversionMap().order()` = 4; `fixed_set()`: minimum displacement √2, so no fixed point, the unit circle is invariant; the pointwise-fixed circle belongs to z → 1/z̄ (viewport `inversion` of `circle_atlas`). `coordinate_regime` now reaches all 8 labels; the original is kept as `coordinate_regime_original` (two unreachable labels, pinned by a test).
- **Retracted (kept, labelled):** `derive_horizon_rotation` (φ = 2π/n with n the *required* order: perturbed to n = 3 the output is 2π/3; its check compares with `C.PI/2` from the same π); `phi_crossing_step` (an identity for every H_NN); `fixed_points_on_unit_circle` (they move by √2); `GradientFlow` (the recursion r → 1 + 1/r, no gradient, potential or action); the tool text r − ħ∇V (not the code).
- **Corrected status:** `d_star_gap` is the rounding of d* to three digits (ACA-001), no longer 'OPEN — highest priority'; `four_horizons`: Schwarzschild's swap of t and r is standard GR (`relativity.schwarzschild_interior`, `test_interior_swap`) and that J_N *is* that swap is an untested claim; the Dirac-sea and Riemann/Wiles rows are claims, the latter's mechanism false for J_N as defined.
- **Confirmed (computed, tested):** the recursion r → 1 + 1/r converges to φ from every positive start.
- **The engine had no tests** before this pass; `tests/test_inversion.py` (14) now pins both the true statements and the artefacts.

### Gallery (2026-11-29)
`gallery/inversion/` (index and four pages, raw Canvas 2D, no libraries, no network; `serve_gallery.sh`, port 8800; 29-value self-check against the Python engine): a circle becomes an exactly flat line under an inversion about one of its points, and a patch of a large circle is nearly flat (sagitta 1/(2R)); the four strokes of J_N (order 4, no fixed point, the circle invariant) beside the pure inversion that fixes the circle; the Smith chart as the home of the flat boundary (the imaginary axis maps to |Γ| = 1) and of the inside-out map (Γ → 1/Γ̄ swaps the passive disc and the active exterior; an eighth of a wavelength is the quarter turn); and how flat a horizon is as a number (K = 3/(4M⁴) at r = 2M). Light cones, the interior, the crossing and the gravastar are not drawn: they belong to the Witch's Hat paper.
