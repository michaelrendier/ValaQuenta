# Engine: The Nightmare Group: the Monster and its 70 siblings (Fermat's Monster)

<!-- engine-facts:begin -->
**Version:** 0.1 · **Confidence floor:** OPEN · **Equations:** 25 · **Paper:** [section 22 of the engineering paper (engine 19)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [6 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/nightmare_group/index.html) · **Toolbox:** [every equation with its parameters](toolbox/50_nightmare_group.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/number_theory_and_crypto/nightmare_group/` (`maths.py`, `data.py`, `tools.py`)
**Class:** `NightmareGroupModule`
**Claim:** the Monster is the automorphism group of the moonshine module V♮, the holomorphic vertex operator algebra of central charge 24 with V₁ = 0; its 70 siblings are the holomorphic c = 24 VOAs with V₁ ≠ 0: the 71 weight-one structures of Schellekens' list, the Nightmare Group. The author's reading (Fermat's Monster): these 71 are the complete map of the generalised Fermat equation, and the Monster's existence is forced. The engine computes what the mathematics around the claim allows and leaves the reading `OPEN`.

> **Where this came from (2026-11-30).** The earlier code is `FourthAgePapers/MonsterSiblings/engine/nightmare_engine.py` (0.100) and `FourthAgePapers/FermatMonster/engine/fermat_monster_engine.py` (0.300), neither in ValaQuenta. The Niemeier gap and the Moonshine fill were already ValaQuenta engine 4 (`hypergon_constructibility`); this engine imports them. Cody's listings (`fermat.txt`, `h_hat_rb.txt`, `monster.txt`, `nightmare.txt`, `riemann.txt`) name the files whose maths is included; the notes per file are in `ContextPlease/claude/scratchpad/2026-11-30_nightmare_group/NOTES.md`.

---

## Cited tables (nothing here is computed; each is checked below by a computation that does not use it)

| table | source | read |
|---|---|---|
| the 71 entries: N = dim V₁ and the spin-1 algebra with levels | Schellekens (1993), *Meromorphic c = 24 conformal field theories*, CMP 153, 159, Table 1 (arXiv:hep-th/9205072); entry 62 reads E8,2 B8,1 (van Ekeren, Möller, Scheithauer 2017, arXiv:1507.08142) | the PDF, 2026-11-30 |
| the 194 degrees of the irreducible characters of the Monster | OEIS A001379 and its b-file (from the GAP character table library; the ATLAS of Finite Groups) | 2026-11-30 |
| the first Thompson decompositions of the coefficients of j into Monster degrees | Tatitscheff (2019), *A short introduction to Monstrous Moonshine*, arXiv:1902.03118, eq. (26) | the PDF, 2026-11-30 |

Copies are in `ContextPlease/claude/references/monster_nightmare_voa/`.

## Computed, 2026-11-30 `:CALCULATED`

| quantity | value | where |
|---|---|---|
| entries of the table; non-abelian | 71; 69 | `schellekens_census` |
| dim V₁ computed from the algebra equals N | 69 of 69 (a wrong multiplicity or level is caught: specimen tests) | same |
| h∨/k = (N − 24)/24 for every component (the "very strange formula") | 69 of 69 | same |
| lattice entries (simply laced, all level 1, rank 24) and siblings | 24 and 47; the 23 root-system entries equal the 23 Niemeier root systems enumerated from their defining condition | `schellekens_census`, `lattice_entries_against_niemeier` |
| Leech kissing number from E4³ − 720Δ | 196560 | `leech_kissing_number` |
| character of every lattice entry from θ_L/η²⁴ against J + N | equal through q⁸; dim V₂ = 196884 for all 24 | `universal_weight_two` |
| the E8³ lattice VOA | character j(τ) itself (constant term 744 = 3·248); N = 744 for entries 68 and 69 | `e8_cubed_is_j` |
| Monster order as the sum of the squares of the 194 degrees | 808017424794512875886459904961710757005754368000000000 = 2⁴⁶·3²⁰·5⁹·7⁶·11²·13³·17·19·23·29·31·41·47·59·71; 170 distinct degrees | `monster_order_from_degrees` |
| supersingular primes as the primes with X₀⁺(p) of genus 0 | the same 15 primes (also equal to the typed list of `hypergon_constructibility`); genus of X₀⁺(37) = 1, X₀⁺(71) = 0 | `supersingular_primes_by_genus` |
| first five coefficients of J beyond 1/q against Thompson's sums of degrees | 196884, 21493760, 864299970, 20245856256, 333202640600: all equal | `mckay_thompson_check` |
| 196560 and 196883 | 196560 = 2⁴·3³·5·7·13 uses only primes p with (p − 1) | 24; 196883 = 47·59·71 uses none; difference 323 = 17·19 | `leech_and_monster_arithmetic` |
| j modulo 16 | E4 ≡ 1 (mod 16), so j ≡ 1/Δ; τ(n) is odd iff n is an odd square; c(7) ≡ 15 (mod 16), the first odd residue (the earlier engine's theorem holds) | `j_mod16_theorem_check` |
| Heegner numbers (class number 1) and j(τ_D) | −3, −4, −7, −8, −11, −19, −43, −67, −163; j = 0, 1728, −3375, 8000, −32768, −884736, −884736000, −147197952000, −262537412640768000, integers to 1e-43 or better and all perfect cubes; e^(π√163) = 640320³ + 744 − 7.499e-13 | `heegner_j_values` |

### The Fermat reading: the gap, the fill and the slot map

| quantity | value | where |
|---|---|---|
| Niemeier Coxeter numbers modulo 16 | 13 residues; the gap is {1, 11, 15} | `gap_and_fill` (via `hypergon_constructibility`) |
| supersingular primes modulo 16 | 9 residues {1, 2, 3, 5, 7, 9, 11, 13, 15}; overlap with Niemeier's 13: 6; union 16. The primes land in 9 residues, **not only on the gap** | same |
| control (exact): 15-subsets of the 20 primes up to 71 that also reach the gap | 10829 of 15504 (69.8 %) | same |
| **slot map** r = (N − 24)/24 mod 16, for every entry, defined from N alone | the lattice entries reach the 13 Niemeier residues; the siblings sit on **1** (entries 5–11, r = 1), **11** (entry 56, C10,1 B6,1) and **15** (entry 62, E8,2 B8,1; and V♮ at r = −1); all 16 residues are reached by the 71. Twelve half-integer entries have no integer slot | `slot_map` |
| look-elsewhere count for the slot map | every modulus from 2 to 18 is covered by the 71 (the lattice alone leaves a gap at 10, 12–18); 19 leaves one gap: **16 is not special** | `slot_scan` |

### The Fermat side (from the files Cody listed)

| quantity | value | where |
|---|---|---|
| Fermat curves xⁿ + yⁿ = zⁿ over F_p, n = 3, 4, 5, 7 | brute-force count = Weil's Jacobi-sum formula; max |N − (p + 1)|/(2g√p) = 0.98, 0.94, 0.74, 0.38 | `fermat_curve_counts` |
| exceptional primes (no solution mod p with xyz ≠ 0), certified to the Weil threshold | n = 3: 2, 7, 13; n = 4: 3, 5, 13, 17, 41 | `fermat_exceptional_primes` |
| the Fermat cubic is the conductor-27 curve | a_p by brute-force count, by Gauss (4p = L² + 27M²) and by the Weierstrass model y² + y = x³ − 7 agree for all primes below 400 (p ≠ 3); root number +1 | `fermat_cubic_ap_check` |
| Simpsons near-misses | 1782¹² + 1841¹² − 1922¹² and 3987¹² + 4365¹² − 4472¹² are exactly nonzero (residuals −7.0e29, 1.2e33); the digits that agree: 9.56 and 10.72 | `fermat_near_misses` |
| Frey curve discriminant 16A²B²(A + B)² | identity on 200 random pairs | `frey_discriminant_check` |
| Cayley–Dickson norm | |ab| = |a||b| to 3e-16 in dimensions 2, 4, 8; fails for every random unit pair in dimension 16 | `cd_norm_failures` |
| survival | #primes + #composites + #{0, 1} = N + 1 at N = 10⁵ (9592 + 90407 + 2); solutions of xⁿ + yⁿ = zⁿ: 127 (n = 2, c ≤ 200), none for n = 3, 4 (c ≤ 100); 26 primes up to 200 are sums of two perfect powers (**Fermat does not define the primes**, wiki 58 Correction A) | `pythagorean_and_survival` |
| primes modulo 16 | equidistributed over the 8 odd residues (largest deviation 0.9 % at 10⁵) | `primes_mod16_control` |
| the Fermat-sedenion factoring locality test | the old verdict "SIGNAL" was 1 hit of 97 against 0; with the same five maps and 3,000 seeded random pairs: random rate 0.17 %, tail 0.15, times 10 tests 1.0: **no signal** (ACA-019) | `fermat_sedenion_locality` |

## Not decided (OPEN)

The author's reading that the 71 entries are a complete map of the generalised Fermat equation, and that the Monster's existence is forced. No map from the 71 entries to Fermat exponents (l, m, n) is defined in any code; the slot map above is the first defined map and it covers all 16 residues, but so does the same map for every modulus up to 18. The Monster's existence is a theorem (Griess 1982; Frenkel–Lepowsky–Meurman) that does not use the Fermat equation. Whether the weight-one Lie algebra determines the VOA is not settled in the sources read.

**Not built** (`NG_NOT_BUILT`): the VOAs themselves; McKay–Thompson series of other classes; any computation inside the Monster; the Griess algebra; a Fermat-exponent map for the 71.

## Retractions and outcomes of the earlier statements

| statement (where) | outcome |
|---|---|
| "Its primes land there and nowhere else" (MonsterFermat.md, corrected 2026-08-15) | FAILS (kept as corrected): the 15 primes land in 9 residues; recomputed |
| the Niemeier 13 and the Monster 9 cover all 16 | HOLDS (arithmetic): union 16; overlap 6; the control: 69.8 % of random prime subsets also cover the gap |
| "71 structures total cover all 16 slots" | had no machinery; now `slot_map` defines it from N alone: HOLDS for modulus 16, and for every modulus up to 18 |
| "j coefficients c₀ .. c₆ even, c₇ ≡ 15 (mod 16)" | HOLDS (`j_mod16_theorem_check`) |
| "Fermat defines the primes" | FAILS (wiki 58 Correction A; 26 primes up to 200 are sums of two perfect powers) |
| "SIGNAL DETECTED: factor pairs land on T32 zero divisors at ∞× the random rate" (`TuringStack/RSA/fermat_sedenion_test.py`) | FAILS (ACA-019): 1 hit of 97 against 0 under five maps; not significant |
| "the Monster's existence is forced; Moonshine is the N-shape map reading itself" | OPEN / INTERPRETATION: no machinery |
