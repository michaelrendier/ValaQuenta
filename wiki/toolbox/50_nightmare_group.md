# The Nightmare Group: the Monster and its 70 siblings (Fermat's Monster)

**Module:** `ValaQuenta.engines.number_theory_and_crypto.nightmare_group`
**Import:** `from ValaQuenta.engines.number_theory_and_crypto.nightmare_group.tools import NightmareGroupModule`
**Theory page:** [nightmare_group.md](../nightmare_group.md)

---

`nightmare_group` · v0.1 · confidence floor **OPEN**

The 71 weight-one structures of the holomorphic vertex operator algebras of central charge 24 (Schellekens): the moonshine module V-natural (automorphism group the Monster, V_1 = 0) and its 70 siblings. Cited tables (Schellekens 1993, the 194 degrees of the Monster from OEIS A001379) checked by computations that do not use them: dim V_1 = N and the very strange formula for all 69 non-abelian entries, the 24 lattice entries against the Niemeier root systems, the Leech kissing number 196560 and the universal dim V_2 = 196884 from the theta function, the Monster order and its 15 primes from the sum of the squared degrees, the supersingular primes from the genus of X_0^+(p), the Thompson decompositions of j, the Heegner values of j, and the Fermat side: Fermat curves over F_p, the Fermat cubic as the conductor-27 curve, the Niemeier gap and its fill with an exact control, and a slot map r = (N-24)/24 that assigns every one of the 71 entries a slot modulo 16. The claims that the 71 are a complete map of the generalised Fermat equation and that the Monster's existence is forced stay OPEN.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`nightmare_group`** — The Nightmare Group: the Monster and its 70 siblings, a label on every step and the computed checks
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('nightmare_group', {})['result']
{'name': 'The Nightmare Group', 'statement': 'The Monster is the automorphism group of the moonshine module V-natural, the holomorphic vertex operator algebra of central  ...
```

**`schellekens_census`** — The 71 weight-one structures against two computed identities: dim V_1 = N and h^v/k = (N-24)/24
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('schellekens_census', {})['result']
{'entries': 71, 'non_abelian': 69, 'dim_ok': 69, 'strange_ok': 69, 'dim_failures': [], 'strange_failures': [], 'lattice_entries': [1, 15, 24, 30, 37, 42, 43, 46, 49, 51,  ...
```

**`lattice_entries_against_niemeier`** — The lattice entries of the table against the 23 Niemeier root systems enumerated from their defining condition
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('lattice_entries_against_niemeier', {})['result']
{'niemeier_root_systems': 23, 'lattice_entries_with_roots': 23, 'matched': 23, 'unmatched': [], 'all_matched': True}
```

**`slot_map`** — Slot of every entry modulo m by r = (N-24)/24: lattice, siblings, Leech (r=0), moonshine module (r=-1)
  params: `modulus`  ·  confidence: `OPEN`  ·  signature: `(modulus=16)`
```python
>>> module.run('slot_map', {})['result']
{'modulus': 16, 'lattice_residues': [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14], 'non_lattice_residues': [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 15], 'union': [0, 1, 2, 3, 4, 5,  ...
```

**`slot_scan`** — Look-elsewhere count for the slot map over the moduli 2 to 48
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('slot_scan', {})['result']
{'rows': {2: {'lattice_missing': 0, 'all_missing': 0}, 3: {'lattice_missing': 0, 'all_missing': 0}, 4: {'lattice_missing': 0, 'all_missing': 0}, 5: {'lattice_missing': 0, ...
```

**`universal_weight_two`** — Character of the 24 lattice entries from theta and eta against J + N: dim V_2 = 196884 for all
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('universal_weight_two', {})['result']
{'all_equal_j_plus_N': True, 'q1_coefficients': {1: 196884, 15: 196884, 24: 196884, 30: 196884, 37: 196884, 42: 196884, 43: 196884, 46: 196884, 49: 196884, 51: 196884, 54 ...
```

**`e8_cubed_is_j`** — The E8^3 lattice VOA has character j(tau) itself; the moonshine module has j - 744
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('e8_cubed_is_j', {})['result']
{'equal': True, 'entries_with_N_744': [68, 69], 'three_times_dim_E8': 744, 'dim_E8_cubed': 744}
```

**`leech_kissing_number`** — Leech kissing number from E4^3 - 720 Delta
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('leech_kissing_number', {})['result']
196560
```

**`monster_order_from_degrees`** — Monster order and primes as the sum of the squares of its 194 cited degrees
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('monster_order_from_degrees', {})['result']
{'degrees': 194, 'distinct_degrees': 170, 'order': 808017424794512875886459904961710757005754368000000000, 'factorisation': {2: 46, 3: 20, 5: 9, 7: 6, 11: 2, 13: 3, 17: 1 ...
```

**`supersingular_primes_by_genus`** — The 15 supersingular primes as the primes with X_0^+(p) of genus 0 (class numbers and Riemann-Hurwitz)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('supersingular_primes_by_genus', {})['result']
{'tested_up_to': 300, 'primes': [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71], 'count': 15, 'equals_monster_primes': True, 'equals_typed_list': True, 'genus':  ...
```

**`mckay_thompson_check`** — First five coefficients of J beyond 1/q against Thompson decompositions into Monster degrees
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('mckay_thompson_check', {})['result']
{'rows': [{'m': 1, 'coefficient': 196884, 'decomposition': 196884, 'equal': True}, {'m': 2, 'coefficient': 21493760, 'decomposition': 21493760, 'equal': True}, {'m': 3, ' ...
```

**`leech_and_monster_arithmetic`** — 196560 and 196883 factorised; the difference 323 = 17 x 19
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('leech_and_monster_arithmetic', {})['result']
{'leech': 196560, 'leech_factors': {2: 4, 3: 3, 5: 1, 7: 1, 13: 1}, 'monster_irrep': 196883, 'monster_irrep_factors': {47: 1, 59: 1, 71: 1}, 'difference': 323, 'differenc ...
```

**`gap_and_fill`** — The Niemeier gap, the supersingular primes, overlap and union, and the exact control (15 of the 20 primes up to 71)
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('gap_and_fill', {})['result']
{'niemeier_residues': [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14], 'niemeier_count': 13, 'gap': [1, 11, 15], 'supersingular_primes': [2, 3, 5, 7, 11, 13, 17, 19, 23, 29,  ...
```

**`j_mod16_theorem_check`** — j = 1/Delta mod 16 because E4 = 1 mod 16; tau(n) odd iff n is an odd square; c(7) = 15 mod 16
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('j_mod16_theorem_check', {})['result']
{'e4_congruent_1_mod_16': True, 'j_equals_inverse_delta_mod_16': True, 'tau_odd_iff_odd_square': True, 'c0_to_c8_mod_16': [8, 4, 0, 2, 0, 8, 0, 15, 0], 'first_odd_index': ...
```

**`heegner_j_values`** — The nine Heegner numbers and j(tau_D) integer values from the q-series; e^(pi sqrt 163) = 640320^3 + 744 - 7.5e-13
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('heegner_j_values', {})['result']
{'discriminants': [-3, -4, -7, -8, -11, -19, -43, -67, -163], 'count': 9, 'rows': {-3: {'j': 0, 'distance_from_integer': 3.458600294978262e-242, 'is_cube': True}, -4: {'j ...
```

**`fermat_curve_counts`** — Fermat curves over F_p: brute-force count = Jacobi-sum formula; Weil bound ratio below 1
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('fermat_curve_counts', {})['result']
{'curves': {3: {'genus': 1, 'primes_tested': 44, 'jacobi_equals_bruteforce': True, 'max_weil_ratio': 0.9790755624849468}, 4: {'genus': 3, 'primes_tested': 44, 'jacobi_equ ...
```

**`fermat_exceptional_primes`** — Primes with no solution of x^n + y^n = z^n mod p (xyz != 0), certified complete to the Weil threshold
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('fermat_exceptional_primes', {})['result']
{'n': 5, 'genus': 6, 'weil_threshold': 170.8528137423857, 'certified_to': 172, 'exceptional_primes': [2, 11, 41, 71, 101], 'largest': 101}
```

**`fermat_cubic_ap_check`** — The Fermat cubic as the conductor-27 curve: a_p three ways (brute force, Gauss 4p = L^2 + 27M^2, Weierstrass count)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('fermat_cubic_ap_check', {})['result']
{'primes_compared': 77, 'three_routes_agree': True, 'root_number': 1}
```

**`fermat_near_misses`** — The Simpsons near-misses of x^12 + y^12 = z^12 with the exact integer residual
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('fermat_near_misses', {})['result']
{'1782^12 + 1841^12 - 1922^12': {'residual': -700212234530608691501223040959, 'nonzero': True, 'relative': 2.7554281750473835e-10, 'digits_agree': 9.559810905120141, 'inv ...
```

**`frey_discriminant_check`** — Discriminant of the Frey curve y^2 = x(x-A)(x+B) is 16 A^2 B^2 (A+B)^2
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('frey_discriminant_check', {})['result']
{'trials': 200, 'identity_holds': True}
```

**`cd_norm_failures`** — Cayley-Dickson norm multiplicativity at dimensions 2, 4, 8 and 16
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('cd_norm_failures', {})['result']
{2: {'max_deviation': 3.3306690738754696e-16, 'fraction_failing': 0.0}, 4: {'max_deviation': 3.3306690738754696e-16, 'fraction_failing': 0.0}, 8: {'max_deviation': 2.2204 ...
```

**`pythagorean_and_survival`** — Fermat solution counts, the partition primes + composites + {0, 1} = N + 1, and primes as sums of two perfect powers
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('pythagorean_and_survival', {})['result']
{'solutions_n2_c_le_200': 127, 'solutions_n3_c_le_100': 0, 'solutions_n4_c_le_100': 0, 'N': 100000, 'primes': 9592, 'composites': 90407, 'partition_exact': True, 'primes_ ...
```

**`primes_mod16_control`** — Primes by residue modulo 16 against Dirichlet equidistribution
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('primes_mod16_control', {})['result']
{'limit': 100000, 'counts': {1: 1188, 3: 1208, 5: 1200, 7: 1200, 9: 1196, 11: 1201, 13: 1199, 15: 1199}, 'expected': 1198.875, 'max_relative_deviation': 0.009071004066312 ...
```

**`fermat_sedenion_locality`** — The Fermat-sedenion factoring locality test re-measured: 1 hit of 97 against a 0.17 % random rate, 10 tests
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('fermat_sedenion_locality', {})['result']
{'pairs': 97, 'maps': {'raw_mod32': {'factor_pairs': 1, 'fermat_pairs': 0, 'random_rate': 0.006333333333333333, 'tail_factor': 0.4600544486284486, 'tail_fermat': 1.000000 ...
```

**`j_coefficients`** — Coefficients of J = j - 744 from E4^3/Delta, q^-1 upward
  params: `n`  ·  confidence: `ESTABLISHED`  ·  signature: `(n=8)`
```python
>>> module.run('j_coefficients', {})['result']
[1, 0, 196884, 21493760, 864299970, 20245856256, 333202640600, 4252023300096]
```

### Shell commands

`record` · `census` · `slots` · `monster` · `supersingular` · `gap` · `j`


---

*Theory page: [`nightmare_group.md`](../nightmare_group.md).*
