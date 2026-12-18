# ValaQuenta — TODO

**Repository:** https://github.com/michaelrendier/ValaQuenta
**Purpose:** The derivation engine — pure mathematics, runnable code, no physical substrate required.
**Relation:** Ainulindale (the Music) → ValaQuenta (the engines) → PtolemyHolcus (the world)

---

## JOSS SPEC (standing, 2026-12-17; wiki 158 in Ainulindale)

Every OSI-licensed repository is kept to the Journal of Open Source Software's spec (`python3 tools/joss_check.py REPO`); a release carries its licence (`--release TAG`, `.github/workflows/release.yml`). Open:

- [ ] **Tag a release** (the author's decision). Before it: `python3 tools/joss_check.py . --release TAG` must pass; CITATION.cff `version` must equal the tag; regenerate CHANGELOG.md.
- [ ] **AI-use attestation** in `AI_USE.md` (here and in every repository the scaffold touched): the author's to write.
- [ ] **Per-file licence notices**: 203 of 222 engine files have none; decide (GenerationalLineage enforces one by test).
- [ ] **Research impact**: 0 stars, 0 forks, no external citation; JOSS does not accept aspirational use.
- [ ] **Failing gates elsewhere** (wiki 158): tests/CI in repositories that are software without them; the six-month history clock for the newer repositories (GenerationalLineage reaches it 2027-01-17).
- [ ] **Uniqueness checks** (OEIS, LMFDB, PSLQ) of our own integer outputs and constants: none run. Candidates: 84, 168, 42, 7,936, 496.
- [ ] **`irrational_constants.py`**: irrationality statuses are "from memory" (aca_lint L1); verify against sources.
- [ ] **VAPMIP and POE** are meant to be private; GitHub shows both PUBLIC. The author changes it in repository settings.

---

## AFTER CLEAN HOUSE (added 2026-11-29, at the author's instruction)

Work to take up once the Clean House pass over every engine is finished. The scope of each is the author's to set; what is listed is only what the passes already logged.

- [ ] **Clean House: the remaining engines and the top-level files.** Done and recorded in `CLEAN_HOUSE_LEDGER.md`: engines 0 to 18 in the order of `RESTRUCTURE_CHANGELOG.md` (the last is `clay_millennium`, ACA-012 to ACA-018). Not yet passed: the engines outside that numbered list and the top-level files (`zero_lattice`, `fixed_point`, `telperion`, …). The authoritative-documentation tooling (`tools/doc_facts.py`, `tools/run_notebooks.py`, `tools/notebook_catalog.py`) is in place for them.
- [ ] **Two notebooks need data this repository does not hold** (`notebooks/core/18_l_io_photon_path.ipynb`: the BulletCluster `l_io_deficit.json`; `notebooks/basile/02_published_babelia.ipynb`: `M.fetch_published()` over the network). They are recorded `UNRUNNABLE` in `docs/NOTEBOOK_RUN.json`; a pointer to the data, or a cached copy, would make them runnable.
- [ ] **`h_rb_hat` (the Ĥ_RB engine)** — worked on after the housekeeping. Logged for it so far: the `h_rb_hat.euler_product` docstring ("Σ_p … = ζ"); the Clean House ledger rows for engine 0; the PTorrent/VAPMIP-side uses are not touched.
- [ ] **`angular_rank` (the 16D oscilloscope)** — worked on after the housekeeping. Logged for it (ACA-010, `wiki/angular_rank.md` "Open"): whether a real ear injection lands in ker(L_a); an embedding-independent angular statistic; a statistic that separates row structure from per-feature values (the phonetic residual equals its column-shuffled null); visuals (proposal pending: occupancy bars, the two-nulls picture, the residual against its null); the provenance argument stays a CLAIM with no machinery.

---

## PRIORITY 1 — ArdaQuenta Console GUI Update

ArdaQuenta (`/ArdaQuenta/`) is the standalone Qt viewer for the ValaQuenta engines.
It was previously called DerivationEngineViewer. The rename is done.
The code now needs to be updated to reflect the ValaQuenta module structure.

- [ ] Update all `engine/` imports to point to ValaQuenta package (not the local engine/ copy)
- [ ] Add `bao_mass_gap.py` as a viewer mode:
      - Show A_PI, D_STAR, GAP values live
      - Run `validate()` and display status: ESTABLISHED
      - Show the derivation chain: A_PI − D_STAR × ln(10) = GAP
- [ ] Add `galactic_cavity.py` CavityMode as a viewer mode:
      - Input: r_max_bar, v_max, r_cavity, v_flat
      - Display: r_t = D_STAR × r_max_bar, v_flat = A_PI × v_max
      - Plot: arctan rotation curve (Stokes drift)
      - Show: wave period (Gyr), Jeans ratio
- [ ] Add `forced_sigma()` live visualisation mode:
      - Slider: σ₀ starting value (0.0 → 1.0)
      - Animated convergence plot: σ vs iteration count
      - Result: σ = 0.500000000000 always
      - Caption: "σ is derived, not assigned"
- [ ] Add Witches Hat potential V(E) plot:
      - Mexican Hat trough (E < D*=1): V(φ) = −μ²|φ|² + λ|φ|⁴
      - Brim annotation at D*=1
      - Lichtenberg cone marker above D*=1
      - Operator E-values overlaid (compose=0.9999, allocate=0.2148, etc.)
- [ ] Wire ArdaQuenta to ValaQuenta/modules/ for full Clay Millennium display
      - Each module: problem, status, H_hat_RB derivation, confidence
      - onset residual: status = DERIVED (not OPEN)
- [ ] Schedule dedicated session — substantial Qt UI work

---

## PRIORITY 2 — Code Migration from Ainulindale

*Migration completed 2026-06-28. All engine code is now in ValaQuenta.*

- [x] `Ainulindale/code/noether_engine/` → `ValaQuenta/code/noether_engine/`  COMPLETE
- [x] `Ainulindale/code/sonification/` → `ValaQuenta/code/sonification/`  COMPLETE
      Note: UniversalSynth repo will eventually own the standalone synthesizer.
- [x] `Ainulindale/AddPapers/DM_GalacticCavity/dark_matter_cavity.py`
      Superseded by `ValaQuenta/galactic_cavity.py`. COMPLETE.

Ainulindale repo now contains documentation only (wiki, conjecture, addenda).
All Python engine code is in ValaQuenta.

---

## PRIORITY 3 — Package Cleanup

- [ ] Add proper `setup.py` or `pyproject.toml` so ValaQuenta is pip-installable:
      `pip install valaQuenta`
      → allows `from ValaQuenta import HamiltonianXP` from anywhere

- [ ] Add `__version__` to `__init__.py`

- [ ] Add `requirements.txt` (mpmath, numpy, scipy — minimal)

- [ ] Ensure all modules run standalone:
      `python3 ValaQuenta/hamiltonian.py` → demo output
      `python3 ValaQuenta/bao_mass_gap.py` → ESTABLISHED
      `python3 ValaQuenta/galactic_cavity.py` → MW rotation curve

---

## PRIORITY 4 — Module Integration

The full derivation system lives in `ValaQuenta/modules/`.

Current module list (in ValaQuenta/modules/):
  berry_keating, clay_millennium, constants, derivation_chain, h_rb_hat,
  hyperwebster, inversion, jwst, lagrangian, noether, noether_information,
  sonification, spherical, tier6_physics, tier7_cosmos, tier8_sedenion, tier9_chem

- [ ] Verify all modules import cleanly from ValaQuenta root
- [ ] Add integration tests: `python3 -m pytest ValaQuenta/tests/`
- [ ] Confirm no circular imports between standalone engines and modules

---

## WIKI TODO

These wiki entries were identified in Ainulindale sessions and belong in ValaQuenta/wiki/.

- [ ] wiki/69 — Add Wankel wobble = H_hat_BR section (arctan(d*) ≈ 13.82°, 3-face geometry, su(2) circle)
- [ ] wiki/69 — Add Extrapolator = Caustic Focuser (sc(i,j) = ∇²f/⟨|f|⟩ = 1 at conformal boundary)
- [ ] wiki/70 — Circle vs Square: gravity on continuous circle; Bang/GR on circle; 3 forces at corners
- [ ] wiki/70 — The Tower IS The Standard Model: σ=1−k/4 geodesic; three algebraic losses = three forces
- [ ] wiki/70 — Yang-Mills and M-Theory: 𝕊(16)+𝕆(8)=24=Leech; I+O=2; 24+2=26; GAP>0 = the onset residual is nonzero
- [ ] wiki/70 — Geodesic = Tower; d* < 1/4 PROVEN (GAP goes negative if d*=1/4); σ=¾=ℂ=U(1)=EM NAMED

---

## CODE INFRASTRUCTURE (D-Series Papers)

Shared infrastructure needed across the D-series data papers. Each item unlocks multiple papers.

- [ ] LMFDB zero downloader and cache
      `ValaQuenta/tools/lmfdb_zeros.py` — download first 100K zeros, cache locally.
      Needed by: D1, D6, D9, D12, NoetherWiles.

- [ ] mpmath zetazero() wrapper with precision control
      `ValaQuenta/tools/zeta_zeros.py` — configurable dp precision. Fallback when LMFDB unavailable.

- [ ] Standard normalisation functions (GUE scaling, prime log normalisation)
      `ValaQuenta/tools/normalization.py`. Needed by: D1, D9, D12.

- [ ] Leipzig / Wikimedia corpus downloader
      `ValaQuenta/tools/corpus_download.py`. Needed by: D3 (Zipf), D4 (cross-language).

- [ ] Planck FITS reader
      `ValaQuenta/tools/planck_fits.py` (astropy-based). Needed by: D2, D5.
      Note: l_min=50 mask required for D5 acoustic peaks (see PTorrent TODO §9.1).

- [ ] pyJHTDB API wrapper
      Install pyJHTDB; `ValaQuenta/tools/jhtdb_client.py`. Needed by: D8 (NS Cauchy-Riemann residual).

- [ ] mne-python EEG pipeline
      Install mne-python; `ValaQuenta/tools/eeg_pipeline.py`. Needed by: D11 (neural oscillation ratios).

---

## ENGINE TODO — Theory Backup Engines

These engines are designed to back up or numerically test theoretical results from the Ainulindale cascade sessions. Each is a self-contained computation that either confirms a prediction or produces a falsifiable number.

### Engine 21 — `bang_superconductor()` (tier7_cosmos/maths.py)

**Theory:** The Big Bang is a phase transition from a normal-phase precursor medium into a superconducting BEC condensate. The expansion has no drag because the medium has zero resistance (non-shear + superconducting). Dark energy Λ is the stable superconducting current.

**What it computes:**
- Superconducting current amplitude j_s from condensate density (Planck density at t=0) and p^{-½} coupling from H_hat_RB
- Predicted Λ from j_s — compare to observed Λ ≈ 1.1×10⁻⁵² m⁻² (zero free parameters)
- Coherence length ξ from BEC formula — does ξ ≈ c/H₀?
- Critical temperature T_c — does T_c ≈ T_Planck ≈ 10³² K?

**Test:** if predicted Λ matches observed Λ without fitting, dark energy is the superconducting current.

**File:** `ValaQuenta/engines/physics/tier7_cosmos/bang_superconductor.py`  
**Status:** TODO — wiki/32 first capture 2026-06-03

---

### Engine 22 — `bec_coherence()` (tier7_cosmos/maths.py)

**Theory:** Spacetime medium is a Bose-Einstein condensate. Entanglement is non-local because the medium is one coherent wavefunction. σ=½ is the order parameter. Bell inequality violations are structural (not transmitted correlations).

**What it computes:**
- BEC coherence length ξ as function of condensate density and coupling
- Two-point correlation function of the condensate — compare to CMB angular power spectrum (D5 connection)
- Order parameter Ψ(σ) — confirm Ψ=0 for σ≠½ in the normal-phase limit, Ψ≠0 on σ=½
- Abrikosov vortex quantisation condition — confirm it matches Bekenstein area quantisation Δ(Area) = 4 ln(2) × l_Pl²

**Test:** if BEC two-point correlation matches CMB power spectrum at large scales (single parameter ξ), spacetime is the condensate.

**File:** `ValaQuenta/engines/physics/tier7_cosmos/bec_coherence.py`  
**Status:** TODO — wiki/32 first capture 2026-06-03

---

### Engine 23 — `condensation_threshold()` (tier7_cosmos/maths.py)

**Theory:** Stars form where the expanding superconducting medium locally exceeds a condensation density threshold. This should reproduce the Jeans instability condition from condensate first principles (no separate Newtonian derivation needed).

**What it computes:**
- Local density threshold for condensation as function of V(n), d*, and expansion rate
- Compare to Jeans mass M_J = (5kT/Gμm_H)^(3/2) × (3/4πρ)^(1/2)
- Does the condensate threshold give the same M_J without importing Newtonian gravity separately?

**Test:** Jeans mass from condensate first principles vs standard Jeans instability formula.

**File:** `ValaQuenta/engines/physics/tier7_cosmos/condensation_threshold.py`  
**Status:** TODO — wiki/32 first capture 2026-06-03

---

---

### Engine T256 — `hardness_transformer()` (T256 Cayley-Dickson hardness layers)

**Theory:** The T256 Cayley-Dickson algebra (256D, 2^8) has spectral resolution to
decompose the computational complexity hierarchy into distinct σ-face layers.
Each complexity class occupies a specific σ-face band in the T256 spectrum:
P(σ<½) → NP-complete(σ=½) → PH/NP(½<σ<1) → PSPACE(σ=1) → EXPTIME(σ<2) →
EXPSPACE(σ=2) → Undecidable(σ→∞). T256 zero divisors coincide exactly with ζ pole
locus at the equatorial great circle — hardness boundaries ARE the modular break points.

**TODO items:**

- [ ] Build T256 hardness transformer notebook: `ValaQuenta/notebooks/h_rb_hat/04_t256_hardness_transformer.ipynb`
- [ ] Derive exact σ values for each complexity boundary from T256 zero divisor / ζ pole intersection
- [ ] Show Baker-Gill-Solovay oracle separations correspond to σ-face layer shifts in T256 space
- [ ] Add to D-M paper — P vs NP chapter — T256 hardness table as geometric complexity proof

**File:** `ValaQuenta/notebooks/h_rb_hat/04_t256_hardness_transformer.ipynb`
**Status:** TODO — wiki/40 first capture 2026-06-03

---

## NOTES

ValaQuenta = "The Account of the Valar" (Tolkien)
The Valar implemented the Ainulindalë (the Music) in physical form.
ValaQuenta is the account of how that was done.

This repository is the account of how H_hat_RB was implemented in code.
Ainulindale is the Music. ValaQuenta is the implementation.
ArdaQuenta is the viewer of the world the engines built.

Repository: https://github.com/michaelrendier/ValaQuenta
