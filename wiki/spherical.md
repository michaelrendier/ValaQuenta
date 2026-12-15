# Engine: Spherical

> **RETRACTED IN PART 2026-12-15 (ACA-027).** The chain "J_N period 2pi -> l = 1 -> Y_1^0 -> equatorial node -> Re(s) = 1/2 -> all non-trivial zeros of zeta lie on Re(s) = 1/2, QED" is withdrawn: only the sign change of Y_1^0 across the equator is computed; no zero of zeta enters, no map from zeros to the sphere is defined, J_N has order 4 and no fixed point (ACA-006), and the Riemann Hypothesis is open. Autopsy, replacement and tests: https://github.com/michaelrendier/ValaQuenta/blob/main/archive/ACA-027_spherical_rh_chain/README.md . The text below is kept as written.


**Module:** `engines/physics/spherical/`  
**Notebooks:** [core/11_spherical.ipynb](../notebooks/core/11_spherical.ipynb)  
**Claim (corrected 2026-12-15, ACA-027):** a standing-wave mode identification is computed (the sign change of Y₁⁰ across θ = π/2); the further steps J_N period 2π → l=1 and Y₁⁰ → Re(s)=½ are assigned identifications, not results, and the Riemann Hypothesis is not addressed.

---

Like `translator_common` and `sigma_cavitation`, this is a **maths-only module**: `__init__.py` and `maths.py`, no `tools.py`, no registry entry. Its functions are imported directly, including by [notebooks/core/11_spherical.ipynb](../notebooks/core/11_spherical.ipynb).

The chain it asserts: Chladni → Courant → Tesla/Schumann → J_N → ζ(s). The N-ball transformer V(n) and its peak n* live here.

## Open

- Having no formulary, this module carries no confidence tiers. Claims that depend on it inherit the tier of the module that invokes it.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| the S² mode: J_N period 2π → l=1 → Y₁⁰ → Re(s)=½ | the Hopf projection chain + spherical harmonic | 2 · SIGN | MINGLING | DEFINITIONAL | **CLEAN** |


Calibration: this verdict agrees with the page's stated status (**maths-only**).
