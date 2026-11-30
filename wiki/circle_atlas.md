# Engine: The Circle Atlas (H_hat_RB and the Complete Shape of Mathematics)

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** THEORETICAL · **Equations:** 12 · **Paper:** [section 14 of the engineering paper (engine 11)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [6 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/circle_atlas/index.html) · **Toolbox:** [every equation with its parameters](toolbox/49_circle_atlas.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/foundations/circle_atlas/` (`maths.py`, `tools.py`, `manifest.json`)
**Class:** `CircleAtlasModule`
**Notebook:** [notebooks/engines/22_circle_atlas.ipynb](../notebooks/engines/22_circle_atlas.ipynb) · **Proof locale:** `engine/proof_locale/circle_atlas.json` · **Ainulindale:** `wiki/137_the_circle_atlas.md`
**Tests:** `tests/test_circle_atlas.py` (35)
**Atlas name:** The Circle Atlas (sixth row of `ContextPlease/claude/ATLAS_REGISTRY.md`).

## API

`VIEWPORTS`
: dict id → {fn, name, source, tier, pi}; 25 viewports (19 + sphere, hypersphere, field_axis, native_units, kite_spectrum, added the same day).

`entry(name)`
: :param name: key of `VIEWPORTS`. :returns: dict id, name, source, tier, `to`, `from`, `pi_route`, `pi_value`, `pi_error`, `circle_in`.

`atlas()`
: runs every viewport.

`signposts()`
: list of {id, enters, exits, pi}: the road into fixed-point space, the road out, and the π route.

`gaps()`
: {no_pi_route, to_fails_raw, named_gaps}.

`sign_carriers()`
: axes k with e_k x = x\* e_k for every x in e₀…e₇ (returns e₈…e₁₅).

`census(repos=None, root=None)`
: token counts (pi, trig, phase, circle, wave) over the repositories' Python files; a text census, not proof.

`import_probe()`
: imports every ValaQuenta module and GenerationalLineage toolset; failures are returned, not repaired.

`verify()`
: all viewports close (Berry–Keating raw is a data point: a hyperbola, residual 6.39), FROM ok, Wick closes BY CONSTRUCTION (|eⁱˢ| = 1 is supplied by the substitution; the real Berry–Keating route is `berry_keating.count_comparison`), sign carriers = e₈…e₁₅.

`v_waveform`, `v_hamiltonian`, `v_lagrangian`, `v_berry_keating`, `v_cardioid`, `v_epicycles`, `v_smith`, `v_apollonian`, `v_inversion`, `v_hopf`, `v_roots_of_unity`, `v_sedenion`, `v_add_scale_sign`, `v_prime_wheels`, `v_ring`, `v_bao_ring`, `v_polygon`, `v_retraction`, `v_winding`
: each returns {"to": {ok, residual, transform, …}, "from": {ok, residual, fibre, …}}.

## Contract of a viewport
TO (enter fixed-point space): the stated transformation applied to the viewport's own object; `residual` is the departure from |z| = 1 (or closure). A viewport that does not close raw sets `ok False` and, if a transformation fixes it, `ok_transformed` (only `berry_keating`). FROM (exit): the construction back, with `fibre` stating what has to be chosen; FROM is a relation, not the inverse function.

## Reused machinery (modify, never reinvent)
`engines/sedenion_algebra/tier8_sedenion.cd_mul` · `engines/sedenion_algebra/box_kite.zero_divisor_pairs` · `engines/sedenion_algebra/hypergon_constructibility.is_constructible` · `engines/foundations/pi_derivations`. The sedenion battery that motivated it is `FourthAgePapers/TheInterface/02_sedenion_battery.py`, `03_sign_test.py`.

## Measured (2026-11-16, executed in notebook 22)
Residuals from the circle: waveform 7e-14, Hamiltonian 6e-15, Lagrangian 9e-6 (discrete action), cardioid multiplier 3e-16, Smith 4e-16, Apollonian tangency 1e-16, inversion 3e-15, Hopf 4e-16, roots of unity 2e-14, sedenion 2e-16 (15 axes, 84 zero-divisor circles, 336 annihilating ordered pairs, 0/300 random circle-point pairs multiply to zero), ADD:SCALE:SIGN 4e-15 (SIGN carriers e₈…e₁₅), prime wheels 2e-16 (Euler product vs Dirichlet at s = 2+3i: 1e-5 level), ring 3e-4, BAO ring (constructed) 3e-3, polygons 3e-8 at 12 doublings, retraction 5e-16, winding 4e-16. **Berry–Keating H = xp raw: residual 6.4 (hyperbola); after t → it: 2e-16.**
Census (text): GenerationalLineage 100 files / 18,106 lines; ValaQuenta 228 / 63,735; RiemannHypothesisProof 118 / 10,877; VAPMIP 308 / 93,356; FourthAgePapers 87 / 31,422; others in the notebook. Import probe: 69 modules/toolsets import, 0 fail.

## Second pass (2026-11-16): sphere, field axes, native units, the kite as a spectrum

`ball_volume(n)`, `ball_table()`
: V_n = π^{n/2}/Γ(n/2+1); table, peak dimension (volume peaks at n = 5, surface area at n = 7), recursion V_n = (2π/n)V_{n−2} to 1e-15. V₁₆ = 0.2353 (the sedenion's n).

`v_sphere`, `v_hypersphere`
: every plane section of S² and every great circle of S^n (n = 1, 3, 7, 15, 31) closes to 1e-14. **Norm defect of unit products** (max over 2000 random pairs): dim 2, 4, 8: 4e-16; dim 16: 0.366. S¹, S³, S⁷ are closed under the product; S¹⁵ is a sphere of circles that is not.

`v_field_axis(...)`, `real_component_effect(theta)`
: exp(θu) = cos θ + u sin θ for any unit imaginary u ∈ S¹⁴ (200 random axes: 2e-14), and for a path of axes u(s) on S¹⁴; the 15 axes are one basis of that field. Re(exp(θe_k)·z) = r cos θ − y_k sin θ and L(e_k)² = −1 for all 15 k (residual 0): each axis pairs Real with e_k and the other 14 into seven planes (the planes of e₈…e₁₅ pair (j, j+8)).

`native_coords(z)`, `from_native(a, b)`, `v_native_units`
: z = 10^a · e^{iπb}: a = log₁₀|z| decades (unit ln 10), b = arg z/π half-turns (unit π). Product adds both (500 random pairs: 4e-16). The unit circle is a = 0, period 2 in b. In these units circumference 2 and disc area 1 are identities of the unit choice, not a derivation of π. ln 10/π is transcendental (Baker, after Gelfond), INTERPRETATION that these are the two native units.

`kite_spectrum()`, `v_kite_spectrum`
: L_d for a zero-divisor diagonal d is skew (residual 0). **Emit:** the same three lines for all 84 diagonals, singular values 0 (×4), √2 (×8), 2 (×4); a non-zero-divisor diagonal e_a ± e_{a+8} has one line √2 (×16). The flow exp(tL_d) of a zero-divisor operator has two incommensurate frequencies (ratio √2): a torus, not a circle, although the NUMBER d/|d| is an exact circle. **Interpret:** the lines say "zero divisor" and give |d|²; one signature for all 84, so the spectrum does **not** say which kite. The nullspace of L_d (its eigenvectors) gives the four annihilating partners and so the kite: 84/84 round trips.

`anchored_readings()`, `KITE_CONSTRUCTS`
: from an anchor a, the reading σ(L_a L_b) splits the 84 diagonals into 7 classes (2, 2, 4, 4 inside the anchor's kite; 8, 32, 32 outside), the same from every anchor. This is the **De Marrais-kite analogue of the scalar kite's string** (Pencil/Flashlight, from the pivot/anchor to each tetrahedron: where it is attached orients the kite). `KITE_CONSTRUCTS` notates three different objects: the De Marrais kite (static, symmetric, no vantage), the Scalar Boxkite (7 ordered pairs, discrete, string from the anchor), and the Scaled Boxkite / Mind's Eye (the De Marrais kite carried by G2, the tetrahedra grab the anchor). The scaled kite is **not computed here** and none of the string machinery is applied to it.

## Gaps (kept, not hidden)
No π route yet: `apollonian`, `inversion`, `bao_ring`, `retraction`. Named gaps: elliptic curves / modular forms, string-theory cardioid superstrings, wing/bell motions, the point that becomes a circle (the polar blow-up is a candidate, INTERPRETATION), 5:5:5 and 2:11:2 frames, BAO/CMB with data, gauge-theory U(1) circles.

## Added 2026-11-17: `v_photon_sphere` (25th viewport)
The circular null orbit of Schwarzschild at r = 3M (G = c = 1). Integrating u'' + u = 3u² from u = 1/3 over a full turn leaves the orbit on r = 3M to 9e-16; the critical impact parameter is 3√3 M = 5.196. It is **unstable**: a perturbation of 1e-8 grows by 267.75 per turn, cosh 2π = 267.747 by the linearisation. It is the circle where "in" turns into "out": rays with b < 3√3 M fall in, b > 3√3 M escape. In the gravastar picture (interior de Sitter, thin shell near r = 2M, Schwarzschild outside) the photon sphere sits outside the shell at 1.5 × its radius (1.4985 for a shell at 2.002 M), and the de Sitter interior's own horizon radius 1/H (2.003 M, from H² = 2M/a³) meets the shell. That the interior de Sitter space of a gravastar is our universe is the author's reading, `INTERPRETATION`; the photon sphere has no π route yet (listed in `gaps()`).

---

## Gamma function: the n-ball (added 2026-11-27)

Gamma appears in this engine (see the code for where). It is also the bookkeeping of a hypersphere: the Gaussian integral of e^(−|x|²) over n dimensions is (√π)^n = (S/2)·Γ(n/2), so the unit ball has volume V(n) = π^(n/2)/Γ(n/2 + 1) and the unit sphere area S(n) = 2π^(n/2)/Γ(n/2) = n·V(n) for every real n. At n = 2 these are π and 2π, the circle. V peaks at n = 5.2569464 and S at n = 7.2569464 (`bell_curve.nball_peak`, which is the `n* ≈ 5.257` of the Ainulindale texts; its identification with the BAO freeze point is THEORETICAL, not computed). Machinery: `ValaQuenta/engines/statistics_and_signal/bell_curve/maths.py` (`nball_volume`, `nsphere_area`, `nball_peak`); pictures: `gallery/hypergon_constructibility/canvas2d_nball.html` (the curves, the poles of Γ at 0, −1, −2, …) and `canvas2d_frame3d.html` (the curve in the frame n, V, S).


---

## Update 2026-11-28 (version 0.2): the weak mappings fixed, the gaps explained, the gasket and the Smith chart computed

**Cody's frame:** describe each thing as a circle; show how to get from outside into fixed-point space (TO); show how to get out of it (FROM); only then look for a π route. Two kinds of π: emergent and constructed.

**What was wrong in 0.1 (recorded, not deleted).** 14 FROM results were the literal `"ok": True, "residual": 0.0` plus a sentence: code that cannot give a wrong answer. Four viewports (`hopf`, `berry_keating`, `add_scale_sign`, `native_units`) pointed at the generic `cos_zero`, and `kite_spectrum` and `field_axis` at the one sedenion route; `sphere` and `hypersphere` shared the least accurate route in the engine. The photon-sphere "drift" test integrated from u = 1/3, an equilibrium of u″ + u = 3u², so it was zero for any end angle.

**Rules now enforced (tests).** (1) A FROM that has not been computed says `"ok": None, "checked": False` and its fibre text begins `STATED, not computed`; `gaps()["from_stated_not_computed"]` lists them (2 remain after the Clean House pass of 2026-11-29, `berry_keating` and `photon_sphere`; the other seven are now computed: the cardioid's two preimages, the ring's eigenspace, the polygon / Gauss–Wantzel agreement, the winding homotopy, the field-axis Jacobian rank 14, the native-units round trip). (2) Every rewritten TO has a **negative control** that must fail. (3) Fibres are **measured** (a rank of a Jacobian, a count) not asserted. (4) Every viewport carries `pi_why`: why that route belongs to that circle. (5) A constructed route is labelled `constructed` (`pi_kind` in `entry`).

### The five rings with no π route in 0.1
- **photon_sphere → `schwarzschild_sweep_limit`.** TO (independent of the closed forms): the critical impact parameter is *measured* by bisection on capture/escape of rays u″ + u = 3u² from infinity (5.196152423 against 3√3 = 5.196152423), the circle's radius as the turning radius just above it (3.001 M), the instability against the linearisation δ″ = δ at φ = 0.5, 1, 2 (ratio to cosh φ within 1e-7; no turn of 2π is used). Control: a circular orbit started at 4M does not stay on a circle. The ray equation is symmetric in φ, so *captured* and *escaped* swap under time reversal (a black hole's capture is a white hole's emergence) and b_c is the same in both readings. **CLAIMS HC-1, HC-2, HC-4 (Cody, 2026-11-28; UNTESTED; register and refutation conditions in `FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md`):** we are inside the white-hole side; the exit is a sphere into the far future when the black hole evaporates; the photon sphere that rays stream onto without end becomes the gravastar's photon sphere; the event horizon is a shape of time. FROM stays STATED.
- **inversion → `residue_inversion`.** The inversion z → 1/z̄ *is* the definition of inside and outside: every point swaps (fraction 1.0), the circle is the fixed set, circles map to circles; control z → 1/z fixes no circle (residual 2). FROM measured: the inversions are the circles of the plane, the Jacobian rank in (centre, radius) is 3. The π route is the winding of the inversion image of a square (π inside, 0 outside).
- **bao_ring → no route, but now measured.** The ring is the sound horizon: with CAMB 2.0.5 at Planck 2018 parameters, r_drag = 147.059 Mpc (background integral; Planck quotes 147.049) and the peak of r²ξ from the Hankel transform of the linear P(k) at 150.5 Mpc, a ratio of 1.0236 (the percent-level shift is measured, not asserted). Δk·r_s = 2π is the Fourier property of a spherical shell (kernel sin kr): circular, so no route (`NON_ROUTES`). FROM (an Alcock–Paczyński stretch makes it an ellipse) is a constructed model and says so. This is not the retracted `bao_mass_gap` (ACA-001).
- **retraction → none.** z → z/|z| is the TO operator itself (fixes |z| = 1, idempotent, undefined at the origin whose blow-up is the circle of directions); it is the pathway, not a viewport. Whether it is "the point cavitating into a circle, still empty inside" stays INTERPRETATION.
- **apollonian → none, computed reason.** See below.

### The Apollonian gasket (rebuilt)
Independent constructions meet: the next circle **by geometry** (reflection in the circle through three tangency points, or the mirror when those are collinear) against Boyd's linear form d′ = 2(a+b+c) − d, along a 12-step chain (relative residual 3e-11) and for the central-gap circle (bend 15); tangency of every generated circle (6e-13); the Descartes quadratic on every quadruple (1e-11); every bend an integer; each circle as a vector of **Minkowski space R³˙¹** (Pedoe; Lagarias–Mallows–Wilks): norm +1 and −1 for every tangent pair (9e-11), which is why the Apollonian group is a group of Lorentz transformations and the gasket lies on the de Sitter hyperboloid. **Cited checks:** the chalkboard result (bends −1, 2, 2 give bend 3, centre −2i/3; image on americanscientist.org, article not read) reproduced exactly; and the caption "5629 circles, smallest r = 1/1499" (@physmagic image) reproduced exactly: **5628 inner circles + the outer = 5629** for bend ≤ 1499, by the rule d′ = 2(a+b+c) − d (my first count of 1436 was a bug: replacing the outer circle of a quadruple gives the circle in the central gap, bend 15, and I had skipped it; the area plateau at 0.943 exposed it). Negative control: three circles not mutually tangent fail the tangency test. FROM measured: the gasket is the orbit of the first four circles under the four reflections (4 moves at the first step, 3 after).
**Why no π route:** the gasket fills the disc up to a set of zero area, so Σ rᵢ² = R² (1 − Σ rᵢ²: 0.0102, 0.00385, 0.00148 at bend ≤ 500, 2000, 8000; the decay exponent 2 − D measured 0.6975, D ≈ 1.302 against the 1.3057 I recall from the literature, unverified) and π cancels. Any π would come from the area of a disc, which is the quantity being measured.
**The gasket and the Smith chart (`gasket_smith_chart`).** Unwrapping the gasket at its NOW point leads directly to the Smith chart: the two Möbius maps compose to the single map **Γ(z) = 1/(1 + 2z)** (checked to 1e-12). The two circles of bend 2 touch at the origin (NOW). w = 1/z sends them to the lines Re w = ∓1 and the outer circle to |w| = 1: the gasket becomes an Apollonian **strip**, a chain of unit circles at centres 2ik, whose bends mapped back are 4k² − 1 = −1, 3, 15, 35, 63, 99 … (residual 5e-12). The Smith map Γ = w/(w + 2) sends the strip to the region between |Γ| = 1 (r = 0) and |Γ − 2/3| = 1/3 (r = 2), two circles tangent at Γ = 1: the chain circles are tangent to both (2e-14) and neighbouring tangencies lie on the r = 1 circle at reactance x = ±1, ±3, ±5 … (1e-16). The pencils at NOW (circles tangent to the two, and circles through the origin orthogonal to them) are the constant-r and constant-x families (orthogonality residual 9e-16). The tangency point is a null vector of R³˙¹, which is where the future/past reading of the gasket (Cody's annotated image) meets the light cone; that reading is the CLAIM HC-10 (UNTESTED).

### The weak mappings
| viewport | was | now | why |
|---|---|---|---|
| hopf | cos_zero | `hopf_fibre_period` | the fibre's own flow; control: rotating only z₁ moves the image; FROM measured: fibre dimension 3 − rank = 1 |
| berry_keating | cos_zero | `zero_density` (MEASURED) | the semiclassical count of xp is phase-space area / 2πħ, the same count read from the zeros |
| add_scale_sign | cos_zero | `sign_half_turn` | Sign is the half-turn |
| native_units | cos_zero | `heegner_163` | π in the native decade unit: ln(640320³ + 744)/√163 |
| kite_spectrum | sedenion_exp_period | `zero_divisor_circle` | the kite's lines are zero-divisor circles |
| field_axis | sedenion_exp_period | `field_axis_period` | a random point of S¹⁴ as the axis |
| sphere | ball3_lattice | `ball_slices_sphere` | slices; FROM measured: one great circle through two non-antipodal points (rank 2), a family through antipodal ones (rank 1), Gr(2,3) of dimension 2 |
| hypersphere | ball3_lattice | `ball_slices_even` | the volume curve by slices; FROM measured: Gr(2, N) has dimension 2(N−2) = 4, 12, 28 for N = 4, 8, 16 |

`entry()` now returns `pi_why`, `pi_kind`, `pi_measured`. Tests: 35 (the page said 10; the file held 19 before this pass).

### Gallery
`gallery/circle_atlas/` (index and five pages, raw Canvas 2D, no libraries, no network; `serve_gallery.sh`, port 8799; 54-value self-check against the Python engine): the map of all 25 viewports with a guided tour (TO, FROM computed or stated, negative controls, π route), the count of choices out of a circle (great circles through two points, the family through an antipodal pair, Gr(2, N) of dimension 2(N − 2)), the Hopf fibres rotating with dots running along them, inversion as the definition of inside and outside (draggable point, the r → 1/r morph, the winding that is π inside and 0 outside), and the photon-sphere ray, the cosh φ instability and the BAO ring. Animated wherever the motion shows the way in or out. The gravastar and boundary-crossing work belongs to the Witch's Hat paper (galactic-cavity portion), not to this gallery. Also:

The gasket, the strip and the Smith chart are animated on `gallery/pi_derivations/canvas2d_unwrapping.html` (two Möbius maps, stage slider, the Smith grid over the gasket's images); the ray sweeps and the photon sphere on `canvas2d_sweeps.html`. See `wiki/pi_derivations.md` for the whole gallery.
