# Engine: Clay Millennium Problems — Σ_RB derivations

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** OPEN · **Equations:** 49 · **Paper:** [section 21 of the engineering paper (engine 18)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [the Clay Millennium Problems gallery](https://michaelrendier.github.io/ValaQuenta/gallery/clay_millennium/index.html) (a gallery of its own) · **Toolbox:** [every equation with its parameters](toolbox/12_clay_millennium.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/riemann_and_primes/clay_millennium/`  
**Notebooks:** [core/12_clay_millennium.ipynb](../notebooks/core/12_clay_millennium.ipynb)  
**Claim:** The seven Clay problems, each with its statement, a label on every step and computations. One is a theorem (Poincaré, Perelman, cited); six are open. The earlier Σ_RB derivations are retracted and kept (ACA-012 to ACA-018).


**Reference:** every equation with its parameters — [toolbox](toolbox/12_clay_millennium.md) · API — [clay_millennium](https://michaelrendier.github.io/ValaQuenta/api/engines/riemann_and_primes/clay_millennium.html). This page is the record; it holds no API.

---

> **Clean House 2026-11-29 (ACA-012 and following).** The engine is being updated one problem at a time, each with its own paper (`paper/clay/<problem>/PAPER.md`), its own code flow chart beside it, and a box in the gallery (`gallery/clay_millennium/`: the statement of the problem, then its visualizations). **Riemann, Yang–Mills, Navier–Stokes and P versus NP are done**;  P versus NP, Hodge, Birch and Swinnerton-Dyer and Poincaré follow. Tests: `tests/test_clay_millennium.py`.

## Riemann (rebuilt 2026-11-29 from `RiemannHypothesisProof`)

`riemann_hypothesis()` now returns the statement, the label of each step of the argument (`RH_STEPS`; step 4, a self-adjoint operator whose spectrum is the zeros, is **OPEN**) and these computed blocks (mpmath; the RHP ledger when that repository is on the machine):

| function | computes | result |
|---|---|---|
| `rh_pi_factor_symmetry` | \|Ξ(s) − Ξ(1−s)\| with and without π^(−s/2) | 1e-33 with π; 1e-5 to 1.5 without |
| `rh_zero_phase` | θ(γₙ)/π − (n−1) over the first 30 zeros | mean −0.501, sd 0.18; spacing 0.981 of Riemann–von Mangoldt |
| `rh_gram_points` | Gram points to t = 300 and the failures of Gram's law | 137 points; failures at n = 126 (t = 282.4547) and 134 |
| `rh_flow_sign` | parity and sign of the flow of ξ′/ξ on a 600-point grid | parity 2e-14; 0 violations; minimum u/(σ−½) 0.0463 |
| `rh_hadamard_heartbeat` | Σ 1/ρ against 1 + γ_E/2 − ½ ln 4π | agreement 2e-5; the first zero holds 21.6% |
| `rh_cayley_equator` | \|w\| − 1 at the zeros for w = (s−1)/s | 2e-16 (a coordinate identity) |
| `rh_ledger` | the 14 identities of `rhp/ledger.py` | 14 of 14 |

The earlier master function and its four sub-functions (`rh_proof_stone`, `rh_proof_wiles_conjugate`, `rh_noether_balance_scan`, `rh_spectral_decomposition`, `riemann_hypothesis_before_2026_11_29`) are **RETRACTED (ACA-012)** and kept with a `retracted` key, the old confidence as `confidence_before_2026_11_29`, and a banner. Not built (listed in `RH_NOT_BUILT`): the RHP pathways P1–P5, the Zipper, the limaçon fit and the orthogonality test. Paper: [`paper/clay/riemann/PAPER.md`](../paper/clay/riemann/PAPER.md); code flow chart: `paper/clay/riemann/riemann_flow.svg`; gallery: five pages (epicycles, landscape, staircase, Hardy trace, GUE spacings).

## Yang–Mills (rebuilt 2026-11-29)

`yang_mills_mass_gap()` now returns the statement (Jaffe–Witten), the label of each step (`YM_STEPS`: 1 classical Yang–Mills and instantons, 2 asymptotic freedom, 3 lattice regularisation and the area law are computed; **4 the continuum quantum theory on R⁴ and 5 the mass gap are OPEN**) and these computations:

| function | computes | result |
|---|---|---|
| `ym_instanton` | the BPST instanton: F from the potential against the closed form, self-duality, S = ¼∫F², Q | 6e-11; 0; S = 78.9568 = 8π²; Q = 1 |
| `ym_running_coupling` | one-loop g²(μ), b₀ = 11N/(48π²), Λ | g² falls with μ; Λ invariant to 2e-18 |
| `ym_u1_2d` | 2D U(1) Wilson loops, exact (I₁/I₀)^(RT) against Monte Carlo | eight loops within about 1σ; σa² = 0.5173 at β = 1.5 |
| `ym_su2_lattice` | SU(2) lattice Metropolis, d = 2 (exact I₂/I₁) and d = 4 | 2D plaquette −0.9σ at β = 1; 4D plaquette 0.358 at β = 1.5, loops fall with area |
| `ym_strong_coupling` | leading strong coupling: plaquette β/4, σa² = −ln(β/4) | 4D at β = 1: 0.248 against 0.25 |

The earlier derivation of a gap from G_p(1) = p⁻¹ > 0 (`yang_mills_mass_gap_before_2026_11_29`) is **RETRACTED (ACA-013)**, kept with a `retracted` key, the old confidence and a banner. Not built (`YM_NOT_BUILT`): a glueball mass from lattice correlators, a continuum extrapolation, SU(3), a Hamiltonian spectrum. Paper: [`paper/clay/yangmills/PAPER.md`](../paper/clay/yangmills/PAPER.md); chart: `paper/clay/yangmills/yangmills_flow.svg`.

## Navier–Stokes (rebuilt 2026-11-29)

`navier_stokes_existence()` now returns the statement (Fefferman), the label of each step (`NS_STEPS`: 1 the equations and their scaling, 4 two-dimensional smoothness, Taylor–Green and Burgers are computed; 2 Leray, 3 Caffarelli–Kohn–Nirenberg and 6 Tao are **cited, not recomputed**; **5, three-dimensional global regularity or blow-up, is OPEN**) and these computations:

| function | computes | result |
|---|---|---|
| `ns_taylor_green_2d` | the exact 2D Taylor–Green solution: residual of the equations, energy decay | 5e-9; rate 0.4000 = 4ν |
| `ns_burgers`, `ns_burgers_exact`, `ns_burgers_slope` | viscous Burgers: a spectral solver against the exact Cole–Hopf/Bessel series; the largest slope | 2.2e-7 (ν = 0.05); finite slope, growing as ν falls; inviscid shock time 1 |
| `ns_tg3d` | 3D Taylor–Green, pseudo-spectral RK4: dE/dt = −2νZ, nonlinear transfer, divergence, spectra | 2e-4; 6e-18; 4e-17; E(0) = 1/8 |
| `ns_vorticity_2d` | 2D decaying turbulence: snapshots, energy and enstrophy | enstrophy non-increasing |
| `ns_scaling` | the exponent 1 − 3/p of the L^p norm under u → λu(λx, λ²t) | L³ critical; energy exponent −1/2 |

The earlier derivation (NS as "Yang–Mills minus i", the eddy period from the speed of sound) is **RETRACTED (ACA-014)**: `navier_stokes_existence_before_2026_11_29`, kept with a `retracted` key, the old confidence and a banner. Not built (`NS_NOT_BUILT`): a 3D singularity search, a high-resolution Beale–Kato–Majda study, an inertial-range spectrum, Tao's averaged equation. Paper: [`paper/clay/navierstokes/PAPER.md`](../paper/clay/navierstokes/PAPER.md).

## P versus NP (rebuilt 2026-11-29)

`p_vs_np()` now returns the statement (Cook), the label of each step (`PNP_STEPS`: 1 the definitions of P and NP, 2 Cook–Levin and 6 the three barriers are **cited, not recomputed** (`PNP_KNOWN`); 3 the cost of verification and 4 the random-3-SAT threshold are computed; **5, P = NP or not, is OPEN**) and these computations:

| function | computes | result |
|---|---|---|
| `sat_random_3sat`, `_mulberry32` | a seeded random 3-SAT instance (the gallery reproduces it in JavaScript) | first outputs pinned |
| `sat_verify` | checking a certificate | at most 3m literal evaluations |
| `sat_dpll` | a deterministic DPLL solver with the search tree | agrees with enumeration on 39 instances |
| `sat_count_models` | models by enumeration and by counting DPLL | agree |
| `sat_phase_transition` | satisfiable fraction and median effort against m/n | the fraction falls through 1/2 at 4.64, 4.54, 4.40 for n = 20, 30, 40 (gallery bake); the effort peaks there |
| `sat_walksat`, `sat_landscape` | local search and the energy landscape on the hypercube | minima counted |

The earlier definition (P = what the Red channel solves, NP = what the Blue channel needs, "adjointness preserves truth, not cost, so P ≠ NP") is **RETRACTED (ACA-015)**: `p_vs_np_before_2026_11_29`, kept with a `retracted` key, the old confidence and a banner. Not built (`PNP_NOT_BUILT`): a lower bound, a polynomial algorithm, CDCL, survey propagation. Paper: [`paper/clay/pnp/PAPER.md`](../paper/clay/pnp/PAPER.md).

## Hodge (rebuilt 2026-11-29)

`hodge_conjecture()` now returns the statement (Deligne, Clay), the label of each step (`HODGE_STEPS`: 1–3 the decomposition and the definition of a Hodge class, 4 Lefschetz (1,1) and dimension at most 3, 6 the failure of the integral version, **cited**, not recomputed (`HODGE_KNOWN`); 5 the Fermat counts are computed; **7, every Hodge class of degree 2k with 2 ≤ k ≤ dim X − 2 algebraic, is OPEN**) and these computations:

| function | computes | result |
|---|---|---|
| `hodge_hypersurface` | Hodge numbers of a smooth hypersurface from Griffiths' Jacobian ring (`_jacobian_ring_dims`) | Euler characteristic equals the Chern-class value in 50 cases; K3 h^{1,1} = 20, quintic threefold h^{1,2} = 101, cubic fourfold h^{2,2} = 21 |
| `hodge_fermat_classes` | rational Hodge classes of a Fermat hypersurface by counting Galois orbits of characters | cubic surface rank 7, quartic K3 rank 20 = h^{1,1}, cubic fourfold 21; quintic surface 37 of 45 (8 dimensions of type (1,1) in no rational class) |
| `hodge_exe` | Hodge classes of E × E by an integer-relation search | rank 3 generically, 4 with complex multiplication (τ = i, e^{2πi/3}, i√2, (1+i√7)/2 checked) |
| `hodge_cm_depth` | the landscape over τ of the smallest \|c₀ + c₁τ + c₂τ²\| | exact valleys at CM points |

The earlier derivation (one algebraic cycle per prime, rational coupling G_p(1) = 1/p giving rational Hodge classes, Red/Blue as H^{p,q}/H^{q,p}) is **RETRACTED (ACA-016)**: `hodge_conjecture_before_2026_11_29`, kept with a `retracted` key, the old confidence and a banner. Not built (`HODGE_NOT_BUILT`): a proof or counterexample outside the known families, explicit cycles on the Fermat varieties, Mumford–Tate groups, Deligne's absolute classes. Paper: [`paper/clay/hodge/PAPER.md`](../paper/clay/hodge/PAPER.md). Gallery: five pages in the Hodge box (torus, diamond, Jacobian ring, Fermat ranks, landscape).

## Birch and Swinnerton-Dyer (rebuilt 2026-11-29)

`birch_swinnerton_dyer()` now returns the statement (Wiles, Clay), the label of each step (`BSD_STEPS`: 1 Mordell, 2 modularity and the functional equation (cited; the continuation is computed), 5 the Gross–Zagier/Kolyvagin cases are **cited, not recomputed** (`BSD_KNOWN`); 3, 4 and 6, the analytic rank, the points and the leading-coefficient formula, are computed for four curves; **7, rank = analytic rank for every curve, is OPEN**) and these computations (pure Python and mpmath, no PARI):

| function | computes | result |
|---|---|---|
| `ec_ap`, `ec_an` | traces a_p by point counts; the Dirichlet coefficients of L | 37a1: −2, −3, −2, −1, −5, −2 |
| `ec_root_number`, `ec_completed_l`, `ec_l_value` | the completed L-function, the root number found from the independence of the cut-off | w = +1, −1, +1, −1 for 11a3, 37a1, 389a1, 5077a1 |
| `ec_analytic_rank` | order of vanishing at s = 1 and L^(r)(1)/r! by Cauchy's formula | 0, 1, 2, 3 and 0.2538419, 0.3059998, 0.7593165, 1.7318499 |
| `ec_points`, `ec_canonical_height`, `ec_regulator` | rational points by search, heights by doubling in exact arithmetic | regulators 0.0511114, 0.152459, 0.417143 |
| `ec_real_period`, `ec_tamagawa`, `ec_torsion` | Ω by quadrature, c_p, torsion | Ω = 6.3460465, 5.9869173, 4.9804251, 4.1516880; torsion 5, 1, 1, 1 |
| `ec_bsd` | the quotient L^(r)(1)/r! · |tors|² / (Ω Reg ∏c) | 1.000000000, 1.000000002, 1.0000052, 1.0000004 (Ш of order 1) |
| `ec_np_growth` | the 1965 growth of ∏ N_p/p and its slope in log log x | 0.10, 1.07, 2.11, 3.41 at 30,000 primes (rank 3: 2.88 at 8,000) |

The earlier derivation (L(E, s) as a Blue Euler product; rank as a Blue eigenspace) is **RETRACTED (ACA-017)**: `birch_swinnerton_dyer_before_2026_11_29`, kept with a `retracted` key, the old confidence and a banner. Not built (`BSD_NOT_BUILT`): descent, additive reduction, composite conductors, Heegner points, the p-adic L-function. Paper: [`paper/clay/bsd/PAPER.md`](../paper/clay/bsd/PAPER.md). Gallery: five pages in the BSD box (chord and rational points, L-function near s = 1, growth, both sides, Hasse landscape).

## Poincaré (rebuilt 2026-11-29; a theorem, cited)

`poincare_conjecture()` now returns the statement (Milnor, Clay), the label of each step (`PC_STEPS`; the theorem, step 6, is **cited, not recomputed**: Perelman 2002–2003, Clay prize declined 2010; `PC_KNOWN`) and computations around it:

| function | computes | result |
|---|---|---|
| `pc_todd_coxeter` | the order of a group from a presentation by coset enumeration, with the coset table | orders 1, 5, 12, 8, 24, 48, 120 for S³, L(5,1), L(12,1), Q8, 2T, 2O, 2I |
| `pc_smith_invariants`, `pc_abelianization` | H₁ by Smith normal form of the relator exponent matrix | 2I (the Poincaré homology sphere): H₁ = 0, order 120 |
| `pc_round_sphere` | the round 3-sphere under Ricci flow in closed form, Hamilton's volume identity | r² = r₀² − 4t, T = r₀²/4 |
| `pc_ricci_flow` | a rotationally symmetric metric on S² × S¹ (periodic grid, Runge–Kutta): the shrinking cylinder, a neckpinch | cylinder exact to 2e-14; neck dφ²/dt = −1.88 against −2; R from 41 to 2064 |

The earlier derivation (the Ricci flow as the Σ_RB coupling flow, "validates the framework") is **RETRACTED (ACA-018)**: `poincare_conjecture_before_2026_11_29`, kept with a `retracted` key, the old confidence and a banner. Not built (`PC_NOT_BUILT`): Ricci flow with surgery, Perelman's entropy, geometrisation, the S³ poles (a first solver was unstable there). Paper: [`paper/clay/poincare/PAPER.md`](../paper/clay/poincare/PAPER.md). Gallery: five pages in the Poincaré box (loops, neck, landscape, Cayley graph, homology).

## What it computes

All 7 Clay Millennium Problems derived from Σ_RB. RH engine: two independent proofs (Stone / Wiles conjugate), Noether balance scan, spectral decomposition + onset residual. Poincaré (SOLVED) and FLT (Wiles 1995) validate the framework. 6 open problems: RH, Yang-Mills, NS, P/NP, Hodge, BSD.

This module is a **map, not a proof**. `clay_summary` reports `solved: 1, open: 6` — the one solved problem is Poincaré, and it was solved by Perelman, not here. The module's value is that it states each problem in Σ_RB terms and names the σ facet it would live at.

`rh_noether_balance_scan` is the only equation in the module tagged COMPUTATIONAL rather than THEORETICAL: it runs an actual scan of G_p(σ)/G_p(1−σ) = p^{1−2σ} and confirms the ratio is 1 only at σ=½.

## Results — run 2026-07-28

12/12 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `poincare_conjecture` | ESTABLISHED | ✓ | {'problem': 'Poincaré Conjecture', 'clay_number': 7, 'prize': '$1,000,000 (declined)', '… |
| `rh_noether_balance_scan` | COMPUTATIONAL | ✓ | {'test_A_method': 'G_p(σ)/G_p(1−σ) = p^{1−2σ}; ratio = 1 iff σ=½', 'scan_A': [{'sigma': … |
| `birch_swinnerton_dyer` | THEORETICAL | ✓ | {'problem': 'Birch and Swinnerton-Dyer', 'clay_number': 6, 'prize': '$1,000,000', 'statu… |
| `clay_summary` | THEORETICAL | ✓ | {'total': 7, 'open': 6, 'solved': 1, 'problems': [{'number': 1, 'name': 'Riemann Hypothe… |
| `hodge_conjecture` | THEORETICAL | ✓ | {'problem': 'Hodge Conjecture', 'clay_number': 5, 'prize': '$1,000,000', 'status': 'OPEN… |
| `navier_stokes` | THEORETICAL | ✓ | {'problem': 'Navier-Stokes Existence and Smoothness', 'clay_number': 3, 'prize': '$1,000… |
| `p_vs_np` | THEORETICAL | ✓ | {'problem': 'P vs NP', 'clay_number': 4, 'prize': '$1,000,000', 'status': 'OPEN', 'state… |
| `rh_proof_stone` | THEORETICAL | ✓ | {'proof': "I — Stone's theorem", 'template': 'Poincaré (SOLVED): trivial Σ_RB → S³. RH: … |
| `rh_proof_wiles_conjugate` | THEORETICAL | ✓ | {'proof': 'II — Wiles Modularity Theorem (conjugate)', 'two_solved_certs': ['Poincaré (P… |
| `rh_spectral_decomposition` | THEORETICAL | ✓ | {'explicit_formula': 'ψ(x) = x − Σ_ρ x^ρ/ρ − ln(2π) − ½ln(1−x⁻²)', 'x_value': 10.0, 'psi… |
| `riemann_hypothesis` | THEORETICAL | ✓ | {'problem': 'Riemann Hypothesis', 'clay_number': 1, 'prize': '$1,000,000', 'status': 'OP… |
| `yang_mills_mass_gap` | THEORETICAL | ✓ | {'problem': 'Yang-Mills Existence and Mass Gap', 'clay_number': 2, 'prize': '$1,000,000'… |

## Open

- Six of seven remain open. Nothing in this module is submitted as a Clay proof.
- `rh_proof_stone` and `rh_proof_wiles_conjugate` are labelled 'proof' in their result dicts. They are proof *templates* — derivation routes — and the THEORETICAL tier is the operative label.

---

## Generational lineage of the seven — the bones (2026-08-28)

A separate engine — `SedenionFactoralRelativity/engine/clay.py` (`python3 -m
engine.clay`) — runs each problem through the generational-lineage / ADD·SCALE·
SIGN / Two-Trees decomposition, **Poincaré as the control**. A curated
structural mapping with a consistency checker (`check_consistency()`, I1–I5, all
hold), **not** a derivation. Two factoring methods added:
`descriptive_or_definitional`, `import_deficit` (SFR README §4.12).

| # | problem | status | tier·root | Two Trees | kind | verdict |
|---|---|---|---|---|---|---|
| 7 | Poincaré | SOLVED | 1·SCALE | TELPERION | **DEFINITIONAL** | CONTROL |
| 1 | Riemann Hypothesis | OPEN | 2·SIGN | MINGLING | DESCRIPTIVE | CONFIRM |
| 2 | Yang–Mills mass gap | OPEN | 3·ADD | MINGLING | DESCRIPTIVE | CONFIRM |
| 3 | Navier–Stokes | OPEN | 1·SCALE | LAURELIN | DESCRIPTIVE | CONFOUND |
| 4 | P vs NP | OPEN | 3·ADD | LAURELIN | DESCRIPTIVE | CONFIRM |
| 5 | Hodge | OPEN | 3·SIGN | LAURELIN | DESCRIPTIVE | CONFOUND |
| 6 | Birch–Swinnerton-Dyer | OPEN | 3·ADD | MINGLING | DESCRIPTIVE | CONFIRM |

**The bone.** Poincaré is the *only* one whose central tool is DEFINITIONAL
(Ricci flow constructs the diffeomorphism; nothing imported) and whose lineage
terminates. Every open problem has a DESCRIPTIVE central object that imports
**exactly one** piece — and that import **is** the open problem:
RH → the zero-set locus (C1); Yang–Mills → the `10³` factor in `GAP ≈
1/(1000√2)`; Navier–Stokes → the discarded Blue channel (`i → 0`); P vs NP → the
non-commutativity ⇒ complexity bridge; Hodge → the missing cycles; BSD → the
`r ≥ 2` construction. **A problem is open exactly when it is described but not
constructed.** Full output: SFR README (end); Ainulindalë `wiki/105`; RH at
length in `RiemannHypothesisProof/ADDENDUM_generational_lineage_2026-08-28.md`.
