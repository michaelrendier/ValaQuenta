# Engine: H_NN  Berry-Keating Operator

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** OPEN · **Equations:** 8 · **Paper:** [section 16 of the engineering paper (engine 13)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Toolbox:** [every equation with its parameters](toolbox/06_berry_keating.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/riemann_and_primes/berry_keating/`  
**Notebooks:** [core/07_berry_keating.ipynb](../notebooks/core/07_berry_keating.ipynb)  
**Claim:** d* is a spectral floor read off H=xp, not a fitted constant. d*·ln(10) lands near A_PI and the residue is the onset residual.


**Reference:** every equation with its parameters — [toolbox](toolbox/06_berry_keating.md) · API — [berry_keating](https://michaelrendier.github.io/ValaQuenta/api/engines/riemann_and_primes/berry_keating.html). This page is the record; it holds no API.

---

## What it computes

> **Clean House 2026-11-29 (ACA-007): read this first.** What this engine computes: the spectrum of the symmetric xp operator on a periodic box in ln x is 2πħk/L (spacing 2πħ/L → 0 as the box grows: continuous in the limit, no ladder); the cutoff phase-space count (E/2π)(ln(E/2π) − 1) + 1 minus the Riemann–von Mangoldt smooth count θ(E)/π + 1 is 0.12487, 0.12497, 0.124993, 0.124998 at E = 50, 200, 1000, 3000 (tends to 1/8 from below), and the cutoff product ℓxℓp = 2πħ is an input. What is retracted and kept: `h_nn_eigenvalues` (a harmonic-oscillator ladder given as the xp spectrum), `xp_spectrum_discrete` (a hyperbola called a torus, E an input), the "RESOLVED / Wiles" label on the T map (no code behind it), and the 0.000707 "gap" with its candidate searches (the rounding of d*, ACA-001). The engine does not decide the Riemann hypothesis; it computes the quantities named, from a data file of 3,066 zeros. Record: `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-007), `INFRACTIONS.md`, `tests/test_berry_keating.py`.

H_NN candidate xp operator. d* gap workbench (gap=0.000707, RETRACTED: the rounding of d*). T coordinate map scaffold. Open Problems 2 & 3.

`d_star_gap_report` and `gap_candidates` are the honest core of this module: they enumerate candidate expressions for d* and report the residual of each, rather than selecting the one that lands closest. The tautological candidate `Omega/ln(10)` reproduces d* to 5 significant figures by construction — it is listed as a candidate precisely so that it is visible as circular, not quietly used as a derivation.

## Results — run 2026-07-28

6/6 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `T_map` | OPEN | ✓ | {'x': 1.0, 'd_star': 0.246, 'ln_x': 0.0, 'phase': 0.0, 'T_re': 1.0, 'T_im': 0.0, 'T_mod'… |
| `T_map_trajectory` | OPEN | ✓ | {'trajectory': [{'x': 0.1, 'd_star': 0.246, 'ln_x': -2.3025850929940455, 'phase': -0.566… |
| `d_star_gap_report` | OPEN | ✓ | {'d_star_spec': 0.246, 'd_star_taut': 0.24630720147342253, 'ln_10': 2.302585092994046, '… |
| `gap_candidates` | OPEN | ✓ | [{'expression': 'Omega/ln(10)', 'value': 0.24630720147342253, 'x_ln10': 0.56714329040978… |
| `h_nn_eigenvalues` | OPEN | ✓ | {'hbar_nn': 0.1, 'eigenvalues': [0.05, 0.15000000000000002, 0.25, 0.35000000000000003, 0… |
| `xp_spectrum` | OPEN | ✓ | {'x_values': [0.1, 0.2571428571428571, 0.41428571428571426, 0.5714285714285715, 0.728571… |

## Open

- The module's confidence floor is OPEN and stays OPEN. d* = 0.24600 (ACA-001: this is the Higgs VEV in TeV rounded, not a spectral computation of this engine); the earlier line here ("quoted from the BK spectral computation") is retracted and kept in `INFRACTIONS.md`.
- Why ln(10) rather than any other base. See derivation_chain `d_star_tower_ln10`, which is also marked OPEN.

---

## Computed, 2026-11-29

| quantity | how it is computed | value |
|---|---|---|
| spacing of the xp spectrum on a periodic log-box, L = 10, 20, 40 | discrete Fourier frequencies of −iħ∂ᵤ | 0.6283, 0.3142, 0.1571 (= 2πħ/L) |
| cutoff count minus smooth zero count, E = 50, 200, 1000, 3000 | area(x > ℓx, p > ℓp, xp < E)/(2πħ) minus θ(E)/π + 1 (mpmath) | 0.12487, 0.12497, 0.124993, 0.124998 |
| zeros ≤ E, E = 50, 200, 1000, 3000 | the bundled data file (3,066 zeros) | 10, 79, 649, 2469 |
| cutoff product changed from 2πħ to 3 | same area | difference > 10 at E = 1000 (the 1/8 follows the chosen cell) |

## The clock is built in — H = xp needs no camshaft (2026-08-31)

*CLAIM (the author's reading, 2026-08-31; none of it is computed by this engine). The paragraphs below are kept as written.*

`H = xp` generates the dilation flow `x → eᵗx`. **The flow IS the clock** —
there is no external timing signal, the way a Wankel has no camshaft: port
timing is a consequence of geometry. The timing structure is the **4 : 3**: the
four faces of `d*` (Boundary / Stability / Flow / Translator) against the three
of Lambert W (`A_π`, the rotor faces). `lcm(4,3) = 12` — the phase never
repeats before twelve, so the semiclassical orbit precesses (the "flowers")
instead of closing.

**The EM-side reading — the Cymatic Nodal Line.** `RiemannHypothesisProof`
PAPER.md §6.3.1: `σ_RB` is the hypercomplex Riemann–Silberstein vector, so the
RedBlue field is Maxwell (`i ∂_t F = c ∇×F`, `Re F` = E, `Im F` = cB). `σ = ½`
is the line on which the functional-equation reflection is amplitude-perfect
(`|ξ(s)| = |ξ(1−s)|`), making the field a **pure standing wave** whose nodes are
the zeros — a Chladni figure. The **onset residual `Δ`** is then the width of the
first band above that nodal line: the first stroke of the same engine, the
ignition impulse of recombination (`wiki/inductive_onset_residual.md` §"The gap is the first
motion"). *[RETRACTED 2026-11-29, ACA-011: that section no longer exists; Δ is the rounding of the typed d*, with no recombination quantity in it. Text kept.]* Third bearing on `Re(s) = ½`, alongside Courant `Y₁⁰` and the
vanishing Noether current — none closes C1.

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the spectral coordinate d* = 0.24600 | the H = xp spectral floor | 2 · SCALE | MINGLING | DEFINITIONAL | **FLAGGED** — deficit: is d* = 0.24600 exact, or an approximation to something else? |


Calibration: this verdict agrees with the page's stated status (**OPEN**).
