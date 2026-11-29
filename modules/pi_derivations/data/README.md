# Data of the pi_derivations engine

`zeros_1_to_3600.csv`: the imaginary parts γₙ of the first 3,066 nontrivial zeros of ζ (γ < 3600), 12 digits, polished by mpmath's `siegelz`. **Byte-identical copy** of
`RiemannHypothesisProof/data/zeros_1_to_3600.csv` (md5 3691b508dce9e68f2e7eeebfd6de20a1, first added in that repository by the commit "Notebook 02: prime wheels … a 3065-zero pathway",
5db9f29), copied 2026-11-28 so that the route `zero_density` does not depend on a sibling repository being present: on CI the sibling is absent, the fallback of 60 zeros from mpmath
reached only about 1e-3 and the test failed (recorded in `ContextPlease/INFRACTIONS.md`). Used by `pi_derivations.maths.zero_density` and baked into the gallery page `canvas2d_integrals.html`.
