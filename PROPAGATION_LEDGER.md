# Propagation ledger

Every downstream file ValaQuenta's tools changed or skipped. Working tree only; nothing committed from here.

- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/PROVENANCE.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/wiki/18_fermat_lattice.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/wiki/131_riemann_canonical_maths.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/wiki/123_sigma_rb_mass_gap_calibration.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/wiki/14_redblue_hamiltonian.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/wiki/70_precession_stroke_oblique_crank_trine.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/AgeThird/D-CS_Memory_Edit_TODO.md
- 2026-11-25 `h_rb_hat` d*-block applied to Ainulindale/AgeThird/VAPMIP_Paper.md
- 2026-11-25 `h_rb_hat` d*-block applied to FourthAgePapers/EquationSpace/06_results_facets.md
- 2026-11-25 `h_rb_hat` d*-block applied to GenerationalLineage/wiki/Concepts-What-It-Was-Built-To-Do.md
- 2026-11-25 `h_rb_hat` d*-block applied to PtolemyDesktop/MONAD.md
- 2026-11-25 `h_rb_hat` d*-block applied to PtolemyDesktop/wiki/RedBlueHamiltonian.md
- 2026-11-25 `h_rb_hat` d*-block applied to RiemannHypothesisProof/docs/RIEMANN_CANONICAL_MATHS.md

## 2026-11-26 · `t32_nilpotency` 0.110 / 0.120 (engine 3) — propagated by hand (the d*-block tool does not apply: the engine does not use d*)
- `FourthAgePapers/FermatMonster/engine/fermat_monster_engine.py`: `t32_nilpotency_check` now reports `random_word_baseline_pct` and `gap_primes_prime_matched_control` (imports `matched_prime_control`).
- `TuringStack/sha1_demonstration.md`, `FourthAgePapers/CryptoVulnerability/sha1_demonstration.md`: "global annihilator" and "closed zero-ideal" corrected to the null subalgebra / detector statement, retraction kept in the text.
- `TuringStack/sha256_iv_zero_divisor_demo.py` (comments), `TuringStack/fermat_sedenion_test.py`, `FourthAgePapers/CryptoVulnerability/fermat_sedenion_test.py`: pointer to the maintained copy.
- `GenerationalLineage/engine/toolsets/t32_nilpotency.py`, `wiki/T32-Nilpotency.md`: name-collision note (path nilpotent vs word nilpotent).
- `Ainulindale/wiki/78_t32_nilpotency.md` (§5, §6), `01_overview.md` (version), `135_engine_findings_ledger.md` (X-60, X-61, X-62).
- Checked, no change needed: `SedenionSpectralRelativity` (no use), `RiemannHypothesisProof` (names only), `PtolemyDesktop` (no use of the engine), `VAPMIP` Tuning-the-Engine 19 (never edited; X-60 is its correction), `ContextPlease` hist_wiki (archives).
- Galleries: `gallery/t32_nilpotency/` registered in the central index (`ContextPlease/claude/galleries/build_index.py`, `michaelrendier.github.io/index.html`); `.github/workflows/docs.yml` now copies the gallery and the flow charts into the published site.

## 2026-11-27 · `hypergon_constructibility` 0.200 and `bell_curve` 1.2 (n-ball / Gamma)
- `Ainulindale`: wiki 77 (§3 note, new §6 Niemeier gap), ledger X-64 to X-67, `TODO.md` and wiki 138 (n* computed; BAO reading stays THEORETICAL).
- `FourthAgePapers/FermatMonster/engine/fermat_monster_engine.py`: the proof text in `fermat_n_shape_map` replaced by the four-line proof; status of the N-shape reading stated.
- Gamma / n-ball pointer added to the wiki pages of the ValaQuenta engines that use Gamma: `circle_atlas`, `prime_gauge_field`, `add_scale_sign`, `pi_derivations`, `singularity_null`, `tier7_cosmos`, `relativity`, `zeta_uns_path` (and the full section in `bell_curve`).
- Galleries: `gallery/hypergon_constructibility/` in the central index (`ContextPlease/claude/galleries/build_index.py`) and in `.github/workflows/docs.yml`.
- Not yet touched, by design: the `RiemannHypothesisProof` TODO "N-shape peak vs n* = 5.257" (now answered as a computed value; the algebraic connection is still to be derived), `FourthAgePapers/NBallTransformer` (no text to update; notebooks only), `GenerationalLineage` and the other repositories that call Gamma in their own code (the pointer is the engine in ValaQuenta).

