#!/usr/bin/env python3
"""make_clay_papers.py -- writes one paper per Clay problem, generated from the code of ValaQuenta/engines/riemann_and_primes/clay_millennium, next to that problem's code flow chart
(paper/clay/<problem>/PAPER.md and <problem>_flow.svg/.png). Numbers come from fresh runs; listings are extracted from the source and executed cold
(cs-paper-code-conventions, Convention B) and sessions are shown as transcripts (Convention D).

    python3 paper/clay/make_clay_papers.py            # write every paper
    python3 paper/clay/make_clay_papers.py --check    # fail if a paper is out of sync with the code
"""
import ast
import contextlib
import inspect
import io
import os
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM  # noqa: E402

GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
_listing = [0]


def source_of(fn):
    """Function source with its docstring removed (statements verbatim)."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(fn)))
    f = tree.body[0]
    f.returns = None
    f.decorator_list = []
    for arg in f.args.args + f.args.kwonlyargs:
        arg.annotation = None
    if f.body and isinstance(f.body[0], ast.Expr) and isinstance(getattr(f.body[0], "value", None), ast.Constant) and isinstance(f.body[0].value.value, str):
        f.body = f.body[1:] or [ast.Pass()]
    return ast.unparse(tree)


def run_cold(code):
    """Execute code in an empty namespace; return its printed output."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<listing>", "exec"), {"__name__": "__listing__"})
    return buf.getvalue()


def listing(caption, path, fns, header, demo):
    """B: extracted unit + the constants it needs, executed cold, with the transcript of ``demo``."""
    _listing[0] += 1
    unit = header.strip() + "\n\n" + "\n\n".join(source_of(f) for f in fns)
    out = run_cold(unit + "\n\n" + demo)
    return (f"**Listing {_listing[0]} — {caption}** (`{path}`; extracted, {unit.count(chr(10)) + 1} lines, executed cold)\n\n```python\n{unit}\n\n{demo}\n```\n\n```\n{out.rstrip()}\n```\n")


def transcript(title, code):
    out = run_cold(code)
    return f"**{title}**\n\n```\n" + "\n".join(f">>> {l}" if l.strip() and not l.startswith(" ") else l for l in code.strip().splitlines()) + f"\n{out.rstrip()}\n```\n"


