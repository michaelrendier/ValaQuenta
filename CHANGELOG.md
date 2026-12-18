# Changelog

Generated from the git history of ValaQuenta by `tools/joss_check.py --scaffold` on 2026-12-17; every entry is a commit's date and first line. There are no tagged releases yet: everything below is unreleased.


## 2026-12

- 2026-12-17 Literature and publication audit: CITATION.cff, NOTICE, AI_USE.md (attestation left to the author), CONTRIBUTING, code of conduct; ledger of the JOSS gates
- 2026-12-17 R9: the recorded rate is the midpoint step's own discrete rate, log(1 + g d2 + (g d2)^2/2)/g; wording and ledger follow the chase
- 2026-12-17 R9 corrected: the balanced state is a source, the recorded 6.1 is the largest d2_k, the gear flow changes phase volume by prod(1 + g d2_k); test, docstring note
- 2026-12-17 H_RB gallery rebuilt: every page interactive with an About panel and a self-check against the engine (JavaScript ports in hrb_math.js, tested under node); S2/S3
- 2026-12-17 h_rb_hat clean house, second pass: labels corrected where the code's own values contradict them; gallery data regenerates again; standardize skips headless page
- 2026-12-17 packaging: list uns, phase_operator and demarrais_boxkite so the installed package can import them
- 2026-12-17 demarrais_boxkite: live gallery, wiki, toolbox, docs; labels on controls that act only in one mode
- 2026-12-17 demarrais_boxkite engine 1.0: De Marrais box-kites from the doubling rule, checked against his printed tables; notebook 35 and local gallery (not published)
- 2026-12-16 references: de Marrais box-kite series, sources list (PDFs local)
- 2026-12-15 Correction (2026-12-15, per the author): no email about the UDEO or cancer work was sent; the letter to Erika Schafer is an outline of a possible pathway, nothi
- 2026-12-15 ACA-023 to ACA-027: tier7, tier6 couplings, singularity_null, spherical retracted in part with originals archived, computed replacements and specimen tests; REP
- 2026-12-15 ACA-022: tier9_chem / DeriveCancerDrugs cancer-targeting claims retracted: nothing established; autopsy, computed replacements, specimen tests
- 2026-12-15 ACA-021: archive the Fermat-Monster v0.300 engine with autopsy and specimen tests; nightmare_group.gap_and_fill takes the primes it tests (output follows input)
- 2026-12-10 disambiguation: General Sterling 10, Sterling/Stirling, Lorenz/Lorentz
- 2026-12-10 uns: module docstring coordinates as a literal block (sphinx -W)
- 2026-12-10 uns 0.1: Universal Native Space as a coordinate system (engine 22, Full Engine Protocol): exact native/Cartesian maps, the n-dimensional form, flat curves on th
- 2026-12-07 CI: docstrings for the h_rb_hat scripts; keep run-at-import scripts out of autodoc; fix two RST blocks
- 2026-12-07 ACA-020 specimen tests: Gemini report claims recomputed
- 2026-12-02 gallery lightbox: image double-offset (flex centring + translate) pushed it off-centre and under the info panel; anchor at left:0;top:0
- 2026-12-02 Merge h_rb_hat-sigma-scans into main: files placed under engines/operators/h_rb_hat; imports re-pointed from modules/ to engines/<category>/ (53 tests pass; man
- 2026-12-02 phase_operator: paper section 23 (engine 21), wiki as API/code reference only; doc facts regenerated
- 2026-12-02 phase_operator: field-list docstrings (test_docstrings); box_kite gallery link fix withdrawn (existing engines are not touched)
- 2026-12-02 gallery: engine index carries the repository-page and all-galleries navigation; box_kite flow chart link fixed
- 2026-12-02 phase_operator: notebook (runs clean), toolbox 52, API page, wiki page, doc facts and indexes regenerated
- 2026-12-02 phase_operator 0.1 (new engine, Full Engine Protocol): offset and gate, the n-ball volume as offset, triangles, tier-0 lineage, the scalar phase scaling functio
- 2026-12-02 sigma scan 1e-7..1, blind sigma map (B1-B6), walkthrough PDF generator
- 2026-12-02 IrrationalHamiltonian (free Fock Hamiltonian over the constants), primon gas and other irrational-Hamiltonian tests (6 tests)
- 2026-12-02 h_rb_hat: scalar output table 0..1e6, irrational constants object and relation search, F=ma Hamilton flow, real-axis lift (10 tests)
- 2026-12-02 Testing: Gamma in the red/blue pair, pivot definitions in three jurisdictions, quadratic form of the balance (37 tests)
- 2026-12-02 Testing: Hilbert-Schmidt on moving pivots and sedenion L_a (19 tests)
- 2026-12-02 Testing: J_N as S4, noncommuting rotations, spinor minus sign (15 tests)
- 2026-12-02 Testing: orthogonality and the emergence of i (12 tests with negative controls)

## 2026-11

- 2026-11-30 doc_facts: test file count
- 2026-11-30 Gallery: restore the shared components in vq.css (a rebuild had emptied them), never recompute them once present; test that the standard stays whole; thumbnails
- 2026-11-30 Galleries: every engine gallery page in the one standard style (vq_lib/vq.css, page.js, standard header with back links, contact bar and footer; engines keep on
- 2026-11-30 doc_facts: gallery counts (15 engines, 114 pages) and the generator named
- 2026-11-30 CI: working/ and misc/ out of the test run (pytest norecursedirs); noether_engine imports follow its move; module docstring title underlines match the new modul
- 2026-11-30 Galleries: nightmare_group (6 pages) and two_trees (6 pages + the nine views of the AbrikosovTree header image), each page recomputing its numbers against the P
- 2026-11-30 Galleries in the VAPMIP gallery style: engine gallery (every engine as a card, categories as groups, page thumbnails, lightbox, nav back to the repository page)
- 2026-11-30 tools/propagate_layout.py + ledger: the restructure carried to 13 repositories
- 2026-11-30 Restructure: engines/<category>/<engine>/, working/ (engines_pending, noether_engine, experiments), misc/; alias shim for the old import names; engine/layout.py
- 2026-11-30 two_trees: THE ANGLE and the Lindblad ratios (sqrt(2) identities), zero-divisor products cancel in pairs (336 of 336; octonions 0); 14 equations
- 2026-11-30 two_trees 0.1 (new engine, Full Engine Protocol): Telperion (primes) and Laurelin (factors), Mingling crossings, Dirichlet split of zeta, sedenion zero divisors
- 2026-11-30 ENGINES.md (every engine and what it does), RESTRUCTURE_PROPOSAL.md (category tree, mapping)
- 2026-11-30 ENGINE_ACCOUNTING.md + tools/engine_accounting.py: every engine (registered, top-level, other repos) with tests/notebook/wiki/cleaned status
- 2026-11-30 nightmare_group 0.1 (new engine, Full Engine Protocol): the Monster and its 70 siblings, the 71 holomorphic c = 24 VOAs; cited tables checked, slot map, Fermat 
- 2026-11-30 Ledger: documentation pass (clean-clone install, stale numbers, notebooks executed, the CI slip)
- 2026-11-30 doc_facts: use the registry another test already filled (the full suite registers the engines first)
- 2026-11-30 ValaQuenta engine gallery index: a grid like the repositories, one box per engine with a header image from its gallery, the engine's purpose, its code flow char
- 2026-11-30 Documentation made authoritative: doc_facts (computed numbers, engine wiki headers, link check, tests), run_notebooks (every notebook executed, recorded), noteb
- 2026-11-30 clay_millennium 0.2: Poincare rebuilt (ACA-018), engine close; ValaQuenta engine gallery index (Clay apart); white paper draft 13: sections 1-2 in the ScalarCon
- 2026-11-29 clay_millennium: Birch and Swinnerton-Dyer rebuilt (ACA-017): L-functions, ranks 0-3, BSD quotient; five gallery pages, paper, flow chart
- 2026-11-29 clay_millennium: Hodge rebuilt (ACA-016): Hodge numbers, Fermat Hodge classes, E x E; five gallery pages, paper, flow chart
- 2026-11-29 clay_millennium: P versus NP part rebuilt from computed complexity (seeded random 3-SAT, DPLL with search tree and literal-evaluation count, verification cost, 
- 2026-11-29 clay_millennium: Yang-Mills box (instanton landscape, area law, static potential, running coupling, plaquette scan) and Navier-Stokes part rebuilt from computed
- 2026-11-29 clay_millennium: Riemann gallery box (statement + five Canvas pages: epicycles, landscape, prime staircase, Hardy trace, GUE spacings; 20-value self-check), Rie
- 2026-11-29 clay_millennium, Riemann part (Clean House, ACA-012): the two 'proofs' and the Noether-balance 'derivation' retracted and kept labelled; riemann_hypothesis rebu
- 2026-11-29 inductive_onset_residual 0.3 (Clean House pass, ACA-011): residual is the rounding of the typed d*, validate() checks labelled (5 of 10 independent), explicit f
- 2026-11-29 angular_rank: docstring note moved out of the field list (Sphinx -W build); ledger row for my own miss
- 2026-11-29 TODO: h_rb_hat and angular_rank queued for work after Clean House (author's instruction)
- 2026-11-29 angular_rank 0.2 (Clean House pass, ACA-010): two nulls for two questions (internal 0, concentration 0.25), reportable flag fired on noise ~50%, Q1/Q3 independe
- 2026-11-29 oblique_gear: the 3*sqrt(3)*R*E closed form is a computed identity, not a cited standard (number from memory flagged by aca_lint); K = 7 cited from a search sum
- 2026-11-29 gallery/oblique_gear: Wankel rotor with speed control, Wankel oscilloscope view (volume computed, pressure a labelled model), gauge, SPARC against M/L, helix; w
- 2026-11-29 oblique_gear 0.2 (Clean House pass, ACA-009): SPARC premise re-measured (follows assumed M/L), Wankel gear and helix gauge example, 18 tests, notebook; retracti
- 2026-11-29 gallery/derivation_chain: five pages (conjugate-blind check, gap as rounding, tower null, curve ranks, ln 10 landscape with the four d* values); paper section 1
- 2026-11-29 derivation_chain 0.2 (Clean House pass, ACA-008): functional-equation check, d* rounding, scale invariants, PARI ranks, explicit formula computed; retractions k
- 2026-11-29 gallery/circle_atlas: regenerate pages (Wick circle recorded as closing by construction)
- 2026-11-29 berry_keating 0.2 (Clean House pass, ACA-007): computed xp spectrum and count law; retractions kept and labelled
- 2026-11-29 gallery/inversion: four pages (a circle becomes a line, the four strokes of J_N, the Smith chart inside out, how flat a horizon is); inversion engine finished
- 2026-11-28 Pointers to TuringStack updated for its reorganisation (udeo_crypto / RSA / GPI_LLMVulnerability / references / wiki)
- 2026-11-28 inversion 0.2 (Clean House pass, ACA-006): J_N has order 4 and no fixed point; derive_horizon_rotation retracted; 14 tests
- 2026-11-28 gallery/circle_atlas: five animated pages, flowcharts regenerated, published with the site
- 2026-11-28 circle_atlas Clean House pass: seven FROM results computed (2 remain STATED), ledger, toolbox pages, paper section 14
- 2026-11-28 circle_atlas: no code path reads math.pi (HALF_TURN), perturbation test added
- 2026-11-28 pi_derivations: bundle the zeros (CI has no sibling repos); test counts corrected; package data listed
- 2026-11-28 relativity: schwarzschild_interior and curved_interior (the signature swap inside the horizon, claim HC-3, test_interior_swap)
- 2026-11-28 gallery/pi_derivations: seven pages, each route shown where there is something to show
- 2026-11-28 pi_derivations 0.2 and circle_atlas 0.2: two kinds of pi, measured fibres, no hard-coded success
- 2026-11-28 ACA-001: the retracted 'Yang-Mills mass gap / BAO spectral residue' wording replaced (originals in ContextPlease/INFRACTIONS.md), retraction banners, standard w
- 2026-11-28 tier8_sedenion 0.2 (engine 9, Clean House): the D-CS claims measured (7 of 14 fail), Hermite bisection and zero-divisor pair fixed, 16 tests, notebooks repaired
- 2026-11-28 relativity 0.2 (engine 8, Clean House): binary-pulsar elements read from the papers, the observed-value note corrected, test 32, notebook 26 re-executed, four-p
- 2026-11-28 requirements: drop the stray 'ok' (a pytest fork installed 2026-09-28 by the old pip-hook parser; it shadowed the real pytest)
- 2026-11-28 ptycho_weak_lensing 0.2: pixel pipeline (PSF from stars, PSF-corrected shapes, simulation, calibration), toolbox page, README counts; vq_venv_sync parser fix af
- 2026-11-27 bracketing_firing_order 0.2: five-page gallery, paper section 10, flow chart, central index; generational-lineage skill 0.3.0 and sync rule
- 2026-11-27 bracketing_firing_order 0.2: the four orderings A-D on 16-vectors, both readings, evolve, tests, wiki claim table
- 2026-11-27 add_scale_sign 0.3: five-page gallery, quadrant-label fix (X-71), paper section 9, flow chart, docs, central index
- 2026-11-27 Testing/test_bell_curve: expect version 1.2 (CI tests Testing/ as well as tests/)
- 2026-11-27 add_scale_sign 0.2: tests, exact inverse, group_laws_exact, wiki claim table, ledger X-70
- 2026-11-27 box_kite 0.4: five gallery pages, OpenSCAD octahedron, non-split group result, paper section 8, flow chart
- 2026-11-27 bell_curve tools version 1.2 to match the manifest
- 2026-11-27 box_kite 0.3: labelled octonion group enumerated (1344 = 8 x 168, transitive on the 168 points), tests, notebook, wiki
- 2026-11-27 Docs build: zero Sphinx warnings (escape bars at build time, reST layout of 17 older docstrings); flow charts regenerated
- 2026-11-27 Engine 4 complete: code flow chart, paper section 7 (draft 4), changelog and propagation ledger; flowchart tool ignores stdlib imports
- 2026-11-27 Hypergon gallery (ring, Niemeier gap, n-ball and Gamma, 3D frame + OpenSCAD); bell_curve 1.2 nball_volume/nsphere_area/nball_peak; Gamma/n-ball propagated to th
- 2026-11-27 Docstrings: field lists and missing docstrings for bell_curve, witches_hat, zeta_uns_path, aizawa_attractor; hypergon_constructibility 0.200 (Niemeier gap theor
- 2026-11-27 test_census skips in a clean clone (needs the sibling repositories); changelog
- 2026-11-27 CI: manifests get license and name, zeta_uns_path labels use COMPUTATIONAL, scikit-learn in the dev extra, dstar_comment_block field list; the docstring tests s
- 2026-11-27 Enable the Basile work: track modules/basile, tests, wiki, toolbox, notebooks and API page (CI install no longer fails); published files still never vendored
- 2026-11-26 tools/repo_venv.py (+refresh, system-software block), vq_venv_sync downstream refresh, requirements (tensorflow, whisper, pyrtlsdr, gmpy2), INSTALL.md, changelo
- 2026-11-26 t32_nilpotency 0.130: closed form of the square law (weight parity, ring homomorphism, Thue-Morse), fifth gallery page (primes against composites by length), pa
- 2026-11-26 t32_nilpotency 0.120 (control, nilpotency_window, matched_prime_control), final code flow chart, left-to-right flow chart layout, gallery About panels and contr
- 2026-11-26 t32_nilpotency gallery: four interactive canvas2d pages with Python-checked JS port; commutativity test
- 2026-11-26 Engine 3 t32_nilpotency (0.110): GF(2) square law, trace-Laplacian detector, radical census; tests, wiki, notebook
- 2026-11-26 Engine 2 constants (0.130): four faces from engine.constants, withdrawn readings recorded, tests; tools/flowchart.py: ast-derived ISO 5807 code flow charts for 
- 2026-11-25 H_RB gallery: documented-map pages, code flow chart derived from the source; changelog
- 2026-11-25 Restructuring pass: engine 0 (four d* faces, single source) and engine 1 (h_rb_hat): documented sigma_rb map, tests, H_RB gallery, draft engineering paper, prop
- 2026-11-24 zeta_uns_path: Landau ratio, zero-count fluctuation S(T), prime-wave fit (20 tests)
- 2026-11-24 zeta_uns_path: pseudo-cardioid decomposition (spring + mirror), Re<0 share, mean value 1 (18 tests)
- 2026-11-24 Engines: aizawa_attractor v1.0 (9 tests) and zeta_uns_path v1.0 (16 tests): Full Engine Protocol (module, manifest, proof_locale, notebook, wiki, toolbox, regis
- 2026-11-22 bell_curve v1.1: ols handles n = 2 (found by the user-state warm-up drift); test added (46)
- 2026-11-22 bell_curve v1.0: statistics, probability and statistical-mechanics engine (Full Engine Protocol); 45 tests cross-checked against scipy
- 2026-11-22 scale wiki: pointers to the two ring experiments
- 2026-11-21 scale v0.2: Broca-Wernicke Rings Scale (vertical Broca, horizontal Wernicke), two_pathways, spiral_similarity; tests, wiki, toolbox, README count
- 2026-11-21 Symbols and labels: A_PI=W(1), ALPHA_FS=1/137.036, OMEGA_ZETA_SIGMA=d* (OMEGA_ZS kept as deprecated alias); BAO/Yang-Mills labels removed from the residual; sta
- 2026-11-21 h_rb_hat notes: the Clay statement of the mass gap and the 2026-11 Yang-Mills news
- 2026-11-21 bao_mass_gap -> inductive_onset_residual: W(1) by induction (digits per step = d*), the running d*, the residual, the 0_RB hub weight, couplings, live d* census
- 2026-11-21 experiments: test both readings of 'inductive' against d* and the gap (induction gives d* = digits per iteration = 0.2463072; the gap is d* rounded to 3 digits)
- 2026-11-19 relativity engine: Minkowski, curved, tangent and metric spaces with jurisdictions (31 tests, notebook 26, wiki, toolbox 43)
- 2026-11-19 witches_hat: semiclassical.py (the hat's actions in closed form, the exact quantum thresholds, the offset gamma, the Weyl count); tests (4)
- 2026-11-19 length_time: classify the zeros of the conversion field (simple zero = infinite transit time = horizon property; square-root zero = finite); Schwarzschild kappa
- 2026-11-19 witches_hat: length_time.py (transit ruler, conjugacy t = dW/dE, two rulers, hilltop clock, swap signature, Penrose/Smith compactifications); tests (8); wiki
- 2026-11-19 witches_hat: ray_bundle, brim_bundle, tip_report, cone_tip_height, natural_units (the action cone, its tip and sheets, from the whole bundle); tests (13); wiki
- 2026-11-19 L_SM engine: per-particle one-loop terms (coleman_weinberg) and the hat against temperature (finite_temperature_hat); equations loops and hat_temperature; tests
- 2026-11-19 L_SM engine (Standard Model Lagrangian, 19 equations) with the measured comparison against L_NN and L_(I|O); witches_hat path-of-action tools (action.py); regis
- 2026-11-17 Witch's Hat core: the Standard-Model and VAPMIP (monad) Lagrangians kept separate and compared; snapshot_plane, hilltop, l_io_action; tests; wiki
- 2026-11-17 Witch's Hat engine core: snapshot, shapes (quartic family, fermion exchange hole, boson, DoG), focus/aim/defocus/regimes, zeta pair correlation; tests, notebook
- 2026-11-17 Circle Atlas: photon sphere viewport (25th); gravastar photon sphere / de Sitter horizon
- 2026-11-16 Circle Atlas second pass: sphere/hypersphere/n-ball, field axes, native units, box-kite spectrum and anchored readings; pi routes heegner_163, ball3_lattice, se
- 2026-11-16 Add The Circle Atlas and the Pi Derivation Toolset engines
- 2026-11-12 Ptycho-Weak-Lensing engine: weak lensing (spin-2), ptychographic pointings, modulus variant, polarization E/B; Full Engine Protocol (module, manifest, proof_loc
- 2026-11-09 wiki/box_kite: atlas disambiguation note (Box-Kite Atlas); API names unchanged

## 2026-10

- 2026-10-21 DPrint: standalone dPrint() module (PythonPath/DPrint.py), live stream of data changes; Testing/ directory with test_DPrint.py (10 tests) and API Code Reference
- 2026-10-21 Wiki: firing-plans update notes on bracketing_firing_order pages; accumulated toolbox/docs/registry changes
- 2026-10-14 Add addition_matrix engine v1.0 (columns as rotors, closed-form law of the factor search, K=0 address): maths, tools, manifest, notebooks, wiki, Toolbox page, t
- 2026-10-13 Wiki: pencil_hyperstring measured tension law, box_kite update pointer

## 2026-09

- 2026-09-28 Wiki: cross-repo links are GitHub URLs (relative ../../Repo links only worked in the author's tree)
- 2026-09-28 Hygiene: no personal paths in package code; neutral wording in the UDEO module
- 2026-09-28 Provenance: draft origin/created in every manifest; review sheet for the per-component labels
- 2026-09-28 Wiki: pages for oblique_gear, spectral_primes, udeo_crypto; Reference line on every page; index repass; run() contract
- 2026-09-28 Docstring leftovers: provenance to the wiki, process= on every equation, reST for code/
- 2026-09-28 Tests: 71 pytest checks (registry, manifests, listings, docstrings, README, known results); run them in CI
- 2026-09-28 Listings: five short mechanisms as complete, cold-run code (Convention B)
- 2026-09-28 Fix what a clean clone exposed: package not importable after install, noisy registry, old-schema manifests
- 2026-09-28 README: link the published docs
- 2026-09-28 CI: build docs with warnings as errors and deploy to GitHub Pages
- 2026-09-28 Sphinx docs: API reference for every module, locations page, Read the Docs config
- 2026-09-28 README as API: Code Reference; move results to wiki/results_at_a_glance.md
- 2026-09-28 Docstrings: Sphinx reST field lists; register all modules; fix NumPy 2 and GL lens imports
- 2026-09-28 License ValaQuenta GPL-3.0-only; add packaging and manifests for every registered module
- 2026-09-28 Wiki: SIGN and the direction of the Noether currents
- 2026-09-27 Add Bracketing/Firing-Order/Set-Membership engine, oblique_gear + spectral_primes modules, and The Toolbox wiki
- 2026-09-25 Name the Blackjack subgroup precisely; test and rule out its use as a Horner replacement
- 2026-09-22 Add the Prime Gauge Field engine (Phase 12)
- 2026-09-17 box_kite/maths.py: add pencil() and verify_pencil_counts()
- 2026-09-16 Scrap factoral_decomposition engine — starting fresh on the addition-matrix/repass design
- 2026-09-15 factoral_decomposition: the construction blueprint, and its (honest) undo
- 2026-09-05 console_curses: dicts in the RESULT panel — one entry per line
- 2026-09-05 console_curses: pretty-print JSON in the RESULT panel
- 2026-09-01 ValaQuenta derivation-machinery pass: the Generational Lineage map + the ASS note
- 2026-09-01 THE VALAQUENTA FORMAT — valaquenta.plugin/1
- 2026-09-01 Engine manifest (Full Engine Protocol 2c): procedural menus for The ValaQuenta Tab
- 2026-09-01 engine: proof_locale — English 'puzzle pieces' for the on-the-fly proofs
- 2026-09-01 wiki: lemniscate/Smith-chart identity -> [THEORETICAL:CALCULATED]
- 2026-09-01 wiki: the lemniscate = the Smith chart's conjugate (product) face
- 2026-09-01 curses: THE DERIVATION BROWSER + process= contract + analysis lenses
- 2026-09-01 engine: emerger -- The Emerger (Sedenion Bracketing & Firing Order) v0.1

## 2026-08

- 2026-08-31 wiki + engine notes: mass gap = first motion of recombination; timing built in (4:3)
- 2026-08-31 wiki: d_star_rg.md — the CD tower as the Wilson RG, d*_RG as its fixed point
- 2026-08-31 wiki/un_sieve: 'Clocked by zeta' — the +7.19 b gap is invariant under every zeta ordering; only the real zeros (not the integers) move it, by ~15%
- 2026-08-30 wiki: un_sieve - Laurelin's book (birth) vs Telperion's (extinction)
- 2026-08-30 desitter_cavitation engine — No Singularity (Fourth Age)
- 2026-08-29 README: add modules/add_scale_sign (the tier-0 datatype) + generalized equation; wiki count 37→51
- 2026-08-28 ADD:SCALE:SIGN datatype module (ASS/ASSWord + EquationModule, registered); generational-lineage calibration blocks across all engine wiki pages; noether forced_
- 2026-08-25 Units: the equation index (fourth domain of the decomposition discipline)
- 2026-08-25 The Scale: decompositional analysis, forwards and backwards (full engine protocol)
- 2026-08-22 wiki/ring_theory: the ring-theory spine, tying inversion/hamiltonian/noether
- 2026-08-15 docstrings: Sphinx reST field lists + docs/ build; de-shadow `datum` param
- 2026-08-15 docstring: imperative register — instruct the call, drop the changelog
- 2026-08-15 Rename snapshot/Epoch/precession -> datum/Datum/bearing; add sight()
- 2026-08-15 angular_rank: the 16D oscilloscope — full engine protocol, 5 parts
- 2026-08-05 box_kite v0.2: the chart of addresses, and the charts DO touch
- 2026-08-05 box_kite: the ZD geometry debugger; archimedes_screw v0.3: the negative space
- 2026-08-05 archimedes_screw: domain_ladder — the projection ledger baseline
- 2026-08-05 archimedes_screw v0.2: when the leaf falls — the composite side
- 2026-08-04 archimedes_screw: name zero_sum, clean_path_L, l_io_decomposition — the psi slot correspondence
- 2026-08-04 Engine: the Archimedes Screw — prime coordinates on u = ln x

## 2026-07

- 2026-07-31 tier7-9 notebooks + core sigma/hypergon/t32/l_io/BAO modules; udeo_crypto methods; prime_gate; wiki pages
- 2026-07-29 Restore laptop sys.path entries; carry both paths, never substitute
- 2026-07-29 Get ValaQuenta ready for visitors: wiki, notebooks, installers

## 2026-06

- 2026-06-28 README: update architecture tree, replace PtolemyHolcus→VAPMIP
- 2026-06-28 TODO: Priority 2 complete, Priority 4 path fix, wiki/code/T256 sections added
- 2026-06-28 Absorb Ainulindale engine: modules, engine, notebooks, code, addenda
- 2026-06-26 Add Telperion swimming engine v0.100
- 2026-06-26 2026-06-26: Fixed Point engine (The Boundary) — FourthAgePaper ZeroTree
- 2026-06-25 2026-06-25: Zero Lattice engine (Telperion) — FourthAgePaper
- 2026-06-14 2026-06-14: galactic cavity update, README, wiki added
- 2026-06-03 2026-06-03: Add Engine 21/22/23 TODO — superconducting medium, BEC coherence, condensation threshold
- 2026-06-02 Sync: ValaQuenta initial local state — modules, lexicon, corpora

## 2026-05

- 2026-05-30 v1.0.0 — DerivationEngine established
- 2026-05-04 Initial commit