## 2026-11-27 · `box_kite` 0.3 (the labelled group)
- `Ainulindale`: wiki 84 (the group sentence), ledger X-68.
- Checked, no change needed: every other mention of PSL(2,7) in the active repositories uses it as Aut(Fano) = GL(3,2), which remains correct (it is the quotient). Not edited, by design: the verbatim engine snapshots under `FourthAgePapers/ScalarContextPropagation/repo_appendix/box_kite_engine/` and `VAPMIP/FourthAgePaper/...` (appendix copies), and Tuning-the-Engine 25 (never edited); they still carry the earlier sentence.

## 2026-11-27 · `box_kite` 0.4 (visuals, the split result)
- `Ainulindale`: ledger X-69 (non-split; associator octonion block not flat); wiki 84 gains a pointer to the gallery.
- Galleries: `gallery/box_kite/` in the central index (`ContextPlease/claude/galleries/build_index.py`, port 8793) and in `.github/workflows/docs.yml`.
- Still not edited, by design: the verbatim engine snapshots (`ScalarContextPropagation/repo_appendix/box_kite_engine/`, VAPMIP appendix copy) and Tuning-the-Engine; the 0.3 sentence in them stands as a dated snapshot.

## 2026-11-27 · `add_scale_sign` 0.2 (exact inverse)
- `GenerationalLineage/engine/add_scale_sign.py`: same `__invert__` fix (Fractions stay Fractions); its 179 tests pass.
- `Ainulindale`: ledger X-70.
- Checked by `tools/propagate.py`: the other downstream mentions (wiki 107, 95, SFR wiki, VAPMIP Ring-Circle-Operators) describe the datatype and do not quote the manifest's exactness claim; not edited. Verbatim snapshots and Tuning-the-Engine are not edited, by design.

## 2026-11-27 · `add_scale_sign` 0.3 (visuals, quadrant labels)
- `Ainulindale`: ledger X-71; wiki 107 gains a pointer to the gallery.
- Galleries: `gallery/add_scale_sign/` in the central index (`ContextPlease/claude/galleries/build_index.py`, port 8794) and in `.github/workflows/docs.yml`.
- `GenerationalLineage/engine/add_scale_sign.py` has no `to_smith`, so the quadrant fix does not apply there (checked by grep).

## 2026-11-27 · `bracketing_firing_order` 0.2 (the four orderings)
- `GenerationalLineage/engine/bracketing_firing_order.py` (+ `tests/test_firing_plans.py`, `wiki/Firing-Plans.md`): A–D, `mode_counts`, `evolve_operator`, `evolve_value`.
- `SedenionSpectralRelativity/firing_plan.py` is the origin and is not edited; the engine of record is now `ValaQuenta/engines/foundations/bracketing_firing_order`.
- Galleries (bracketing_firing_order 0.2): `gallery/bracketing_firing_order/` in the central index (`ContextPlease/claude/galleries/build_index.py`, port 8795) and in `.github/workflows/docs.yml`.

## 2026-11-28 · `ptycho_weak_lensing` 0.2 (pixels to shear)
- Downstream users of the engine: `BulletCluster` (shear_measure.py still uses second moments without a PSF: the correction route is this module; not wired in, by design, until a real PSF is in hand). `Ainulindale/wiki/132_ptycho_weak_lensing.md` gains a pointer. The repository's own engine notebook 21 is unchanged (the new part is documented in the wiki and the tests).

