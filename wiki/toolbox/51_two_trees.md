# The Two Trees: Telperion (the primes) and Laurelin (the factors)

**Module:** `ValaQuenta.engines.riemann_and_primes.two_trees`
**Import:** `from ValaQuenta.engines.riemann_and_primes.two_trees.tools import TwoTreesModule`
**Theory page:** [two_trees.md](../two_trees.md)

---

`two_trees` · v0.1 · confidence floor **OPEN**

Telperion (the primes) and Laurelin (the factors) partition the integers with the Mingling {0, 1}. Counted two ways, the three Mingling crossings (n = 9, 11, 13) found by counting, the Dirichlet split of zeta into the prime-power part T = -zeta'/zeta and the rest L (L is not the composites), the first failure of the Cayley-Dickson norm at dimension 16 and the zero-divisor counts of the sedenions, the author's Fano lines against the engine's labelling, the unfolding of computed zeros, the share of primes on the Niemeier-gap residues mod 16, and the composites by number of prime factors. The twist angle and windings are assigned inputs. The map from an integer to a zero-divisor pair is OPEN.

### Equations (`formulary()`)

Call any of these via `module.run('<name>', {params})`, or `module.viewer_data('<name>', {params}, 'text')` for a formatted string.

**`two_trees`** — The Two Trees: the record, nine labelled steps and every computed check
  params: —  ·  confidence: `OPEN`  ·  signature: `()`
```python
>>> module.run('two_trees', {})['result']
{'statement': 'Telperion (the primes) and Laurelin (the factors) partition the integers with the Mingling {0, 1}; each meets the zeta zeros and the sedenion zero divisors ...
```

**`partition`** — Primes, composites and {0,1} counted by the sieve and by trial division
  params: `limit`  ·  confidence: `ESTABLISHED`  ·  signature: `(limit=20000)`
```python
>>> module.run('partition', {})['result']
{'limit': 20000, 'sieve': {'telperion': 2262, 'mingling': 2, 'laurelin': 17737}, 'trial_division': {'telperion': 2262, 'laurelin': 17737, 'mingling': 2}, 'methods_agree': ...
```

**`conservation_identity`** — B(n)+R(n)+M(n)=1 in exact rationals (an identity of the definitions)
  params: `limit`  ·  confidence: `ESTABLISHED`  ·  signature: `(limit=5000)`
```python
>>> module.run('conservation_identity', {})['result']
{'limit': 5000, 'held_for_all_n': True, 'label': 'DEFINITIONAL'}
```

**`mingling_crossings`** — The n where running primes equal running composites, by counting
  params: `limit`  ·  confidence: `ESTABLISHED`  ·  signature: `(limit=1000000)`
```python
>>> module.run('mingling_crossings', {})['result']
{'limit': 1000000, 'crossings': [9, 11, 13], 'last_n_with_primes_ge_composites': 13, 'composites_exceed_primes_after': True, 'ratio_to_e_squared': [1.218, 1.489, 1.759],  ...
```

**`cd_tower`** — The Cayley-Dickson tower with the assigned twist of each tree
  params: —  ·  confidence: `THEORETICAL`  ·  signature: `()`
```python
>>> module.run('cd_tower', {})['result']
[{'k': 0, 'name': 'R', 'dim': 1, 'sigma': 1.0, 'telperion_twist_deg': 0.0, 'laurelin_twist_deg': -0.0, 'separation_deg': 0.0, 'label': 'sigma and the twists ASSIGNED (def ...
```

**`first_failure_of_norm`** — The first Cayley-Dickson dimension where the norm stops being multiplicative
  params: `trials`, `seed`  ·  confidence: `ESTABLISHED`  ·  signature: `(trials=400, seed=11)`
```python
>>> module.run('first_failure_of_norm', {})['result']
{'per_dimension': {2: {'max_deviation': 3.3306690738754696e-16, 'fraction_failing': 0.0}, 4: {'max_deviation': 3.3306690738754696e-16, 'fraction_failing': 0.0}, 8: {'max_ ...
```