def riemann():
    """The Riemann paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# The Riemann Hypothesis in ValaQuenta: what the code computes and where it stops\n")
    a("**Draft 1 (2026-11-29).** One of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (the `rh_*` functions and `riemann_hypothesis`); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); gallery: `gallery/clay_millennium/` (the Riemann box); code flow chart: `riemann_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository and from the author's `RiemannHypothesisProof` paper and code. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS` (this project's construction), `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine holds the Riemann Hypothesis as a record with a label on each step of the argument and seven computed blocks taken from the author's `RiemannHypothesisProof`: π as the factor that centres the functional equation, the Hardy phase at the zeros, the Gram points, the flow of ξ′/ξ, the zero circles of the Heartbeat, the Cayley chart that puts the critical line on a circle, and an executable ledger of 14 identities. The step that would give the hypothesis, a self-adjoint operator whose spectrum is the zeros, is `OPEN` and nothing in the engine supplies it. The engine's earlier \"two independent proofs\" are retracted and kept (ACA-012). Five pictures in the gallery are computed from the same functions.\n")
    a("## 1. The problem\n")
    a("The Riemann zeta function ζ(s) = Σ n^(−s) (Re s > 1) continues analytically to the plane except s = 1; its non-trivial zeros lie in the strip 0 < Re s < 1; the hypothesis is that all have Re s = ½ (Clay Mathematics Institute, Millennium Prize Problem). The completed function ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) satisfies ξ(s) = ξ(1−s) (`ESTABLISHED`, Riemann 1859).\n")
    a("## 2. The record\n")
    a(transcript("the steps of the argument and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.RH_STEPS:\n    print(k, '|', label)"))
    a("Step 3 is definitional: the amplitude Lagrangian L = e^(−σE) + e^(−(1−σ)E) is symmetric by construction, so its minimum at σ = ½ is the AM–GM equality case. Step 4, a self-adjoint operator whose spectrum is the imaginary parts of the zeros with a boundary condition that selects them (the Berry–Keating / Hilbert–Pólya step), is `OPEN`; so is its geometric form, the identification of ζ with the l = 1, m = 0 harmonic under J_N. The pathways of the RHP plan that are not built are listed in `RH_NOT_BUILT`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 π centres the functional equation `ESTABLISHED:CALCULATED`\n")
    a(transcript("Ξ(s) = π^(−s/2)Γ(s/2)ζ(s) against Γ(s/2)ζ(s), at 30 digits", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.rh_pi_factor_symmetry()\nfor x in r['rows']:\n    print(x['s'], '%.2e' % x['with_pi'], '%.2e' % x['without_pi'])\nprint(r['pi_centres_the_symmetry'])"))
    a("With the factor the symmetry holds to 1e-32; without it the residual is 1e-5 to 1.5. The coordinate θ = πσ then maps the strip to the polar range of a sphere with the critical line on the equator; that map is an exact change of variable and holds for any function symmetric about ½.\n")
    a("### 3.2 The Hardy phase and the Gram points `ESTABLISHED:CALCULATED`\n")
    a(transcript("the phase offset at the zeros, and the first failures of Gram's law", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nz = CM.rh_zero_phase(30)\nprint(round(z['rows'][0]['offset'], 6), round(z['mean_offset'], 4), round(z['sd_offset'], 3), round(z['spacing_over_rvm_mean'], 4))\ng = CM.rh_gram_points(300.0)\nprint(g['n_points'], [(f['n'], round(f['g'], 4)) for f in g['failures']])"))
    a("θ(γₙ)/π − (n − 1) fluctuates about −½ (the midpoint convention of S(T) at a jump), not about 0; the earlier statement \"θ(tₙ) ≈ nπ\" is not what this gives. The number of Gram points up to t = 300 equals ⌊θ(300)/π⌋ + 1 = 137 (an independent count) and Gram's law fails first at n = 126, t = 282.4547.\n")
    a("### 3.3 The zero circles and the Cayley chart `ESTABLISHED:CALCULATED`\n")
    a(listing("the critical line as the unit circle, and the zeros it needs", "engines/riemann_and_primes/clay_millennium/maths.py: _zeros, rh_cayley_equator", [CM._zeros, CM.rh_cayley_equator], "import math\n\n_ZERO_CACHE = []", "r = rh_cayley_equator(10)\nprint('%.1e' % r['max_abs_w_minus_1_on_zeros'], round(r['abs_w_sigma_0p4'], 6), round(r['abs_w_sigma_0p6'], 6))"))
    a("With w = (s − 1)/s the critical line is |w| = 1; the identity holds at the zeros to 1e-16 and fails at σ = 0.4 and 0.6, as it must. It is a coordinate identity, not a property of the zeros. The sum of 1/ρ over the zeros agrees with the Hadamard constant 1 + γ_E/2 − ½ ln 4π = 0.0230957 to 2e-5 (60 zeros plus the density tail), the first zero holding 21.6%.\n")
    a("### 3.4 The flow of ξ′/ξ and the ledger `OURS:CALCULATED`\n")
    a(transcript("parity and sign of the flow on a 600-point grid, and the RHP ledger", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nf = CM.rh_flow_sign()\nprint(f['grid_points'], f['violations'], '%.1e' % f['parity_residual'], round(f['min_u_over_sigma_minus_half'], 4))\nl = CM.rh_ledger()\nprint(l['status'], l['passed'], 'of', l['total'])"))
    a("L = ξ′/ξ has L(1 − s̄) = −conj L(s), so u = Re L is odd and v = Im(−L) even under σ → 1 − σ (residual 2e-14), and u (σ − ½) > 0 at every one of the 600 grid points (minimum 0.046). The sign condition is equivalent to the hypothesis; on a finite grid it is a picture of that equivalence. The ledger of `RiemannHypothesisProof/rhp/ledger.py` runs from the engine when that repository is present and reports 14 of 14.\n")
    a("## 4. What was retracted (ACA-012)\n")
    a("The earlier engine returned status \"OPEN — two independent proofs\". Proof I (Stone's theorem) took the γₙ from tables of zeros already written ½ + iγₙ, and its operator-identity check compared |ζ(½ + iγ)| with |ζ(½ − iγ)|, which are equal for every Dirichlet series with real coefficients; `gamma_all_real` tests the float type and is true for [1.0, 2.0, 3.0]. Proof II (a Frey curve is impossible) has no computation. The \"Noether balance forces σ = ½\" is p^(1−2σ) = 1 at σ = ½ for any base, by the symmetrisation. The functions are kept with a `retracted` key, the old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a(transcript("the check of Proof I holds for a series that is not zeta", "import cmath, math\ncoef = [(-1) ** n * math.cos(n) for n in range(1, 40)]\nf = lambda s: sum(c * cmath.exp(-s * math.log(n)) for n, c in enumerate(coef, start=1))\nfor t in (3.0, 14.1347, 21.022):\n    print(t, '%.1e' % abs(abs(f(complex(0.5, t))) - abs(f(complex(0.5, -t)))))"))
    a("## 5. Pictures\n")
    a("`gallery/clay_millennium/` (the Riemann box states the problem, then five pages; raw Canvas 2D, no libraries; every page recomputes its numbers in the browser and compares 20 values with the Python engine on load): the zeta spiral drawn as a chain of epicycles (the approximate functional equation); a rotatable landscape of log |ζ(σ + it)| in which the zeros are pits on σ = ½; the prime staircase rebuilt zero by zero by the explicit formula; the Hardy trace Z(t) with its zeros and Gram points and the zero count N(T); and the spacings of the zeros against the GUE surmise (mean 0.9953, variance 0.134 for the first 299 spacings; GUE surmise 0.178, Poisson 1).\n")
    a("## 6. Code flow\n")
    a("![code flow chart of the Riemann functions](riemann_flow.svg)\n\nThe chart is derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Riemann part, arrows are calls found in the code, the right-hand lane is the other engine they call.\n")
    a("## 7. What is open\n")
    a("Step 4 (the operator); the geometric form 4′; the pathways P1–P5 of the RHP plan (linear-recurrence rank, the second coordinate, the de Bruijn–Newman flow, violation detectors, the standing-wave module), the Zipper, the limaçon fit and the orthogonality test, none of which is built; and the exact UNS form of ζ(s).\n")
    a("## Appendix A — ContextPlease\n")
    a("ContextPlease is the author's archive of working context for the assistant. This paper used: `~/.clauderc_canonical_maths`; the RHP paper `RiemannHypothesisProof/paper/PAPER.md` (sections 3, 6, 7, 9, 11, 13) and primer `PRIMER_2026-11-12_ENGINE_PAUSE_ALL_FINDINGS.md`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-012).\n")
    return "\n".join(P)


def yangmills():
    """The Yang-Mills paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# Yang–Mills in ValaQuenta: gauge theory computed, and where the mass gap stays open\n")
    a("**Draft 1 (2026-11-29).** Second of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`yang_mills_mass_gap` and the `ym_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `yangmills_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run (Monte Carlo runs are seeded); `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine's Yang–Mills record gives the Clay statement, a label on each of five steps, and five computations of gauge theory with checks that do not share their answer: the BPST instanton (the field strength computed from the potential equals the closed form, the field is self-dual, the action is 8π²/g² and the topological charge is 1), the one-loop running of the coupling with its invariant scale Λ, the 2D U(1) Wilson loops against the exact Bessel-ratio area law, an SU(2) lattice Monte Carlo checked against the exact 2D plaquette I₂/I₁ and run in 4D, and the leading strong-coupling string tension. Existence of the continuum quantum theory on R⁴ and the mass gap are `OPEN` and nothing here constructs them. The earlier derivation of a gap from G_p(1) = p⁻¹ > 0 is retracted and kept (ACA-013).\n")
    a("## 1. The problem\n")
    a("For any compact simple gauge group G, a non-trivial quantum Yang–Mills theory exists on R⁴ and has a mass gap Δ > 0 (Jaffe and Witten, Clay Mathematics Institute, Millennium Prize Problem). The classical theory has the action S = ¼ ∫ F^a_{μν} F^a_{μν}, F = ∂A − ∂A + [A, A].\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.YM_STEPS:\n    print(k, '|', label)"))
    a("## 3. What the code computes\n")
    a("### 3.1 The BPST instanton `ESTABLISHED:CALCULATED`\n")
    a(transcript("the instanton of size 1.3: three checks", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ym_instanton(1.3)\nprint('%.1e %.1e' % (r['field_strength_residual'], r['self_duality_residual']))\nprint(round(r['action'], 6), round(r['eight_pi_squared'], 6), round(r['charge'], 12))"))
    a("In regular gauge A^a_μ = 2 η^a_{μν} x_ν/(x² + ρ²). The field strength computed from this potential by central differences (F = ∂A − ∂A + ε A A) equals the closed form −4 η^a_{μν} ρ²/(x² + ρ²)² to 1e-10, the dual F̃ = ½ ε F equals F, and the radial integral of ¼ F² over R⁴ is 8π², the charge 1.\n")
    a("### 3.2 The running coupling `ESTABLISHED:CALCULATED`\n")
    a(transcript("one loop, SU(2) and SU(3)", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor N in (2, 3):\n    r = CM.ym_running_coupling(N)\n    print(N, round(r['b0'], 6), [round(g, 4) for m, g in r['flow']], '%.0e' % r['lambda_invariance_residual'])"))
    a("The coupling falls with the scale (asymptotic freedom), and the single scale Λ = μ exp(−1/(2 b₀ g²(μ))) does not change along the flow: a dimensionless coupling generates the only mass scale of the pure theory.\n")
    a("### 3.3 Area law, exactly and by Monte Carlo `ESTABLISHED:CALCULATED`\n")
    a(listing("the exact 2D plaquette of U(1) and the string tension", "engines/riemann_and_primes/clay_millennium/maths.py: _bessel_ratio", [CM._bessel_ratio], "import math\nfrom scipy.special import iv", "r = _bessel_ratio(1.5)\nprint(round(r, 7), round(-math.log(r), 7), round(r ** 4, 5))"))
    a(transcript("2D U(1), β = 1.5: exact against Monte Carlo", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nu = CM.ym_u1_2d(1.5, L=8, sweeps=900, therm=200)\nfor k in ((1, 1), (1, 2), (2, 2), (2, 3)):\n    v = u['loops'][k]\n    print(k, round(v['exact'], 4), round(v['measured'], 4), round(v['error'], 4))"))
    a("In two dimensions the plaquettes are independent, so ⟨W(R, T)⟩ = (I₁/I₀)^(RT) exactly: an area law with string tension −ln(I₁/I₀) = 0.5173 at β = 1.5. The Monte Carlo is an independent computation of the same loops. The first version of this Monte Carlo read 0.504 for the plaquette against the exact 0.596: the proposal had been applied to every link while the local action was evaluated, so neighbouring links of the other parity changed in the same plaquette. It was caught only because an exact answer existed, and a specimen test reproduces the bug.\n")
    a("### 3.4 SU(2) on the lattice `ESTABLISHED:CALCULATED`\n")
    a(transcript("the exact 2D check (β = 1) and the 4D run (β = 1.5, 4⁴ sites)", "from scipy.special import iv\nfrom ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr2 = CM.ym_su2_lattice(1.0, L=8, sweeps=400, therm=80, d=2)\nprint(round(r2['plaquette'][0], 4), round(r2['plaquette'][1], 4), round(iv(2, 1.0) / iv(1, 1.0), 4))\nr4 = CM.ym_su2_lattice(1.5, L=4, sweeps=120, therm=30, d=4)\nprint(round(r4['plaquette'][0], 4), round(CM.ym_strong_coupling(1.5)['plaquette'], 4), {k: round(v[0], 4) for k, v in r4['loops'].items()})\nr1 = CM.ym_su2_lattice(1.0, L=4, sweeps=60, therm=20, d=4)\nprint(round(r1['plaquette'][0], 4), round(r1['plaquette'][1], 4), CM.ym_strong_coupling(1.0)['plaquette'])"))
    a("The links are unit quaternions updated by Metropolis in checkerboard blocks. In two dimensions the plaquette ⟨½ Tr U⟩ equals I₂(β)/I₁(β) exactly (from the Bessel recurrence I₁′ = I₂ + I₁/β) and the code agrees; in four dimensions the Wilson loops fall with area, the plaquette lies below the leading strong-coupling term β/4 (higher orders are not included), and at β = 1 it is 0.2447 ± 0.004 against 0.25. The Creutz ratio χ(2,2) estimates the string tension a²σ; at these lattice sizes it is a rough number and no continuum extrapolation is attempted.\n")
    a("## 4. What was retracted (ACA-013)\n")
    a("The earlier engine derived a mass gap from the coupling G_p(1) = p⁻¹ being positive for every prime: a ground state above zero, hence Δ > 0, with \"Δ = 0 requires G_p(1) = 0\" as the reason a massless vacuum cannot occur, and a line \"lattice QCD: mass gap confirmed numerically, ESTABLISHED\". The function returned the ten values p⁻¹ and their minimum (1/29); there is no operator, spectrum or eigenvalue, and the lattice line has no number or source in the engine. The function is kept as `yang_mills_mass_gap_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the Yang–Mills functions](yangmills_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Yang–Mills part and arrows are calls found in the code.\n")
    a("## 6. What is open\n")
    a("Existence of the continuum quantum theory on R⁴ (step 4) and the mass gap (step 5). Not built: a glueball mass from correlators of lattice operators, a continuum extrapolation of the string tension, SU(3), a Hamiltonian spectrum.\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-013).\n")
    return "\n".join(P)


def navierstokes():
    """The Navier-Stokes paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# Navier–Stokes in ValaQuenta: fluid computations, and where regularity stays open\n")
    a("**Draft 1 (2026-11-29).** Third of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`navier_stokes_existence` and the `ns_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `navierstokes_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine's Navier–Stokes record gives the Clay statement, a label on each of six steps, and fluid computations with checks that do not share their answer: the 2D Taylor–Green vortex as an exact solution, viscous Burgers by the exact Cole–Hopf (Bessel-series) solution against a spectral solver, a 3D pseudo-spectral Taylor–Green simulation with the energy identity dE/dt = −2νZ and a vanishing nonlinear energy transfer, a 2D decaying-turbulence run whose enstrophy never grows, and the scaling table (the energy is supercritical, L³ is critical). Three-dimensional global regularity or finite-time blow-up is `OPEN` and nothing here decides it. The earlier derivation of blow-up from \"Yang–Mills minus i\" is retracted and kept (ACA-014).\n")
    a("## 1. The problem\n")
    a("For smooth, divergence-free initial data on R³ with suitable decay, does u_t + (u·∇)u + ∇p = νΔu, ∇·u = 0 have a smooth solution for all time, or can a singularity form in finite time? (Fefferman, Clay Mathematics Institute, Millennium Prize Problem.)\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.NS_STEPS:\n    print(k, '|', label)"))
    a("Leray's weak solutions, the Caffarelli–Kohn–Nirenberg partial regularity and Tao's averaged blow-up are theorems of the literature that the engine cites and does not recompute. Step 5 is `OPEN`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 An exact solution `ESTABLISHED:CALCULATED`\n")
    a(transcript("the 2D Taylor–Green vortex (ν = 0.1)", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ns_taylor_green_2d(0.1, 0.7)\nprint('%.1e %.1e' % (r['residual'], r['divergence']), round(r['energy_decay_rate_measured'], 9), r['energy_decay_rate_exact'])"))
    a("u = (cos x sin y, −sin x cos y) e^(−2νt) with p = −¼(cos 2x + cos 2y) e^(−4νt) solves the 2D equations; the residual of u_t + (u·∇)u + ∇p − νΔu, from central differences of the closed form, is 5e-9, and the kinetic energy decays at the rate 4ν.\n")
    a("### 3.2 Burgers: the picture of a shock, and viscosity `ESTABLISHED:CALCULATED`\n")
    a(listing("the exact viscous Burgers solution from u(x, 0) = −sin x (the Hopf–Cole integral)", "engines/riemann_and_primes/clay_millennium/maths.py: ns_burgers_exact", [CM.ns_burgers_exact], "import numpy as np", "x = np.array([0.5, 1.0, 2.0])\nprint(np.round(ns_burgers_exact(x, 0.0, 0.05), 6), np.round(-np.sin(x), 6))\nprint(np.round(ns_burgers_exact(np.array([0.0, 3.0]), 1.5, 0.02), 5))"))
    a(transcript("the spectral solver against the exact solution, and the largest slope for three viscosities", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nb = CM.ns_burgers(0.05, N=256, T=1.5, dt=5e-4)\nprint('%.1e' % b['max_error_vs_exact'], b['inviscid_shock_time'])\nfor nu in (0.1, 0.05, 0.02):\n    s = CM.ns_burgers_slope(nu, tmax=3.0, nt=60)\n    print(nu, round(s['max_slope'], 3), round(s['time_of_max_slope'], 2))"))
    a("The exact solution is the Hopf–Cole integral u = ∫ (x − y)/t e^(−G/2ν) dy / ∫ e^(−G/2ν) dy with G = ∫₀^y u₀ + (x − y)²/(2t), computed with the exponent's minimum subtracted so nothing cancels. A second exact route, a Bessel series from the Cole–Hopf transform, agrees with it to 1e-10 at ν = 0.1 and 4e-9 at ν = 0.05 but loses about 2a/ln 10 digits near the shock (a = 1/(2ν)) and is useless at ν = 0.02; it is kept as `ns_burgers_series`. With u₀ = −sin x the inviscid solution forms a shock at t* = 1/max(−u₀′) = 1. The viscous solution is smooth for every ν > 0: its largest slope is finite, peaks after t*, and grows as the viscosity falls. This is the picture of what a finite-time singularity is and how viscosity bounds one in a model with no vortex stretching and no pressure.\n")
    a("### 3.3 Three dimensions: the Taylor–Green vortex `ESTABLISHED:CALCULATED`\n")
    a(transcript("a 16³ run: the energy identity, the nonlinear transfer and the divergence", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ns_tg3d(0.02, N=16, T=2.0, dt=0.02)\nprint(r['E'][0], round(r['E'][-1], 5))\nprint('%.1e %.1e %.1e' % (r['energy_identity_residual'], r['nonlinear_energy_transfer'], r['divergence']))\nprint(round(max(r['max_vorticity']), 3))"))
    a("The simulation is dealiased (2/3 rule) pseudo-spectral with RK4, in the rotational form u × ω projected onto divergence-free fields. The energy changes only through the viscosity: dE/dt = −2νZ with Z the enstrophy ½⟨|ω|²⟩ (checked against the simulated E and Z), and the nonlinear term transfers no net energy (6e-18). In the gallery runs (ν = 0.02, 0.01 on 32³ and 0.005 on 48³, t ≤ 10) the energy identity holds to 2e-4 to 3e-4 and the spectrum at the cut-off is at most 2e-5 of its peak at t = 10, so the runs are resolved; they are not turbulent (no scale separation, no inertial range). The largest vorticity grows as the viscosity falls (2.0, 4.4 and 10.4 for ν = 0.02, 0.01, 0.005) and the question whether it stays bounded as ν → 0 is not addressed by three viscosities.\n")
    a("### 3.4 Scaling `ESTABLISHED:CALCULATED`\n")
    a(transcript("the exponent of the L^p norm under u → λ u(λx, λ²t)", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ns_scaling()\nprint(r['L_p_exponents'], r['critical_L_p'], r['energy_exponent'], r['energy_is_supercritical'])"))
    a("‖u_λ‖_{L^p} = λ^(1 − 3/p) ‖u‖_{L^p}. The energy (p = 2) has exponent −1/2: it is supercritical, so a bound on the energy says less and less about smaller scales; L³ is critical. A bound on a critical or subcritical norm would give regularity; the controlled quantities are on the other side of the gap.\n")
    a("## 4. What was retracted (ACA-014)\n")
    a("The earlier engine derived blow-up from the statement that Navier–Stokes is the real projection of Yang–Mills minus i, with complex nodes of ψ projecting to real singularities, and gave an eddy \"standing-wave period\" 2L/c from the speed of sound together with a galaxy/eddy \"scale ratio\". There is no equation, solution or computation behind the six steps; the sound speed does not enter incompressible flow, and the ratio is that of two arbitrary lengths. The function is kept as `navier_stokes_existence_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the Navier–Stokes functions](navierstokes_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Navier–Stokes part and arrows are calls found in the code.\n")
    a("## 6. What is open\n")
    a("Three-dimensional global regularity or finite-time blow-up (step 5). Not built: a search for a 3D singularity, a high-resolution Beale–Kato–Majda study, a turbulent inertial-range spectrum, and Tao's averaged equation.\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-014).\n")
    return "\n".join(P)


def pnp():
    """The P versus NP paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# P versus NP in ValaQuenta: finding and checking, computed on random 3-SAT\n")
    a("**Draft 1 (2026-11-29).** Fourth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`p_vs_np` and the `sat_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `pnp_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run (the generator is seeded); `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine's P versus NP record gives the Clay statement, a label on each of six steps, and complexity computations on random 3-SAT: a seeded generator that the gallery reproduces in JavaScript, a deterministic DPLL solver whose search tree is recorded, the cost of verifying a certificate (at most 3m literal evaluations, counted), model counts by two independent routes, the fraction of satisfiable formulas and the solver's effort across clause densities, and WalkSAT on the energy landscape of an instance. Whether P equals NP is `OPEN` and nothing here decides it. The earlier definition of P and NP by a Red and a Blue channel, with the conclusion P ≠ NP, is retracted and kept (ACA-015).\n")
    a("## 1. The problem\n")
    a("A decision problem is in P if an algorithm solves it in time polynomial in the input size, and in NP if a proposed solution can be checked in polynomial time. Is P = NP? (Cook, Clay Mathematics Institute, Millennium Prize Problem.) SAT, deciding whether a Boolean formula in conjunctive normal form has a satisfying assignment, is NP-complete (Cook 1971, Levin 1973), so P = NP if and only if SAT can be solved in polynomial time.\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.PNP_STEPS:\n    print(k, '|', label)"))
    a("Cook–Levin, Karp's reductions and the three barriers (relativization, natural proofs, algebrization) are theorems of the literature that the engine cites in `PNP_KNOWN` and does not recompute. Step 5 is `OPEN`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 The instances `ESTABLISHED:CALCULATED`\n")
    a(listing("the seeded generator and a random 3-SAT instance", "engines/riemann_and_primes/clay_millennium/maths.py: _mulberry32, sat_random_3sat", [CM._mulberry32, CM.sat_random_3sat], "from typing import List", "cl = sat_random_3sat(6, 4, 1)\nprint(cl)\nprint(sat_random_3sat(6, 4, 1) == cl)"))
    a("The generator is mulberry32; the gallery ports it to JavaScript, and the JavaScript reproduces the first outputs, the instances, the solver's node counts and the walks of the Python engine on load.\n")
    a("### 3.2 Finding and checking `ESTABLISHED:CALCULATED`\n")
    a(transcript("a 20-variable instance: the search tree and the check", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\ncl = CM.sat_random_3sat(20, 80, 3)\nd = CM.sat_dpll(cl, 20)\nprint(d['satisfiable'], d['nodes'], d['literal_evaluations'])\nv = CM.sat_verify(cl, d['assignment']) if d['satisfiable'] else None\nprint(v)"))
    a("The solver is deterministic DPLL: unit propagation, then a branch on the smallest unassigned variable of the first unsatisfied clause, False before True; a node is one call of the recursion. The solver's work is counted in the same unit as checking: every literal examined during unit propagation and while looking for the next unsatisfied clause is one literal evaluation, so the two costs can be compared. Checking an assignment is one pass over the clauses and costs at most 3m literal evaluations. Two independent routes to the number of satisfying assignments, enumeration of all 2ⁿ and a counting DPLL, agree:\n")
    a(transcript("model counts by two routes, eight seeds", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor seed in range(1, 9):\n    c = CM.sat_random_3sat(8, 34, seed)\n    r = CM.sat_count_models(c, 8)\n    print(seed, r['enumerated'], r['counted'], r['agree'], CM.sat_dpll(c, 8)['satisfiable'])"))
    a("### 3.3 The threshold and the effort `ESTABLISHED:CALCULATED`\n")
    a(transcript("n = 20, 30 instances per density", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.sat_phase_transition(20, (2.0, 3.0, 4.26, 5.0, 6.0), trials=30)\nfor row in r['rows']:\n    print(row['alpha'], round(row['p_sat'], 2), row['median_nodes'])"))
    a("Random 3-SAT formulas with few clauses per variable are almost always satisfiable, with many almost never, and a simple search is easy at both ends and hardest in between (Mitchell, Selman, Levesque 1992). The fraction of satisfiable instances falls through one half at a density of about 4.6 at n = 20 in the run above; in the gallery bake (100 instances per density) the crossing is 4.64, 4.54 and 4.40 for n = 20, 30 and 40, shrinking with n toward the limiting value. The literature value of the limiting threshold (about 4.27) is known to this paper only through search summaries and is not used by any computation. In the gallery runs (n = 20, 30, 40, 100 instances per density) the satisfiable fraction at density 2 is at least 0.95 and at density 7 at most 0.25, the median effort peaks between 3.5 and 5.5, and on the scaling sweep (n = 10 to 100, density 4.26, 40 instances each) the median work of the search, counted in literal evaluations, exceeds the work of checking at every size and grows faster with n (the gallery's scaling page tabulates it); that trend over a small range does not establish an exponential law and it is one solver without clause learning on one random ensemble.\n")
    a("### 3.4 The landscape `ESTABLISHED:CALCULATED`\n")
    a(transcript("the energy landscape of a 10-variable formula, and a local search", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\ncl = CM.sat_random_3sat(10, 42, 5)\nL = CM.sat_landscape(cl, 10)\nprint(len(L['heights']), L['minimum'], L['global_minima'], L['local_minima'])\nw = CM.sat_walksat(cl, 10, seed=3, max_flips=400)\nprint(w['solved'], w['flips'], w['unsatisfied'][0], w['unsatisfied'][-1])"))
    a("The number of unsatisfied clauses at each of the 2ⁿ assignments is an energy on the hypercube whose global minima are the certificates; the landscape has many local minima from which no single flip lowers the count. WalkSAT, a local search that flips a variable of a random unsatisfied clause, walks over it.\n")
    a("## 4. What was retracted (ACA-015)\n")
    a("The earlier engine defined P as the problems the analytic trajectory x(t) = x₀eᵗ solves \"in O(1) per step\" and NP as those that need the numerically integrated elliptic orbit (\"no closed form\"), argued that \"1 = 1 is adjoint to 1! = 1\" and that the factorial is exponential, and ended its derivation \"Adjointness preserves truth, not cost. P ≠ NP.\" while the status said OPEN; it also credited the algebrization barrier to Aaronson alone (it is Aaronson and Wigderson, 2009). Neither definition defines P or NP, which are classes of decision problems by running time; one arithmetic operation is not bit complexity; the absence of a closed form is not a lower bound; and the record contradicted itself. The function is kept as `p_vs_np_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the P versus NP functions](pnp_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the P versus NP part and arrows are calls found in the code.\n")
    a("## 6. What is open\n")
    a("Whether P = NP (step 5). Not built: a lower bound for an NP-complete problem, a polynomial-time algorithm for one, a clause-learning (CDCL) solver, and the algorithms of the satisfiability-threshold proofs (survey propagation).\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-015).\n")
    return "\n".join(P)


def hodge():
    """The Hodge paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# The Hodge conjecture in ValaQuenta: Hodge numbers, Hodge classes of Fermat varieties and of E × E, computed\n")
    a("**Draft 1 (2026-11-29).** Fifth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`hodge_conjecture` and the `hodge_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `hodge_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine's Hodge record gives the Clay statement, a label on each of seven steps, and computations of the objects the conjecture is about: the Hodge numbers of smooth hypersurfaces from Griffiths' Jacobian ring, checked against the Euler characteristic from Chern classes (35 cases in the gallery, 50 in the tests); the rational Hodge classes of Fermat varieties by counting Galois orbits of characters (Shioda's criterion), which shows how many of the dimensions of type (k, k) are rational classes; and the Hodge classes of the surface E × E by an integer-relation search, which finds the jump from rank 3 to rank 4 at the points where E has complex multiplication. The conjecture in codimension 2 ≤ k ≤ dim X − 2 is `OPEN` and nothing here decides it. The earlier derivation from \"one algebraic cycle per prime\" is retracted and kept (ACA-016).\n")
    a("## 1. The problem\n")
    a("On a non-singular complex projective variety X, H²ᵏ(X, ℚ) ∩ Hᵏ,ᵏ(X) is the group of Hodge classes. The class of an algebraic subvariety of codimension k is a Hodge class. Is every Hodge class a rational linear combination of such classes? (Hodge, 1950; Deligne, Clay Mathematics Institute, Millennium Prize Problem.) The integral version is false (Atiyah–Hirzebruch), Lefschetz proved the (1,1) case in 1924, and with the hard Lefschetz theorem the conjecture holds when dim X ≤ 3.\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.HODGE_STEPS:\n    print(k, '|', label)"))
    a("The Lefschetz, Atiyah–Hirzebruch, Grothendieck and Zucker statements were checked by a literature search and are cited, not re-read; Deligne's absolute Hodge classes and Shioda's work on Fermat varieties are named in `HODGE_KNOWN` and were not verified. Step 7 is `OPEN`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 Hodge numbers from the Jacobian ring `ESTABLISHED:CALCULATED`\n")
    a(listing("the graded dimensions of the Jacobian ring of the Fermat polynomial", "engines/riemann_and_primes/clay_millennium/maths.py: _jacobian_ring_dims", [CM._jacobian_ring_dims], "from typing import List", "print(_jacobian_ring_dims(2, 4))\nprint(_jacobian_ring_dims(3, 5))"))
    a(transcript("the Hodge numbers of the K3 surface, the quintic threefold and the cubic fourfold, and the two checks", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor n, d in ((2, 4), (3, 5), (4, 3)):\n    r = CM.hodge_hypersurface(n, d)\n    print(n, d, r['hodge'], r['euler_from_hodge_numbers'], r['euler_from_chern_classes'], r['agree'], r['symmetric'])"))
    a("For a smooth hypersurface of dimension n and degree d, the primitive part of Hⁿ has h^{n−q,q} equal to the dimension of the Jacobian ring in grade (q + 1)d − (n + 2) (Griffiths' residues), and every other even degree is spanned by a power of the hyperplane class. The checks do not share the computation: the alternating sum of the Hodge numbers equals the Euler characteristic ((1 − d)ⁿ⁺² − 1)/d + n + 2 from the Chern classes of the hypersurface, and the numbers are symmetric under complex conjugation and under Serre duality, for every n from 1 to 5 and d from 2 to 6 (`test_hodge_numbers_of_hypersurfaces_agree_with_the_euler_characteristic_…`). The K3 surface has h^{1,1} = 20, the quintic threefold h^{1,2} = 101, the cubic fourfold h^{2,2} = 21.\n")
    a("### 3.2 Hodge classes of Fermat varieties `ESTABLISHED:CALCULATED`\n")
    a(listing("the rational Hodge classes of the Fermat hypersurface by counting characters", "engines/riemann_and_primes/clay_millennium/maths.py: hodge_fermat_classes", [CM.hodge_fermat_classes], "from typing import Any, Dict\nfrom ValaQuenta.engines.riemann_and_primes.clay_millennium.maths import hodge_hypersurface", "print({k: v for k, v in hodge_fermat_classes(2, 5).items() if k != 'label'})"))
    a(transcript("rational Hodge classes against h^{k,k}", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor n, d in ((2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (4, 3), (4, 5)):\n    r = CM.hodge_fermat_classes(n, d)\n    print(n, d, 'rank', r['hodge_rank_total'], 'h^{k,k}', r['h_kk'], 'not rational', r['transcendental_kk'])"))
    a("The primitive cohomology of the Fermat hypersurface is a sum of one-dimensional pieces, one for each character a = (a₀, …, aₙ₊₁) with 0 < aᵢ < d and Σaᵢ ≡ 0 mod d; the piece has type (n − q, q) with q + 1 = Σaᵢ/d. The Galois group (ℤ/d)* permutes the characters, and an orbit spans a rational sub-Hodge structure that is made of Hodge classes exactly when every character in it has type (k, k). The count gives the cubic surface rank 7 (the 27 lines), the quartic K3 rank 20 = h^{1,1}, the cubic fourfold rank 21 = h^{2,2}, and for the quintic surface rank 37 of h^{1,1} = 45: eight dimensions of type (1,1) are in no rational class. A dimension of type (1,1) that is not rational is not a counterexample; the conjecture concerns rational classes only.\n")
    a("### 3.3 The surface E × E `ESTABLISHED:CALCULATED`\n")
    a(listing("the Hodge classes of E × E by an integer-relation search", "engines/riemann_and_primes/clay_millennium/maths.py: hodge_exe", [CM.hodge_exe], "from typing import Any, Dict", "import math\nprint(hodge_exe(1j)['picard_number'], hodge_exe(1j)['relation'])\nprint(hodge_exe(1j * math.pi / 3)['picard_number'])"))
    a(transcript("seven period ratios", "import math, cmath\nfrom ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor name, t in (('i', 1j), ('e^(2 pi i/3)', complex(-.5, math.sqrt(3) / 2)), ('i sqrt 2', 1j * math.sqrt(2)), ('(1+i sqrt 7)/2', complex(.5, math.sqrt(7) / 2)), ('0.3+1.1i', complex(.3, 1.1)), ('pi i/3', 1j * math.pi / 3), ('e^(2i)', cmath.exp(2j))):\n    r = CM.hodge_exe(t)\n    print(name, r['cm'], r['relation'], r['discriminant'], r['picard_number'])"))
    a("H²(E × E, ℤ) has rank 6. The two fibre classes and the antisymmetric class (the graph of the identity) are always of type (1,1). The three symmetric classes (M₁₁, M₁₂ + M₂₁, M₂₂) are of type (1,1) exactly when M₁₁ + (M₁₂ + M₂₁)τ + M₂₂τ² = 0, an integer relation among 1, τ and τ², which exists when τ is a quadratic irrational: then E has complex multiplication and the rank is 4 (the extra class is the graph of multiplication by the CM number), otherwise 3. By Lefschetz's theorem all of these classes are algebraic. The value τ = 0.3 + 1.1i, which I first took for a generic example, has a relation (13, −6, 10) because it lies in ℚ(i); the search found it. The landscape of the smallest value |c₀ + c₁τ + c₂τ²| over the plane of τ (`hodge_cm_depth`) is the gallery's last page.\n")
    a("## 4. What was retracted (ACA-016)\n")
    a("The earlier engine derived the conjecture from the inductive structure: each prime p generates one algebraic cycle (\"the hypersurface at prime p\"), the coupling G_p(1) = 1/p is rational, so the Hodge classes are rational, and every Hodge class is a facet of Σ_RB on X, with H^{p,q} the Red channel and H^{q,p} the Blue. The function returned the fractions 1/p for eight primes; there is no variety, cohomology class or cycle, the rationality of a coupling is not the rationality of a cohomology class, and the Red/Blue split is the complex-conjugation symmetry h^{p,q} = h^{q,p} that the decomposition already has. The validation lines also misplaced the literature: the Hodge decomposition predates the 1950 conjecture, absolute Hodge classes are Deligne's, and Grothendieck's 1969 paper corrects Hodge's generalized conjecture. The function is kept as `hodge_conjecture_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the Hodge functions](hodge_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Hodge part and arrows are calls found in the code.\n")
    a("## 6. What is open\n")
    a("The conjecture for every Hodge class of degree 2k with 2 ≤ k ≤ dim X − 2 (step 7). Not built: a proof or counterexample outside the known families, explicit algebraic cycles on the Fermat varieties, Mumford–Tate groups, Deligne's absolute Hodge classes on abelian varieties.\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-016).\n")
    return "\n".join(P)


def bsd():
    """The Birch and Swinnerton-Dyer paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# Birch and Swinnerton-Dyer in ValaQuenta: L-functions, ranks and the BSD quotient of four curves, computed\n")
    a("**Draft 1 (2026-11-29).** Sixth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`birch_swinnerton_dyer` and the `ec_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `bsd_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number in a transcript is a fresh run; numbers in the prose come from the gallery bake (`gallery/clay_millennium/build_data.py bsd`); `make_clay_papers.py --check` fails if a transcript drifts.\n")
    a("## Abstract\n")
    a("The engine's Birch and Swinnerton-Dyer record gives the Clay statement, a label on each of seven steps, and the computation of both sides of the conjecture for four elliptic curves of rank 0, 1, 2 and 3 (11a3, 37a1, 389a1, 5077a1), in pure Python and mpmath with no PARI: the traces aₚ by counting points, the L-function by the approximate functional equation with the root number found from the independence of the cut-off, the order of vanishing at s = 1 and the leading coefficient from a Cauchy-formula Taylor expansion, the rational points by search, the canonical heights by repeated doubling in exact rational arithmetic, the regulator, the real period by quadrature, the Tamagawa numbers and the torsion. The quotient L⁽ʳ⁾(1)/r! · |tors|² / (Ω · Reg · ∏cₚ), which BSD says is the order of the Tate–Shafarevich group, comes out 1.000000000, 1.000000002, 1.0000052 and 1.0000004. The rank equals the order of vanishing in each case. The conjecture for every curve is `OPEN`; nothing here decides it. The earlier derivation from a \"Blue Euler product\" is retracted and kept (ACA-017).\n")
    a("## 1. The problem\n")
    a("For an elliptic curve E over ℚ, the group E(ℚ) of rational points is finitely generated (Mordell): a torsion group and ℤʳ. The L-function L(E, s) = ∏ₚ Lₚ(E, p⁻ˢ)⁻¹ is built from the numbers aₚ = p + 1 − Nₚ of points modulo each prime, and is entire with a functional equation by the modularity theorem. BSD: ord_{s=1} L(E, s) = r, and the leading coefficient is Ω · Reg · ∏cₚ · |Ш| / |E(ℚ)_tors|². (Birch, Swinnerton-Dyer, 1965; Wiles, Clay Mathematics Institute, Millennium Prize Problem.) Gross–Zagier and Kolyvagin proved the rank part when the analytic rank is at most 1.\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.BSD_STEPS:\n    print(k, '|', label)"))
    a("Mordell's theorem, modularity, Gross–Zagier and Kolyvagin and Coates–Wiles are theorems of the literature that the engine cites in `BSD_KNOWN` and does not recompute; the average-rank theorems of Bhargava and Shankar are named and not verified. Step 7 is `OPEN`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 Traces and the coefficients of L `ESTABLISHED:CALCULATED`\n")
    a(listing("the number of points of a Weierstrass cubic modulo p and the trace", "engines/riemann_and_primes/clay_millennium/maths.py: _legendre, ec_count_points, ec_ap", [CM._legendre, CM.ec_count_points, CM.ec_ap], "", "a = (0, 0, 1, -1, 0)    # y^2 + y = x^3 - x, the curve 37a1\nprint([ec_ap(a, p) for p in (2, 3, 5, 7, 11, 13)])"))
    a("The six traces of 37a1 are the classical −2, −3, −2, −1, −5, −2 and those of 11a3 are −2, −1, 1, −2, 1, 4. For a bad prime the same count on a minimal model gives 1 (split), −1 (non-split) or 0 (additive). The coefficients aₙ of L follow by multiplicativity and the prime-power recursion a_{pᵏ} = aₚ a_{pᵏ⁻¹} − p a_{pᵏ⁻²} (`ec_an`; the tests check multiplicativity and the recursion).\n")
    a("### 3.2 The L-function and its order of vanishing at s = 1 `ESTABLISHED:CALCULATED`\n")
    a(transcript("the root number of 37a1, found from the cut-off independence, and its analytic rank", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ec_root_number(CM.EC_CURVES['37a1'], 37)\nprint(r['w'], '%.1e' % r['mismatch_plus'], '%.1e' % r['mismatch_minus'])\na = CM.ec_analytic_rank(CM.EC_CURVES['37a1'], 37)\nprint(a['order'], round(a['leading'], 9), [round(c, 6) for c in a['taylor'][:3]])"))
    a("With θ(y) = Σ aₙ e^{−2πny/√N} and the modular relation θ(1/y) = w y² θ(y), the completed function is Λ(s) = I(s, A) + w I(2 − s, 1/A) for any cut-off A, where I(s, B) = Σ aₙ (√N/2πn)ˢ Γ(s, 2πnB/√N). For the right w the value is independent of A (here to 1e-19 or better) and for the wrong w it is not (mismatch of order 0.02 to 0.4); the root number is therefore found, not supplied. The Taylor coefficients of L(1 + x) come from Cauchy's formula on a circle of radius 0.4 with 16 points at 40 digits. The orders found are 0, 1, 2, 3 with leading coefficients 0.253841861 (L(1) of 11a3), 0.305999774 (L′(1) of 37a1), 0.759316500 (L″(1)/2 of 389a1) and 1.731849901 (L‴(1)/6 of 5077a1); the coefficients below the order are zero to about 1e-8.\n")
    a("### 3.3 Points, heights, the regulator `ESTABLISHED:CALCULATED`\n")
    a(transcript("the canonical height of the generator of 37a1 by successive doublings, and the regulator of 389a1", "from fractions import Fraction as F\nfrom ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\na = CM.EC_CURVES['37a1']\nfor n in (4, 6, 8, 10):\n    print(n, round(CM.ec_canonical_height((F(0), F(0)), a, n), 9))\nr = CM.ec_regulator(CM.EC_CURVES['389a1'], 2)\nprint(r['points'], [round(h, 6) for h in r['heights']], round(r['regulator'], 6))"))
    a("The canonical height is ĥ(P) = lim h(x(2ⁿP))/4ⁿ with h = log max(|numerator|, denominator), the doublings in exact rational arithmetic; the heights in the transcript converge (the last row is the n = 10 value; I first wrote the normalisation from memory of a tabulated regulator, which is not a source read here; the value is the computation's own, and the tests pin it as a regression value) and the points of 389a1 give the regulator 0.152459. Points are found by search over x = a/b² and kept in order of height when the Gram determinant stays positive. The regulator so found is an upper bound for the regulator of E(ℚ): a point that is k times a generator makes the regulator k² times larger.\n")
    a("### 3.4 The BSD quotient `ESTABLISHED:CALCULATED`\n")
    a(transcript("both sides of the formula for 37a1", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.ec_bsd('37a1')\nfor k in ('analytic_rank', 'points_found', 'rank_agrees', 'leading_coefficient', 'real_period', 'regulator', 'tamagawa', 'torsion_order'):\n    print(k, r[k])\nprint('quotient', round(r['quotient'], 8))"))
    a("The real period is the integral of dx/√(4x³ + b₂x² + 2b₄x + b₆) over E(ℝ); the Tamagawa numbers at the multiplicative primes are the valuation of the discriminant (split) or 1 or 2 (non-split); the torsion is read from the points of finite order found and bounded by the gcd of #E(𝔽ₚ) over good primes. For the four curves (gallery bake) the quotients are 1.000000000 (11a3, torsion of order 5, Ω = 6.3460465), 1.000000002 (37a1), 1.0000052 (389a1) and 1.0000004 (5077a1, regulator 0.417143, Ω = 4.151688), in each case with the analytic rank equal to the number of independent points found. The input to none of these computations is the value 1, the rank, or the regulator; a specimen test replaces the generator of 37a1 by the point (1, 0), twice the generator, and the quotient becomes 0.25.\n")
    a("### 3.5 Growth of the point counts `ESTABLISHED:CALCULATED`\n")
    a(transcript("the experiment of 1965 on 8,000 primes: the slope of log ∏ Nₚ/p against log log x", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k in ('11a3', '37a1', '389a1', '5077a1'):\n    g = CM.ec_np_growth(CM.EC_CURVES[k], 8000, 200)\n    print(k, g['primes'], round(g['slope'], 2))"))
    a("With 30,000 as the limit (gallery bake) the slopes are 0.10, 1.07, 2.11 and 3.41; with 8,000 (above) they are 0.06, 1.07, 2.18 and 2.88. The rank-3 slope moves from 2.88 below the rank to 3.41 above it as the limit grows: the fit is of a noisy sum against log log x, the convergence is slow and the constant depends on the curve. The slope is not the rank; both values are recorded as measured.\n")
    a("## 4. What was retracted (ACA-017)\n")
    a("The earlier engine derived BSD from the identification of L(E, s) with the Euler product of a \"Blue channel\" B̂ₚ = ½p² + ℘(x; g₂(p), g₃(p)) and of the rank with the dimension of a Blue eigenspace at s = 1, and called the identification \"formally correct\". The function evaluated `euler_product(1.0)` (the pole of ζ) and the Blue energy at six primes; no curve, trace, L-value or rational point appears, and the quantity it computes is not the L-function of any curve. The validation lines gave Coates–Wiles as \"rank 0, CM case\" and Kolyvagin as \"rank ≤ 1 for modular curves\" without the hypotheses on the analytic rank. The function is kept as `birch_swinnerton_dyer_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the BSD functions](bsd_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the BSD part and arrows are calls found in the code.\n")
    a("## 6. What is open\n")
    a("Rank = analytic rank for every curve (step 7), and in particular for analytic rank at least 2. Not built: descent (a computation of the rank and of Ш independent of the search for points), additive reduction and non-minimal models, curves of composite conductor, Heegner points, the p-adic L-function.\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-017).\n")
    return "\n".join(P)


def poincare():
    """The Poincare paper."""
    _listing[0] = 0
    P = []
    a = P.append
    a("# The Poincaré conjecture in ValaQuenta: fundamental groups, homology and the Ricci flow, computed around a theorem\n")
    a("**Draft 1 (2026-11-29).** Last of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](" + GH + "engines/riemann_and_primes/clay_millennium/maths.py) (`poincare_conjecture` and the `pc_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `poincare_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number in a transcript is a fresh run; numbers in the prose come from the gallery bake (`gallery/clay_millennium/build_data.py poincare`); `make_clay_papers.py --check` fails if a transcript drifts.\n")
    a("## Abstract\n")
    a("The Poincaré conjecture is a theorem (Perelman, 2002–2003); the engine does not recompute the proof. Its record gives the statement, a label on each of six steps, and computations of the objects around the theorem: the order of a group from a presentation by Todd–Coxeter coset enumeration, with the abelianisation by Smith normal form, so that the Poincaré homology sphere (H₁ = 0, fundamental group of order 120) is told from the 3-sphere; the Ricci flow of the round 3-sphere in closed form with Hamilton's volume identity; and a finite-difference Ricci flow of a rotationally symmetric metric on S² × S¹ in which a thin neck pinches, with φ² of the neck falling at the rate of the shrinking cylinder. The earlier record, which \"validated\" the framework by identifying the Ricci flow with a prime coupling flow, is retracted and kept (ACA-018).\n")
    a("## 1. The problem\n")
    a("Every closed simply-connected 3-manifold is homeomorphic to the 3-sphere. (Poincaré, 1904; Milnor, Clay Mathematics Institute.) Poincaré asked it after finding a closed 3-manifold with the homology of the sphere that is not the sphere; Smale (dimension at least 5) and Freedman (dimension 4) proved the analogues; Hamilton introduced the Ricci flow ∂g/∂t = −2 Ric (1982); Perelman proved the conjecture and the geometrisation conjecture with Ricci flow with surgery (2002–2003) and declined the Clay prize in 2010. None of these statements is re-read here.\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor k, claim, label in CM.PC_STEPS:\n    print(k, '|', label)"))
    a("Step 6, the theorem, is cited and not recomputed. The engine has no status `OPEN` for this problem.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 Groups from presentations `ESTABLISHED:CALCULATED`\n")
    a(listing("the abelianisation of a presentation by Smith normal form", "engines/riemann_and_primes/clay_millennium/maths.py: pc_smith_invariants", [CM.pc_smith_invariants], "from typing import List", "print(pc_smith_invariants([[2, 4], [6, 8]]))\nprint(pc_smith_invariants([[0, 0]]))"))
    a(transcript("order and H₁ of seven groups: the 3-sphere, two lens spaces, and the binary groups", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nfor name, (ng, rels) in CM.PC_GROUPS.items():\n    r = CM.pc_todd_coxeter(ng, rels)\n    print(name, r['index'], r['cosets_defined'], CM.pc_abelianization(ng, rels)['factors'])"))
    a("The coset enumeration (Todd–Coxeter, HLT strategy with coincidence processing) returns the index of the trivial subgroup, the order. The groups are the fundamental groups of the 3-sphere (trivial), of the lens spaces L(5,1) and L(12,1) (ℤ/5, ℤ/12), and of the spherical space forms S³/G for G the quaternion group of order 8 and the binary tetrahedral, octahedral and icosahedral groups of orders 24, 48 and 120; the presentations are ⟨s, t | (st)² = s³ = tⁿ⟩ for n = 3, 4, 5. The last has trivial H₁: it is perfect, and the manifold is the Poincaré homology sphere, which has the homology of the 3-sphere and a fundamental group of order 120. Homology does not decide the conjecture; the group does. The tests check the enumeration against A₅ (60), A₄ (12) and the dihedral group of order 12, and that the Euclidean (3,3,3) triangle group and the free group do not close. The coset table is a permutation representation: every generator acts as a permutation and every relator acts as the identity at every coset (checked in the tests and again in the browser).\n")
    a("### 3.2 The Ricci flow `ESTABLISHED:CALCULATED`\n")
    a(transcript("the round 3-sphere in closed form, and the volume identity", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.pc_round_sphere(1.0, 0.1)\nprint(round(r['radius'], 6), round(r['singular_time'], 4), round(r['scalar_curvature'], 6))\nprint(round(r['dV_dt'], 6), round(r['minus_R_V'], 6))"))
    a("For the round sphere Ric = (2/r²) g gives d(r²)/dt = −4, so the sphere shrinks to a point at T = r₀²/4, with scalar curvature 6/r² and volume 2π²r³; Hamilton's identity dV/dt = −∫R dV holds (the two sides are computed by differentiating V(t) and from R V).\n")
    a(listing("the right-hand sides of the Ricci flow of a rotationally symmetric metric (the Angenent–Knopf equations, periodic grid)", "engines/riemann_and_primes/clay_millennium/maths.py: _rf_rhs", [CM._rf_rhs], "from typing import List", "N = 8\nh = 6.283185307179586 / N\nphi, psi = [1.0] * N, [1.0] * N\nprint(_rf_rhs(phi, psi, h, 2)[0][:3])"))
    a(transcript("the neck pinches: a bulb of radius 1.1, a neck of radius 0.2, 64 points", "from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM\nr = CM.pc_ricci_flow('neck', 64, 0.03, 20, stop_phi_min=0.1)\nprint(round(r['t_final'], 5), r['steps'])\nprint([round(v, 4) for v in r['phi_min'][::6]])\nprint([round(v, 1) for v in r['R_max'][::6]])\nprint('%.1e' % r['volume_identity_max_relative_error'])"))
    a("The metric g = ψ² dx² + φ² g(S²) on a circle gives φ_t = φ_ss + (n − 1)(φ_s² − 1)/φ and ψ_t = nψ φ_ss/φ with ds = ψ dx and n = 2; the scalar curvature is R = −2n φ_ss/φ + n(n − 1)(1 − φ_s²)/φ². A cylinder φ = r₀ satisfies φ² = r₀² − 2t exactly, and the solver reproduces it to 2e-14 (test). In the neck the late rate dφ²/dt is about −1.83 on 64 points (the last frame of the transcript's run reaches φ = 0.1) and −1.88 on 128 points at φ = 0.029 (the gallery bake), moving towards the cylinder value −2 as the neck thins; the maximal curvature rises from 41 to 2,064 as φ_min falls from 0.2 to 0.029 at t = 0.0213, and Hamilton's identity holds to 8e-5 (the volume change and the curvature integral are computed independently). The poles of the 3-sphere need a different discretisation: a first version with ghost cells at the poles was unstable there (ψ grew to 1.7 within 20 steps), which is why the neck is computed on S² × S¹, a manifold that is not simply connected.\n")
    a("## 4. What was retracted (ACA-018)\n")
    a("The earlier engine stated that simple connectivity means \"no nontrivial distinction\", that the Ricci flow is the Σ_RB coupling flow with G_p(σ) = p⁻σ → 0, and that the problem's solution \"validates the framework\" because the framework \"predicted the structure before Perelman's proof\". The function tabulated p⁻σ for four primes; no manifold, metric, curvature, group or flow appears, the Ricci flow has no relation to the prime couplings, and \"VALIDATED by Perelman's proof\" turns a theorem about 3-manifolds into a confirmation of an unrelated construction. The function is kept as `poincare_conjecture_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.\n")
    a("## 5. Code flow\n")
    a("![code flow chart of the Poincaré functions](poincare_flow.svg)\n\nDerived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Poincaré part and arrows are calls found in the code.\n")
    a("## 6. What is not built\n")
    a("Ricci flow with surgery on a general 3-manifold (the Perelman proof: entropy functionals, non-collapsing, canonical neighbourhoods, finite extinction); the discretisation at the poles of S³; geometrisation; fundamental groups of arbitrary triangulated 3-manifolds.\n")
    a("## Appendix A — ContextPlease\n")
    a("This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-018).\n")
    return "\n".join(P)


PAPERS = {"riemann": riemann, "yangmills": yangmills, "navierstokes": navierstokes, "pnp": pnp, "hodge": hodge, "bsd": bsd, "poincare": poincare}


def main(argv):
    check = "--check" in argv
    rc = 0
    for name, fn in PAPERS.items():
        out = os.path.join(HERE, name, "PAPER.md")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        text = fn()
        if check:
            same = os.path.exists(out) and open(out, encoding="utf-8").read() == text
            print(name, "in sync" if same else "OUT OF SYNC")
            rc |= 0 if same else 1
        else:
            open(out, "w", encoding="utf-8").write(text)
            print("wrote", out, len(text.splitlines()), "lines;", _listing[0], "listing(s)")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
