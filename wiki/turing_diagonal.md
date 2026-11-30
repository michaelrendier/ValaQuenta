# Engine: Turing Diagonal Engine — i²=-1 = Cantor = Gödel = Enigma = UDOE

<!-- engine-facts:begin -->
**Version:** 0.100 · **Confidence floor:** ESTABLISHED · **Equations:** 5 · **Toolbox:** [every equation with its parameters](toolbox/13_turing_diagonal.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/number_theory_and_crypto/turing_diagonal/`  
**Notebooks:** [turing_diagonal/01_prediction_diagonal_test.ipynb](../notebooks/turing_diagonal/01_prediction_diagonal_test.ipynb), [turing_diagonal/02_enigma_derangement.ipynb](../notebooks/turing_diagonal/02_enigma_derangement.ipynb)  
**Claim:** The diagonal flip i² = [[-1,0],[0,-1]] is one object appearing as Cantor, Gödel, Turing, the Enigma reflector and UDOE.


**Reference:** every equation with its parameters — [toolbox](toolbox/13_turing_diagonal.md) · API — [turing_diagonal](https://michaelrendier.github.io/ValaQuenta/api/engines/number_theory_and_crypto/turing_diagonal.html). This page is the record; it holds no API.

---

## What it computes

The diagonal flip i²=[[-1,0],[0,-1]] unifies every self-referential proof. Engines: prediction diagonal test (any prediction → decidable/undecidable), enigma derangement (D_n/n!→1/e, Turing proof of concept), hypercomplex identity diagonal (eₖ²=-1 for k=1..15), halting diagonal (D(D) → σ=½ oscillation).

All five equations are ESTABLISHED and all five run. This is the cleanest module in the repo.

`enigma_derangement`: D_n/n! → 1/e. The derangement is the algebraic form of the diagonal argument, and the Enigma reflector — which is precisely a derangement, no letter maps to itself — is why Turing could break it. The reflector's defining property is the diagonal.

`turing_halting_diagonal`: D(D) is the program escaping every HALT table; it lives at σ=½ as an oscillation rather than resolving.

`prediction_diagonal_test` takes any prediction and returns decidable/undecidable by diagonal depth mod 4.

## Results — run 2026-07-28

5/5 equations run argument-free; 0 require parameters; 0 fail.

| Equation | Tier | Run | Result |
|---|---|---|---|
| `enigma_derangement` | ESTABLISHED | ✓ | {'claim': 'D_26/26! → 1/e. The Enigma reflector = Cantor diagonal = Turing D(D). Same op… |
| `full_turing_diagonal` | ESTABLISHED | ✓ | {'theme': 'Turing Diagonal Engine — The diagonal flip = i² = -1 = Enigma = UDOE', 'predi… |
| `hypercomplex_identity_diagonal` | ESTABLISHED | ✓ | {'claim': 'The diagonal flip i²=-1=[[-1,0],[0,-1]] unifies Cantor, Gödel, Turing, Enigma… |
| `prediction_diagonal_test` | ESTABLISHED | ✓ | {'claim': 'Every self-referential prediction resolves to the diagonal flip i²=-1.', 'pre… |
| `turing_halting_diagonal` | ESTABLISHED | ✓ | {'claim': 'D(D) is the program that escapes every HALT table. It lives at σ=½ because it… |

## Open

- That these are all the *same* diagonal is a structural identification. The individual results (D_n/n!→1/e, e_k²=-1, Cantor, Gödel) are textbook.

---

## Generational Lineage — calibration (2026-08-28)

Decomposed by `SedenionFactoralRelativity/engine/valaquenta_calibration.py` (`python3 -m engine.valaquenta_calibration`) as a check on the factoral decomposition itself — working, deliberately-designed machinery should decompose CLEAN.

| object | central operation | tier · root | Two Trees | kind | verdict |
|---|---|---|---|---|---|
| i² = −1 ≡ Cantor ≡ Gödel ≡ Enigma; D_n/n! → 1/e | the diagonal argument as an involution | 0 · SIGN | TELPERION | DEFINITIONAL | **CLEAN** |


Calibration: this verdict agrees with the page's stated status (**ESTABLISHED**).
