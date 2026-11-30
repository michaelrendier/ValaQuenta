# Engine: The Two Trees: Telperion (the primes) and Laurelin (the factors)

<!-- engine-facts:begin -->
**Version:** 0.1 · **Confidence floor:** OPEN · **Equations:** 14 · **Gallery:** [15 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/two_trees/index.html) · **Toolbox:** [every equation with its parameters](toolbox/51_two_trees.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/riemann_and_primes/two_trees/` (`maths.py`, `tools.py`)
**Class:** `TwoTreesModule`
**Claim:** the integers are exactly the primes (Telperion, "what cannot be decomposed"), the composites (Laurelin, the factors, "what is decomposed") and {0, 1} (the Mingling); the engine counts each statement from its definition and records which parts are identities, which are assigned inputs and which are open.

> **Where this came from (2026-11-30).** The author asked for the Two Trees engine and its spill into the zero lattice, the Abrikosov tree, the Riemann zero tree and Telperion, with `riemann.txt` (the primes) and `fermat.txt` (the factors). The code was in `AbrikosovTree/engine/two_trees.py` (0.300) and `telperion_engine.py`, `RiemannHypothesisProof/rhp/twotrees_zeta.py`, `VAPMIP/engines/e06_two_trees.py` and the loose `ValaQuenta/telperion.py` and `zero_lattice.py`. This engine re-measures the first four; the last two (and the Blender/SCAD renders) are not yet ported (see Not built).

## Computed, 2026-11-30 `:CALCULATED`

| quantity | value | where |
|---|---|---|
| integers 0..100000 into primes / composites / Mingling, by sieve and by trial division | 9592 / 90407 / 2; the two methods agree: True (DEFINITIONAL) | `partition` |
| B(n) + R(n) + M(n) = 1 | exact in rationals; an identity of the definitions, not a conservation law | `conservation_identity` |
| n with (primes up to n) = (composites up to n), n up to 10⁶ | [9, 11, 13]; after 13 composites exceed primes at every n to 10⁶; ratios to e² [1.218, 1.489, 1.759] (reported, no claim: no count of what else was tried) | `mingling_crossings` |
| first Cayley-Dickson dimension where |ab| = |a||b| fails | 16 (deviation ~10⁻¹⁶ at 2, 4, 8; 0.2 at 16) | `first_failure_of_norm` |
| sedenion zero divisors | 42 assessors in 7 box-kites; 84 diagonals; 336 ordered zero-product pairs; all equal the published values | `zero_divisor_locus` |
| the author's seven Fano lines (i, i+1, i+3 mod 7) | a Fano plane; they do **not** close as e_i e_j = ±e_k in the engine's Cayley-Dickson labelling, whose lines are {a, b, a xor b} (those do close): the same plane in a different labelling | `fano_lines_check` |
| T = -ζ'/ζ and L = ζ - 1 - T at s = 2 + 3i | T + L = ζ - 1 to 0.0e+00; -ζ' = ζ·T to 3.5e-18; series (10⁵ terms) match to 3.2e-06 and 5.8e-09 | `dirichlet_split` |
| supports of T and L | T lives on the prime powers (9700 of the first 100000 n; 9592 are primes); L has weight 1 - ln p on every prime, so L is **not** "the composites": the split of ζ is by weight | same |
| first 100 zeros (mpmath, not typed), mean of n - w_n | 1.3750 (spread 0.218); the smooth part of N(T) predicts (computed from the Riemann-Siegel theta) about 1.375 | `zero_unfold_residual` |
| primes to 10⁶ on the residues {1, 11, 15} mod 16 (the gap residues come from the Niemeier Coxeter numbers) | share 0.3747 against 3/8 = 0.375: a property of mod 16 (Dirichlet), not of the Monster | `silver_leaves` |
| n ≤ 10⁶ by number of prime factors | primes 78498, semiprimes 210035 | `laurelin_factor_census` |
| THE ANGLE π/8 and the two Lindblad resonance ratios (flat curve: κ/Ω = √2) | tan(π/8) = √2 − 1 and both ratios (1 + √2 = 1/tan(π/8); 1 − √2/2 = tan(π/8)/√2) hold to 10⁻¹⁶; they follow from √2 alone, so the angle is not an independent appearance in the galaxy; the angle itself is a definition | `the_angle_and_lindblad` |
| zero-divisor products (e_a + s e_{b+8})(e_c + t e_{d+8}) = 0 ("an addition equals a subtraction") | all 336 ordered pairs cancel as two pairs of opposite terms on two basis elements; the octonions give 0 (counted) | `addition_equals_subtraction` |

## Assigned inputs (not findings)

The twist Θ(k) = k × 22.5° with Telperion winding + and Laurelin winding − through the Cayley-Dickson tower, and σ(k) = 1 − k/4, are the author's definitions (`cd_tower`, labelled `ASSIGNED`). The engine does not derive them.

## Not built (`OPEN` / to do)

- A map from an integer to a zero-divisor pair ("Fermat's Nightmare shakes every composite loose", "a prime passes through the sedenions intact"): no map is defined, so the statement cannot be run.
- The shakeable-leaf conjecture (an RSA semiprime as a marginally bound leaf).
- The Abrikosov-vortex reading of the zeros, `zero_lattice.py` and `telperion.py` (loose files, to be ported), the Blender/SCAD/SVG renders of `AbrikosovTree/render`, and the t-Fourier line heights of T and L (`rhp/twotrees_zeta.line_heights`).

## Sources

`AbrikosovTree/engine/two_trees.py`, `telperion_engine.py`; `RiemannHypothesisProof/rhp/twotrees_zeta.py`, `docs/two_trees_in_zeta_and_gemini_worm_2026-11-09.md`; `VAPMIP/engines/e06_two_trees.py`; `Ainulindale/wiki/47_the_two_trees.md` (the Tolkien correspondence; not to be confused with the Broca/Wernicke trees). Moreno (1998) and Hurwitz (1898) are cited, not re-read; see the manifest.
