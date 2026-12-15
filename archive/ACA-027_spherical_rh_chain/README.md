# ACA-027 · `spherical`: "Riemann Hypothesis conclusion … QED" from a standing-wave mode

**Status: RETRACTED IN PART, PRESERVED.** `spherical_maths_as_found.py` is the file at commit `541a5dd` (frozen, not registered). Specimen tests: `tests/test_aca_027_spherical.py`.

**What was claimed.** `full_chain_report` laid out five steps, Chladni → Courant → Tesla/Schumann → J_N → "Riemann Hypothesis conclusion": "The equatorial node θ=π/2 corresponds to Re(s)=½ … All non-trivial zeros of ζ(s) are constrained to Re(s)=½ by the J_N standing wave geometry. QED." Step statuses read "ESTABLISHED — algebraic consequence of Z₄ cycle structure" and, for the Wiles line, "ESTABLISHED — Wiles (1995), OP-3 CLOSED".

**What the code computes.** The sign change of Y₁⁰ = √(3/4π) cos θ across θ = π/2 (true, textbook); the Courant count for l = 1 (two nodal domains within the bound); the ideal Earth-ionosphere cavity eigenfrequency 10.46 Hz against the typed measured 7.83 Hz (25 % apart; the code prints the deviation). No zero of ζ is computed and no map from a zero to a point of the sphere is defined: the pairing of the equator with Re(s) = ½ is a sentence. "J_N period 2π selects l = 1" is not derived (every l has 2π-periodic harmonics) and `inversion` (ACA-006) computes that J_N has order 4 and no fixed point. The Wiles line cites a theorem and then asserts an identification with the critical line; the same "T_transform = Eichler–Shimura = Wiles" statement was retracted in ACA-007.

**Types.** T9 (QED, ESTABLISHED, OP-3 CLOSED), T3 (a correspondence shown as a step), T10 (the module header states the chain's end before any computation).

**Record.** Original strings returned under `*_retracted` keys; `retracted` key on `full_chain_report` and `j_n_mode_identification`; the clay_millennium engine states RH is open. Wiki page, index row, notebook, `box_kite` wiki cross-reference and the PtolemyDesktop copies carry banners or corrected lines (rule H rows in `INFRACTIONS.md`).