## 2026-11-28 · `relativity` 0.2 (Clean House engine 8)
- Binary-pulsar elements and the observed Ṗb value read from the papers (WNT 2010, WH 2016; PDFs in `ContextPlease/claude/references/binary_pulsar_B1913/` and `Ainulindale/references/relativity/`); `BINARY_PULSAR_REFERENCE` added; test added (32 in `Testing/test_relativity.py`); notebook 26 re-executed clean (0 errors); wiki `relativity.md`, `toolbox/43_relativity.md` regenerated, `Ainulindale/wiki/143` (d* four-faces note, Clean House note) and the findings ledger row X-72 updated.
- Downstream users: none beyond the documentation (propagate.py found 2 files; the other is the notebook generator in `ContextPlease/claude/scratchpad/2026-11-19_lagrangian_sm/`, unchanged and still valid).
- Test run 2026-11-28 (explicit order `pytest tests Testing`): 384 passed, 3 skipped, 1 failed: `Testing/test_lagrangian_sm.py::test_engine_is_registered_and_its_manifest_validates`, an order-dependent test (registry already populated; see findings ledger X-73). Passes alone and in CI order. Not caused by the relativity changes; left as recorded.

## 2026-11-28 · `tier8_sedenion` 0.2 (Clean House engine 9)
- The claude.ai-era D-CS claims re-measured (`claim_census`, 14 entries; findings X-74…X-77); failures kept as `Oops:` retractions in the code, the wiki and the Ainulindale documents that carry them (`AgeThird/D-CS_Paper.md`, wiki 27); `Tuning-the-Engine` and the archives are not edited (standing rule).
- Downstream: `engines/physics/tier6_physics/maths.py:287` carries the same wrong zero-divisor pair (left for that engine's pass); `engines/foundations/circle_atlas` imports `cd_mul` (unchanged); six other generated notebooks carry the unfixed setup cell (X-77).

## 2026-11-29 · circle_atlas 0.2 / pi_derivations 0.2 (Clean House pass)

| downstream | what was stale | change |
|---|---|---|
| `FourthAgePapers/TheInterface/README.md` | "18 close on the circle" (re-measured: 24 of 25; Berry–Keating raw is the exception); "28 routes" (now 43) | numbers corrected in §K–M with the date |
| `FourthAgePapers/BoxkiteHyperGyroscope` (`ask_holcus.py`, README) | imports `circle_atlas.maths` viewports `sedenion`, `kite_spectrum`, `anchored_readings` | unchanged: the entries still exist and run (their TO/FROM keys are as before; FROM now has `checked`) |
| `Ainulindale/wiki/137`, `138`, `135` | engine pass notes | updated 2026-11-28 / 29 |

## 2026-11-29 · inversion 0.2 (ACA-006)

| downstream | what was stale | change |
|---|---|---|
| `PtolemyDesktop/wiki/*.md` (12 pages: AndrewWiles, ShimuraTaniyamaEichler, Langlands, Deligne, Selberg, Dirac, Tesla, Cymatics, IEEE519, UF_Formulary_Index, UF_JoukowskyTransform, WatsonCrickFranklin) | "the J_N boundary r = 1 is fixed", "J_N is an involution", "J_N is Wiles' T_transform / the critical line" | retraction banner added under each title (text kept as written) |
| `UniversalSynth/docs/CANONICAL_MATHS.md` | says J_N "fixes the unit circle setwise" and applies it four times to return | correct as written (order 4, invariant circle); no change |
| `~/.clauderc_ValaQuenta` (`CTX_INVERSION`, injected every session) | described InversionMap/GradientFlow/four_horizons as ESTABLISHED and 'verified' | block replaced; mirrored to `ContextPlease/claude/clauderc/`; original logged in `INFRACTIONS.md` |
| `Ainulindale/wiki/03_inversion_engine.md`, `ValaQuenta/wiki/inversion.md`, `wiki/toolbox/07_inversion.md`, notebook `core/03_inversion` | the claims | banner + corrected statuses; toolbox regenerated; notebook re-run with new cells |

## 2026-11-29 · TuringStack reorganised (udeo_crypto / RSA / GPI_LLMVulnerability / references / wiki)

Pointers of the form `TuringStack/<old path>` in living documents and code comments were rewritten to the new paths (the map is `TuringStack/LAYOUT_MAP.md`): ValaQuenta (`wiki/emerger.md`, `wiki/hypergon_constructibility.md`, `paper/make_paper.py` and the generated paper, `engines/operators/h_rb_hat/sigma16.py`, `engines/sedenion_algebra/emerger/maths.py`, `engines/foundations/t32_nilpotency/maths.py`, `gallery/hrb/build_gallery.py`), Ainulindale wiki (81, 77, 109, 126), GenerationalLineage (`engine/emerger.py`, `engine/ping.py`, one wiki page), SedenionSpectralRelativity README, FourthAgePapers/AdditionMatrixOrbits README, ContextPlease (`claude/galleries/build_site.py`, `clauderc_context.md`) and the live context files `~/.clauderc_context`, `_context_2`, `_citations`, `_canonical_maths`, `_ValaQuenta` (mirrored). Not rewritten: ledgers, changelogs, census snapshots, archives, `.bak` files, VAPMIP (the author's uncommitted edits are there; its `zd_approach_directions.py` and the Tuning-the-Engine specs still use the old paths).

## berry_keating (2026-11-29, ACA-007)
Propagated by sweep (names and claims): `Ainulindale/wiki/07_berry_keating_engine.md` (banner above the text, text kept), `PtolemyDesktop/wiki/MontgomeryDyson.md` (one line labelled RETRACTED). Not touched, with reason: `ValaQuenta/engines/physics/tier6_physics` and `tier7_cosmos` repeat "harmonic oscillator" phrases (their own passes); `ContextPlease/claude/hist_wiki/*`, the corpus lists and `zips-11-21-26/` are archives/mirrors; `_worktrees/FourthAgePapers_witches-hat/.../sources/` is a frozen copy for that paper. Live context `CTX_BERRY_KEATING` corrected and mirrored.

## derivation_chain 0.2 (2026-11-29, ACA-008)

| downstream | what was stale | change |
|---|---|---|
| `ValaQuenta/README.md`, `Ainulindale/wiki/01_overview.md` engine tables | 20 rows differed from the registry (version, equation count, floor), `derivation_chain` showing 14 / THEORETICAL / 0.100 | rewritten by `tools/sync_engine_tables.py` (new; registry is the source) |
| `ValaQuenta/wiki/00_index.md` | "THEORETICAL; the dropouts; read this first" | row rewritten (OPEN; claims DC-1…DC-14; eleven lines retracted) |
| `Ainulindale/wiki/105_the_millennium_problems_in_ainulindale.md` | the mass-gap bullet gave GAP as the Yang–Mills mass gap | one clarifying sentence (rounding of d*, ACA-001/ACA-008) |
| `~/.clauderc_ValaQuenta` (`CTX_DERIVATION_CHAIN`, injected every session) | statuses ESTABLISHED for the retracted dropouts | block replaced; mirrored to `ContextPlease/claude/clauderc/`; original logged in `INFRACTIONS.md` |
| `ContextPlease/claude/scripts/aca_repo_page.py` | no ACA-008 line | line added (pages regenerated) |
| `requirements.txt`, `pyproject.toml` | PARI not listed | `cypari>=2.5` (tested 2.5.7, PARI 2.15.4), extras `elliptic` and `dev` |

Not touched, with reason: `engines/physics/tier6_physics/maths.py` (lines 332–475 cite "BK dropout, Tier 2" and the "Geometric Observer" as the measurement operator: their own pass); `engines/physics/tier7_cosmos/maths.py:1624` (a key text, `derivation_chain` as a name); `FourthAgePapers/DStar/paper/dstar_paper.md:59` (says two weightings were tried; the code has three and its numbers 3.690 and 1.987 are right; the paper's own pass); `RiemannHypothesisProof/docs/standing_wave_check_2026-11-07.md` (a dated note listing Tier 1); `Ainulindale/wiki/127_names_of_the_null_operator.md` (provenance of the name "Geometric Observer", a historical record); `Ainulindale/AgeThird/*` drafts and `PtolemyDesktop/UnrefinedArchive` (archives); cross-engine: `h_rb_hat.euler_product` docstring says Σ_p G_p e^{it ln p} = ζ(σ+it) (ζ is a product; its own pass).

Also not fixed (no generator in the repository): `NOTEBOOK_CATALOG.ipynb` cell counts and first-line claims for `02_derivation_chain` and `07_berry_keating` (it was last regenerated with the circle_atlas pass); `notebooks/00_index.ipynb` description for `02_derivation_chain` corrected by hand.

## oblique_gear 0.2 (2026-11-29, ACA-009)

| downstream | what was stale | change |
|---|---|---|
| `ValaQuenta/galactic_cavity.py` (two lines), `wiki/galactic_cavity.md`, `wiki/results_at_a_glance.md` | "confirmed against SPARC 97-galaxy sample", "mean 0.249 vs prediction 0.246, p=0.794" | RETRACTED labels added above the kept text |
| `Ainulindale/wiki/CS_SIGMA_EVALUATION.md` | "p = 0.794 means fail to reject: high p is confirmation here" | note added before the cavity-vs-NFW section; the text is kept |
| `~/.clauderc_ValaQuenta` (`CTX_OBLIQUE_GEAR`) | "REFUTED as stated … 6 equations" | block replaced; mirrored to `ContextPlease/claude/clauderc/`; original logged in `INFRACTIONS.md` |
| README, Ainulindale `01_overview.md` | `oblique_gear` row 0.1 / 6 | rewritten by `tools/sync_engine_tables.py` (0.2 / 13) |
| ACA pages | no ACA-009 line | `aca_repo_page.py` entries for ValaQuenta and Ainulindale |

Not touched, with reason: `notebooks/engines/11_galactic_cavity.ipynb` (its own pass); `engines/physics/tier7_cosmos/maths.py` (lines 559 and 642 cite the SPARC test and "175 galaxies": its own pass); `FourthAgePapers/TODO.md:241` ("d* confirmed twice P1/P2") and `UmbrellaNoether/SIGMA_VALUATION_SPARC_CASCADE.md` ("once SPARC confirms D_star at >20σ"): the Witch's Hat paper's pass (the re-measurement is in `ContextPlease/claude/scratchpad/2026-11-29_oblique_gear/`); `Ainulindale/AgeThird/*` drafts (archives); `NOTEBOOK_CATALOG.ipynb` and `notebooks/00_index.ipynb` (no generator; the index does not list `31_oblique_gear`).


## angular_rank 0.2 (2026-11-29, ACA-010)

| downstream | what was stale | change |
|---|---|---|
| `ValaQuenta/modules/__init__.py` (engine list text) | "ONE measurement", "report the EXCESS, never the raw fraction", "face 0.402" | wording corrected with the ACA-010 note |
| `Ainulindale/wiki/86_the_16d_oscilloscope.md` §5, `88_the_paper_trail.md` §4 | "a raw kernel fraction near a quarter is evidence of nothing"; 0.4020 "recorded; not re-run"; "12 equations, 15/15 clean"; winding "held by the gearing" | RETRACTED notes and the re-measured numbers added beside the kept text |
| README, `Ainulindale/wiki/01_overview.md` | `angular_rank` row 0.1 / 12 / ESTABLISHED | rewritten by `tools/sync_engine_tables.py` (0.2 / 15 / THEORETICAL) |
| `~/.clauderc_ValaQuenta` (`CTX_ANGULAR_RANK`) | "ONE measurement", "EVIDENCE OF NOTHING", "ESTABLISHED for the instrument" | block replaced; mirrored to `ContextPlease/claude/clauderc/`; original logged in `INFRACTIONS.md` |
| ACA pages | no ACA-010 line | `aca_repo_page.py` entries for ValaQuenta and Ainulindale |

Not touched, with reason: `VAPMIP/docs/wiki/Operating-L-IO.md` §4 (VAPMIP carries the author's uncommitted edits and this is a manual written 2026-08-15; the corrections are in `wiki/angular_rank.md` and here); `VAPMIP/notebooks/tuning_the_engine/specs/phase_27.py` (Tuning-the-Engine is never edited; its check "residual ≈ 0.40 within 0.03" passes at 0.3852, and it already says the 0.402 is a small-sample value); `GenerationalLineage/engine/valaquenta_calibration.py` ("DESCRIPTIVE-OK" verdict agrees with the page's status, which has changed; its own pass); `NOTEBOOK_CATALOG.ipynb` (no generator).

## inductive_onset_residual 0.3 (2026-11-29, ACA-011)

| downstream | what was stale | change |
|---|---|---|
| `ValaQuenta/wiki/00_index.md` (row and a question row), `wiki/results_at_a_glance.md` | "ESTABLISHED, Δ = 1/(1000√2), 7/7 checks, 0 free params"; "approximate identity (0.035%)"; "the 1/√2 factor is explained" | row rewritten; correction note beside the kept text |
| `ValaQuenta/wiki/berry_keating.md` | "ignition impulse of recombination (§ The gap is the first motion)" | RETRACTED note (the section no longer exists) |
| `Ainulindale/wiki/56`, `03`, `07` | "within 0.035% of 1/(1000√2)", "≈ 1/(1000√2)" without the input uncertainty | one bracketed correction each |
| README | `inductive_onset_residual` row 10 equations | 13 (`tools/sync_engine_tables.py`); function list extended |
| `~/.clauderc_ValaQuenta` | no context block for this engine (and not in `VALAQUENTA_ENGINE_INDEX`) | `CTX_INDUCTIVE_ONSET_RESIDUAL` added; engine added to the index; mirrored to `ContextPlease/claude/clauderc/` |
| ACA pages | no ACA-011 line | `aca_repo_page.py` entries for ValaQuenta and Ainulindale |

Not touched, with reason: `ValaQuenta/engines/operators/h_rb_hat/sigma16.py` (`GAP_CLOSED_FORM = 1/(1000√2)`, a constant comment; the `h_rb_hat` engine is queued for work after Clean House); `Ainulindale/wiki/105`, `120`, `123`, `75b` (already carry their own corrections from ACA-001/ACA-006 or are retraction pages); `Ainulindale/wiki/25_sedenion_manual.md` (GAP placed at e₁₅ as a quantity, no equality claimed); `ValaQuenta/engines/foundations/circle_atlas/maths.py` (`bao_ring`, a constructed model, already labelled); `FourthAgePapers/DStar/` (the registered tests; its own record).
- 2026-11-30 · layout restructure · .claude: 25 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · AbrikosovTree: 3 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · Ainulindale: 75 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · BulletCluster: 4 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · FourthAgePapers: 71 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · GenerationalLineage: 13 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · MultiplicationMatrixExplorer: 4 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · PtolemyDesktop: 7 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · RiemannHypothesisProof: 18 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · SedenionSpectralRelativity: 6 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · TuringStack: 5 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · UniversalSynth: 5 files rewritten, 0 skipped
- 2026-11-30 · layout restructure · VAPMIP: 86 files rewritten, 0 skipped
