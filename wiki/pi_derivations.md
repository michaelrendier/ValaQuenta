# Engine: Pi Derivations (the Pi Derivation Toolset)

<!-- engine-facts:begin -->
**Version:** 0.2 · **Confidence floor:** ESTABLISHED · **Equations:** 5 · **Paper:** [section 13 of the engineering paper (engine 10)](../paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md) · **Gallery:** [7 interactive pages](https://michaelrendier.github.io/ValaQuenta/gallery/pi_derivations/index.html) · **Toolbox:** [every equation with its parameters](toolbox/48_pi_derivations.md) · `:CALCULATED` from the registry, the paper and the galleries by `tools/doc_facts.py`
<!-- engine-facts:end -->

**Module:** `engines/foundations/pi_derivations/` (`maths.py`, `tools.py`, `manifest.json`)
**Class:** `PiDerivationsModule`
**Notebook:** [notebooks/engines/23_pi_derivations.ipynb](../notebooks/engines/23_pi_derivations.ipynb) · **Proof locale:** `engine/proof_locale/pi_derivations.json` · **Ainulindale:** `wiki/138_the_pi_derivation_toolset.md`
**Tests:** `tests/test_pi_derivations.py` (19)
Kept beside the 0_RB toolset (`engines/operators/h_rb_hat`).

## API

`ROUTES`
: dict id → {fn, name, circle_in, tier, needs}; 28 routes.

`derive(name, **kw)`
: :param name: key of `ROUTES`. :returns: dict id, name, value, error (against `math.pi`, comparison only), circle_in, needs, tier.

`all_routes()`
: every route with default parameters.

`circle_audit()`
: routes grouped by `circle_in`.

`emergent_pi()`
: `cos_zero` with its disclosure of inputs.

`verify()`
: every route within tolerance; `u1_normalisation` returns no value.

Route functions: `cos_zero`, `oscillator_period`, `archimedes`, `gregory_leibniz`, `machin`, `madhava`, `wallis`, `viete`, `basel`, `euler_product`, `coprime_probability`, `gaussian_integral`, `gamma_half`, `stirling_ratio`, `gauss_legendre`, `ramanujan_1_over_pi`, `chudnovsky`, `bbp_digit_sum`, `grid_circle_area`, `residue_square`, `cardioid_area`, `smith_arc_length`, `jacobi_conjugate_point`, `sedenion_exp_period`, `ring_eigenvalue`, `u1_normalisation`.

## `circle_in`
`none` (series, products, exp integrals) · `orbit` (a flow that closes) · `constructed` (circle or polygon drawn first) · `dual` (U(1) or its dual, the integers) · `path` (a closed curve that is not a circle) · `library` (Γ) · `identity` (holds for any π).

## Measured (executed in notebook 23)
All 25 value routes within tolerance (errors 0 … 9.5e-4 for the coprime probability, which converges slowly). **Emergent π** `cos_zero` 8.9e-16. Orbit: `oscillator_period` 3.2e-13, `jacobi_conjugate_point` 8.0e-6 (first conjugate point of the Lagrangian at T = π). Path: `residue_square` 3.3e-9 (∮dz/z round a square), `smith_arc_length`. `sedenion_exp_period` 1.8e-14 (exp(θ·e₁₅) by the project's own Cayley–Dickson product). `chudnovsky` 60 digits exact. **`u1_normalisation`: (2/π)·π = 2 holds for any π; the route returns no value and is classed `identity`.**
Rule: the route bodies never read `math.pi` (a test greps the source).

## Added 2026-11-16 (second pass): 28 routes
`ball3_lattice(n)`
: π = 3V₃/4 from counting cells of an n³ grid inside the unit 3-ball (n = 300: error 1.3e-4; `circle_in` constructed).

`heegner_163(digits)`, `heegner_error(digits)`
: π = ln(640320³ + 744)/√163, from the j-invariant of Z[(1+√−163)/2] (an integer). Error 2.2e-31 at 60 digits (the true error of the formula, from e^{π√163} = 640320³ + 744 − 7.5e-13).

`series_speed(d, terms)`
: digits gained per term by Chudnovsky (d = 163) and Ramanujan's 1103 series (d = 58), against π√d/ln 10 (the decade coordinate of e^{π√d}). Measured: 14.197 vs 17.419 − log₁₀ 1728 = 14.182; 7.998 vs 10.391 − log₁₀ 256 = 7.983. The series are exact identities (proved by the Borweins and Chudnovskys); the speed is the decade coordinate minus a fixed integer's decade count; the 0.015 residual is the slow correction from the factorial ratio, not analysed.

---

## Gamma function: the n-ball (added 2026-11-27)

Gamma appears in this engine (see the code for where). It is also the bookkeeping of a hypersphere: the Gaussian integral of e^(−|x|²) over n dimensions is (√π)^n = (S/2)·Γ(n/2), so the unit ball has volume V(n) = π^(n/2)/Γ(n/2 + 1) and the unit sphere area S(n) = 2π^(n/2)/Γ(n/2) = n·V(n) for every real n. At n = 2 these are π and 2π, the circle. V peaks at n = 5.2569464 and S at n = 7.2569464 (`bell_curve.nball_peak`, which is the `n* ≈ 5.257` of the Ainulindale texts; its identification with the BAO freeze point is THEORETICAL, not computed). Machinery: `ValaQuenta/engines/statistics_and_signal/bell_curve/maths.py` (`nball_volume`, `nsphere_area`, `nball_peak`); pictures: `gallery/hypergon_constructibility/canvas2d_nball.html` (the curves, the poles of Γ at 0, −1, −2, …) and `canvas2d_frame3d.html` (the curve in the frame n, V, S).


---

## Update 2026-11-28 (version 0.2): two kinds of π, ten routes added, nothing hard-coded

**Cody's rule (2026-11-28):** there are two kinds of π. **Emergent** π arrives with no circle drawn (as a period, a zero, an exponent, an integral). **Constructed** π is built from a circle, a polygon, a ball or squares. Both are kept; the constructed routes are labelled, not discarded. The engine now carries the label as a field.

`KIND`
: mechanical map from `circle_in` to kind: `none`, `orbit`, `path`, `dual` → **emergent**; `constructed` → **constructed**; `library`; `identity`. `derive(name)` returns `kind`, `face` and `measured` beside `circle_in`.

`kind_audit()`
: routes grouped by kind. Constructed: `archimedes`, `viete`, `grid_circle_area`, `cardioid_area`, `ring_eigenvalue`, `ball3_lattice`, `gauss_circle_divisors`, `jacobi_four_squares`, `ball_slices`, `ball_slices_sphere`, `ball_slices_even`.

`FACE`
: the sorting of `PiFromAbove` §5 (F Fermat, R Riemann, N Noether, combinations), recorded as the paper states it (an interpretation, not computed). Only the routes the paper names carry a face; the rest are `None`.

`NON_ROUTES`
: routes that were considered and cannot exist, with the reason (failures stay recorded): `euclidean_horizon_period` (the period 8πM is fixed by the Hawking temperature, which contains π; the smoothness condition has 2π as its input), `apollonian_area` (Σ rᵢ² = R², π cancels; see `circle_atlas.apollonian_area_identity`), `bao_ring` (Δk·r_s = 2π is the Fourier property of a spherical shell, circular), `retraction` (z → z/|z| is the TO operator, not a viewport).

### New routes (15; 43 in all). Errors against `math.pi`, comparison only

| route | kind | what it computes | error |
|---|---|---|---|
| `stefan_boltzmann` | emergent | π = (15 ∫x³/(eˣ−1) dx)^¼ (Γ(4)ζ(4); `PiFromAbove` §5, all three faces) | 0 |
| `zeta_even_bernoulli` | emergent (dual) | exact B₂ₙ (fractions) against the direct sum Σk⁻²ⁿ, n = 10: two independent computations meet | 4.4e-16 |
| `gauss_circle_divisors` | **constructed** | lattice points of the disc by the Jacobi divisor sum (the Leibniz series in another guise) | 3.2e-5 |
| `jacobi_four_squares` | **constructed** | lattice points of the 4-ball by r₄(n) = 8Σ d | 4.2e-7 |
| `zero_density` | emergent, **MEASURED** | the scale c of the Riemann–von Mangoldt count solved from the actual zeros (3,066 zeros, second half averaged); c/2. The shape of the law is assumed: this checks the data's scale, it does not derive π (Prime Directive #1) | 5.9e-7 |
| `zero_divisor_circle` | emergent | exp(θa), a = (e₁+e₁₀)/√2 a member of a zero-divisor pair (partner (e₄−e₁₅)/√2 found by `zero_divisor_circle_report`); a² = −1 although the algebra is not normed | 1.8e-14 |
| `straight_line_sweep` | emergent (orbit) | u″ + u = 0 sweeps π from infinity to infinity (the baseline under the 4M/b deflection) | 2.2e-12 |
| `schwarzschild_sweep_limit` | emergent (path) | the sweep of u″ + u = 3u² as b → ∞ by Richardson extrapolation (each level removes one power of M/b; nothing is fitted) | 7.0e-10 |
| `ball_slices` | **constructed** | Vₙ = ∫Vₙ₋₁(1−t²)^((n−1)/2) dt from V₀ = 1; V₂ = π. Internal checks: V₄ = V₂²/2, V₆ = V₂³/6 | 1.2e-14 |
| `ball_slices_sphere` | **constructed** | V₃ = 4π/3 from slices | 2.4e-14 |
| `ball_slices_even` | **constructed** | V₁₀ = π⁵/5!, π = (5! V₁₀)^(1/5) | 3.5e-14 |
| `residue_inversion` | emergent (path) | Im∮dz/z / 2 over the inversion image of a square: π inside the loop, 0 outside (`enclosure_residue`) | 3.3e-9 |
| `hopf_fibre_period` | emergent (orbit) | first return of the U(1) fibre flow through a point of S³ | 6.6e-13 |
| `sign_half_turn` | emergent | the Sign operation of ADD:SCALE:SIGN: first return of Σ(iθ)ᵏ/k! to −1 | 0 |
| `field_axis_period` | emergent | exp(θu) for a random unit imaginary u of the sedenion (a point of S¹⁴); every seed gives the same value | 1.8e-14 |

`ball_volumes(nmax)` returns the whole curve V₀…Vₙₘₐₓ built by slicing; it rises to n = 5 and falls (balls of different sizes, one per dimension), and V₁₂ equals π⁶/6! to the printed residual.

### What the once-over found in the engine
- **No route read `math.pi`** (the source grep stands). A stronger test now makes `math.pi` and `numpy.pi` *wrong* (3.0) and checks that every route's value does not move.
- **The (2/π)·π = 2 route** stays `identity`; `constants.derive_pi` was corrected (ACA-003, see `INFRACTIONS.md`).
- **`zero_density`** is the only route whose result is solved from data; it is flagged `measured` and its docstring says why it is not a derivation.
- **Two routes are the same series as an older one** and say so: `gauss_circle_divisors` is Gregory–Leibniz, `straight_line_sweep` is `oscillator_period` with the physical reading of the angle.
- **Tests:** 19 for 43 routes (was 8 for 28): one tolerance each, plus the kind rule, the face table, the perturbation test, the `NON_ROUTES` reasons, and the internal checks above.

### Gallery (2026-11-28)
`gallery/pi_derivations/` (index and seven pages, raw Canvas 2D, no libraries, no network; serve with `gallery/pi_derivations/serve_gallery.sh`, port 8798): the map of all 43 routes by kind, series and products animated, constructed routes (polygons, lattice points, balls from slices), emergent orbits (oscillator, Hopf fibre, zero-divisor circle, Sign), ray sweeps past a mass, integrals and the zero count, and the gasket unwrapped into the Smith chart. Each page carries an About panel, a favicon, cited sources, and a self-check: **98 of 98 JavaScript values equal the Python engine's** (data baked by `build_data.py`, pages by `build_pages.py`). Routes that are only a number (Heegner, Chudnovsky, Ramanujan, BBP) are on the map page only. The contact bar shows the author's address only when `PD_CONTACT_EMAIL` is set at build time; it is not stored in the generator.
