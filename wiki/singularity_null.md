# Engine: Singularity-NULL Engine — The Singularity IS Identity. Tower Collapses.

> **RETRACTED IN PART 2026-12-15 (ACA-025).** "Exactly 1 fundamental mode of NULL" was a string literal (computed: 168 zero-divisor pairs in the sedenions, 0 in dimensions 4 and 8) and the "FLT sieve" returned the primes of the sieve of Eratosthenes. Autopsy, replacement and tests: https://github.com/michaelrendier/ValaQuenta/blob/main/archive/ACA-025_singularity_null_turing_diagonal/README.md . The text below is kept as written.


<!-- engine-facts:begin -->
**Version:** 0.100 · **Confidence floor:** THEORETICAL · **Equations:** 5 · **Toolbox:** [every equation with its parameters](toolbox/14_singularity_null.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/operators/singularity_null/`  
**Notebooks:** [singularity_null/01_circle_null_and_tower_collapse.ipynb](../notebooks/singularity_null/01_circle_null_and_tower_collapse.ipynb), [singularity_null/02_bk_singularity_and_flt_primes.ipynb](../notebooks/singularity_null/02_bk_singularity_and_flt_primes.ipynb)  
**Claim:** The Singularity IS identity. The circle says NULL exactly one way — the Ptolemy inversion — and the Cayley-Dickson tower collapses onto it.


**Reference:** every equation with its parameters — [toolbox](toolbox/14_singularity_null.md) · API — [singularity_null](https://michaelrendier.github.io/ValaQuenta/api/engines/operators/singularity_null.html). This page is the record; it holds no API.

---

## What it computes

The Singularity IS identity. The Hamiltonian sees only one thing: AWAY. Engines: circle-null modes (Ptolemy inversion = 1 word), tower collapse snakes (n-ball volume = Snakes & Ladders board, peak n*≈5.257), Berry-Keating singularity (H=xp, repulsive fixed point, σ=½ equatorial geodesic), FLT prime extinction sieve (primes defined by negative space, σ=½ as FLT boundary).

This is the engine where the **Null Operator** is the whole subject. e₀ = 1 is the multiplicative identity, square_1, V(0)=1, the fixed point. NULL-as-identity: nothing × nothing = p. The prime IS a singularity in factor space — its identity is its negative space, what it cannot be.

`flt_prime_extinction_sieve`: FLT defines primes by extinction. What cannot be factored IS the prime. The sieve is defined by what it removes.

`tower_collapse_snakes` reads Snakes and Ladders as the CD tower, with V(n) as the board.


## The Null Operator

`e₀ = 1` is the multiplicative **identity** of the algebra — The Null Operator.
It never participates in zero-divisor crossings and it is the reference axis of
the Cayley-Dickson tower.

This matters when reading results from this engine: where a computation returns
the identity, or `V(0)=1`, or an unchanged value, **that is the answer, not a
missing one**. NULL-as-identity is the operative convention — nothing × nothing
= p; the prime IS a singularity in factor space. An engine reporting e₀ has not
failed to produce a result.

## Results — run 2026-07-28

5/5 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `berry_keating_singularity` | ESTABLISHED | ✓ | {'claim': 'The singularity is the repulsive fixed point of H_BK=xp. σ=½ is the equatoria… |
| `circle_null_modes` | ESTABLISHED | ✓ | {'claim': 'Circle says NULL exactly ONE way: the Ptolemy inversion. Every zero-divisor p… |
| `flt_prime_extinction_sieve` | ESTABLISHED | ✓ | {'claim': 'FLT defines primes by extinction. What cannot be factored IS prime. They exis… |
| `tower_collapse_snakes` | ESTABLISHED | ✓ | {'claim': 'Snakes and Ladders IS the Cayley-Dickson tower. V(n) = board height. Peak at … |
| `full_singularity_null` | THEORETICAL | ✓ | {'theme': 'Singularity-NULL Engine — The Singularity IS Identity. The Tower Collapses.',… |

## Open

- Module floor is THEORETICAL. The four component engines are individually ESTABLISHED; the unification `full_singularity_null` is not.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the singularity IS the identity e₀ (0_RB) | read the all-empty scope as one object | -1 · — | MINGLING | DEFINITIONAL | **FLAGGED** — deficit: the flat circle "says NULL one way" — one direction underdetermined (a flattening artifact) |


Calibration: this verdict agrees with the page's stated status (**THEORETICAL**).

---

## Gamma function: the n-ball (added 2026-11-27)

Gamma appears in this engine (see the code for where). It is also the bookkeeping of a hypersphere: the Gaussian integral of e^(−|x|²) over n dimensions is (√π)^n = (S/2)·Γ(n/2), so the unit ball has volume V(n) = π^(n/2)/Γ(n/2 + 1) and the unit sphere area S(n) = 2π^(n/2)/Γ(n/2) = n·V(n) for every real n. At n = 2 these are π and 2π, the circle. V peaks at n = 5.2569464 and S at n = 7.2569464 (`bell_curve.nball_peak`, which is the `n* ≈ 5.257` of the Ainulindale texts; its identification with the BAO freeze point is THEORETICAL, not computed). Machinery: `ValaQuenta/engines/statistics_and_signal/bell_curve/maths.py` (`nball_volume`, `nsphere_area`, `nball_peak`); pictures: `gallery/hypergon_constructibility/canvas2d_nball.html` (the curves, the poles of Γ at 0, −1, −2, …) and `canvas2d_frame3d.html` (the curve in the frame n, V, S).
