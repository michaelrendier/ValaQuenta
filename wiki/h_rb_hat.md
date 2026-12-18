# Engine: Σ_RB  RedBlue Summed Integral

<!-- engine-facts:begin -->
**Version:** 0.120 · **Confidence floor:** THEORETICAL · **Equations:** 16 · **Paper:** [section 4 of the engineering paper (engine 1)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [35 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/hrb/index.html) · **Toolbox:** [every equation with its parameters](toolbox/05_h_rb_hat.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

> d* faces (all four are needed to chart ln(10) in Universal Native Space):  
>   d*         = 0.24600          the value the code runs with (Boundary, σ_ζ=½ plane)  
>   d*_taut    = 0.246307201473  A_π/ln10, the Flow (radial unit)  
>   d*_RG      = dimension 8; numeric OPEN, no closed form  the Stability (centre r=0)  
>   d*_ln(10)  = 0.5671432904   d*_taut·ln10 = A_π, the Translator (log bridge)  
> Full story of d*: Ainulindale/wiki/17_alpha_omega_d_star.md; ~/.clauderc_canonical_maths @RCCM_FOUR_DSTAR; FourthAgePapers/DStarRG  


**Module:** `engines/operators/h_rb_hat/`  
**Notebooks:** [h_rb_hat/01_fermat_riemann_dual_currents.ipynb](../notebooks/h_rb_hat/01_fermat_riemann_dual_currents.ipynb)  
**Claim:** One summed integral Σ_RB, evaluated at different σ, reproduces GR (σ=2), Yang-Mills (σ=1), QM (σ=½) and Riemann (σ=½) as facets.


**Reference:** every equation with its parameters — [toolbox](toolbox/05_h_rb_hat.md) · API — [h_rb_hat](https://michaelrendier.github.io/ValaQuenta/api/engines/operators/h_rb_hat.html). This page is the record; it holds no API.

---

## Clean House 2026-12-17 (supersedes the tier column and the two statements below where they differ)

Labels now: `euler_product` ESTABLISHED; `self_adjoint_demonstration`, `sigma_rb_baseline` OPEN; every other equation THEORETICAL.

| Claim | Outcome | Measured |
|---|---|---|
| J_red + J_blue + J_3 = 0 (`facet_noether`) | FAILS | −0.8263 at x = p = 1; `balance_zero` False |
| the balance is zero on the critical line (`sigma_rb_term`) | FAILS | the balance does not depend on σ |
| E_Red = E_Blue at σ = ½ (`sigma_rb_baseline`) | FAILS as stated | −2.748 at x = p = 1 |
| `self_adjoint_demonstration` shows self-adjointness preserves truth | NO-MACHINERY | no operator or inner product is computed |
| the facet theories project out of Σ_RB | NO-MACHINERY | only the coupling sums are computed; `kappa` is unused |

Tests: `tests/test_h_rb_hat_claims.py`.

## What it computes

Σ_RB = Σ_p p^{-σ} [R̂_p ⊗ ∂̂_∂M + ∂̂_∂M† ⊗ B̂_p]. The RedBlue Summed Integral. The Boundary Generator. The Σ is the summation sign. The RB is Red-Blue. The existence of a distinction. Facet projections: GR (σ=2), Yang-Mills (σ=1), QM/RH (σ=½), NS (σ=1, Im=0), Noether (boundary invariant), Fermat (forbidden zone). All six open Clay Millennium Problems project from this operator.

The facet equations are the substance: each returns the σ it lives at and its coupling sum. QM and Riemann both return σ=0.5 with coupling sum 4.9896332508 — the same number, which is the module's central claim.

`facet_fermat` is the interesting one: it returns σ='< ½ (forbidden zone)'. Fermat is not a facet at a value of σ, it is the statement that a region of σ is unreachable.

`self_adjoint_demonstration` is ESTABLISHED and states the operative principle: self-adjointness preserves truth, not form.

## Results — run 2026-07-28

16/16 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `euler_product` | ESTABLISHED | ✓ | {'result': (583.7119433744068+0j), 'magnitude': 583.7119433744068} |
| `facet_fermat` | ESTABLISHED | ✓ | {'facet': "Fermat's Last Theorem", 'sigma': '< ½ (forbidden zone)', 'theorem': 'No aⁿ + … |
| `facet_gr` | ESTABLISHED | ✓ | {'facet': 'General Relativity', 'sigma': 2.0, 'coupling_sum': 0.4497032182086859, 'actio… |
| `facet_noether` | ESTABLISHED | ✓ | {'facet': 'Noether Current', 'sigma': 'all σ', 'theorem': 'Every continuous symmetry → o… |
| `facet_qm` | ESTABLISHED | ✓ | {'facet': 'Quantum Mechanics', 'sigma': 0.5, 'coupling_sum': 4.989633250806095, 'equatio… |
| `oblique_crank` | ESTABLISHED | ✓ | {'identification': 'The Witches Hat half-angle IS the oblique crank throw', 'crank_throw… |
| `precession_stroke` | ESTABLISHED | ✓ | {'identification': 'Precession revolution = L_(I\|O) cycle (one complete I→O→I)', 'half_… |
| `self_adjoint_demonstration` | ESTABLISHED | ✓ | {'statement': 'Self-adjointness preserves truth, not form.', '1_equals_1': 1, '1_factori… |
| `sigma_rb_baseline` | ESTABLISHED | ✓ | {'engine': 'SIGMA_RB', 'sigma': 0.5, 'coupling_sum': 4.989633250806095, 'forcing_conditi… |
| `trine_configuration` | ESTABLISHED | ✓ | {'identification': 'Three quantum-force levels = three Wankel faces = trine', 'sigma_lev… |
| `dark_matter_halo` | THEORETICAL | ✓ | {'galaxy_size_ly': 50000.0, 'period_yr': 100000.0, 'frequency_per_yr': 1e-05, 'wavelengt… |
| `facet_navier_stokes` | THEORETICAL | ✓ | {'facet': 'Navier-Stokes', 'sigma': 1.0, 'imaginary': 0.0, 'coupling_sum': 1.74286691688… |
| `facet_riemann` | THEORETICAL | ✓ | {'facet': 'Riemann Zeta / Berry-Keating', 'sigma': 0.5, 'coupling_sum': 4.98963325080609… |
| `facet_yang_mills` | THEORETICAL | ✓ | {'facet': 'Yang-Mills / Standard Model', 'sigma': 1.0, 'coupling_sum': 1.742866916886003… |
| `sigma_phase_diagram` | THEORETICAL | ✓ | {'diagram': [{'sigma': 0.0, 'theory': 'Trivial / Poincaré', 'euler_mag': 1.0, 'euler_re'… |
| `sigma_rb_evaluate` | THEORETICAL | ✓ | {'sigma': 0.5, 'x': 1.0, 'p_momentum': 1.0, 'n_primes': 20, 'terms': [{'prime': 2, 'sigm… |

## Open

- Roughly half this module is THEORETICAL, including the σ phase diagram and the Navier-Stokes facet.
- `dark_matter_halo` produces a galactic period from a 50,000 ly galaxy; it is a consistency check, not an independent measurement.

---

## Generational Lineage calibration

The piece-by-piece decomposition of the equation against the tier-0 floor (shape match, the one divergence) is narrative and lives in [Ainulindale wiki 14 §9](https://github.com/michaelrendier/Ainulindale/blob/main/wiki/14_redblue_hamiltonian.md). Moved 2026-11-25.

## The scalar output over σ, 0 to 1,000,000 (added 2026-12-02; nothing above changed)

`maths.sigma_rb_evaluate` at (x, p, g₂, g₃) = (1, 1, 1, 0) returns (3061/1200)·Σ_p p^(−σ): the σ-dependence of the scalar output is entirely the prime sum (tests S1–S9, `ValaQuenta/Testing/test_h_rb_hat_scale.py`). A summary (full table, graph, constants object and the F = ma derivation: `Ainulindale/wiki/150_the_scalar_output_of_h_rb_hat_and_the_irrational_constants.md`):

| σ | output, N = 20 | N = 100,000 | exact (σ > 1) |
|---|---|---|---|
| 0 | 51.0167 | 255083.0 | diverges |
| 0.5 | 12.7277 | 501.117 | diverges |
| 1 | 4.44576 | 7.41309 | diverges |
| 2 | 1.14712 | 1.15361 | 1.15361 |
| 5 | 0.0912051 | 0.0912051 | 0.0912051 |
| 10 | 0.00253452 | 0.00253452 | 0.00253452 |
| 100 | 2.01225e-30 | 2.01225e-30 | 2.01225e-30 |
| 1000 | 2.3806e-301 | 2.3806e-301 | 2.3806e-301 |
| 10000 | 1.27857e-3010 | 1.27857e-3010 | 1.27857e-3010 |
| 100000 | 2.55338e-30103 | 2.55338e-30103 | 2.55338e-30103 |
| 1e+06 | 2.57643e-301030 | 2.57643e-301030 | 2.57643e-301030 |

* The sum converges only for σ > 1 (exact limit: the prime zeta function); at σ ≤ 1 it diverges with N (σ = 1 like ln ln N); **σ = ½ is not special in the scalar evaluation**: the module's `balance` / `on_critical_line` depend on (x, p), not σ (anomaly, S2).
* −ln(output)/σ → ln 2 as σ → ∞: the p = 2 term is the ground state of the prime sum.
* F = ma: the facet energy H = G(xπ + π²/2 + ℘(x)), G = p^(−σ), has the Hamilton flow x″ = G²(x − ℘′(x)): Newton's law with m = 1 at clock rate G; the blue term alone gives −℘′ (S5, S5b). It is derived from the energy, not a factor of it.
* On the real axis the sedenion scalar object is C = α e₀, Ĥ_RB = Ĥ_BR = α I and J_red + J_blue = 0 (lift B, S6).
* The log-primes ln p are the independent unit axes (integer exponent coordinates) of the terms p^(−σ) = e^(−σ ln p) (S8); among 20 listed constants only √5 = 2φ − 1, ln 10 = ln 2 + ln 5 and (multiplicatively) d* = Ω/ln 10 are relations (S7).
