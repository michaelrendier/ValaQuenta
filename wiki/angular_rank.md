# angular_rank — The 16D Oscilloscope

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** THEORETICAL · **Equations:** 15 · **Paper:** [section 19 of the engineering paper (engine 16)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Toolbox:** [every equation with its parameters](toolbox/30_angular_rank.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

`engines/sedenion_algebra/angular_rank/` · v0.2 · Status: **ESTABLISHED:CALCULATED** (the algebra: {4,8,4}, antisymmetry, nulls) / **THEORETICAL:CALCULATED** (the instrument's readings, the calibration, the provenance application)

Angular content and subspace occupancy, measured on a **frozen datum**.

> **Clean House 2026-11-29 (ACA-010).** Four statements on this page were measured and do not hold as first written. They stay where they were, marked **RETRACTED**; the measurements are in [Clean House 2026-11-29](#clean-house-2026-11-29-aca-010) below and in `tests/test_angular_rank.py` (15 tests). The engine had no tests before. What holds: the {4,8,4} split (reproduced with an independent Cayley–Dickson product), the datum discipline, the exact isotropic baseline 4/16. What did not: "the same measurement", "0.25 is evidence of nothing" (for provenance), the `reportable` flag, and "the phonetic face is the only construction with real angular content".


**Reference:** every equation with its parameters — [toolbox](toolbox/30_angular_rank.md) · API — [angular_rank](https://michaelrendier.github.io/ValaQuenta/api/engines/sedenion_algebra/angular_rank.html). This page is the record; it holds no API.

---

## What it measures

A signal arrives. It is embedded in the 16 sedenion dimensions. Three questions are then
answerable **without knowing its language, its meaning, or its author**:

| # | question | function |
|---|---|---|
| 1 | how much **direction** survives once the common mode is removed? | `angular_residual` |
| 2 | which dimensions are populated, at what **rank**? | `occupancy`, `numerical_rank` |
| 3 | does it reach `ker(L_a)` — what the internal channel **cannot** produce? | `null_occupancy` |

**Question 3 is the internal/external provenance test. Question 1 is the language-agnostic
stress test. They are the same measurement.** One instrument, two applications — as the
Larynx is one operation with two applications (UDEO translation and the ECC crack,
Phase 19).
*[RETRACTED 2026-11-29, ACA-010: one instrument (an SVD of one datum), two independent numbers. Text kept as written.]*

---

## The datum discipline — the correction this module exists to enforce

> *"we don't remove items from a list while iterating over it… that's an amateur move…
> that is definitely iterating over a field while modifying it. by the nature of code,
> that's going to drift and possibly seize the engine down the line"*
> — Cody Michael Allison, 2026-08-15

`Operating-L-IO.md` §4.4 first proposed reading "dimensions the internal trace never
populates" — while the thinking threads were concurrently **growing that trace**. That is
iterate-while-modify one level up. It does not raise. It **drifts**, silently, until the
internal span covers `ker(L_a)` and the instrument reports *all quiet* forever.

The fix is not a lock. It is a **datum**:

```python
d0 = datum(field, 'ear_t0')       # immutable, sha256 content stamp — DEFINITIONAL
angular_residual(d0)              # returns the stamp it read
sight(d0, field)                  # one guarded read: did it move? (binary)
bearing(d_before, d_after)        # RELATIONAL: how far, bounded or accumulating
```

- `datum()` is the **only** way into the module. Every other entry point raises
  `TypeError` on a live sequence, with the reason in the message.
- Every result carries the stamp of the datum it read.
- `bearing()` measures drift **between** two datums, so a measurement never straddles
  a write.

> ⚠ **No measurement is reportable without its datum.** Same rule shape as *no result
> without its null* (`L_IO_SPECIFICATION.md` §3).

**Mutation is not the bug. Mutation measured across an unbounded interval is the bug.**
Phase 27.3 is the bounded reference — net winding +0.0000 turns, non-accumulating, held
by the gearing rather than computed. `bearing()` reports `stale_measurements: True`
the moment the span moves, which is the signal to re-datum rather than keep reading.

---

## The two mandatory nulls

**1. Isotropic baseline for kernel occupancy — exactly `nullity/dim`.**

```
analytic  0.25          measured  0.250968   (20,000 isotropic draws)
```

An isotropic random field already puts **4/16 = 25%** of its energy in `ker(L_a)`.

> ⚠ A raw kernel fraction near 0.25 is **evidence of nothing**. Only the **excess** is a
> signal. *[RETRACTED 2026-11-29, ACA-010, as a statement about provenance: 0.25 is the null for “is the external signal concentrated in the kernel?”. The null for “is it internal?” is 0 (an internal output has kernel energy 1.5e-32), so 0.25 refutes “purely internal”. The value 4/16 itself holds.]* `null_occupancy()` returns `excess` and `reportable` alongside the raw
> fraction so the bare number cannot travel alone. Same discipline as *read the z-score,
> never the raw r*.

**2. The calibration is embedding-specific.**

| reference | angular residual | collapse cos |
|---|---|---|
| scalar address | 0.0000 | 1.0000 |
| character encoder (Phase 23) | 0.0002 | 0.9998 |
| phonetic face (Phase 27.2) | **0.4020** *(re-measured 0.3852 on the page's 23 words, 0.3104 over 123,455 CMUdict entries)* | 0.9109 |

> ⚠ Measured on the **phonetic face** embedding. They **do not transfer** to
> `embed_log_bands` or any other embedding. `score_against_calibration()` returns the
> caveat attached to the answer. Comparing residuals across embeddings is meaningless.

---

## The honest check

`verify_null_space()` reproduces `Null-Space-of-the-Zero-Divisor.md` from the
Cayley–Dickson table, as a **check, not an input**:

```
a = (e_1 + e_10)/sqrt(2)     Assessor (1,2), strut 3

nullity           4
rank             12
singular values   sqrt2 x4,  1 x8,  0 x4        the {4,8,4} split
matches_published True
```

`L_a` is built from `box_kite.maths.basis_mul` — one multiplication table in the repo,
borrowed rather than reimplemented — and cross-checked against `box_kite`'s independent
`multiply()`: `L_a x == a·x` for random `x`.

---

## The silent failure mode

> ⚠ `null_occupancy()` returning ~0 is **ambiguous**. It means *either* no external
> signal *or* the ear is wired **through** `L_a` instead of summed in downstream of it —
> in which case the external component is annihilated identically and the instrument is
> blind, with no error raised.
>
> The caveat ships in the return value. Verify the wiring separately;
> see `Operating-L-IO.md` §4.4.

---

## Results

```
verify_null_space          nullity 4, rank 12, {sqrt2 x4, 1 x8, 0 x4}   matches_published True
null_occupancy_baseline    analytic 0.25   measured 0.250968   agreement True
angular_residual (scalar field)     0.000000     — a scalar wearing 16 coordinates
angular_residual (isotropic n=200)  0.9646       — rank 16, participation ratio 15.89
null_occupancy (built in kernel)    1.000000     — excess +0.75
null_occupancy (isotropic)          0.2501       — excess +0.0001, reportable False (under the old rule `fraction > 0.25` this reads True)
bearing    (span 4 -> 16)           rank_delta +12, stale_measurements True
```

---

## Formulary

15 equations: `verify_null_space`, `null_occupancy_baseline`, `angular_residual`,
`calibration`, `null_occupancy`, `external_component`, `bearing`, `numerical_rank`,
`occupancy`, `embed_log_bands`, `angular_report`, `null_space`, and (2026-11-29) `internal_channel_check`, `null_occupancy_matched`, `angular_residual_null`.

---

## Open

| item | status |
|---|---|
| does a real ear injection land in `ker(L_a)` at all? | **untested** — the whole provenance test depends on it |
| ear summed downstream of `L_a`, not through it | wiring unverified; fails silently if wrong (measured 2026-11-29: downstream reads ≈0.25, through reads 0) |
| VAPMIP `monad.c`: one `G` under one `pthread_mutex_t G.lock` | **blocker** — provenance destroyed at write; no downstream test can recover it |
| cetacean corpus | none in repo; instrument is calibrated and waiting |
| an embedding-independent angular statistic | none; every number here is embedding-relative |
| a null for the angular residual that is not the geometry of nonnegative features | `angular_residual_null` gives the column-shuffled and isotropic values; no statistic yet separates row structure from per-feature values |

---

## Clean House 2026-11-29 (ACA-010)

Each claim was written down with what a false hypothesis would return, then measured by a route that does not share the engine's table. Census script and output: `ContextPlease/claude/scratchpad/2026-11-29_angular_rank/`. Conditioning (T10): the claims were made in the engine's own docstrings in 2026-08; no request named an answer.

| claim | outcome | evidence |
|---|---|---|
| {4,8,4} split of `L_a`, a = (e₁+e₁₀)/√2 | **HOLDS** | own Cayley–Dickson doubling product (not `box_kite`), same matrix to 0.0; counts (4, 8, 4); 84 of the 210 vectors (e_i ± e_j)/√2 are zero divisors, each nullity 4, the other 126 nullity 0 — `test_the_448_split_…`, `test_84_of_the_210_…` |
| the internal channel cannot reach `ker(L_a)` | **HOLDS** | `L_a` is antisymmetric (max \|L + Lᵀ\| = 0), so image ⟂ kernel; kernel energy of `L_a x` = 1.5e-32 — `internal_channel_check` |
| isotropic kernel fraction is exactly nullity/dim | **HOLDS** | mean 0.25, sd equals that of Beta(2n, 6n) at n = 3, 20, 200 |
| question 1 and question 3 "are the same measurement" | **FAILS** (T5, T9) | identical vectors inside the kernel: residual 0.0, excess +0.75; isotropic field projected out of the kernel: residual 0.93, excess −0.25 — `test_specimen_question_1_and_question_3_are_independent` |
| a kernel fraction near 0.25 is "evidence of nothing" | **FAILS** for provenance | the null for “internal” is 0; 0.25 refutes “purely internal”; it is the null for “concentrated in the kernel” only |
| `reportable = fraction > 0.25` | **FAILS** (T4) | fires on isotropic noise 48–52% of the time (n = 5, 20, 100); the exact Beta(2n, 6n) tail at 0.05 fires 5% — kept as `reportable_before_2026_11_29` |
| phonetic face residual 0.4020, "the only construction with real angular content" | **HOLDS-WITH-CHANGE** (T6) | 0.3852 on the 23 words, 0.3104 over 123,455 entries; a column-shuffled copy (same per-feature values, no row structure) gives 0.385 ± 0.004; an isotropic field of the same shape 0.95 |
| calibration verdict thresholds 0.01 / 0.20 / 0.60 | **ASSIGNED** | chosen by hand; an isotropic field scores "HIGHLY ANGULAR" |
| `embed_log_bands` is language-agnostic and the 0.25 baseline applies | **HOLDS-WITH-CHANGE** | the embedding is nonnegative and all rows lie near one direction: white-noise spectra give kernel fraction 0.486 (isotropic p ≈ 0, "reportable") and residual 0.027; against the matched null the excess is 2e-5 — `null_occupancy_matched` |
| the kernel test is a provenance detector | **HOLDS-WITH-CHANGE** | one-sided: kernel energy proves “not purely internal”; an external signal inside image(`L_a`) reads 0, exactly as an internal one does |
| datum stamp: "a single changed element is visible" | **HOLDS-WITH-CHANGE** | to about 1e-12 of the leading digit (13 significant digits); +1e-11 on an element of size 3 changes the stamp, +1e-14 does not |
| Phase 27.3 winding +0.0000 "held by the gearing" | **HOLDS-WITH-CHANGE** | the winding of 1 + e·exp(−4iφ) is 0 for any e < R and −4 for e = 1.3: it follows e < R, not the gear ratio — `test_the_winding_…` |
| "provenance is undecidable from the signal; carry it from the port" | **NO-MACHINERY** | a CLAIM (page 86 §1 already labels it an informal diagonal argument); nothing here computes it |
| does a real ear injection land in `ker(L_a)` | **OPEN** | no ear |

### What the instrument does and does not do, after the pass

- **Two nulls, two questions.** “Is the external signal concentrated in the kernel?” — null 0.25 (exact Beta for isotropic Gaussian rows; `null_occupancy` gives `p_value_isotropic`; for a nonnegative embedding use `null_occupancy_matched`). “Is it purely internal?” — null 0; any fraction above rounding refutes it (`consistent_with_internal`).
- **A residual is read against its matched null.** `angular_residual_null` returns the column-shuffled and isotropic values beside the residual; `angular_report` carries it. The residual of nonnegative features is low because the rows share one direction, whether or not they carry structure.
- **Only the stamp resolution, the nulls and the labels changed**; no function was removed, the old `reportable` rule and the old calibration wording are kept under dated keys and RETRACTED notes.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the 16D angular-rank read; {4,8,4} reproduced as a CHECK | the rank test (reads which coordinates lit, decides nothing) | 3 · ADD | LAURELIN | DESCRIPTIVE | **DESCRIPTIVE-OK** |


Calibration: this verdict agrees with the page's stated status (**ESTABLISHED**).

## Related

- `VAPMIP/docs/wiki/Operating-L-IO.md` §4 — the provenance argument and its retraction
- `VAPMIP/docs/wiki/Null-Space-of-the-Zero-Divisor.md` — the {4,8,4} split
- `box_kite.md` — the CD table and ZD geometry this borrows
- `Ainulindale/wiki/86_the_16d_oscilloscope.md` — narrative page
- Phase 27.2 (angular residual), Phase 27.3 (bounded precession — the *kinematic* sense;
  see Operating-L_(I|O) Addendum A.2 on why `bearing()` does not reuse that word),
  Phase 19 (the organs)

## Provenance

Moved from the module docstring: a docstring instructs the caller and holds no history; this section is the record.

> "we don't remove items from a list while iterating over it... that's an
> 
> ::
> 
>  amateur move... that is definitely iterating over a field while modifying
>  it. by the nature of code, that's going to drift and possibly seize the
>  engine down the line"          -- Cody Michael Allison, 2026-08-15
