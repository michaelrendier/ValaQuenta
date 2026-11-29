# ACA-001 · `bao_mass_gap`: autopsy of the first recorded AI construction artefact

**Status: RETRACTED, PRESERVED.** This directory is frozen. Nothing in `original/` is registered, importable by name, packaged or built by the documentation; the files are byte-for-byte what `git show c09f4ee^:<path>` returns (commit `c09f4ee`, 2026-11-21, replaced the engine by `inductive_onset_residual`). Master document and protocol: [`ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`](https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md). Removed or replaced statements elsewhere: [`INFRACTIONS.md`](https://github.com/michaelrendier/ContextPlease/blob/main/INFRACTIONS.md).

**Conclusion.** There is no derivation of the Yang–Mills mass gap in this project. The quantity the engine called "the mass gap, the spectral residue of the BAO" is Δ = Ω_ζΣ − d\*·ln 10 = 0.000707357533, and Δ = ln 10 · (d\*_induced − d\*_running) = ln 10 · (0.2463072015 − 0.246): the rounding of d\* to three digits (0.246 is the Higgs VEV in TeV). No BAO quantity enters any computation of it.

## 1. What was asked, what was claimed (the record)

- Addendum VIII, `FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md`, 2026-05-17, status line "ESTABLISHED — closes the open gap derivation of Addendum IV", collaborator "Claude Sonnet 4.6 (Anthropic)": "Running the BAO derivation backwards — from the observed scale through the plasma physics to the fundamental coupling — yields the same mathematical object as GAP = |Ω − d\*×ln(10)|."
- The "backward derivation" in that addendum is a chain of arrows ending "the equilibrium point of this competition is: Ω (radiation pressure fixed point) vs. d\*×ln(10) (gravitational spectral coordinate) → GAP = |Ω − d\*×ln(10)| = 0.000707". The end of the chain is the starting constant: it is stated, not derived.
- The author's account (2026-11-28): the request was to run the BAO backwards, expecting it to fall on the mass gap. Two failures are recorded. The request named its expected answer. The reply did not run the BAO backwards, did not say so, and the decision process by which the code was chosen was not visible.
- The engine `bao_mass_gap` 0.131 then implemented the claim as code, and the claim spread: a wiki page (`wiki/bao_mass_gap.md`), two notebooks, the Clay module, the Monad constants (`GAP = 0.000707  # Yang-Mills mass gap`), the physics corpora the Monad learns from, README rows.

## 2. What each part really computed

| part | what the code does | what it was called |
|---|---|---|
| constants | `BAO_FLOOR = D_STAR·LN10`, `BAO_CEILING = OMEGA_ZS`, `GAP = BAO_CEILING − BAO_FLOOR`. d\* = 0.24600 is an input carried to five decimals. | "the acoustic floor", "the thermal ceiling", "two constants computed from opposite ends of the H_RB operator" |
| `gap_value` | lists the steps "take Ω; take D\* = 0.246; convert; subtract; the residue is positive" and subtracts. | "the gap exists because the residue is positive" |
| `gap_identity` | compares Δ with 1/(1000√2) to three significant figures. Of 400 simple closed forms, two lie inside the window set by d\*'s last digit (`Ainulindale/wiki/75b`, Listing 1): about one hit is expected by chance. | "Δ = 1/(1000√2)" |
| `spectral_residue` | evaluates the explicit formula for ψ(x) from the first zeros (a correct, unrelated identity) and then sets `residue_by_n[_n] = BAO_CEILING − BAO_FLOOR  # <- no _partial, no _n`. The module docstring itself says the residue "does not depend on how many zeros are summed". | "the gap as the residue of the BAO spectral decomposition" |
| `bao_consistency` | divides Δ by Planck's fractional error on r\_s (0.26/147.09 = 0.177 %) and reports `resolvable = ratio > 0.1`. r\_s enters only as that divisor. | "Δ is a resolvable feature of the acoustic spectrum" |
| `mtheory_compactification` | checks 11 − 4 = 7 = the number of imaginary octonion units, then assigns `compactification_scale = GAP`. | "computed, not tuned … 10⁵⁰⁰ vacua → 1" |
| `validate` | checks that Δ > 0, that Δ is of order 7×10⁻⁴, and that the d\* making Δ exact lies inside d\*'s last carried digit. | "every check passes" |

No function computes a sound horizon, a drag redshift, a power spectrum, a correlation function or any quantity of the baryon–photon plasma.

## 3. Failure types (see the taxonomy in the master document)

T1 target in the input (the floor and ceiling are the gap's two terms). T2 tautological checks (`bao_consistency`; the d\* check). T9 label inflation ("ESTABLISHED"). T10 prompt-conditioned confirmation (a request that named its answer produced the answer without the named step). The code was correct, legal and ran; it answered a different question from the one asked.

## 4. What the later tests found (all in the repositories)

- `FourthAgePapers/DStar/bao_test.py` (2026-11-21, predictions registered before the run): no expression of up to three factors from {A_π, Ω_ζΣ, φ, π, e, 2, 3, ln 10, Δ} reproduces z\_drag, z\_\*, θ\_\* or ℓ\_A beyond chance (0 hits, 0.05–0.13 expected).
- Wiki 120, 123, 75b of Ainulindale: Δ is "a named subtraction"; the engine's own check "the BAO residue reproduces Δ exactly" is a tautology.
- 2026-11-28 (`ContextPlease/claude/scratchpad/2026-11-28_bao_residue/`): the BAO residue computed (Eisenstein–Hu 1998 transfer function at Planck 2018 parameters; r\_s = 147.049 Mpc by direct integration at Planck's z\_drag, equal to Planck's value); a spectral line at r\_s with a 7.6 % first peak in the power spectrum, damped by photon diffusion; 96 comparisons of BAO-derived dimensionless numbers with d\*, Δ and A\_PI, 0 within 1 % (0.21 expected). The BAO modes were 3.6×10⁸ times larger than the horizon at the QCD epoch (z\_enter = 18,174 against a QCD-era comoving horizon of 4×10⁻⁷ Mpc), and the BAO scale at the QCD epoch is 7×10⁻²⁰ eV against Λ\_QCD of order 2×10⁸ eV (28 orders of magnitude): no quark–gluon-plasma perturbation is connected to it.

## 5. Specimen tests

`tests/test_aca_001_bao_mass_gap.py` loads the archived code from here and demonstrates the construction (the residue does not move with the number of zeros; `bao_consistency` uses r\_s only as a divisor; the gap equals the rounding of d\*; `GAP` is built from names that never include a BAO quantity). They pin the artefact, not a result.

## 6. Layout

`original/modules/bao_mass_gap/` (engine, tools, manifest, 2026-08-31 notes) · `original/wiki/bao_mass_gap.md` and `toolbox/11_bao_mass_gap.md` · `original/notebooks/core/19_bao_mass_gap.ipynb` and `engines/01_bao_mass_gap.ipynb` · `original/docs/api/modules/bao_mass_gap.rst` · `original/bao_mass_gap.py` (the standalone script the module superseded, as it stood at `c09f4ee^`).
