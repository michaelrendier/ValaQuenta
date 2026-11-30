# Restructure of ValaQuenta: proposal, EXECUTED 2026-11-30

> Approved by the author and carried out by `tools/restructure.py` (see `RESTRUCTURE_CHANGELOG.md`). Differences from the proposal below: category directories have no numeric prefix (a Python package name cannot start with a digit); `engine/` keeps its name (it is the framework; `core/` would break every downstream import); `PythonPath/` and `Testing/` stay; helpers sit beside their parent engine; `two_trees` is in `riemann_and_primes`.

Goal: one place for every engine, organised by kind of mathematics, with `working/` for unfinished work and `misc/` for stragglers.

```
ValaQuenta/
  README.md  INSTALL.md  LICENSE  pyproject.toml  requirements.txt   (the front door: unchanged)
  engines/                    every engine, one directory each, by category
    01_foundations/
      constants/
      add_scale_sign/
      bracketing_firing_order/
      scale/
      units/
      t32_nilpotency/
      pi_derivations/
      circle_atlas/
    02_sedenion_algebra/
      box_kite/
      emerger/
      hypergon_constructibility/
      tier8_sedenion/
      angular_rank/
    03_operators/
      h_rb_hat/
      inversion/
      oblique_gear/
      singularity_null/
      sigma_expansion/
      inductive_onset_residual/
      prime_gauge_field/
    04_riemann_and_primes/
      two_trees/
      berry_keating/
      zeta_uns_path/
      spectral_primes/
      aizawa_attractor/
      archimedes_screw/
      derivation_chain/
      clay_millennium/
    05_physics/
      relativity/
      lagrangian/
      lagrangian_sm/
      noether/
      noether_information/
      witches_hat/
      desitter_cavitation/
      l_io_photon_path/
      ptycho_weak_lensing/
      jwst/
      tier6_physics/
      tier7_cosmos/
    06_number_theory_and_crypto/
      nightmare_group/
      addition_matrix/
      udeo_crypto/
      turing_diagonal/
    07_language_and_semantics/
      hyperwebster/
      translator_discocat/
      translator_vsa/
      basile/
    08_statistics_and_signal/
      bell_curve/
      sonification/
    09_chemistry/
      tier9_chem/
      (telperion and zero_lattice move into `two_trees/` when it is built; see below)
  working/                    unfinished or incomplete, nothing here is relied on
    engines_pending/          the 14 loose top-level files until each is ported, plus unregistered helper packages
    code_noether_engine/      the full-physics Noether engine (code/noether_engine; its migration to StandardModelIP is pending)
    experiments/
  core/                       engine/ (registry, constants, proof_locale, shared machinery): the framework the engines stand on
  tests/  notebooks/  wiki/  docs/  gallery/  paper/  tools/  schema/   (supporting, unchanged names)
  misc/                       stragglers: bao_mass_gap.py (deprecated), addenda/, PythonPath/, Testing/, data/, examples/, verify_install.py, env.sh, venv_install.log
```

## Mapping

