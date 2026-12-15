# ACA-021 · `fermat_monster_engine.py` v0.300: autopsy of "the Generalized N-Shape Fermat Equation IS the Monster Group and its 70 siblings"

**Status: RETRACTED, PRESERVED.** This directory is frozen. `fermat_monster_engine_v0.300_as_found.py` is byte-for-byte the file `FourthAgePapers/FermatMonster/engine/fermat_monster_engine.py` at commit `28d689e` (sha256 `e88c9d2d34da280cddea8f20c3275a75277d9000a6de376b9519b06bdb07c5ab`). It is not registered, packaged or built by the documentation. The specimen tests that load it by path are `ValaQuenta/tests/test_aca_021_fermat_monster.py`.

**Conclusion.** The engine does not contain the claim its header states. Fermat's equation never enters any function: an "N-shape" is a residue mod 16 of a Coxeter number or of a prime, and nothing maps an exponent triple (l, m, n) to a residue. Several of its verdict fields are true whatever the input, several are typed constants, and one prose statement is the opposite of the number printed beside it. The arithmetic facts it contains (that no Niemeier root system has Coxeter number ≡ 1, 11 or 15 mod 16; the McKay decompositions; the mod-16 pattern of the j-coefficients) are real, are recomputed from definitions in `ValaQuenta/engines/number_theory_and_crypto/nightmare_group` and `hypergon_constructibility`, and are not in question. The claim that they are "the complete Fermat map" is OPEN / INTERPRETATION, as the 2026-11-30 Clean House ledger already recorded.

## 1. What was claimed

Module header: "One claim: The Generalized N-Shape Fermat Equation (x^l + y^m = z^n for all exponent configurations) IS the Monster Group and its 70 Schellekens siblings — the 71 holomorphic c=24 VOAs are the complete map of Fermat N-shapes", "Fermat DEFINES the primes", "THEOREM", and (`wiles_noether_check`) "Lagrangian conservation VERIFIED". The same text was copied into `AbrikosovTree/engine/telperion_engine.py` ("The N-shape theorem (proved in FermatMonster engine v0.300)"), the Zero-Tree papers, `MonsterFermat.md`, several Ainulindale wiki pages and the post-quantum N-shape papers (list in `INFRACTIONS.md`, ACA-021 section).

## 2. What each function really computed (all numbers re-run 2026-12-15)

| function (line) | what the code does | what it was called | type |
|---|---|---|---|
| `fermat_n_shape_map` (1271) | `monster_shapes = set(gap_fill.keys())` is the Niemeier gap itself, whether or not any Moonshine prime fills it; `full_coverage = (niemeier ∪ monster_shapes) == all 16`, which is the union of a set and its complement. The per-shape fill flag `filled_by_monster` is computed but never enters the union. | "the 71 VOAs COVER all 16 N-shapes … the complete Generalized Fermat structure"; `full_coverage: True` | T1, T2, T9 |
| | specimen: with `MOONSHINE_PRIMES = [2]` the engine still returns `full_coverage: True` (`gap_all_filled` correctly turns False) | | |
| | the Niemeier part (no rank-24 A/D/E system has h ≡ 1, 11, 15 mod 16) is a true elementary argument; the Fermat part is one sentence in a docstring ("x^h + y^m = z^n gives a forbidden zone component at e_{h mod 16}") with no code | "THEOREM" | T9 |
| `cd_tower_check` (101) | the ℝ, ℍ and 𝕆 rows hold typed `norm_product: 1.0` and `norm_holds: True`; ℂ is computed from one pair; 𝕊 is computed from one pair. Measured over 300 random pairs with the engine's own `sed_mul`: max deviation of the norm ratio from 1 is 0.0 in dimensions 2, 4 and 8, and 0.50 in dimension 16 | "ZD at dim = 16 is the algebraic source of FLT extinction" | T4 for the typed rows; the conclusion about the algebras is correct (Hurwitz) |
| `wiles_noether_check` (553) and `wiles_noether_formal` (890) | with J_red = exp(−(k−s)E) and J_blue = exp(−sE) the product is exp(−kE) for every s and E: an identity of the two definitions. The "symmetry s → k−s maps red to blue" check compares exp(−sE) with exp(−(k−(k−s))E), the same expression. E is fixed at 1.0. | "Lagrangian conservation VERIFIED", "D15 NR4 … CONFIRMED", "FLT in Noether language" | T2, T4, T9 |
| `frey_curve_sedenion_map` (634) | no input; `delta_mod16 = 16 % 16`, `j_abc_odd_mod16 = 256 % 16`, `ribet_mod16 = 2 % 16`, `genus_x0_2 = 0` and `dim_s2_gamma0_2 = 0` are typed; `'is_theorem': True` is a literal. The discriminant formula 16(abc)^(2p) is true (and is checked for 200 random cases in `nightmare_group.frey_discriminant_check`). Calling residue classes mod 16 "sedenion sectors e₀, e₂" is a labelling, not a map. | "FLT extinction = the even sector's inability to support the required modular form" | T3, T4, T9 |
| `pi_from_monster` (1035) | `'verified': True` is a literal; j(τ*) = −640320³ is a typed integer (the assert compares two typed numbers); the "π from the log" step is ln(640320³ + 744)/√163 on a typed integer; "ALL constants built from Moonshine primes" is a check on four chosen numbers with no null: 396, 9801 and 26390 are small (about 32 % of integers of 300–1000 are 29-smooth), 640320 is 29-smooth with probability about 1 % at its size and its smoothness is explained by CM theory (the j-value at a class-number-one point is a cube); 1103 ≡ 15 mod 16 is one constant picked from Ramanujan's formula after the fact (a random odd prime lies in {1, 11, 15} mod 16 with probability 3/8) | "π is what survives the Monster's collapse" | T4, T6, T7 |
| `fermat_niemeier_bridge` (365) | B1 `niemeier_gap = [1, 11, 15]` is typed and `all_in_prime_sector` checks it against the typed set; B2 `'Q3_automorphism_order': 48` is typed and "48 = 2 × 24" is numerology; B3 the "structural claim" that the fill primes "are ALSO the primes responsible for McKay coefficients" has no code; B4 counts Fermat solutions by brute force (a real count, independent of any algebra, that finds none for n ≥ 3 up to the bounds, as it must) and then asserts the extinction is caused by the zero divisors | "ZD forces both FLT extinction AND the Niemeier gap simultaneously" | T3, T6, T9 |
| `mckay_observation` (247) | compares typed `J_COEFFICIENTS` and `MONSTER_IRREP_DIMS` with each other; "744 mod 16 = 8 = BOUNDARY" | "McKay numbers = J_red × J_blue type conservation" | T2, T7 |
| `j_sedenion_map` (331) | residues mod 16 of 7 typed coefficients; no null for "the distribution is NOT uniform" with 7 samples | "the j-function 'knows' the sedenion prime sector" | T6 |
| `j_mod16_theorem` (736) | the arithmetic is right (E₄ ≡ 1 mod 16, τ(n) odd iff n is an odd square, c₇ ≡ 15) but the τ values are a typed table; the "Monster connection" (47 | 196883, 47 ≡ 15 mod 16) is a coincidence stated as a cause | "the Monster's own prime stamps e₁₅" | T7, T6 |
| `t32_nilpotency_check` (491) | honest: reports the 50 % baseline and the prime-matched control (p ≈ 0.13) and says so | | none |