**`zero_divisor_locus`** — Assessors, box-kites, diagonals and zero-product pairs of the sedenions
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('zero_divisor_locus', {})['result']
{'assessors': 42, 'box_kites': 7, 'diagonals': 84, 'ordered_zd_pairs': 336, 'kills_per_diagonal': 4, 'all_match_published': True, 'label': 'CALCULATED; the identification ...
```

**`fano_lines_check`** — The author's seven Fano lines against the Cayley-Dickson labelling
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('fano_lines_check', {})['result']
{'author_lines': [(1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 1), (6, 7, 2), (7, 1, 3)], 'author_lines_are_a_fano_plane': True, 'author_lines_close_in_cd_labelling ...
```

**`dirichlet_split`** — T + L = zeta - 1 and -zeta' = zeta T, with the supports of T and L
  params: `terms`  ·  confidence: `ESTABLISHED`  ·  signature: `(terms=20000)`
```python
>>> module.run('dirichlet_split', {})['result']
{'s': (2+3j), 'split_residual': 0.0, 'convolution_residual': 3.469446951953614e-18, 'series_T_residual': 1.583046853063766e-05, 'series_L_residual': 5.9120011938081e-08,  ...
```

**`zero_unfold_residual`** — The unfolding of the first zeros (computed) against the index
  params: `count`  ·  confidence: `ESTABLISHED`  ·  signature: `(count=30)`
```python
>>> module.run('zero_unfold_residual', {})['result']
{'count': 30, 'first_zeros': [14.134725141734695, 21.022039638771556, 25.01085758014569, 30.424876125859512, 32.93506158773919], 'mean_n_minus_w': 1.3761135017221335, 'sp ...
```

**`silver_leaves`** — Primes by residue mod 16 and the share on the Niemeier-gap residues
  params: `limit`  ·  confidence: `ESTABLISHED`  ·  signature: `(limit=200000)`
```python
>>> module.run('silver_leaves', {})['result']
{'limit': 200000, 'gap_residues': [1, 11, 15], 'counts': {1: 2229, 3: 2245, 5: 2248, 7: 2252, 9: 2237, 11: 2250, 13: 2263, 15: 2259}, 'share_on_gap': 0.3746872045821053,  ...
```

**`laurelin_factor_census`** — Composites by number of prime factors; semiprimes
  params: `limit`  ·  confidence: `ESTABLISHED`  ·  signature: `(limit=100000)`
```python
>>> module.run('laurelin_factor_census', {})['result']
{'limit': 100000, 'by_omega': {1: 9592, 2: 23378, 3: 25556, 4: 18744, 5: 11185, 6: 5933, 7: 2973, 8: 1418, 9: 671, 10: 306, 11: 138, 12: 63, 13: 25, 14: 11, 15: 4, 16: 2} ...
```

**`the_angle_and_lindblad`** — THE ANGLE (pi/8) and the two Lindblad ratios: identities of sqrt(2), computed
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('the_angle_and_lindblad', {})['result']
{'angle_deg': 22.5, 'tan_angle_minus_sqrt2_minus_1': -1.1102230246251565e-16, 'sixteen_angles_minus_2pi': 0.0, 'bar_ratio': 2.414213562373095, 'bar_minus_1_over_tan': 0.0 ...
```

**`addition_equals_subtraction`** — Zero-divisor products of the sedenions: the four basis terms cancel in pairs (octonions: none)
  params: —  ·  confidence: `ESTABLISHED`  ·  signature: `()`
```python
>>> module.run('addition_equals_subtraction', {})['result']
{'ordered_zero_pairs': 336, 'cancel_as_two_opposite_pairs': 336, 'cancel_on_one_basis_element': 0, 'other': 0, 'octonion_zero_pairs': 0, 'octonion_note': 'the octonions a ...
```

### Shell commands

`record` · `crossings` · `zeta` · `silver` · `primes`


---

*Theory page: [`two_trees.md`](../two_trees.md).*