| now | proposed |
|---|---|
| `modules/constants/` | `engines/01_foundations/constants/` |
| `modules/add_scale_sign/` | `engines/01_foundations/add_scale_sign/` |
| `modules/bracketing_firing_order/` | `engines/01_foundations/bracketing_firing_order/` |
| `modules/scale/` | `engines/01_foundations/scale/` |
| `modules/units/` | `engines/01_foundations/units/` |
| `modules/t32_nilpotency/` | `engines/01_foundations/t32_nilpotency/` |
| `modules/pi_derivations/` | `engines/01_foundations/pi_derivations/` |
| `modules/circle_atlas/` | `engines/01_foundations/circle_atlas/` |
| `modules/box_kite/` | `engines/02_sedenion_algebra/box_kite/` |
| `modules/emerger/` | `engines/02_sedenion_algebra/emerger/` |
| `modules/hypergon_constructibility/` | `engines/02_sedenion_algebra/hypergon_constructibility/` |
| `modules/tier8_sedenion/` | `engines/02_sedenion_algebra/tier8_sedenion/` |
| `modules/angular_rank/` | `engines/02_sedenion_algebra/angular_rank/` |
| `modules/h_rb_hat/` | `engines/03_operators/h_rb_hat/` |
| `modules/inversion/` | `engines/03_operators/inversion/` |
| `modules/oblique_gear/` | `engines/03_operators/oblique_gear/` |
| `modules/singularity_null/` | `engines/03_operators/singularity_null/` |
| `modules/sigma_expansion/` | `engines/03_operators/sigma_expansion/` |
| `modules/inductive_onset_residual/` | `engines/03_operators/inductive_onset_residual/` |
| `modules/prime_gauge_field/` | `engines/03_operators/prime_gauge_field/` |
| `modules/two_trees/` | `engines/04_riemann_and_primes/two_trees/` |
| `modules/berry_keating/` | `engines/04_riemann_and_primes/berry_keating/` |
| `modules/zeta_uns_path/` | `engines/04_riemann_and_primes/zeta_uns_path/` |
| `modules/spectral_primes/` | `engines/04_riemann_and_primes/spectral_primes/` |
| `modules/aizawa_attractor/` | `engines/04_riemann_and_primes/aizawa_attractor/` |
| `modules/archimedes_screw/` | `engines/04_riemann_and_primes/archimedes_screw/` |
| `modules/derivation_chain/` | `engines/04_riemann_and_primes/derivation_chain/` |
| `modules/clay_millennium/` | `engines/04_riemann_and_primes/clay_millennium/` |
| `modules/relativity/` | `engines/05_physics/relativity/` |
| `modules/lagrangian/` | `engines/05_physics/lagrangian/` |
| `modules/lagrangian_sm/` | `engines/05_physics/lagrangian_sm/` |
| `modules/noether/` | `engines/05_physics/noether/` |
| `modules/noether_information/` | `engines/05_physics/noether_information/` |
| `modules/witches_hat/` | `engines/05_physics/witches_hat/` |
| `modules/desitter_cavitation/` | `engines/05_physics/desitter_cavitation/` |
| `modules/l_io_photon_path/` | `engines/05_physics/l_io_photon_path/` |
| `modules/ptycho_weak_lensing/` | `engines/05_physics/ptycho_weak_lensing/` |
| `modules/jwst/` | `engines/05_physics/jwst/` |
| `modules/tier6_physics/` | `engines/05_physics/tier6_physics/` |
| `modules/tier7_cosmos/` | `engines/05_physics/tier7_cosmos/` |
| `modules/nightmare_group/` | `engines/06_number_theory_and_crypto/nightmare_group/` |
| `modules/addition_matrix/` | `engines/06_number_theory_and_crypto/addition_matrix/` |
| `modules/udeo_crypto/` | `engines/06_number_theory_and_crypto/udeo_crypto/` |
| `modules/turing_diagonal/` | `engines/06_number_theory_and_crypto/turing_diagonal/` |
| `modules/hyperwebster/` | `engines/07_language_and_semantics/hyperwebster/` |
| `modules/translator_discocat/` | `engines/07_language_and_semantics/translator_discocat/` |
| `modules/translator_vsa/` | `engines/07_language_and_semantics/translator_vsa/` |
| `modules/basile/` | `engines/07_language_and_semantics/basile/` |
| `modules/bell_curve/` | `engines/08_statistics_and_signal/bell_curve/` |
| `modules/sonification/` | `engines/08_statistics_and_signal/sonification/` |
| `modules/tier9_chem/` | `engines/09_chemistry/tier9_chem/` |
| `bao_mass_gap.py` | `misc/` |
| `capacitor.py` | `working/engines_pending/capacitor.py` (then `engines/07_language_and_semantics/`) |
| `corpus.py` | `working/engines_pending/corpus.py` (then `engines/07_language_and_semantics/`) |
| `fixed_point.py` | `working/engines_pending/fixed_point.py` (then `engines/03_operators/`) |
| `galactic_cavity.py` | `working/engines_pending/galactic_cavity.py` (then `engines/05_physics/`) |
| `hamiltonian.py` | `working/engines_pending/hamiltonian.py` (then `engines/04_riemann_and_primes/`) |
| `lexicon.py` | `working/engines_pending/lexicon.py` (then `engines/07_language_and_semantics/`) |
| `noether.py` | `working/engines_pending/noether.py` (then `engines/05_physics/`) |
| `prime_gate.py` | `working/engines_pending/prime_gate.py` (then `engines/04_riemann_and_primes/`) |
| `semantic_domain.py` | `working/engines_pending/semantic_domain.py` (then `engines/07_language_and_semantics/`) |
| `semantic_word.py` | `working/engines_pending/semantic_word.py` (then `engines/07_language_and_semantics/`) |
| `telperion.py` | `working/engines_pending/telperion.py` (then `engines/04_riemann_and_primes/`) |
| `understand.py` | `working/engines_pending/understand.py` (then `engines/07_language_and_semantics/`) |
| `zero_lattice.py` | `working/engines_pending/zero_lattice.py` (then `engines/04_riemann_and_primes/`) |
| `modules/sigma_cavitation/` | `working/engines_pending/sigma_cavitation/` (then beside its parent) |
| `modules/spherical/` | `working/engines_pending/spherical/` (then beside its parent) |
| `modules/translator_common/` | `working/engines_pending/translator_common/` (then beside its parent) |
| `working/noether_engine` | `working/` (noether_engine) and `misc/` (the rest) |
| `ZeroLattice/`, `build/`, `valaquenta.egg-info/` | `misc/` or deleted from git if generated (build, egg-info) |

## What moving costs (decide before approving)

- The Python import path changes (`ValaQuenta.modules.X` becomes `ValaQuenta.engines.<category>.X`). Every import in tests, notebooks, wiki listings, the paper generator, the gallery builders, ArdaQuenta, GenerationalLineage and other repos must change; `tools/propagate.py` and a sweep can do it, then the full suite and `doc_facts --check` must pass.
- Proposed to keep a one-release compatibility shim (`ValaQuenta/modules/__init__.py` forwarding the old names) so nothing downstream breaks while it moves.
- `git mv` is used so history follows each file. Registration (`__main__._register_all`) is rewritten to walk `engines/*/*/manifest.json`.
- Order: working/ and misc/ first (no import changes), then one category at a time with the suite after each.

