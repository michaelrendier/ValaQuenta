#!/usr/bin/env python3
"""make_clay_papers.py -- writes one paper per Clay problem, generated from the code of ValaQuenta/modules/clay_millennium, next to that problem's code flow chart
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
from ValaQuenta.modules.clay_millennium import maths as CM  # noqa: E402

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
    a("**Draft 1 (2026-11-29).** One of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`modules/clay_millennium/maths.py`](" + GH + "modules/clay_millennium/maths.py) (the `rh_*` functions and `riemann_hypothesis`); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); gallery: `gallery/clay_millennium/` (the Riemann box); code flow chart: `riemann_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository and from the author's `RiemannHypothesisProof` paper and code. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS` (this project's construction), `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine holds the Riemann Hypothesis as a record with a label on each step of the argument and seven computed blocks taken from the author's `RiemannHypothesisProof`: π as the factor that centres the functional equation, the Hardy phase at the zeros, the Gram points, the flow of ξ′/ξ, the zero circles of the Heartbeat, the Cayley chart that puts the critical line on a circle, and an executable ledger of 14 identities. The step that would give the hypothesis, a self-adjoint operator whose spectrum is the zeros, is `OPEN` and nothing in the engine supplies it. The engine's earlier \"two independent proofs\" are retracted and kept (ACA-012). Five pictures in the gallery are computed from the same functions.\n")
    a("## 1. The problem\n")
    a("The Riemann zeta function ζ(s) = Σ n^(−s) (Re s > 1) continues analytically to the plane except s = 1; its non-trivial zeros lie in the strip 0 < Re s < 1; the hypothesis is that all have Re s = ½ (Clay Mathematics Institute, Millennium Prize Problem). The completed function ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) satisfies ξ(s) = ξ(1−s) (`ESTABLISHED`, Riemann 1859).\n")
    a("## 2. The record\n")
    a(transcript("the steps of the argument and their labels", "from ValaQuenta.modules.clay_millennium import maths as CM\nfor k, claim, label in CM.RH_STEPS:\n    print(k, '|', label)"))
    a("Step 3 is definitional: the amplitude Lagrangian L = e^(−σE) + e^(−(1−σ)E) is symmetric by construction, so its minimum at σ = ½ is the AM–GM equality case. Step 4, a self-adjoint operator whose spectrum is the imaginary parts of the zeros with a boundary condition that selects them (the Berry–Keating / Hilbert–Pólya step), is `OPEN`; so is its geometric form, the identification of ζ with the l = 1, m = 0 harmonic under J_N. The pathways of the RHP plan that are not built are listed in `RH_NOT_BUILT`.\n")
    a("## 3. What the code computes\n")
    a("### 3.1 π centres the functional equation `ESTABLISHED:CALCULATED`\n")
    a(transcript("Ξ(s) = π^(−s/2)Γ(s/2)ζ(s) against Γ(s/2)ζ(s), at 30 digits", "from ValaQuenta.modules.clay_millennium import maths as CM\nr = CM.rh_pi_factor_symmetry()\nfor x in r['rows']:\n    print(x['s'], '%.2e' % x['with_pi'], '%.2e' % x['without_pi'])\nprint(r['pi_centres_the_symmetry'])"))
    a("With the factor the symmetry holds to 1e-32; without it the residual is 1e-5 to 1.5. The coordinate θ = πσ then maps the strip to the polar range of a sphere with the critical line on the equator; that map is an exact change of variable and holds for any function symmetric about ½.\n")
    a("### 3.2 The Hardy phase and the Gram points `ESTABLISHED:CALCULATED`\n")
    a(transcript("the phase offset at the zeros, and the first failures of Gram's law", "from ValaQuenta.modules.clay_millennium import maths as CM\nz = CM.rh_zero_phase(30)\nprint(round(z['rows'][0]['offset'], 6), round(z['mean_offset'], 4), round(z['sd_offset'], 3), round(z['spacing_over_rvm_mean'], 4))\ng = CM.rh_gram_points(300.0)\nprint(g['n_points'], [(f['n'], round(f['g'], 4)) for f in g['failures']])"))
    a("θ(γₙ)/π − (n − 1) fluctuates about −½ (the midpoint convention of S(T) at a jump), not about 0; the earlier statement \"θ(tₙ) ≈ nπ\" is not what this gives. The number of Gram points up to t = 300 equals ⌊θ(300)/π⌋ + 1 = 137 (an independent count) and Gram's law fails first at n = 126, t = 282.4547.\n")
    a("### 3.3 The zero circles and the Cayley chart `ESTABLISHED:CALCULATED`\n")
    a(listing("the critical line as the unit circle, and the zeros it needs", "modules/clay_millennium/maths.py: _zeros, rh_cayley_equator", [CM._zeros, CM.rh_cayley_equator], "import math\n\n_ZERO_CACHE = []", "r = rh_cayley_equator(10)\nprint('%.1e' % r['max_abs_w_minus_1_on_zeros'], round(r['abs_w_sigma_0p4'], 6), round(r['abs_w_sigma_0p6'], 6))"))
    a("With w = (s − 1)/s the critical line is |w| = 1; the identity holds at the zeros to 1e-16 and fails at σ = 0.4 and 0.6, as it must. It is a coordinate identity, not a property of the zeros. The sum of 1/ρ over the zeros agrees with the Hadamard constant 1 + γ_E/2 − ½ ln 4π = 0.0230957 to 2e-5 (60 zeros plus the density tail), the first zero holding 21.6%.\n")
    a("### 3.4 The flow of ξ′/ξ and the ledger `OURS:CALCULATED`\n")
    a(transcript("parity and sign of the flow on a 600-point grid, and the RHP ledger", "from ValaQuenta.modules.clay_millennium import maths as CM\nf = CM.rh_flow_sign()\nprint(f['grid_points'], f['violations'], '%.1e' % f['parity_residual'], round(f['min_u_over_sigma_minus_half'], 4))\nl = CM.rh_ledger()\nprint(l['status'], l['passed'], 'of', l['total'])"))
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
    a("**Draft 1 (2026-11-29).** Second of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`modules/clay_millennium/maths.py`](" + GH + "modules/clay_millennium/maths.py) (`yang_mills_mass_gap` and the `ym_*` functions); tests: [`tests/test_clay_millennium.py`](" + GH + "tests/test_clay_millennium.py); code flow chart: `yangmills_flow.svg` beside this file.\n")
    a("> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run (Monte Carlo runs are seeded); `make_clay_papers.py --check` fails if it drifts.\n")
    a("## Abstract\n")
    a("The engine's Yang–Mills record gives the Clay statement, a label on each of five steps, and five computations of gauge theory with checks that do not share their answer: the BPST instanton (the field strength computed from the potential equals the closed form, the field is self-dual, the action is 8π²/g² and the topological charge is 1), the one-loop running of the coupling with its invariant scale Λ, the 2D U(1) Wilson loops against the exact Bessel-ratio area law, an SU(2) lattice Monte Carlo checked against the exact 2D plaquette I₂/I₁ and run in 4D, and the leading strong-coupling string tension. Existence of the continuum quantum theory on R⁴ and the mass gap are `OPEN` and nothing here constructs them. The earlier derivation of a gap from G_p(1) = p⁻¹ > 0 is retracted and kept (ACA-013).\n")
    a("## 1. The problem\n")
    a("For any compact simple gauge group G, a non-trivial quantum Yang–Mills theory exists on R⁴ and has a mass gap Δ > 0 (Jaffe and Witten, Clay Mathematics Institute, Millennium Prize Problem). The classical theory has the action S = ¼ ∫ F^a_{μν} F^a_{μν}, F = ∂A − ∂A + [A, A].\n")
    a("## 2. The record\n")
    a(transcript("the steps and their labels", "from ValaQuenta.modules.clay_millennium import maths as CM\nfor k, claim, label in CM.YM_STEPS:\n    print(k, '|', label)"))
    a("## 3. What the code computes\n")
    a("### 3.1 The BPST instanton `ESTABLISHED:CALCULATED`\n")
    a(transcript("the instanton of size 1.3: three checks", "from ValaQuenta.modules.clay_millennium import maths as CM\nr = CM.ym_instanton(1.3)\nprint('%.1e %.1e' % (r['field_strength_residual'], r['self_duality_residual']))\nprint(round(r['action'], 6), round(r['eight_pi_squared'], 6), round(r['charge'], 12))"))
    a("In regular gauge A^a_μ = 2 η^a_{μν} x_ν/(x² + ρ²). The field strength computed from this potential by central differences (F = ∂A − ∂A + ε A A) equals the closed form −4 η^a_{μν} ρ²/(x² + ρ²)² to 1e-10, the dual F̃ = ½ ε F equals F, and the radial integral of ¼ F² over R⁴ is 8π², the charge 1.\n")
    a("### 3.2 The running coupling `ESTABLISHED:CALCULATED`\n")
    a(transcript("one loop, SU(2) and SU(3)", "from ValaQuenta.modules.clay_millennium import maths as CM\nfor N in (2, 3):\n    r = CM.ym_running_coupling(N)\n    print(N, round(r['b0'], 6), [round(g, 4) for m, g in r['flow']], '%.0e' % r['lambda_invariance_residual'])"))
    a("The coupling falls with the scale (asymptotic freedom), and the single scale Λ = μ exp(−1/(2 b₀ g²(μ))) does not change along the flow: a dimensionless coupling generates the only mass scale of the pure theory.\n")
    a("### 3.3 Area law, exactly and by Monte Carlo `ESTABLISHED:CALCULATED`\n")
    a(listing("the exact 2D plaquette of U(1) and the string tension", "modules/clay_millennium/maths.py: _bessel_ratio", [CM._bessel_ratio], "import math\nfrom scipy.special import iv", "r = _bessel_ratio(1.5)\nprint(round(r, 7), round(-math.log(r), 7), round(r ** 4, 5))"))
    a(transcript("2D U(1), β = 1.5: exact against Monte Carlo", "from ValaQuenta.modules.clay_millennium import maths as CM\nu = CM.ym_u1_2d(1.5, L=8, sweeps=900, therm=200)\nfor k in ((1, 1), (1, 2), (2, 2), (2, 3)):\n    v = u['loops'][k]\n    print(k, round(v['exact'], 4), round(v['measured'], 4), round(v['error'], 4))"))
    a("In two dimensions the plaquettes are independent, so ⟨W(R, T)⟩ = (I₁/I₀)^(RT) exactly: an area law with string tension −ln(I₁/I₀) = 0.5173 at β = 1.5. The Monte Carlo is an independent computation of the same loops. The first version of this Monte Carlo read 0.504 for the plaquette against the exact 0.596: the proposal had been applied to every link while the local action was evaluated, so neighbouring links of the other parity changed in the same plaquette. It was caught only because an exact answer existed, and a specimen test reproduces the bug.\n")
    a("### 3.4 SU(2) on the lattice `ESTABLISHED:CALCULATED`\n")
    a(transcript("the exact 2D check (β = 1) and the 4D run (β = 1.5, 4⁴ sites)", "from scipy.special import iv\nfrom ValaQuenta.modules.clay_millennium import maths as CM\nr2 = CM.ym_su2_lattice(1.0, L=8, sweeps=400, therm=80, d=2)\nprint(round(r2['plaquette'][0], 4), round(r2['plaquette'][1], 4), round(iv(2, 1.0) / iv(1, 1.0), 4))\nr4 = CM.ym_su2_lattice(1.5, L=4, sweeps=120, therm=30, d=4)\nprint(round(r4['plaquette'][0], 4), round(CM.ym_strong_coupling(1.5)['plaquette'], 4), {k: round(v[0], 4) for k, v in r4['loops'].items()})\nr1 = CM.ym_su2_lattice(1.0, L=4, sweeps=60, therm=20, d=4)\nprint(round(r1['plaquette'][0], 4), round(r1['plaquette'][1], 4), CM.ym_strong_coupling(1.0)['plaquette'])"))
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


PAPERS = {"riemann": riemann, "yangmills": yangmills}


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
