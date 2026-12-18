# THE TOOLBOX — WIKI INDEX

ValaQuenta's tool-usage reference, one page per tool. Code-reference /
API style throughout — parameters, return values, call examples. The
theory, provenance, and "why this exists" for each tool lives in its own
page under `ValaQuenta/wiki/` (linked from each Toolbox page); this index
and its pages do not repeat that content.

> **Protocol, matching `VAPMIP/docs/wiki/Tuning-the-Engine/00_index.md`'s
> own rule:** a repass on this index is part of updating the Toolbox every
> time — add the new page and its row, then re-check the whole table is
> current before calling the update done.

**Scope (Cody, 2026-09-27):** every tool Claude has written for
ValaQuenta — every `modules/<name>/tools.py` (the `EquationModule`
registry contract: `formulary()`, `run()`, `viewer_data()`,
`shell_commands()`). Not the raw `maths.py` internals underneath a
module (those are the module's own theory page's business), and not
the pre-Full-Engine-Protocol top-level files (`hamiltonian.py`,
`noether.py`, `galactic_cavity.py`, `capacitor.py`, `understand.py`,
`semantic_word.py`, `semantic_domain.py`, `fixed_point.py`,
`zero_lattice.py`, `telperion.py`, `corpus.py`, `lexicon.py`) or the
four `modules/` directories with no `tools.py` at all
(`factoral_decomposition`, `sigma_cavitation`, `spherical`,
`translator_common`) — none of those carry a `tools.py`, so there is no
"tool" part of them to document here. "Outside ValaQuenta" repos are
explicitly deferred — add an entry when a real, concrete use for it
comes up, not preemptively.

**Ordering:** follows `ValaQuenta/wiki/00_index.md`'s own section order
(top-level engines → foundations → currents → problems → physics →
sound/language), for every entry in that index that has a `tools.py`;
modules with a real `tools.py` but not yet listed in `00_index.md`
(`hypergon_constructibility`, `l_io_photon_path`, `prime_gauge_field`,
`sigma_expansion`, `t32_nilpotency`, `udeo_crypto`) are appended after,
in the order found.

---

## Tools

