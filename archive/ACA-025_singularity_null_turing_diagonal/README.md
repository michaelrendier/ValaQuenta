# ACA-025 · `singularity_null` and `turing_diagonal`: a literal count and a sieve that sieves nothing

**Status: RETRACTED IN PART, PRESERVED.** `singularity_null_maths_as_found.py` and `turing_diagonal_maths_as_found.py` are the files at commit `541a5dd` (frozen). Specimen tests: `tests/test_aca_025_singularity_null.py`.

| function | what the code did | type |
|---|---|---|
| `singularity_null.circle_null_modes` "Circle says NULL exactly ONE way … EXACTLY 1 fundamental mode of NULL … a vocabulary of size 1" | `count_answer` is a string literal. Nothing is counted. Computed (`zero_divisor_pair_count`): the number of unordered zero-product pairs {e_i ± e_j}·{e_k ± e_l} is 0 in dimensions 2, 4 and 8 and **168** in the sedenions (336 ordered). Whether all 168 are "one Ptolemy word" is an interpretation with no code | T4, T9, T10 (the module header states the answer "exactly 1" before the function) |
| `singularity_null.flt_prime_extinction_sieve` "FLT defines primes by extinction" | the primes it returns come from the classical sieve of Eratosthenes (coded inside the function "for comparison"); the "FLT sieve" crosses out nothing (its own text: "Nothing is crossed out"). Computed in `nightmare_group.pythagorean_and_survival`: 26 primes up to 200 are sums of two perfect powers, so they would be struck by an exclusion of that kind; the claim was already recorded as FAILS on 2026-11-30 | T1, T2 |
| `turing_diagonal.*` | textbook diagonal arguments (Cantor, Turing) and the identity e_k² = −1 for k = 1..15, correct; the "σ = ½ address" of the diagonal program, "15 embedded Enigma reflectors" and "`ESTABLISHED (Turing 1936)` + THEORETICAL" labels are narrative. `prediction_diagonal_test` shows `-pred = flipped` for any vector (an identity). All functions now carry `aca_kind: REPORT WITH NARRATIVE` | T3, T9 |

**Record.** `claim_retracted` and `count_answer_retracted` keep the original strings; `retracted` keys name this entry.
