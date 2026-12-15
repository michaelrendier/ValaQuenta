# ACA-024 · `tier6_physics.gauge_unification`: the running couplings, the "approximate unification at 10¹⁵ to 10¹⁶ GeV" and a printed template

**Status: CORRECTED, ORIGINAL PRESERVED.** `tier6_physics_maths_as_found.py` is the file before the 2026-12-15 pass (frozen, not registered). Specimen tests: `tests/test_aca_024_tier6_couplings.py`.

**What the code did.** One-loop running with `b1 = -41/6; b2 = 19/6; b3 = 7.0` in `α(μ) = α₀ / (1 − (b/2π) α₀ ln(μ/M_Z))`. With this formula a positive b makes the coupling grow. The Standard Model has b₃ = −7 (asymptotic freedom), b₂ = −19/6 and, in GUT normalisation, b₁ = +41/10. The printed table therefore had α₃ rising from 0.118 to 0.172 at 1 TeV (it falls to about 0.09) and α₁ falling (it rises); −41/6 is also not the GUT-normalised value. Every row of the printed table had `unified: False`, and the dictionary returned beside it still said `gut_scale: '~10¹⁵-10¹⁶ GeV (approximate unification)'` (a literal fallback; the table said the opposite).

**A second bug.** `'result': f'{"+", "-"}[actual_sign > 0]e{actual_k}'` formatted a tuple; the octonion products printed as the text `('+', '-')[actual_sign > 0]e3`.

**What replaces it (computed).** `sm_beta_coefficients()` computes b₁ = 41/10, b₂ = −19/6, b₃ = −7 from the Standard Model field content (Weyl fermions and the Higgs doublet) with the textbook index formula; `running_couplings_one_loop()` runs the couplings and computes the three pairwise crossing scales: α₁ = α₂ at 8.7×10¹² GeV, α₁ = α₃ at 2.2×10¹⁴, α₂ = α₃ at 9.7×10¹⁶, a spread of 4.0 decades, and the closest approach of the three (relative spread 8.7 % at 2.2×10¹⁴ GeV). So at one loop the Standard Model couplings do not meet, which is the known result; the claim of "approximate unification" is withdrawn (it is not a finding of this module). The starting values α_i(M_Z) are ASSIGNED inputs (typed, not re-read from the PDG here). The number of generations does not move the crossing scales (each generation adds 4/3 to all three b because it fills complete SU(5) multiplets); the number of Higgs doublets and the starting values do.

**Types.** T8 (a confident wrong standard result: the sign of the beta coefficients), T5 (the dictionary contradicted its own table), T4 (a literal fallback string), T3.

**Record kept.** The old table is returned as `running_couplings_retracted`, the old literal as `gut_scale_retracted`, the old string as `result_before_2026_12_15`; the retracting comment sits above the old coefficients.
