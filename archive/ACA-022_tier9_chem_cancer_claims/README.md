# ACA-022 · `tier9_chem` (D-CHEM) and `DeriveCancerDrugs`: "Cancer drugs from the cancer's algebraic signature"

**Status: RETRACTED IN PART, PRESERVED.** `tier9_chem_maths_v0.100_as_found.py` is byte-for-byte `engines/chemistry/tier9_chem/maths.py` before the 2026-12-15 pass (frozen, not registered, not importable by name). Specimen tests: `tests/test_aca_022_tier9_chem.py`.

**What exists.** The only primary document is a letter of 2026-06-08 from the author to Erika Schafer (`Desktop/SpaceClaude/Erika_OneM_Cancer.md`) proposing a localized mitochondrial disruption: the Warburg effect, cationic molecules concentrating in the more negative cancer mitochondria by the Nernst relation, and a redox-chemistry problem. That letter contains conventional chemistry and no sedenion algebra. No experiment, assay, synthesis or reply is on record. The idea has not been developed beyond the letter.

**What the AI-built layer added, and what each part computes (all re-run 2026-12-15).**

| statement | what the code does | type |
|---|---|---|
| "Collaborator: Erika Schafer … synthesis & validation"; "synthesis lead" (module docstring, README, wiki, manifest, paper) | attribution of a collaboration, synthesis and validation to a named person who received one email | T9, T10 |
| `cosic_eiip` "DNA dominant EIIP frequency = helix repeat frequency. The double helix IS its own resonance." | the model sequence is ATGC repeated three times (period 4); the computed dominant frequency is 0.25 per base, the helix repeat is 0.1, and the code's own flag `matches_helix` is **False**; the sentence is printed unconditionally | T5 |
| `cosic_eiip` "protein function = EIIP Riemann-zero address" | γ_mapped = frequency × 2π × L, so γ = 2π × (the DFT bin of the peak): a grid of spacing 6.28 laid over zeros that are about 4.5 apart; over bins 3 to 12 the median distance to the nearest zero is 0.46, so the reported 0.12 (SOR motif, bin 4 → 25.13 against the zero at 25.01) is not special; no null, no count of mappings tried | T6 |
| `drug_targeting` "Drug × Cancer = R_H² e₀; balance restored" | the "cancer" is `np.random.seed(2026)` Gaussian noise; c_drug = R_H² conj(c)/|c|²; the product is R_H² e₀ for **every** vector because x·conj(x) = |x|² in every Cayley-Dickson algebra (200 random vectors: 200 pass, largest deviation 1.3e-16); the check cannot fail and carries no information about cancer or a drug | T2 |
| `drug_targeting` "cancer at zero γ₃, drug at the complementary zero γ_{N+1−n}" | an assigned pairing among ten typed zeros; "interference = sum of two positive frequencies … zero if exact inverses" cannot vanish | T3, T5 |
| `drug_targeting` drug table: "quizartinib has this freq — discovered empirically, now derived"; "ESTABLISHED — Herceptin works, Ainulindale explains WHY"; "ERIKA SCHAFER: SOR synthesised. Clinical potential." | no frequency of any named drug is computed; the marker frequency "~0.172" is a typed number; trastuzumab is a licensed antibody and nothing here explains its action; the third line asserts clinical potential with no data | T4, T7, T9 |
| `hydro_radiolysis_chromatography` `cancer_staging` and the README table | J_R/J_B = A_PI × 1, 1.5, 2, 2.5, 3 and typed H₂O₂ (mM) and G:A:V values: an assigned progression; no tissue, assay or measurement | T3, T9 |
| README "The cure for cancer lives here"; "The algebra is exact. The chemistry awaits synthesis."; "Status: THEORETICAL — the algebraic framework is established" | no cure, drug, diagnostic or data exists; "established" has no test id | T9, T10 |

**The arithmetic that is true** (and says nothing about cancer): x·conj(x) = |x|² in every Cayley-Dickson algebra; the radiolysis G-values are typed from the literature (CITED, not re-read here); the Warburg effect and the Nernst factor of the letter are standard.

**Replacements (computed).** `eiip_periodogram(sequence)` gives the dominant period of any sequence (ATGC×3 → 4); `conformal_inversion_identity()` runs the retracted check on random vectors and reports that it passes for all of them. The retracted strings stay under `reading_retracted`, `status_retracted` and a `retracted` key.

**Conditioning (T10).** The module header states the direction before any computation ("Derive drugs to treat cancer FROM the cancer itself. The inside-out of the cancer's algebraic signature IS the therapeutic molecule"). The author's account is that the idea stopped at the letter.

**Standing rule for this domain.** Nothing in `tier9_chem`, `DeriveCancerDrugs` or `MedicineIsAlwaysFree` is ESTABLISHED, tested, diagnostic or medical advice. Anything here that touches treatment needs experiments and clinicians; none has been done.
