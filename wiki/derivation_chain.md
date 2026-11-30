# Engine: Derivation Chain — Tiers 1–5

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** OPEN · **Equations:** 25 · **Paper:** [section 17 of the engineering paper (engine 14)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [5 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/derivation_chain/index.html) · **Toolbox:** [every equation with its parameters](toolbox/04_derivation_chain.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/riemann_and_primes/derivation_chain/`  
**Notebooks:** [core/02_derivation_chain.ipynb](../notebooks/core/02_derivation_chain.ipynb)  
**Claim (as recorded on 2026-06-28; see the banner below):** Tiers 1–5 form a single ordered chain: from Alpha_F + A_PI to d*, to Riemann=Fermat, to the Tier-2 dropouts, to H_RB.


**Reference:** every equation with its parameters — [toolbox](toolbox/04_derivation_chain.md) · API — [derivation_chain](https://michaelrendier.github.io/ValaQuenta/api/engines/riemann_and_primes/derivation_chain.html). This page is the record; it holds no API.

---

## What it computes

> **Clean House 2026-11-29 (ACA-008): read this first.** This engine holds the author's derivation chain, Tiers 1–5, as it was written. Most of its "drop-outs" were results the code could not produce: a check that compares a number with its conjugate, a balance that is zero because one term is defined as minus the others, an "observer spectrum" that is the input list, literal `True` flags. Those lines are kept under RETRACTED banners (original wording in `ContextPlease/INFRACTIONS.md`); the interpretive statements are the author's and are listed as **CLAIMS DC-1 … DC-14**, none with machinery in this engine; and what the code does compute is below. The statements of the Riemann hypothesis, the Yang–Mills mass gap, Navier–Stokes regularity, Langlands and BSD are **not decided by this engine**. The Riemann hypothesis is reported verified in Lean by Alpöge and Claude (release of 2026-11-20: [remark](https://alpo.ge/remark.pdf), [Rubinstein's explanation](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), Lean sources at alpo.ge); the repository keeps a local copy as a control group for the author's pathways and builds nothing toward it.

The chain, as the code states it: A_PI and d* → Riemann = Fermat (T1) → six "drop-outs" (T2) → H_RB (T3) → geometries and a Geometric Observer (T4) → ln as a natural unit, the d* tower, ħ and ln (T5).

### Computed, 2026-11-29

| quantity | value | where |
|---|---|---|
| ξ(s) − ξ(1−s), mpmath, at 0.3+14i and 2.2+5i | 9.0e-20 | `functional_equation_census` |
| \|D(½+it)\| − \|D(½−it)\| for a real Dirichlet series (sin n) | 0.0 (holds for every real series; this was the engine's "verification") | same |
| 15-prime Euler product at γ₁ against \|ζ(½+iγ₁)\| | 0.1026 against 1.1e-07 | same |
| ζ: Λ(s) = Λ(1−s), centre ½; y² = x³ − x: Λ(s) = Λ(2−s), centre 1, and Λ_E(s) ≠ Λ_E(1−s) | PARI (cypari 2.5.7, PARI 2.15.4) | same |
| scale-invariant candidates among 9 functions of (x, p) | 5 (xp, (xp)², sin(xp), ln(xp), xp + 1/xp): xp is not unique | `scale_invariant_candidates` |
| Noether balance for random J_R, J_B | 0.0 (J_G is defined as −(J_R+J_B)); the J_R/J_B ratio rises monotonically in σ, no extremum at ½ | `noether_by_construction` |
| \|ψ\| of the "standing wave" | 1 everywhere (a phase wave); a real standing wave has nodes | `phase_wave_has_no_node` |
| time for x to grow tenfold when ẋ = x | ln 10 = 2.3026 (not one Hubble time) | `decade_in_hubble_times` |
| E_Planck, T_Planck | 1.9561e+09 J, 1.4168e+32 K; the typed constants differ from scipy.constants by 3.1e-10; the Landauer ratio is ln 2 identically | `planck_checks` |

The gap A_PI − d*·ln 10 as a function of the typed d* (it is the rounding of d*, ACA-001; zero at d* = Ω/ln 10 = 0.2463072015):

| d* | A_PI − d*·ln 10 |
|---|---|
| 0.2460000000 | +7.074e-04 |
| 0.2461000000 | +4.771e-04 |
| 0.2463100000 | -6.444e-06 |
| 0.2463072015 | +0.000e+00 |
| 0.2464000000 | -2.137e-04 |

Ranks from PARI (`bsd_curve_table`); rank equals analytic rank on these four instances, which is a computed instance and not a proof of anything:

| curve | conductor | rank | analytic rank | rank typed in the engine | typed rank correct |
|---|---|---|---|---|---|
| `y²=x³−x` | 32 | 0 | 0 | 0 | yes |
| `y²+y=x³−x` | 37 | 1 | 1 | 1 | yes |
| `y²+y=x³−7x+6` | 5077 | 3 | 3 | 3 | yes |
| `y²=x³−x²−2x` | 96 | 0 | 0 | 1 | **no** |

The von Mangoldt explicit formula ψ(x) = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x⁻²) with the 3,066 bundled zeros against ψ(x) = Σ ln p (`explicit_formula_check`; the truncation error is the last column):

| x | ψ(x) | explicit formula | difference |
|---|---|---|---|
| 50.5 | 49.4854 | 49.4848 | +0.0006 |
| 100.5 | 94.0453 | 94.1138 | -0.0685 |
| 300.5 | 299.2323 | 299.2569 | -0.0246 |

The d* tower (`tower_weight_null`): of three weights the engine tried, log₂(dim+1) is closest to ln 10 (residual 0.316; linear 1.387, ln(dim+1) 0.925), not the linear one as the old derivation text said (corrected). A look-elsewhere count over thirteen simple weights (the family is chosen by this pass and is not exhaustive): the closest is 0.1574 from ln 10, and 59% of random targets in [1, 4] are reached as closely, so ln 10 is not singled out; no weight function was found.

### Claims (the author's statements; none has machinery in this engine)

| id | tier | claim | machinery |
|---|---|---|---|
| DC-1 | T1 | R̂_p† = B̂_p is the functional equation stated as an operator identity; Riemann and Fermat are two faces of one mark | none (no operator is built); ξ(s) = ξ(1−s) is computed in functional_equation_census() |
| DC-2 | T2 | the drop-outs (Yang–Mills, Berry–Keating, Noether, Navier–Stokes, Langlands, BSD) fall out of the two root constants | none; each function returns the table named in its banner (see OUTCOMES) |
| DC-3 | T3 | H_RB = Σ_p p^(−σ)[R̂_p ⊗ ∂̂ + ∂̂† ⊗ B̂_p] is what remains after the drop-outs | a definition; the code evaluates Σ_p p^(−½) over ten primes |
| DC-4 | T2 | at σ = 1 H_RB is a Yang–Mills gauge field | none |
| DC-5 | T2 | Navier–Stokes is H_RB with Im(ψ) = 0; the missing i is the apparent singularity | none; Tao 2016 (JAMS 29, 601–674) is blow-up for an averaged equation |
| DC-6 | T2 | the dark-matter halo is the Im(ψ) that Navier–Stokes dropped; the antinode of a galactic standing wave | none; phase_wave_has_no_node() computes the wave the code uses |
| DC-7 | T2 | Langlands is the gauge current J^μ at σ = 1 over the sedenion strata; e_k ↔ GL(k+1) | none (a label table) |
| DC-8 | T2 | BSD: rank(E) is the dimension of the Blue eigenspace at s = 1 | none; ranks are computed in bsd_curve_table() with PARI |
| DC-9 | T4 | σ = ½ is the equatorial node in radial complex spherical polar coordinates; the ½ is a Cartesian scar; the zeros settle there as Chladni sand | equidistance computed; the rest none. The Riemann hypothesis is reported verified in Lean (links in the wiki) |
| DC-10 | T4 | ∂̂_{∂M} is the Hamiltonian of the observer; its spectrum is the zero ordinates | none; observer_spectrum() returns the list it is given |
| DC-11 | T4 | consciousness inhabits the zero-divisor zone e₈–e₁₅ | none |
| DC-12 | T5 | ln is the Hubble constant of ℕ; H_BK and H_de Sitter are the same object | d ln x/dt = 1 computed (an identity); any exponential growth has constant ȧ/a |
| DC-13 | T5 | d*_ℝ + d*_ℂ + d*_ℍ + d*_𝕆 = ln 10 | residuals computed; no weight function found; tower_weight_null() gives no evidence |
| DC-14 | T5 | ħ_NN = d*; physical ħ is d* at the Planck scale; ħ and ln 2 are the quanta of action and of information | none; units differ (planck_checks) |

### Outcome of each function (the claim census of the pass)

| function | outcome |
|---|---|
| `riemann_equals_fermat` | HOLDS-WITH-CHANGE (Wiles/modularity: established; the "verified" check FAILS, T2; Frey line FAILS, T4; centres differ) |
| `yang_mills_dropout` | FAILS (RETRACTED, ACA-001 family): the rounding of d* |
| `berry_keating_dropout` | FAILS (RETRACTED, T4; ACA-007): xp is not unique under scale invariance |
| `noether_dropout` | FAILS (RETRACTED, T2): zero by the definition of J_G; no extremum at σ = ½ |
| `navier_stokes_dropout` | FAILS (RETRACTED, T5): the wave has no node; DC-5, DC-6 NO-MACHINERY |
| `langlands_dropout` | NO-MACHINERY (DC-7); the literal verified flag is retracted |
| `bsd_dropout` | HOLDS-WITH-CHANGE (one typed rank wrong, corrected; DC-8 NO-MACHINERY) |
| `h_rb_emergence` | NO-MACHINERY (DC-3 is a definition); the literal flag is retracted |
| `geometry_definition` | HOLDS (equidistance) / NO-MACHINERY (DC-9) |
| `geometric_observer` | FAILS (RETRACTED, T1): the spectrum is the input list; DC-10, DC-11 NO-MACHINERY |
| `ln_natural_unit` | HOLDS (d ln x/dt = 1; explicit formula) / FAILS (two lines retracted) / NO-MACHINERY (DC-12) |
| `d_star_tower_ln10` | HOLDS-WITH-CHANGE (residuals computed; the closest-hypothesis line corrected); OPEN (DC-13) |
| `planck_ln_connection` | HOLDS (E_Planck, T_Planck) / FAILS (ħ×ln 2 = E_P; ħ/d*) / NO-MACHINERY (DC-14) |

## Open

- CLAIMS DC-1 … DC-14 above have no machinery here; DC-13 (the d* tower sum equals ln 10) is OPEN with a computed null.
- The engine's constants: α is the CODATA 2018 value 1/137.035999084 (scipy carries a later one, 1/137.035999177); the code root `engine/constants.py` owns that constant, so the update belongs to its own pass.
- Cross-engine note for the `h_rb_hat` pass: its `euler_product` docstring says Σ_p G_p(σ) e^{it ln p} = ζ(σ + it); the Euler product is a product, and Σ_p p^(−s) is not ζ(s).
- Two lines that carried over from the claude.ai-era attribution (`"There is another Hamiltonian sitting here!?" — Claude.ai`) are kept as quoted; the date of that remark is not recorded.

## Gallery

`gallery/derivation_chain/` (index and five pages, raw Canvas 2D, no libraries, no network; `serve_gallery.sh`, port 8801; a 30-value self-check compares the JavaScript with `dc_data.js`, baked by `build_data.py` from this engine, mpmath and PARI): `canvas2d_conjugate_blind.html` (|ξ| against the truncated Euler product; the conjugate check), `canvas2d_gap_rounding.html` (the "gap" as a line in the typed d*), `canvas2d_tower_null.html` (thirteen weights, the look-elsewhere count), `canvas2d_curve_ranks.html` (four curves, ranks, the two functional-equation centres), `canvas2d_ln10_landscape.html` (ln 10 as a terraced cone in radial complex spherical polar coordinates, the four values of d*, an isometric rotatable view; the author's reading, a first draft; URL options `?view=top|side|iso&wk=1&ex=N&n=K&sp=0`).

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the chain from raw constants to the master equation (tiers 1–5) | compose the tier maps; the dropouts | 3 · ADD | LAURELIN | DEFINITIONAL | **FLAGGED** — deficit: is d*_ℝ+d*_ℂ+d*_ℍ+d*_𝕆 = ln(10) derivable, or coincidence? (d_star_tower_ln10, OPEN) |


Calibration (2026-08-28): this verdict agreed with the page's status at that date (**THEORETICAL**). The engine's status label is now **CONJECTURE:CALCULATED** (Clean House 2026-11-29, ACA-008); the calibration row is kept as the historical record.
