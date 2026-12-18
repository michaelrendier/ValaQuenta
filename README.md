# ValaQuenta

**The derivation engine.** Pure mathematics. Runnable code. No physical substrate required.

> **Documentation scope.** ValaQuenta is strictly API code reference documentation: file, class, parameters, return values, the results the code prints, a confidence table. Narrative and origin live in Ainulindale; paper listings live in the papers. New engines start at version 1.0 and are incremented each time they are touched.

```
Ainulindale (the Music) → ValaQuenta (the engines) → VAPMIP (the world)
```

> **State of the code (2026-12-15).** Not every engine here can say no. A falsifiability sweep rated each engine A to D with its evidence, and found retracted or contradicted content in several (register entries ACA-021 to ACA-027, in addition to ACA-001 to ACA-020): [Ainulindale wiki 155](https://github.com/michaelrendier/Ainulindale/blob/main/wiki/155_falsifiability_sweep_valaquenta_and_udeo.md) is the one place that lists every engine, its grade, its tests and what was found; each retraction has its original in [`archive/`](archive/) with an autopsy and specimen tests; the register is [AI_CONSTRUCTION_ARTEFACTS.md](https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md). Retracted text is kept, labelled, and never deleted.

Python ≥ 3.9 · License **GPL-3.0-only** ([LICENSE](LICENSE); third-party software in [NOTICE](NOTICE)) · cite: [CITATION.cff](CITATION.cff) · AI use: [AI_USE.md](AI_USE.md) · [CONTRIBUTING](CONTRIBUTING.md) · the version, the engine and equation counts and every other number about the repository are in the table below, computed from the code.

ValaQuenta is a Python package of exact mathematical engines. Each engine is a
module you can import and call, and each is also a plugin of the ValaQuenta
Format ([FORMAT.md](FORMAT.md)) that the derivation browser lists and runs.

## At a glance

<!-- facts:begin -->

Computed from the repository by `tools/doc_facts.py` (every value is `:CALCULATED`; the command that reproduces it is in the last column; `tests/test_doc_facts.py` fails when this block drifts).

| fact | value | reproduce |
|---|---|---|
| package version | 0.159 | `python3 -c 'import ValaQuenta; print(ValaQuenta.__version__)'` |
| registered engines | 54 | `python3 -c 'from ValaQuenta.__main__ import _register_all; print(len(_register_all().list_modules()))'` |
| registered equations | 641 | `sum of len(registry.list_equations(m)) over registry.list_modules()` |
| confidence floors of the engines | CONJECTURE 1, ESTABLISHED 18, OPEN 12, THEORETICAL 23 | `registry.get_module(m).confidence_floor over registry.list_modules()` |
| module directories with a manifest | 54 | `ls engines/*/*/manifest.json | wc -l` |
| library directories (no manifest, imported by engines) | `sigma_cavitation`, `spherical`, `translator_common` | `directories of modules/ without manifest.json` |
| wiki pages | 84 | `ls wiki/*.md | wc -l` |
| toolbox pages (one per engine, generated) | 54 | `ls wiki/toolbox/*.md | wc -l, less the index` |
| notebooks | 113; last recorded execution: 108 of 112 ran clean (727 code cells), 2 unrunnable here (external data), 2 archived (frozen retracted originals, not meant to run), 0 failed | `python3 tools/notebook_catalog.py; python3 tools/run_notebooks.py (docs/NOTEBOOK_RUN.json)` |
| engine galleries (no Clay) | 18 engines, 129 pages | `python3 gallery/build_gallery.py` |
| Clay Millennium Problems gallery (its own gallery) | 35 pages | `ls gallery/clay_millennium/canvas2d_*.html | wc -l` |
| papers | 1 engineering paper (28 numbered sections, 22 of them engine sections) and 7 Clay problem papers | `grep -c '^## [0-9]' paper/*.md; grep -c '^## [0-9]*[.] Engine' paper/*.md; ls paper/clay/*/PAPER.md` |
| test files | 49 | `ls tests/test_*.py | wc -l` |
| tests collected | 935 | `python3 -m pytest --collect-only -q` |

<!-- facts:end -->

## ContextPlease

[ContextPlease](https://github.com/michaelrendier/ContextPlease) is the author's *Manual Transmission Context Continuity* library: the versioned record that lets a new human or AI agent pick up a project without rediscovering it. Nothing in it is loaded automatically. ValaQuenta uses from it the canonical notation (`claude/.clauderc_canonical_maths`), the paper conventions (`claude/skills/cs-paper-code-conventions`), the Clean House protocol (`claude/skills/clean-house`), the register of AI construction artefacts (`AI_CONSTRUCTION_ARTEFACTS.md`, ACA-001 to ACA-018, with the original wording of every retracted claim in `INFRACTIONS.md`) and the symbol rulings. What ValaQuenta takes from it is cited where it is used; this repository does not duplicate it.

## Current Repo Focus

The repository is an **API code reference**, and every statement in it is meant to be one the code can reproduce. The Clean House pass (rerun every claim, withdraw and keep what fails, rebuild what is missing) has been completed for engine 0 through engine 18, `clay_millennium`; the remaining engines and the top-level files are next (order in `RESTRUCTURE_CHANGELOG.md`), and the work queued for after the pass is in `TODO.md`. The documentation follows the same rule as the code:

- **Numbers are computed, not typed.** The counts above are written by `tools/doc_facts.py` (each `:CALCULATED`, with the command that reproduces it) and `tests/test_doc_facts.py` fails when they drift, when the header of an engine's wiki page differs from the registry, or when a relative link breaks.
- **Results are labelled.** A claim carries `ESTABLISHED`, `THEORETICAL`, `CONJECTURE` or `OPEN`, and the suffix `:CALCULATED` when this repository's own code produced the result. A claim that did not reproduce is kept, labelled, with its original wording in ContextPlease (`CLEAN_HOUSE_LEDGER.md` lists the outcome of every claim re-run).
- **Notebooks are run, not assumed.** `tools/run_notebooks.py` executes every notebook and records the outcome in `docs/NOTEBOOK_RUN.json`; `NOTEBOOK_CATALOG.ipynb` lists them with that record.

## Quick start

```bash
git clone https://github.com/michaelrendier/ValaQuenta
cd ValaQuenta
bash install.sh                        # creates .venv, installs, verifies
source .venv/bin/activate
python3 verify_install.py              # recomputes the arithmetic, not just the imports
```

A session at the registry. The prompt is a literal `>>>`; the output is what it
printed.

```python
>>> from ValaQuenta.working.engines_pending.noether import NoetherCurrents
>>> NoetherCurrents().forced_sigma(1000.0, sigma_0=-3.0)   # any E, any σ₀
0.5
>>> from ValaQuenta.working.engines_pending.hamiltonian import HamiltonianXP
>>> HamiltonianXP().scale_check(2, 3, lam=2.0)             # H(λx, p/λ) = H(x, p)
True
>>> from ValaQuenta.__main__ import _register_all
>>> registry = _register_all()
>>> registry.list_equations('noether')
['noether.conservation_diagnostic', 'noether.violation_scan',
 'noether.resonance_artifacts', 'noether.blockchain_record',
 'noether.blockchain_verify', 'noether.blockchain_summary']
>>> out = registry.run('noether.conservation_diagnostic',
...                    {'psi_norms': [0.5, 0.5, 0.7], 'g': 1.0, 'algebra': 2})
>>> out['result']['status'], out['result']['conserved']
('PASS', True)
```

## Repository layout (restructured 2026-11-30)

```
ValaQuenta/
  engines/<category>/<engine>/   every engine: maths.py, tools.py, manifest.json, data/   (import: ValaQuenta.engines.<category>.<engine>)
    foundations  sedenion_algebra  operators  riemann_and_primes  physics
    number_theory_and_crypto  language_and_semantics  statistics_and_signal  chemistry
  engine/                        the framework the engines stand on (registry, manifest, constants, layout, proof_locale)
  working/                       unfinished: engines_pending/ (loose engine files awaiting a port), noether_engine/, experiments/
  misc/                          stragglers that fit no group (ZeroLattice/, addenda/)
  tests/  notebooks/  wiki/  docs/  gallery/  paper/  tools/  schema/  examples/  data/  archive/
  PythonPath/  Testing/          standing paths named in the author's protocols (unchanged)
```

`ENGINES.md` says what every engine does; `ENGINE_ACCOUNTING.md` lists tests, notebook, wiki and Clean House status for each. The old import names (`ValaQuenta.modules.<engine>`, `ValaQuenta.<loose file>`) still work for one release through `ValaQuenta/_aliases.py`; new code uses the new names. `tools/restructure.py` is the script that did the move; `engine/layout.py` finds an engine's directory by name.

## API: Code Reference

Two kinds of code. **Registry engines** live in `engines/<category>/<engine>/` and share one contract (the layout is below). **Standalone engines** are single files not yet ported, in `working/engines_pending/`. Each registry engine has
`maths.py` (the mathematics, plain functions), `tools.py` (the `EquationModule`
class that publishes them as a formulary), and `manifest.json` (provenance and
UI registration).

### Standalone engines

| Import | What it is | Public API | Results |
|---|---|---|---|
| `ValaQuenta.engines.operators.inductive_onset_residual` | Inductive onset residual | `induction`, `onset_residual`, `hub_fiber`, `couplings`, `explicit_formula`, `census`, `validate`, `delta_vs_typed_d_star`, `gap_vs_inverse_sqrt2`, `explicit_formula_convergence` | [wiki](wiki/inductive_onset_residual.md) |
| `ValaQuenta.working.engines_pending.capacitor` | Capacitor — The semantic low-pass filter. | `Capacitor` | [wiki](wiki/capacitor.md) |
| `ValaQuenta.working.engines_pending.corpus` | CorpusProcessor — Feed any text archive to the ValaQuenta. | `CorpusProcessor` | [wiki](wiki/corpus.md) |
| `ValaQuenta.working.engines_pending.fixed_point` | Fixed Point Engine — The Boundary | `v_nball`, `v_nball_peak`, `transformer_profile`, `FixedPoint`, `two_fixed_points`, `angular_quantum_sequence` … | [wiki](wiki/fixed_point.md) |
| `ValaQuenta.working.engines_pending.galactic_cavity` | Galactic Particle Derivation Engine | `CavityMode`, `CosmologicalSMIG` | [wiki](wiki/galactic_cavity.md) |
| `ValaQuenta.working.engines_pending.hamiltonian` | HamiltonianXP — H = xp (Berry & Keating, 1999) | `HamiltonianXP`, `FermatEllipticHamiltonian`, `RedBlueHamiltonian` | [wiki](wiki/hamiltonian.md) |
| `ValaQuenta.working.engines_pending.lexicon` | Lexicon — The accumulated experience of the ValaQuenta. | `Lexicon` | [wiki](wiki/lexicon.md) |
| `ValaQuenta.working.engines_pending.noether` | Forward and backward Noether currents from one symmetry. | `NoetherCurrents` | [wiki](wiki/noether.md) |
| `ValaQuenta.working.engines_pending.prime_gate` | PrimeGate — the Boundary-Crossing Alarm | `sieve`, `BoundaryAlarm`, `sigma_half_alarm`, `PrimeGateEngine` | [wiki](wiki/prime_gate.md) |
| `ValaQuenta.working.engines_pending.semantic_domain` | SemanticDomain — The description bounds the semantic space. | `SemanticDomain` | [wiki](wiki/semantic_domain.md) |
| `ValaQuenta.working.engines_pending.semantic_word` | SemanticWord — A word is its multidimensional context. | `SemanticWord` | [wiki](wiki/semantic_word.md) |
| `ValaQuenta.working.engines_pending.telperion` | The Swimming Engine  v0.100 | `m87_compression`, `BellPhase`, `GalaxyType`, `LindbladMode`, `BaoTowerMapping`, `ResonanceCoupling` … | [wiki](wiki/telperion.md) |
| `ValaQuenta.working.engines_pending.understand` | Understand — Read, Listen, Ponder, Calculate, Understand. | `Understand` | [wiki](wiki/understand.md) |
| `ValaQuenta.working.engines_pending.zero_lattice` | Zero Lattice Engine — Telperion | `build_mul_table`, `multiply`, `norm_sq`, `e_k`, `find_zd_pairs`, `classify_zd_pairs` … | [wiki](wiki/zero_lattice.md) |

### Registry modules

`python3 -m ValaQuenta --info` prints this table from the live registry. Each
module is imported as `from ValaQuenta.modules.<name> import <Class>`; its
functions are in `ValaQuenta.modules.<name>.maths`. The **toolbox** page lists
every equation with its parameters, confidence and a worked call.

| Module | Engine | Equations | Confidence floor | Reference |
|---|---|---|---|---|
| `inductive_onset_residual` | Inductive onset residual | 13 | OPEN | [toolbox](wiki/toolbox/11_inductive_onset_residual.md) · [wiki](wiki/inductive_onset_residual.md) |
| `inversion` | Inside-Out Inversion Engine (I\|O) | 7 | ESTABLISHED | [toolbox](wiki/toolbox/07_inversion.md) · [wiki](wiki/inversion.md) |
| `lagrangian` | L_NN Ainulindale Lagrangian | 8 | THEORETICAL | [toolbox](wiki/toolbox/08_lagrangian.md) · [wiki](wiki/lagrangian.md) |
| `noether` | Noether Currents ∂_μJ^μ = 0 | 6 | THEORETICAL | [toolbox](wiki/toolbox/09_noether.md) · [wiki](wiki/noether.md) |
| `noether_information` | J_info Information Current | 4 | CONJECTURE | [toolbox](wiki/toolbox/10_noether_information.md) · [wiki](wiki/noether_information.md) |
| `berry_keating` | H_NN Berry-Keating Operator | 8 | OPEN | [toolbox](wiki/toolbox/06_berry_keating.md) · [wiki](wiki/berry_keating.md) |
| `sonification` | Sonification ω = pitch | 19 | ESTABLISHED | [toolbox](wiki/toolbox/25_sonification.md) · [wiki](wiki/sonification.md) |
| `hyperwebster` | HyperWebster Horner Bijection | 6 | THEORETICAL | [toolbox](wiki/toolbox/15_hyperwebster.md) · [wiki](wiki/hyperwebster.md) |
| `jwst` | JWST Spectral Pixel → 𝕆 | 5 | THEORETICAL | [toolbox](wiki/toolbox/22_jwst.md) · [wiki](wiki/jwst.md) |
| `turing_diagonal` | Turing Diagonal Engine — i²=-1 = Cantor = Gödel = Enigma = UDOE | 5 | ESTABLISHED | [toolbox](wiki/toolbox/13_turing_diagonal.md) · [wiki](wiki/turing_diagonal.md) |
| `singularity_null` | Singularity-NULL Engine — The Singularity IS Identity. Tower Collapses. | 5 | THEORETICAL | [toolbox](wiki/toolbox/14_singularity_null.md) · [wiki](wiki/singularity_null.md) |
| `sigma_expansion` | Sigma Expansion — J_red/J_blue Balance Curve | 4 | THEORETICAL | [toolbox](wiki/toolbox/36_sigma_expansion.md) · [wiki](wiki/sigma_expansion.md) |
| `t32_nilpotency` | T32 Nilpotency — Hyperwebster Address Primitives | 3 | ESTABLISHED | [toolbox](wiki/toolbox/37_t32_nilpotency.md) · [wiki](wiki/t32_nilpotency.md) |
| `hypergon_constructibility` | Hypergon Constructibility — Gauss-Wantzel + Factorization Test | 7 | OPEN | [toolbox](wiki/toolbox/33_hypergon_constructibility.md) · [wiki](wiki/hypergon_constructibility.md) |
| `l_io_photon_path` | L_(I\|O) Photon Path Engine (GR) | 6 | THEORETICAL | [toolbox](wiki/toolbox/34_l_io_photon_path.md) · [wiki](wiki/l_io_photon_path.md) |
| `archimedes_screw` | The Archimedes Screw (Prime Coordinate Engine) | 29 | THEORETICAL | [toolbox](wiki/toolbox/29_archimedes_screw.md) · [wiki](wiki/archimedes_screw.md) |
| `box_kite` | The Box-Kite Debugger (ZD Geometry) | 20 | ESTABLISHED | [toolbox](wiki/toolbox/28_box_kite.md) · [wiki](wiki/box_kite.md) |
| `angular_rank` | The 16D Oscilloscope (Angular Rank) | 15 | THEORETICAL | [toolbox](wiki/toolbox/30_angular_rank.md) · [wiki](wiki/angular_rank.md) |
| `scale` | The Scale (Decompositional Analysis, Forwards and Backwards) | 13 | ESTABLISHED | [toolbox](wiki/toolbox/31_scale.md) · [wiki](wiki/scale.md) |
| `units` | Units (The Equation Index) | 4 | ESTABLISHED | [toolbox](wiki/toolbox/32_units.md) · [wiki](wiki/units.md) |
| `add_scale_sign` | ADD:SCALE:SIGN (the tier-0 datatype) | 7 | ESTABLISHED | [toolbox](wiki/toolbox/02_add_scale_sign.md) · [wiki](wiki/add_scale_sign.md) |
| `desitter_cavitation` | De Sitter Cavitation Engine — No Singularity: the Abrikosov-Vortex Core | 8 | THEORETICAL | [toolbox](wiki/toolbox/23_desitter_cavitation.md) · [wiki](wiki/desitter_cavitation.md) |
| `emerger` | The Emerger (Sedenion Bracketing & Firing Order) | 8 | THEORETICAL | [toolbox](wiki/toolbox/24_emerger.md) · [wiki](wiki/emerger.md) |
| `constants` | Tier 0 Constants — π φ e √ i derived from H_RB | 11 | THEORETICAL | [toolbox](wiki/toolbox/03_constants.md) · [wiki](wiki/constants.md) |
| `derivation_chain` | Derivation Chain — Tiers 1–5 | 25 | OPEN | [toolbox](wiki/toolbox/04_derivation_chain.md) · [wiki](wiki/derivation_chain.md) |
| `h_rb_hat` | Σ_RB RedBlue Summed Integral | 16 | THEORETICAL | [toolbox](wiki/toolbox/05_h_rb_hat.md) · [wiki](wiki/h_rb_hat.md) |
| `clay_millennium` | The seven Clay Millennium Problems: statement, labels, computations | 49 | OPEN | [toolbox](wiki/toolbox/12_clay_millennium.md) · [wiki](wiki/clay_millennium.md) |
| `tier6_physics` | Tier 6 — Full Physics: QM + Standard Model | 10 | THEORETICAL | [toolbox](wiki/toolbox/18_tier6_physics.md) · [wiki](wiki/tier6_physics.md) |
| `tier7_cosmos` | Tier 7 — Cosmology + Mathematics + Standard Model from H_RB | 15 | THEORETICAL | [toolbox](wiki/toolbox/19_tier7_cosmos.md) · [wiki](wiki/tier7_cosmos.md) |
| `tier8_sedenion` | Tier 8 — D-CS: Sedenion Self-Organisation Paper | 10 | THEORETICAL | [toolbox](wiki/toolbox/20_tier8_sedenion.md) · [wiki](wiki/tier8_sedenion.md) |
| `tier9_chem` | Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022) | 6 | THEORETICAL | [toolbox](wiki/toolbox/21_tier9_chem.md) · [wiki](wiki/tier9_chem.md) |
| `translator_discocat` | The Translator v1 — DisCoCat (pregroup . tensor) | 5 | OPEN | [toolbox](wiki/toolbox/26_translator_discocat.md) · [wiki](wiki/translator_discocat.md) |
| `translator_vsa` | The Translator v2 — VSA / hyperdimensional (bind.bundle.permute) | 6 | OPEN | [toolbox](wiki/toolbox/27_translator_vsa.md) · [wiki](wiki/translator_vsa.md) |
| `udeo_crypto` | UDEO RSA Key-Recovery — Five Candidate Mechanisms, Honestly Scored | 8 | OPEN | [toolbox](wiki/toolbox/38_udeo_crypto.md) · — |
| `bracketing_firing_order` | Bracketing, Firing Order, and Set Membership | 9 | ESTABLISHED | [toolbox](wiki/toolbox/01_bracketing_firing_order.md) · [wiki](wiki/bracketing_firing_order.md) |
| `oblique_gear` | The Oblique Gear Across Scale (Black Hole / Galaxy) | 14 | OPEN | [toolbox](wiki/toolbox/16_oblique_gear.md) · — |
| `nightmare_group` | The Nightmare Group: the Monster and its 70 siblings (Fermat's Monster) | 25 | OPEN | [toolbox](wiki/toolbox/50_nightmare_group.md) · [wiki](wiki/nightmare_group.md) |
| `two_trees` | The Two Trees: Telperion (the primes) and Laurelin (the factors) | 14 | OPEN | [toolbox](wiki/toolbox/51_two_trees.md) · [wiki](wiki/two_trees.md) |
| `prime_gauge_field` | The Prime Gauge Field | 5 | THEORETICAL | [toolbox](wiki/toolbox/35_prime_gauge_field.md) · [wiki](wiki/prime_gauge_field.md) |
| `spectral_primes` | Spectral Representation of the Primes (Spin / Wobble) | 5 | OPEN | [toolbox](wiki/toolbox/17_spectral_primes.md) · — |
| `basile` | Basile: Invertible Location Maps (Library of Babel / Babelia) | 17 | ESTABLISHED | [toolbox](wiki/toolbox/39_basile.md) · [wiki](wiki/basile.md) |
| `addition_matrix` | Addition Matrix: Columns as Rotors, the Law of the Factor Search | 10 | ESTABLISHED | [toolbox](wiki/toolbox/40_addition_matrix.md) · [wiki](wiki/addition_matrix.md) |

Library modules — mathematics only, not registered as engines:

| Module | What it is | | | Reference |
|---|---|---|---|---|
| `spherical` | Spherical harmonics, Courant nodal domains, Schumann modes | — | — | [wiki](wiki/spherical.md) |
| `sigma_cavitation` | σ-parameterised sedenion cavitation SVG renderer (`generate`) | — | — | [wiki](wiki/sigma_cavitation.md) |
| `translator_common` | Shared vector space of the two Translator engines | — | — | [wiki](wiki/translator_common.md) |

### The registry contract

```python
from ValaQuenta.engine.registry import EquationModule, Equation, get_registry, register
```

| Name | Role |
|---|---|
| `Equation` | One named equation: `name`, `display`, `latex`, `radian_form`, `confidence`, `code_verified`, `params`, `compute`, `process`. |
| `EquationModule` | Base class of every `tools.py`: `name`, `display_name`, `version`, `description`, `confidence_floor`, `formulary()`, `run(equation_name, params)`, `viewer_data(equation_name, params, display_mode)`. |
| `ModuleRegistry` | `register(module)`, `get_module(name)`, `get_equation('module.equation')`, `list_modules()`, `list_equations(module_name=None)`, `run('module.equation', params)`. |

Confidence tiers, strongest first: `ESTABLISHED` · `THEORETICAL` · `CONJECTURE` ·
`OPEN`. A tier is a claim about the mathematics, not about the code: the code
runs at every tier.

To add an engine, follow the six steps in the docstring of
[`engine/registry.py`](engine/registry.py) and validate it with
`python3 -m ValaQuenta.engine.manifest validate` and
`python3 -m ValaQuenta.engine.format validate`.

### Where one engine's reference lives

Each registered engine `<name>` has the same set of artefacts, and every one of them is generated from the engine or checked against it:

| artefact | where | what it is |
|---|---|---|
| function reference | [API pages](https://michaelrendier.github.io/ValaQuenta/api/engines.html), `docs/api/` (Sphinx autodoc of `engines/<category>/<engine>/`) | every function, its parameters and return values, from the docstrings |
| results page | `wiki/<name>.md` | the results the engine prints, the retractions and the open items; the header (version, floor, equation count, paper section, gallery, toolbox) is written by `tools/doc_facts.py` |
| toolbox page | `wiki/toolbox/NN_<name>.md` | every equation with its parameters, confidence tier and a worked call (`tools/gen_toolbox.py`) |
| notebook | `notebooks/` (indexed in `NOTEBOOK_CATALOG.ipynb`) | the derivation, executed; the outcome of the last run is in `docs/NOTEBOOK_RUN.json` |
| engineering paper | `paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md` | the engine's own main section: listings extracted from the source and run cold, transcripts, the Clean House findings |
| visualizations | `gallery/<name>/` (index: `gallery/index.html`) | interactive pages that recompute their numbers in the browser and compare them with the engine; `clay_millennium` has its own gallery |
| tests | `tests/test_<name>.py` | the checks, including specimen tests that pin the retracted wording |

### Listings

Five short mechanisms are shown as complete, self-contained code, each executed
cold with its output: the Horner address of a word, the P1 word-to-zero hash, the
prime-channel signature, the collision test of a stepped process, and the one-step
solution of the σ balance. See **Listings** in the docs (`docs/listings.rst`,
generated by `docs/gen_listings.py`; `tests/test_listings.py` runs them).

### Tests

```bash
pip install pytest
python3 -m pytest                    # registry, manifests, listings, docstrings, README, documentation facts, and one test file per engine
python3 tools/doc_facts.py --check   # the numbers and links the documentation states (includes the collected-test count)
```

The number of tests is in the table above. A result that is a computed fact has a test; a number that is a measurement of another repository's data (telescope data, SPARC tables) is skipped, and says so, when the data is not on the machine.

### Building the documentation

The per-function reference is published at **https://michaelrendier.github.io/ValaQuenta/** (GitHub Pages, rebuilt on every push to `main`; `.github/workflows/docs.yml`). It is built by Sphinx from the docstrings:

```bash
pip install -e ".[docs]"
python3 docs/gen_api.py                          # regenerate docs/api/ after adding a module
sphinx-build -b html docs docs/_build/html       # open docs/_build/html/index.html
```

`.readthedocs.yaml` builds the same tree for Read the Docs, and CI treats warnings
as errors. The parts of the repository that are not importable package code
(`code/`, `addenda/`, notebooks, the wiki) are listed with their locations on the
docs page *Elsewhere in the repository*.

### Conventions

- **Docstrings** are Sphinx reST field lists (`:param x:`, `:returns:`,
  `:raises E:`), consumed by `sphinx.ext.autodoc`; types come from the
  annotations. A docstring tells the caller what to do, not what happened. The
  history of a result lives in the wiki.
- **Arithmetic** is `fractions.Fraction` exact where the maths is exact; floats
  appear only at an output boundary.
- **Numbers that fail stay in the data.** Refuted results are reported as
  refuted, with the number that refuted them.
- **Plugins** declare a licence. Every built-in engine is `GPL-3.0-only`.

## Install

```bash
git clone <this repo>            # into a directory on your PATH-able parent
cd ValaQuenta

bash install.sh                  # Linux   — creates .venv, installs, verifies
bash install-macos.sh            # macOS   — same, prefers Homebrew python
powershell -ExecutionPolicy Bypass -File .\install.ps1   # Windows
```

Flags: `--user` (no venv), `--system` (use distro packages), `--no-jupyter`.
Run the scripts with `bash install.sh`, not `./install.sh` — the executable bit
does not survive every filesystem.

Then, any time:

```bash
python3 verify_install.py
```

This does not merely check that imports succeed. It recomputes GAP from its two
inputs, confirms A_PI satisfies `W·e^W = 1`, counts the zero-divisor pairs
(84), and checks that `H=xp` conserves energy. If the arithmetic is broken it
will say so.

Dependencies are in `requirements.txt`: numpy, scipy and matplotlib are
required; JupyterLab is needed only to open the notebooks.

### ⚠ The venv is the general-purpose environment for every repo

**`ValaQuenta/.venv` is provisioned to run code in ANY repo in ThePlace** —
ValaQuenta, Ainulindale, VAPMIP, PtolC, RiemannHypothesisProof, FourthAgePapers,
SedenionSpectralRelativity. Only **BulletCluster** keeps a separate venv, because
its telescope pins are specific to that work.

```bash
source env.sh          # activate
./env.sh check         # verify — prints every module and its version
```

**Do not use the system python for project code.** It has numpy 2.4.6 (pip,
`~/.local`) shadowing numpy 1.26.4 (apt), and every apt-built C extension is
still linked against 1.x. Confirmed broken system-wide: `pandas`,
`scikit-learn`, **`nltk`**, `bottleneck`, `numcodecs`, `zarr`, `reproject`,
`aplpy`. pip cannot repair it in place — PEP 668, externally managed.
**All of them work inside the venv.**

> The 2026-08-06 primer recorded "NLTK is broken in this environment — do not
> spend time fixing it." That was never NLTK's fault. It is the numpy ABI split,
> and the venv fixes it. WordNet corpora still need
> `python -m nltk.downloader wordnet`.

Verified 2026-08-14, Python 3.12.3, **35/35 imports clean**. `requirements.txt`
records the version actually installed and tested beside each pin, plus the
packages deliberately *excluded* (whisper, PyQt, rtlsdr, bpy, qtermwidget) and
the system libraries some entries imply.

## Run

```bash
python3 -c "from ValaQuenta.engines.operators.inductive_onset_residual.maths import validate; validate()"
python3 -c "from ValaQuenta.working.engines_pending.understand import Understand; u=Understand(); print(u.process('the prime'))"
python3 -m ValaQuenta --info        # registry summary
python3 -m ValaQuenta --curses      # THE DERIVATION BROWSER, no Qt needed
```

### The Derivation Browser (`--curses`)

A file-manager over the registry — you pick ValaQuenta apart one scope at a
time, `dir()`-style, the way a package browser walks a package. The breadcrumb
**is** the API path (`/ <engine> / <equation>`); the engine naming conventions
**are** the function breadcrumbs.

- **Left pane** — the current listing (engines → equations → run). `..` goes up.
- **Right pane** — the **DECLARATION**: a plain-English, outside-observer line
  of *what this does as a derivation step* (`Equation.process`,
  `EquationModule.process_description`), then `latex` / `radian_form` / params.
  An equation with no `process=` shows a visible `[process= not set]` TODO.
- **`Enter`** runs the equation; **`p`** shows the proof-on-the-fly INPUTS a
  sympy guided derivation would consume (the seam is wired, the tour is TODO).
- **`a`** opens the **analysis lenses** — run a tool *across any engine's
  mathematics, including its own*: `emerge` (sedenion bracketing & firing
  order), `spectral` and `lineage` (`GenerationalLineage`), `calibrate`
  (the generational-lineage decomposition of the current engine). Sibling
  repos are imported lazily; a missing one is reported, not fatal.

Keys: `↑↓` nav · `→/Enter` open·run · `←/⌫` up · `Tab` focus · `/` filter ·
`d` display mode · `a` lenses · `p` proof inputs · `q` quit.

## Where to start

| If you want | Go to |
|---|---|
| Results without running anything | [wiki/00_index.md](wiki/00_index.md) |
| The order the derivation goes in | [wiki/derivation_chain.md](wiki/derivation_chain.md) |
| The top-level engines, worked | [notebooks/engines/](notebooks/engines/) |
| One module per Millennium problem / tier | [notebooks/core/](notebooks/core/) |
| What is known to be broken | [wiki/00_index.md](wiki/00_index.md) § Known defects |
| What each engine printed when last run | [wiki/results_at_a_glance.md](wiki/results_at_a_glance.md) |
| Every function, with parameters | [Code Reference](#api-code-reference) below, and `docs/` (Sphinx) |
| Every equation of an engine, with its parameters | [wiki/toolbox/00_index.md](wiki/toolbox/00_index.md) |
| How the engines fit together, with the code that runs | the engineering paper, [paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md](paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) (one section per engine) |
| The seven Clay Millennium Problems | [wiki/clay_millennium.md](wiki/clay_millennium.md) and [paper/clay/](paper/clay/) (one paper and one code flow chart per problem) |
| The visualizations | [the engine gallery index](https://michaelrendier.github.io/ValaQuenta/gallery/index.html) (`gallery/index.html`); the Clay Millennium Problems have [a gallery of their own](https://michaelrendier.github.io/ValaQuenta/gallery/clay_millennium/index.html) |
| What was found wrong and withdrawn | [CLEAN_HOUSE_LEDGER.md](CLEAN_HOUSE_LEDGER.md) (and the ACA register in ContextPlease) |
| What changed, engine by engine | [RESTRUCTURE_CHANGELOG.md](RESTRUCTURE_CHANGELOG.md), [PROPAGATION_LEDGER.md](PROPAGATION_LEDGER.md) |

The last complete execution of every notebook is recorded in `docs/NOTEBOOK_RUN.json` and summarised in the table above (what ran clean, what needs data this repository does not hold, which are frozen originals of retracted work); `NOTEBOOK_CATALOG.ipynb` lists each notebook with its kernel, cells and last run. `python3 verify_install.py` checks the arithmetic they rely on.

---

---

## Relation to Other Repos

| Repo | Role |
|------|------|
| `Ainulindale/` | The Music — theory, wikis, derivation notebooks, addenda |
| `ValaQuenta/` | The Engines — runnable mathematics, this repo |
| `VAPMIP/` | The World — LSHS system, Ptolemy corpus engine, SVG outputs |