## 3. Failure types

T1 (the covered set contains the gap by construction), T2 (the Noether product, the symmetry check), T3 and T4 (typed constants and literal `True` presented as results), T6 (no null for the mod-16 coincidences), T7 (tables typed, not read), T9 (THEOREM, VERIFIED, CONFIRMED above a prose argument), T10 (the header states the conclusion the engine was to reach). The author's account of the request is not in the repository.

## 4. What replaces it (all in ValaQuenta; each recomputed from a definition)

| retracted function | replacement |
|---|---|
| `fermat_n_shape_map` coverage | `nightmare_group.gap_and_fill(fill_primes=…)`: the Niemeier residues from `hypergon_constructibility.niemeier_gap_theorem`, the fill residues from primes passed in or computed (supersingular primes by genus), the union computed from what was actually reached, and the exact control over all 15-subsets of the primes up to 71 (about 68 % also reach the gap). Perturbation test: with `fill_primes=[2]` the union is not all 16. |
| the 71 / 24 / 47 breakdown | `nightmare_group.schellekens_census`, `lattice_entries_against_niemeier` (69 of 69 entries; 24 lattice entries = 23 Niemeier + Leech) |
| `cd_tower_check` | `nightmare_group.cd_norm_failures` (measured in dimensions 2, 4, 8, 16) |
| `mckay_observation`, `j_sedenion_map` | `nightmare_group.mckay_thompson_check` (J from E₄³/Δ, Thompson decompositions), `j_coefficients_mod_16` |
| `j_mod16_theorem` | `nightmare_group.j_mod16_theorem_check` (τ from Jacobi's identity, not a table) |
| `frey_curve_sedenion_map` | `nightmare_group.frey_discriminant_check` (200 random integer pairs through a general Weierstrass discriminant); the level-lowering and S₂(Γ₀(2)) = 0 statements are CITED (Ribet 1990; genus of X₀(2) = 0), not computed |
| `pi_from_monster` | `nightmare_group.heegner_j_values` (j at all nine Heegner points from the q-series in mpmath, distance to an integer, e^(π√163) against 640320³ + 744) |
| `wiles_noether_*` | none; the product is an identity of the definitions (labelled DEFINITIONAL in `h_rb_hat`/`lagrangian_sm` pages) and says nothing about modularity or FLT |
| `fermat_niemeier_bridge` B4 | `nightmare_group.fermat_curve_counts`, `fermat_exceptional_primes`, `fermat_near_misses` |

## 5. Record kept

The original is in this directory; the live file carries a banner and a `RETRACTED` line in each affected docstring (text kept as written); every changed sentence in a live document is in `ContextPlease/INFRACTIONS.md`, section ACA-021; the register entry is in `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`.

## 6. Caught in process (2026-12-15)

While drafting this autopsy the assistant first wrote that the "all Moonshine primes" check "cannot fail because every integer up to about 30 factors over those 15 primes". That is wrong for 640320 (about 1 % at its size); the row above is the corrected statement. Entered under ACA-005's pattern.