| Page | Tool | Date | Covers |
|------|------|------|--------|
| [01_bracketing_firing_order.md](01_bracketing_firing_order.md) | Bracketing, Firing Order, Set Membership | 2026-09-27 | `engines/foundations/bracketing_firing_order/` |
| [02_add_scale_sign.md](02_add_scale_sign.md) | ADD:SCALE:SIGN (the tier-0 datatype) | 2026-09-28 | `engines/foundations/add_scale_sign/` |
| [03_constants.md](03_constants.md) | Tier 0 Constants — π φ e √ i derived from H_RB | 2026-09-27 | `engines/foundations/constants/` |
| [04_derivation_chain.md](04_derivation_chain.md) | Derivation Chain — Tiers 1–5 | 2026-09-27 | `engines/riemann_and_primes/derivation_chain/` |
| [05_h_rb_hat.md](05_h_rb_hat.md) | Σ_RB  RedBlue Summed Integral | 2026-09-27 | `engines/operators/h_rb_hat/` |
| [06_berry_keating.md](06_berry_keating.md) | H_NN  Berry-Keating Operator | 2026-09-27 | `engines/riemann_and_primes/berry_keating/` |
| [07_inversion.md](07_inversion.md) | Inside-Out Inversion Engine  (I\|O) | 2026-09-27 | `engines/operators/inversion/` |
| [08_lagrangian.md](08_lagrangian.md) | L_NN  Ainulindale Lagrangian | 2026-09-27 | `engines/physics/lagrangian/` |
| [09_noether.md](09_noether.md) | Noether Currents  ∂_μJ^μ = 0 | 2026-09-27 | `engines/physics/noether/` |
| [10_noether_information.md](10_noether_information.md) | J_info  Information Current | 2026-09-27 | `engines/physics/noether_information/` |
| [11_inductive_onset_residual.md](11_inductive_onset_residual.md) | The inductive onset residual | 2026-09-27 | `engines/operators/inductive_onset_residual/` |
| [12_clay_millennium.md](12_clay_millennium.md) | Clay Millennium Problems — Σ_RB derivations | 2026-09-27 | `engines/riemann_and_primes/clay_millennium/` |
| [13_turing_diagonal.md](13_turing_diagonal.md) | Turing Diagonal Engine — i²=-1 = Cantor = Gödel = Enigma = UDOE | 2026-09-27 | `engines/number_theory_and_crypto/turing_diagonal/` |
| [14_singularity_null.md](14_singularity_null.md) | Singularity-NULL Engine — the singularity IS identity | 2026-09-27 | `engines/operators/singularity_null/` |
| [15_hyperwebster.md](15_hyperwebster.md) | HyperWebster  Horner Bijection | 2026-09-27 | `engines/language_and_semantics/hyperwebster/` |
| [16_oblique_gear.md](16_oblique_gear.md) | The Oblique Gear Across Scale (Black Hole / Galaxy) | 2026-09-27 | `engines/operators/oblique_gear/` |
| [17_spectral_primes.md](17_spectral_primes.md) | Spectral Representation of the Primes (Spin / Wobble) | 2026-09-27 | `engines/riemann_and_primes/spectral_primes/` |
| [18_tier6_physics.md](18_tier6_physics.md) | Tier 6 — Full Physics: QM + Standard Model | 2026-09-27 | `engines/physics/tier6_physics/` |
| [19_tier7_cosmos.md](19_tier7_cosmos.md) | Tier 7 — Cosmology + Mathematics + Standard Model from H_RB | 2026-09-27 | `engines/physics/tier7_cosmos/` |
| [20_tier8_sedenion.md](20_tier8_sedenion.md) | Tier 8 — D-CS: Sedenion Self-Organisation Paper | 2026-09-27 | `engines/sedenion_algebra/tier8_sedenion/` |
| [21_tier9_chem.md](21_tier9_chem.md) | Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022) | 2026-09-27 | `engines/chemistry/tier9_chem/` |
| [22_jwst.md](22_jwst.md) | JWST  Spectral Pixel → 𝕆 | 2026-09-27 | `engines/physics/jwst/` |
| [23_desitter_cavitation.md](23_desitter_cavitation.md) | De Sitter Cavitation Engine — No Singularity | 2026-09-27 | `engines/physics/desitter_cavitation/` |
| [24_emerger.md](24_emerger.md) | The Emerger (Sedenion Bracketing & Firing Order) | 2026-09-27 | `engines/sedenion_algebra/emerger/` |
| [25_sonification.md](25_sonification.md) | Sonification  ω = pitch | 2026-09-27 | `engines/statistics_and_signal/sonification/` |
| [26_translator_discocat.md](26_translator_discocat.md) | The Translator v1 — DisCoCat (pregroup · tensor) | 2026-09-27 | `engines/language_and_semantics/translator_discocat/` |
| [27_translator_vsa.md](27_translator_vsa.md) | The Translator v2 — VSA / hyperdimensional | 2026-09-27 | `engines/language_and_semantics/translator_vsa/` |
| [28_box_kite.md](28_box_kite.md) | The Box-Kite Debugger (ZD Geometry) | 2026-09-27 | `engines/sedenion_algebra/box_kite/` |
| [29_archimedes_screw.md](29_archimedes_screw.md) | The Archimedes Screw (Prime Coordinate Engine) | 2026-09-27 | `engines/riemann_and_primes/archimedes_screw/` |
| [30_angular_rank.md](30_angular_rank.md) | The 16D Oscilloscope (Angular Rank) | 2026-09-27 | `engines/sedenion_algebra/angular_rank/` |
| [31_scale.md](31_scale.md) | The Scale (Decompositional Analysis) | 2026-09-27 | `engines/foundations/scale/` |
| [32_units.md](32_units.md) | Units (The Equation Index) | 2026-09-27 | `engines/foundations/units/` |
| [33_hypergon_constructibility.md](33_hypergon_constructibility.md) | Hypergon Constructibility — Gauss–Wantzel + Factorization | 2026-09-27 | `engines/sedenion_algebra/hypergon_constructibility/` |
| [34_l_io_photon_path.md](34_l_io_photon_path.md) | L_(I\|O) Photon Path Engine (GR) | 2026-09-27 | `engines/physics/l_io_photon_path/` |
| [35_prime_gauge_field.md](35_prime_gauge_field.md) | The Prime Gauge Field | 2026-09-27 | `engines/operators/prime_gauge_field/` |
| [36_sigma_expansion.md](36_sigma_expansion.md) | Sigma Expansion — J_red/J_blue Balance Curve | 2026-09-27 | `engines/operators/sigma_expansion/` |
| [37_t32_nilpotency.md](37_t32_nilpotency.md) | T32 Nilpotency — Hyperwebster Address Primitives | 2026-09-27 | `engines/foundations/t32_nilpotency/` |
| [38_udeo_crypto.md](38_udeo_crypto.md) | UDEO RSA Key-Recovery — Five Candidate Mechanisms | 2026-09-27 | `engines/number_theory_and_crypto/udeo_crypto/` |
| [39_basile.md](39_basile.md) | Basile — Invertible Location Maps (Library of Babel / Babelia) | 2026-09-30 | `engines/language_and_semantics/basile/` |
| [40_addition_matrix.md](40_addition_matrix.md) | Addition Matrix: Columns as Rotors, the Law of the Factor Search | 2026-10-14 | `engines/number_theory_and_crypto/addition_matrix/` |
| [41_witches_hat.md](41_witches_hat.md) | The Witch's Hat Engine (virtual brim, hat potential, paths of action) | 2026-11-19 | `engines/physics/witches_hat/` |
| [42_lagrangian_sm.md](42_lagrangian_sm.md) | L_SM: the Standard Model Lagrangian | 2026-11-19 | `engines/physics/lagrangian_sm/` |
| [43_relativity.md](43_relativity.md) | Relativity: Minkowski, curved, tangent and metric spaces | 2026-11-19 | `engines/physics/relativity/` |
| [44_bell_curve.md](44_bell_curve.md) | The Bell Curve (Statistics, Probability, Statistical Mechanics) | 2026-11-22 | `engines/statistics_and_signal/bell_curve/` |
| [45_aizawa_attractor.md](45_aizawa_attractor.md) | The Aizawa Attractor (rotation with a radial driver) | 2026-11-24 | `engines/riemann_and_primes/aizawa_attractor/` |
| [46_zeta_uns_path.md](46_zeta_uns_path.md) | The Zeta Pathway in Universal Native Space (rotation, spring, primes) | 2026-11-24 | `engines/riemann_and_primes/zeta_uns_path/` |
| [47_ptycho_weak_lensing.md](47_ptycho_weak_lensing.md) | Ptycho-Weak-Lensing (shear, mass map, pointings, polarization) | 2026-11-28 | `engines/physics/ptycho_weak_lensing/` |
| [48_pi_derivations.md](48_pi_derivations.md) | Pi Derivations (every route to π, labelled by what of the circle it already holds) | 2026-11-28 | `engines/foundations/pi_derivations/` |
| [49_circle_atlas.md](49_circle_atlas.md) | The Circle Atlas (H_hat_RB and the Complete Shape of Mathematics) | 2026-11-28 | `engines/foundations/circle_atlas/` |
| [50_nightmare_group.md](50_nightmare_group.md) | The Nightmare Group: the Monster and its 70 siblings (Fermat's Monster) | 2026-11-30 | `engines/number_theory_and_crypto/nightmare_group/` |
| [51_two_trees.md](51_two_trees.md) | The Two Trees: Telperion (the primes) and Laurelin (the factors) | 2026-11-30 | `engines/riemann_and_primes/two_trees/` |
| [52_phase_operator.md](52_phase_operator.md) | The Phase Operator: the offset and the gate of one object | 2026-12-02 | `modules/phase_operator/` |
| [53_uns.md](53_uns.md) | Universal Native Space: the arena | 2026-12-10 | `engines/foundations/uns/` |
| [54_demarrais_boxkite.md](54_demarrais_boxkite.md) | De Marrais Box-Kites (sedenion zero-divisors) | 2026-12-17 | `engines/sedenion_algebra/demarrais_boxkite/` |

**Not carried here** (no `tools.py`, so no tool-level API to document —
see each one's own theory page for the maths): `hamiltonian.py`,
`ring_theory` (lives in `SedenionFactoralRelativity`, not ValaQuenta),
`galactic_cavity.py`, `capacitor.py`, `understand.py`, `semantic_word.py`,
`semantic_domain.py`, `fixed_point.py`, `zero_lattice.py`, `telperion.py`,
`corpus.py`, `lexicon.py`, `pencil_hyperstring` (proposal, no code),
`three_ring_scale` (proposal, no code), `d_star_rg` (deferred, lives in
`FourthAgePapers/DStarRG/`), `spherical`, `sigma_cavitation`,
`translator_common`, `factoral_decomposition`, `valaquenta_format`,
`generational_lineage_map`, `engine_manifest` (infrastructure, not an
`EquationModule`).

---

*Full theory pages: [`ValaQuenta/wiki/00_index.md`](../00_index.md).*
