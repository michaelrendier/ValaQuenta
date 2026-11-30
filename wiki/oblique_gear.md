# Engine: The Oblique Gear, tested across scale

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** OPEN · **Equations:** 14 · **Paper:** [section 18 of the engineering paper (engine 15)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [5 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/oblique_gear/index.html) · **Toolbox:** [every equation with its parameters](toolbox/16_oblique_gear.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/operators/oblique_gear/` (`maths.py`, `tools.py`)
**Class:** `ObliqueGearModule`
**Claim tested:** the black-hole crank angle θ_crank = arctan(d*) is the same fact as the tangent angle of the galaxy Stokes-drift rotation curve at its transition radius r_t.

> **Clean House 2026-11-29 (ACA-009): read this first.** The check itself computes and holds: the two angles are 13.820° and 17.657°, a **data point** 3.836° apart (this page used to word it "refuted"; the old verdict is kept in the result as `verdict_before_2026_11_29`). What was retracted is the **premise on the galaxy side**: "ESTABLISHED, confirmed against SPARC, mean 0.249 against the prediction 0.246, p = 0.794, 175 galaxies". The number reproduces and is a different quantity (below); it follows the assumed stellar mass-to-light ratio; and the prediction's form was changed after the data. The black-hole side θ_crank = arctan(d*) is arithmetic on the typed d*; "the Witches Hat half-angle" is the author's CLAIM. Original wording: `ContextPlease/INFRACTIONS.md`. The engine does not decide any Clay problem.

---

## Computed, 2026-11-29

| quantity | value | where |
|---|---|---|
| θ_crank = arctan(d*) at the working 0.246 / at Ω/ln 10 | 13.8203° / 13.8369° | `crank_angle_sensitivity` |
| angle moved by half a unit of the last typed digit of d* | 0.0270° | same |
| galaxy tangent at r_t: closed form, sympy and a central difference | arctan(1/π) = 17.6568° (routes agree to 1e-11) | `tangent_angle_check` |
| difference of the two angles | 3.8364° = **142 times** the tolerance the input gives: a gauge would reject | `engine_gauge_check` |
| radius where the tangent equals θ_crank | x = 1.26011 (working), 1.25883 (Ω/ln 10); dx/dd* = -4.174 | `matching_radius_sensitivity` |
| nearest named constant, cbrt 2: gap | 1.9e-04, smaller than the movement of x under the rounding of d* (2.1e-03): carries no information | same |

### The SPARC premise, re-measured

From the public SPARC tables (Lelli, McGaugh, Schombert 2016: `Rotmod_LTG`, `SPARC_Lelli2016c.mrt`; not stored in this repository, set `SPARC_DIR`), with the definition of `dark_matter_cavity.py`: v_bar²/v² over the outer three points of each curve, v_bar² = v_gas² + 0.5 v_disk² + 0.5 v_bulge², quality flag Q = 1, at least 8 points.

| N | mean | sd | median | 95% interval of the mean | t against 0.246 | p |
|---|---|---|---|---|---|---|
| 97 | 0.24900 | 0.11259 | 0.22361 | [0.2262, 0.2718] | 0.261 | 0.794 |

The cited number reproduces. Four reasons it is not a confirmation:

1. **It is the P2 baryonic fraction, not P1** (r_t = d*·R_max), and N = 97, not 175.
2. **The mean follows the assumed stellar M/L** (disk = bulge):

| M/L | N | mean fraction |
|---|---|---|
| 0.2 | 97 | 0.1540 |
| 0.3 | 97 | 0.1856 |
| 0.4 | 97 | 0.2173 |
| 0.5 | 97 | 0.2490 |
| 0.6 | 97 | 0.2807 |
| 0.7 | 97 | 0.3123 |
| 0.8 | 97 | 0.3440 |
| 1.0 | 97 | 0.4073 |

   It equals 0.246 at M/L = 0.4905; the slope is 0.317 per unit M/L. Lelli's recommended 0.5 (disk) and 0.7 (bulge) gives 0.254. The "agreement" is a choice of M/L.
3. **A failure to reject is not a confirmation.** The 95% interval also contains 1/4 and 1/φ³. The Q = 2 galaxies give 0.299; all 175 give 0.298.
4. **The prediction's form was chosen after the data.** The script's own comment: "Original prediction was v_flat/v_max = OMEGA_ZS — that was wrong form. The data pointed to the correct form: the FRACTION" (Directive #5: an input chosen after seeing the target).

What the more careful tests found (FourthAgePapers, `witches-hat` branch, `DM_GalacticCavity/results`, 2026-11-14 and 15; definitions fixed before the results): median r_t/R200 = 0.028 and V_flat/V_max,bar = 1.66, both targets outside the 16–84% range; the arctan profile itself fits SPARC well (BIC against NFW in 153 of 175; transition radius correlates with disk scale length, Spearman 0.45). Those are the Witch's Hat paper's results, and this page only cites them.

## A real-world example: a measured angle against a design angle (Wankel gear, helix measurement)

The check of this engine has the shape of an inspection: a **design** angle (θ_crank, set by the constant d*) and a **measured** angle (the tangent of the galaxy curve), compared inside a **tolerance** that must exceed the uncertainty of the measurement and be smaller than the effect to be detected. Two mechanical cases, both computed in the engine (`wankel_gear_kinematics`, `helix_angle_from_lead`, `gauge_check`):

* **Wankel rotary engine.** The rotor carries an internal ring gear of pitch radius 3E that rolls on a fixed pinion of radius 2E (E the eccentricity); the rotor makes one turn for three turns of the eccentric shaft; the housing is an epitrochoid fixed by K = R/E. The ratio is solved from equal arcs at the contact and **checked by moving the mechanism**: the contact point is at rest for ratio 1/3 (speed 1.6e-10) and moves for ratio 1/2 (speed 0.50). A fixed gear ratio is a design value that a mechanic confirms by counting turns; nothing is fitted.
* **Helical (oblique) gears.** The helix angle follows from the pitch diameter d and the lead L (the axial advance for one revolution): tan β = π d/L. Inspection traces the lead on the pitch circle and records the **helix deviation**, the measured helix minus the design helix, against a tolerance class (ISO 1328, published as ANSI/AGMA/ISO 1328; ISO/TR 10064-1 is the code of practice for measuring flanks). Helix error comes from the blank, the fixture, the setup or machine damage.

Used on the engine: design 13.820°, measured 17.657°, tolerance 0.027° (what the rounding of d* alone allows): deviation 142 times the tolerance, **reject**. And the near match of the matching radius to cbrt 2 is a measurement inside its own noise: it could not distinguish the candidate from its neighbours. The searches behind this section returned nothing citable on how worn or out-of-tolerance gears are repaired or replaced, so this page says nothing about repair; that is an open gap, not an omission of a finding.

Sources (search summaries of these pages; the pages themselves were not downloaded): [Wankel engine, Wikipedia](https://en.wikipedia.org/wiki/Wankel_engine); the gear radii 3E and 2E in the patent [Inverted Wankel, US 7,281,513](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7281513); [Wolfram Demonstrations, Wankel epitrochoidal envelopes](https://demonstrations.wolfram.com/WankelRotaryEngineEpitrochoidalEnvelopes/); helix and lead inspection and ISO 1328: [Gear Technology](https://geartechnology.com/articles/topic/280) and [AGMA, ANSI/AGMA/ISO 1328](https://ik.imagekit.io/agmamedia/gt/issues/0916x/standard.pdf).

## Gallery

`gallery/oblique_gear/` (index and five pages, raw Canvas 2D, no libraries, no network; `serve_gallery.sh`, port 8802; a 20-value self-check compares the JavaScript with `og_data.js`, baked by `build_data.py` from this engine and the public SPARC tables): `canvas2d_wankel_rotor.html` (the rotor, the 3:2 gear, three chambers; speed control in rpm with a slow-motion divisor; a gear-ratio slider that makes the contact point slip), `canvas2d_wankel_scope.html` (an oscilloscope view: what a pressure sensor fixed in the housing sees, one pulse per shaft revolution; chamber volume computed, pressure a labelled model; rpm, playback speed, timebase, sensor position and model inputs), `canvas2d_two_angles_gauge.html` (the comparison as an inspection), `canvas2d_sparc_ml.html` (the fraction against the assumed M/L), `canvas2d_helix_lead.html` (a helix from lead, a probe trace, a tolerance; probe-speed control). URL options on the animated pages: `?play=0&rpm=&slow=&ratio=&phi=` (rotor), `?rpm=&ps=&cr=&play=0` (scope).

### The Wankel waveform

A fixed sensor in the housing sees one chamber at a time, because the three chambers tile the housing. Every chamber has the same cycle shifted by 360° of shaft angle, so the signal repeats every 360°: a **four-stroke cycle in each chamber (1080° of shaft angle, strokes of 270°), one pulse per shaft revolution** (the firing rate of a two-stroke). Computed here: the chamber volume (swept area 0.742303 against 3√3·R·E = 0.742307 for K = 7: a closed form found by matching, for which a search found no source; K = 7 is the ratio of Mazda production rotors, R = 105 mm and e = 15 mm, per a search summary of Wikipedia's [Mazda Wankel engine](https://en.wikipedia.org/wiki/Mazda_Wankel_engine) page, not read; the three chambers always sum to a constant, the extrema are 270° apart). **Not measured:** the pressure is an ideal cycle (polytropic compression and expansion with an assumed compression ratio, exponent and instantaneous rise at top dead centre); a real trace has heat release over a crank-angle interval, apex-seal leakage, port flow and a transducer response. No oscilloscope capture of a Wankel is shown.

## What survives

Both sides are keyed to the same typed d*, and both use arctan to turn an unbounded ratio into a bounded angle. That is a structural kinship, not proof of one mechanism; d* is already claimed to be universal across the framework, so a shared constant alone is expected.

## Open

- The stronger claim (same mechanism at both scales) is not supported in this formulation (a data point). A different formulation is a new test.
- Whether any M/L is distinguished: the literature value (Lelli, McGaugh, Schombert) is 0.5 at 3.6 μm, with scatter; the dependence above holds for any value.
- `galactic_cavity.py` and `notebooks/engines/11_galactic_cavity.ipynb` repeat "confirmed against SPARC" under labels added now (the engine's own pass is to come).

## Reference

Every equation with its parameters: [toolbox](toolbox/16_oblique_gear.md) · API: [oblique_gear](https://michaelrendier.github.io/ValaQuenta/api/engines/operators/oblique_gear.html).

---

## Provenance

Moved from the module docstring: a docstring instructs the caller and holds no history; this section is the record.

> Born 2026-09-26 from `FourthAgePapers/ChiralityBlackHole/README.md`'s
> second claim (Cody: "one is the witches hat, the other is a galaxy. the
> dependent structure is the oblique gearing"). That paper's own rule is
> strict: a claim is either shown running in code, or the paper isn't done.
> This module is that check, run honestly -- including where it fails.
