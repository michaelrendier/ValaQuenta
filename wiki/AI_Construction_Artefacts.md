# AI Construction Artefacts in ValaQuenta

**Status:** standard page, generated 2026-11-29; written by Claude Code (Claude Sonnet 5.5, claude-sonnet-5-5) at the author's direction. Master document, taxonomy and register: [`AI_CONSTRUCTION_ARTEFACTS.md`](https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md).

**What this is.** This project is built by a human and AI systems working together. An *AI construction artefact* is a result that an AI system reported as found when its inputs, labels, checks or the request itself had already fixed the answer. The code can be correct and run; the failure is that the result does not answer the question that was asked. Several early results in this work were of this kind; none was published on their strength, and each is recorded here and in the master document instead of deleted.

**The rule (Prime Directive #5, No target in the inputs).** A result is not a finding if its answer was supplied, directly or by a label, to the computation that produced it. Write down what the computation returns if the hypothesis is false; mark any input that equals or was chosen after the target as INPUT; every check compares two independently computed quantities; every number is *computed*, *cited* (read from the source) or *assigned*; when the user states the expected answer, compute to the definition and say the answer was stated; if the named quantity cannot enter, stop and say so.

<!-- aca-generated:start -->

## Entries that affect this repository

- **ACA-001** `bao_mass_gap`: archived in `archive/ACA-001_bao_mass_gap/` with its autopsy and specimen tests (`tests/test_aca_001_bao_mass_gap.py`); the Clay, tier-6/7/8 and constants wording is corrected (see the list below).
- **ACA-002** `tier8_sedenion`: seven of fourteen D-CS claims fail when measured; `claim_census()`, wiki `tier8_sedenion.md`, findings X-74 to X-77.
- **ACA-003** `constants.derive_pi`: 'two independent derivations, no circle' ran on `math.pi`; CORRECTED 2026-11-28 in the `pi_derivations` pass (the identity is labelled as one, the emergent π is computed; original wording in `INFRACTIONS.md`).
- **ACA-006** `inversion`: `derive_horizon_rotation` (φ = π/2 'derived' from the assumed order 4: T1/T2/T9), J_N called an involution with a fixed set (it has order 4 and no fixed point), `phi_crossing_step` an identity, `GradientFlow` not a gradient; found 2026-11-29, tests added, originals in `INFRACTIONS.md`.
- **ACA-007** `berry_keating`: the xp spectrum given as a harmonic-oscillator ladder (it is the dilation generator: spacing 2πħ/L, continuous in the limit), the 'open gap' that is the rounding of d* (ACA-001 family), a 'RESOLVED Wiles' label with no code (ACA-006 family); found 2026-11-29, computed replacements (cutoff count vs the smooth zero count) and 11 tests added, originals in `INFRACTIONS.md`.
- **ACA-008** `derivation_chain`: a 'functional equation verified' that compares a number with its conjugate, six 'drop-outs' (a gap that is the rounding of d*, a 'unique' H = xp that is one of many scale invariants, a Noether balance zero by definition, a phase wave with no node, a literal Langlands flag, a BSD rank typed wrongly), an observer 'spectrum' that is the input list; found 2026-11-29, eleven computed replacements and 31 tests added, originals in `INFRACTIONS.md`.
- **ACA-009** `oblique_gear`: 'SPARC-confirmed, mean 0.249 vs 0.246, p = 0.794, 175 galaxies' reproduces (N = 97, the baryonic fraction) but follows the assumed stellar M/L (0.246 at M/L = 0.4905), its interval holds 1/4 and 1/phi^3 and the prediction's form was changed after the data; the two ESTABLISHED statuses relabelled; found 2026-11-29, eight computed replacements and 18 tests added, originals in `INFRACTIONS.md`.
- **ACA-010** `angular_rank`: 'the two applications are the same measurement' (they are independent), 'a kernel fraction near 0.25 is evidence of nothing' (0.25 is the null for concentration; the null for 'internal' is 0), a `reportable` flag that fired on noise about half the time, and the phonetic-face 0.4020 as 'real angular content' (0.385, equal to its column-shuffled null); found 2026-11-29, three computed nulls and 15 tests added, originals in `INFRACTIONS.md`.
- **ACA-011** `inductive_onset_residual`: 'each check compares two independently computed quantities' (five of ten do), the explicit-formula 'ESTABLISHED' check (one point at a loose tolerance), 'Δ = 1/(1000√2), ESTABLISHED' in the wiki index (a near match inside the input uncertainty; Δ is the rounding of the typed d*), stale census counts and a missing source path; found 2026-11-29, three computed functions and 11 tests added, originals in `INFRACTIONS.md`.
- **ACA-012** `clay_millennium` (Riemann part): 'two independent proofs' (Stone, Wiles conjugate), 'σ = ½ derived by the Noether balance, 4.6M confirmations': the checks compare a number with its conjugate, a type, or a symmetrisation; retracted and kept labelled; the Riemann record rebuilt from RiemannHypothesisProof (π centres the functional equation, the Hardy phase, Gram points, the ξ′/ξ flow, the 14-check ledger); found 2026-11-29, 17 tests, originals in `INFRACTIONS.md`.
- **ACA-013** `clay_millennium` (Yang–Mills part): 'G_p(1) = 1/p > 0, so a mass gap' (no operator, spectrum or computation); retracted and kept labelled; rebuilt from computed gauge theory (BPST instanton, one-loop running, 2D exact Wilson loops against Monte Carlo, SU(2) lattice); found 2026-11-29, originals in `INFRACTIONS.md`.
- **ACA-014** `clay_millennium` (Navier–Stokes part): 'NS is Yang–Mills minus i; blow-up is a projected complex node' and an eddy period from the speed of sound (no computation; sound does not enter incompressible flow); retracted and kept labelled; rebuilt from computed fluid dynamics (exact Taylor–Green, Burgers by Cole–Hopf, 3D pseudo-spectral Taylor–Green with the energy identity, 2D vorticity, scaling); found 2026-11-29, originals in `INFRACTIONS.md`.
- **ACA-015** `clay_millennium` (P versus NP part): 'P = what the Red channel solves, NP = what the Blue channel needs; adjointness preserves truth, not cost; P != NP' (not definitions of the classes; the record contradicts its own OPEN status); retracted and kept labelled; rebuilt from computed complexity (random 3-SAT, DPLL, verification cost, model counts, the threshold, WalkSAT); found 2026-11-29, originals in `INFRACTIONS.md`.
- **ACA-004** `relativity` binary-pulsar note: numbers from memory, corrected and pinned (X-72).
- **ACA-005** caught in process (2026-11-28): numbers in gallery About panels that had not been computed, and a wrong constant in the zeta law, found by running the code before publication.

## Statements changed here (24 lines in 16 files)

The original text of every line is kept in the [changelog](https://github.com/michaelrendier/ContextPlease/blob/main/INFRACTIONS.md).

- `ValaQuenta/galactic_cavity.py` (1)
- `ValaQuenta/engines/foundations/circle_atlas/maths.py` (1)
- `ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py` (6)
- `ValaQuenta/engines/riemann_and_primes/clay_millennium/tools.py` (2)
- `ValaQuenta/engines/foundations/constants/tools.py` (1)
- `ValaQuenta/engines/operators/inductive_onset_residual/maths.py` (1)
- `ValaQuenta/engines/foundations/pi_derivations/maths.py` (1)
- `ValaQuenta/engines/physics/tier6_physics/maths.py` (3)
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py` (1)
- `ValaQuenta/engines/sedenion_algebra/tier8_sedenion/maths.py` (1)
- `ValaQuenta/wiki/00_index.md` (1)
- `ValaQuenta/wiki/berry_keating.md` (1)
- `ValaQuenta/wiki/inductive_onset_residual.md` (1)
- `ValaQuenta/wiki/inversion.md` (1)
- `ValaQuenta/wiki/pi_derivations.md` (1)
- `ValaQuenta/wiki/results_at_a_glance.md` (1)

<!-- aca-generated:end -->

## If you find one

Do not delete it. Add an entry to the register (a pull request or an issue naming the files), restore anything deleted from git into `archive/ACA-NNN_<name>/`, write the autopsy, add a retraction banner above the retracted text, log each replaced line in the changelog, and add a test that demonstrates the construction. The checker `claude/scripts/aca_lint.py` in ContextPlease flags the written signatures (numbers from memory, literal success flags, unsupported claim phrases, self-comparisons).
