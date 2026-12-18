# AI use in this repository

*Written 2026-12-17 from the git history of this repository. The facts below are counted, not remembered; the attestation at the end is the author's to write.*

**Tools and models.** Claude (Anthropic), run through Claude Code. The commit trailers record the model per commit: of 199 commits (2026-05-04 to 2026-12-17),
148 carry `Co-Authored-By: Claude Sonnet 5.5`, 26 `Claude Sonnet 5`, 13 `Claude Opus 5` and 10 `Claude Sonnet 4.6`; 2 have no trailer. Every commit is
authored under the author's own git identity.

**Where it was used.** Source code of the engines, their tests, the documentation and wiki pages, the generated API pages, notebooks, the
interactive gallery pages, the build and documentation tooling, and drafts of the engineering paper.

**Nature of the assistance.** Code generation and refactoring, test writing, running and reading experiments, drafting prose, and auditing earlier claims.

**What the author decides.** The problems posed, the definitions and names, which results count, and the standing rules the work runs under
(no fitted parameters; failures stay in the code with their diagnosis; no target in the inputs; every anomaly chased to its source). Those rules are in
`ContextPlease/README.md` and `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`.

**How AI-built claims are checked.** A claim holds only when an independent computation or a cited source reproduces it. The register of claims that did
not hold (ACA-001 to ACA-028 at the time of writing) is public, each with its autopsy and a test; wording that failed is superseded in the code and
kept in the record. `CLEAN_HOUSE_LEDGER.md` lists, per claim, whether it HOLDS, was corrected, or has no machinery.

**Attestation (author).** `[ To be written and signed by the author before any submission to a journal. JOSS asks the authors to assert that they reviewed,
edited and validated all AI-assisted output and made the core design decisions; that statement is not made here on the author's behalf. ]`
