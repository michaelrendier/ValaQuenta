"""
paper/make_paper.py -- generates the ValaQuenta engineering white paper (DRAFT 1: sections 1-3.1) from the engines.

    cd <ThePlace> && PYTHONPATH=. ValaQuenta/.venv/bin/python ValaQuenta/paper/make_paper.py            # write the paper
    cd <ThePlace> && PYTHONPATH=. ValaQuenta/.venv/bin/python ValaQuenta/paper/make_paper.py --check    # fail if the committed text drifted

Every Listing is extracted from the source by name (docstrings removed, statements verbatim), joined with exactly the constants it needs,
and executed cold in an empty namespace; every transcript line is the output of that run; every number in a table is a fresh run.
Conventions (cs-paper-code-conventions): A = name and point at the file (long or established), B = a short OURS mechanism as a numbered Listing,
D = a literal transcript. Labels: ESTABLISHED, OURS, THEORETICAL, OPEN; the suffix :CALCULATED marks a result this repository's code produced.
"""
import ast
import contextlib
import glob
import importlib.util
import re
import inspect
import io
import json
import math
import os
import random
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ValaQuenta_Engineering_Whitepaper_DRAFT.md")
from ValaQuenta.engine import constants as C  # noqa: E402
from ValaQuenta.modules.h_rb_hat import maths as M  # noqa: E402
from ValaQuenta.modules.h_rb_hat import oblique_sigma_rb as O  # noqa: E402
from ValaQuenta.modules.h_rb_hat import sigma16 as S16  # noqa: E402
from ValaQuenta.modules.t32_nilpotency import maths as T32  # noqa: E402
from ValaQuenta.modules.hypergon_constructibility import maths as HG  # noqa: E402
from ValaQuenta.modules.bell_curve import maths as BC  # noqa: E402
from ValaQuenta.modules.box_kite import maths as BKM  # noqa: E402
from ValaQuenta.modules.add_scale_sign import maths as ASM  # noqa: E402
from ValaQuenta.modules.bracketing_firing_order import maths as BFM  # noqa: E402
from ValaQuenta.modules.pi_derivations import maths as PD  # noqa: E402
from ValaQuenta.modules.circle_atlas import maths as CA  # noqa: E402
from ValaQuenta.modules.inversion import maths as IV  # noqa: E402
from ValaQuenta.modules.derivation_chain import maths as DCM  # noqa: E402
from ValaQuenta.modules.oblique_gear import maths as OGM  # noqa: E402

GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
PAGES_URL = "https://michaelrendier.github.io/ValaQuenta/gallery/"
CLAY_URL = PAGES_URL + "clay_millennium/"
_listing = [0]


def source_of(fn):
    """Function source with its docstring removed (statements verbatim)."""
    src = textwrap.dedent(inspect.getsource(fn))
    tree = ast.parse(src)
    f = tree.body[0]
    f.returns = None
    for arg in f.args.args + f.args.kwonlyargs:
        arg.annotation = None
    if f.body and isinstance(f.body[0], ast.Expr) and isinstance(getattr(f.body[0], "value", None), ast.Constant) and isinstance(f.body[0].value.value, str):
        f.body = f.body[1:] or [ast.Pass()]
    return ast.unparse(tree)


def run_cold(code):
    """Execute code in an empty namespace; return (stdout, namespace)."""
    buf = io.StringIO()
    ns = {"__name__": "__listing__"}
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<listing>", "exec"), ns)
    return buf.getvalue(), ns


def listing(caption, path, fns, header, demo):
    """B: extracted unit + constants it needs, executed cold, with the REPL transcript of `demo`."""
    _listing[0] += 1
    unit = header.strip() + "\n\n" + "\n\n".join(source_of(f) for f in fns)
    out, _ = run_cold(unit + "\n\n" + demo)
    lines = unit.count("\n") + 1
    shown = unit + "\n\n" + demo
    return (f"**Listing {_listing[0]} — {caption}** (`{path}`; extracted, {lines} lines, executed cold)\n\n```python\n{shown}\n```\n\n"
            f"```\n{out.rstrip()}\n```\n")


def transcript(title, code):
    out, _ = run_cold(code)
    return f"**{title}**\n\n```\n" + "\n".join(f">>> {l}" if l.strip() and not l.startswith(" ") else l for l in code.strip().splitlines()) + f"\n{out.rstrip()}\n```\n"


def psi(seed):
    r = random.Random(seed)
    return [complex(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(16)]


ENGINE_GALLERY = {"h_rb_hat": "hrb", "t32_nilpotency": "t32_nilpotency", "hypergon_constructibility": "hypergon_constructibility", "box_kite": "box_kite", "add_scale_sign": "add_scale_sign",
                  "bracketing_firing_order": "bracketing_firing_order", "relativity": "relativity", "tier8_sedenion": "tier8_sedenion", "pi_derivations": "pi_derivations", "circle_atlas": "circle_atlas",
                  "inversion": "inversion", "derivation_chain": "derivation_chain", "oblique_gear": "oblique_gear"}


def _gallery_index():
    spec = importlib.util.spec_from_file_location("vq_gallery_index", os.path.join(HERE, "..", "gallery", "build_index.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def visuals_block(name):
    """The list of interactive pages of an engine, with published links, or the sentence that the engine has none yet."""
    if name == "clay_millennium":
        n = sum(len(v) for v in clay_cards().values())
        return (f"**Visualizations.** The Clay Millennium Problems have a gallery of their own, [the Clay Millennium Problems gallery]({CLAY_URL}index.html): {n} pages in seven boxes, one per problem, each box opening with the statement of the problem; "
                f"its pages are listed under each problem above. It is not part of the engine gallery index; locally `gallery/clay_millennium/serve_gallery.sh`.\n")
    d = ENGINE_GALLERY.get(name)
    if not d:
        return f"**Visualizations.** `{name}` has no interactive pages yet; the visuals of an engine are proposed and built after its Clean House pass, once the maths has settled (protocol step 11).\n"
    title, sub, pages = _gallery_index().read(d)
    li = "\n".join(f"- [{t}]({PAGES_URL}{d}/{h})" for h, t in pages)
    return (f"**Visualizations.** [{title}]({PAGES_URL}{d}/index.html) has {len(pages)} pages, each recomputing its numbers in the browser and comparing them with this engine on load; "
            f"locally `gallery/{d}/serve_gallery.sh`.\n\n{li}\n")


def insert_visuals(text):
    """Append a Visualizations block to every engine section (before the next main section)."""
    out, pos = [], 0
    heads = [m for m in re.finditer(r"^## \d+\. Engine \d+ · `([^`]+)`", text, re.M)]
    for m in heads:
        nxt = re.search(r"^## ", text[m.end():], re.M)
        end = m.end() + (nxt.start() if nxt else len(text) - m.end())
        name = m.group(1).split("/")[-1].replace(".py", "")
        out.append(text[pos:end].rstrip("\n") + "\n\n" + visuals_block(name) + "\n")
        pos = end
    out.append(text[pos:])
    return "".join(out)


def clay_cards():
    """{problem key: [(page, title)]} read from the Clay gallery's own index page."""
    s = open(os.path.join(HERE, "..", "gallery", "clay_millennium", "index.html"), encoding="utf-8").read()
    res = {}
    for key, body in re.findall(r'<section class="box" id="([a-z]+)">(.*?)</section>', s, re.S):
        res[key] = [(h, re.sub(r"<[^>]+>", "", t)) for h, t in re.findall(r'<a href="([^"]+\.html)"><b>(.*?)</b></a>', body, re.S)]
    return res


def build():
    P = []
    a = P.append
    PSI = psi(20260831)
    tl, ax, _ = O.tilt_axis(PSI)
    D = O.onset_residual()
    faces = C.dstar_faces()
    data = json.load(open(os.path.join(HERE, "..", "gallery", "hrb", "data", "hrb_data.json")))
    # ── front matter
    a("# ValaQuenta: an engineering reference for the equation engines\n")
    a("**Draft 13 (2026-11-30). §1 the problem, §2 notation, disambiguation and install, then one main section per engine in creation order: engine 0 (`engine/constants.py`) is §3, engine 1 (`h_rb_hat`, the Noether Current Operator Ĥ_RB) §4, engine 2 (`constants`) §5, engine 3 (`t32_nilpotency`) §6, engine 4 (`hypergon_constructibility`, with the n-ball of `bell_curve`) §7, engine 5 (`box_kite`) §8, … engine 17 (`inductive_onset_residual`) §20, engine 18 (`clay_millennium`) §21. Every engine section ends with links to its interactive pages; the Clay Millennium Problems have a gallery of their own. §22 lists what is to come. This document is regenerated by `paper/make_paper.py`.**\n")
    a("""> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill (ContextPlease/claude/skills). The author is Cody Michael Allison (Michael Rendier), an independent researcher; he is not a trained mathematician or computer scientist and works by building tools first. His method is to state the engineering question and not the result he hopes for, so that the model is not handed the answer; this is a safeguard, not a guarantee. The paper is an engineering reference for a code repository, not a proof paper: the programs are shown, their outputs are transcripts, and a result is labelled `:CALCULATED` when this repository's code produced it. The model made one substantive error while preparing this draft, recorded in §3.1.8 (it invented two lifts of the sigma_rb map instead of reading the documented one).\n""")
    a("## Abstract\n")
    a(f"ValaQuenta is a Python code repository of {len(glob.glob(os.path.join(HERE, '..', 'modules', '*', 'manifest.json')))} equation engines, each a directory with a manifest, a maths module, a tools module, a wiki page and a notebook, registered through one registry. The problem this paper engineers against is drift: the same constants, symbols and operators are re-typed in dozens of files and repositories, with different names for the same value and the same name for different values; and, found later, a second problem, that a result can run, print a number and still be an artefact of how it was built. The paper documents the repository as a code reference: the engine contract, the single source of constants, and then each engine with the code that runs, the transcript it prints, the tests that check it, what the Clean House pass found wrong with it, and links to its interactive pages. Engine 0 is the constants file; engine 1 is Ĥ_RB, the operator whose two currents J_red (the Noether current) and J_blue (the Noether information current) satisfy Ĥ_RB − Ĥ_BR = J_red + J_blue; engine 18 is the seven Clay Millennium Problems, rebuilt so that each is a statement, a label on every step, and computations.\n")
    a("## 1. The problem\n")
    a("""A research repository that grows by building tools first accumulates copies. By 2026-11 the constant d* = 0.24600 was written in about 120 code files across ten repositories; the value 0.5671432904 (the Lambert W fixed point) was named `OMEGA_ZS` in the code and A_π in the author's notation; the value 1/137.036 was named `A_PI`; and the symbol σ meant at least eight different objects. A change to one file did not reach the others, and a search for σ returned the wrong context.

This is not a complaint about the mathematics; it is a complaint about the engineering interface. A constant that is typed in a hundred places has no schema: there is no single field you can name, read, assert against in a test, or diff between two runs, and changing what it means means finding every copy. A symbol that stands for eight things cannot be grepped. And a claim in a document that has no code behind it cannot be run at all.

There is a second problem, found while the first was being solved. A program can run, print a number and be wrong in a way that no test of the program notices: the answer was supplied to the computation by an input, a label or the request itself (the repository calls these *AI construction artefacts*, ACA-001 to ACA-018 so far, with a ten-part taxonomy in `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`). A reference for a code repository therefore has to say, for each engine, not only what it computes but what was computed independently of what it was built to show, and what was withdrawn.

The gap this paper fills is a code reference with both properties: one place for every constant, one registry for every engine, and for each engine the code that runs, the transcript it prints, the tests that check it, the record of what the Clean House pass kept and what it retracted, and links to the interactive pages that draw it.
""")
    a("""The approach is to make the repository the code root. ValaQuenta holds the single source of every constant (`engine/constants.py`); each engine imports from it; documentation is a code reference generated from the engines and checked by tests; and a propagation tool (`tools/propagate.py`) carries a change to every downstream use, working-tree only, with a ledger. Every file that uses d* in any form carries the same four-line block listing all four values of d* and the location of the full account. Every σ carries its own identifier: `sigma_riemann`, `sigma_rb`, `sigma_self`, `sigma_valuation`, `sigma_stratum`, `sigma_expansion`, `sigma_std`. Engines are documented in dependency order, so a result is stated after the code it uses; each engine's section ends with the pages of its gallery.\n""")
    a("## 2. Notation, disambiguation, and install\n")
    a("### 2.1 Notation\n")
    a("""Every component described in this paper carries one of these labels, applied consistently rather than stated once in prose and forgotten:

- **`ESTABLISHED`**: mathematics or computer science that predates this repository, cited to its source.
- **`OURS`**: code or a design choice built for this repository, not published elsewhere (the engine names, the registry, the datatypes).
- **`FIRST STATED HERE`**: a specific claim or construction, dated, not found stated this way anywhere else the author has checked.
- **`THEORETICAL`**: designed, or partly attempted, but not reduced to running code that checks it.
- **`CONJECTURE`** and **`INTERPRETATION`**: a reading or guess about what a computed result means; the number is computed, the reading is a claim.
- **`OPEN`**: a question the repository poses and does not answer; the label the Clean House pass gives to a claim that was stated as derived and was not.
- **The suffix `:CALCULATED`**: a result this repository's own code produced and a test reproduces (for example `ESTABLISHED:CALCULATED`). It marks a result as falsifiable and reproducible today; it is not a certificate that the statement is true outside the code.

An engine's **confidence floor** is the lowest label of any equation in its registry; a floor of `OPEN` means at least one equation is stated and not settled.
""")
    a("### 2.2 Disambiguation — the code came first, and how a citation says so\n")
    a("""Two different relationships to the literature appear in this paper, and they are marked differently in every citation, not left to the reader to infer:

- **A citation with no tag** is mathematics this repository's code was built *directly against*: the source is the design. The clearest case is de Marrais's box-kite (2000), the pattern of sedenion zero divisors that engines 5 to 7 enumerate.
- **A citation marked `Post-Hoc:`** is a correspondence noticed *after* the code worked, by checking its output against the literature; the code was not built by reading that paper. Reading `Post-Hoc: Mauduit and Rivat (2010)` tells the reader exactly this.

A mathematical name that appears with no tag is still a label applied for a reader who already knows it; nothing in this paper requires knowing the names to follow the code. The reverse is stated with the same care: a piece marked `FIRST STATED HERE` is not found named this way elsewhere, and is not claimed as more than that.

A third kind of record has no precedent in a paper: a **retraction**. Where the Clean House pass found that a claim did not reproduce, the claim is not deleted. The code keeps it under a banner (the Clay engine keeps every earlier derivation as a function whose name ends `_before_2026_11_29`), the original wording is copied to `ContextPlease/INFRACTIONS.md`, and the section of this paper that covers the engine says what failed and why. A reproduced old claim keeps its wording and loses the suspicion.
""")
    a("### 2.3 The engine contract\n")
    a(f"An engine is a directory `modules/<name>/` with `manifest.json` (schema `valaquenta.plugin/1`, [`FORMAT.md`]({GH}FORMAT.md)), `maths.py` (pure functions), `tools.py` (an `EquationModule` subclass exposing `formulary()`), a wiki page in API style, a toolbox page generated by `tools/gen_toolbox.py`, and a notebook. `from ValaQuenta.__main__ import _register_all` registers every engine; `registry.run('<engine>.<equation>', params)` runs one equation. This contract is Convention A: the paper names it and points at the files.\n")
    a("### 2.4 How code appears in this paper\n")
    a("""The paper follows the conventions of the `cs-paper-code-conventions` skill, decided per component and not per paper. An established or long mechanism is named and the file is pointed at (Convention A, as the scikit-learn paper does). A short mechanism that is the contribution is shown as a numbered **Listing** extracted from the source by name, with its docstring removed and its statements verbatim, joined with exactly the constants it needs and executed cold in an empty namespace (Convention B). A session at a live evaluator is shown as a transcript with the prompt, so that the reader can retype it and see the same output (Convention D). Every number in a table is a fresh run, and `paper/make_paper.py --check` fails if the committed text drifts from what the engines print. No listing assumes the reader carried state forward from an earlier one: where a listing needs an earlier result, the value is restated.
""")
    a("### 2.5 The objects this paper uses, defined plainly\n")
    a("""- **Engine.** A directory under `modules/` that computes one family of results; the unit of this paper's sections.
- **Registry and formulary.** The registry holds every engine; an engine's `formulary()` lists its equations, each with a name, a display form, a confidence label, a flag saying whether the code was verified, and a function to run.
- **Clean House.** The author's housekeeping pass over a repository, one engine at a time: rerun everything, record each claim as holds, holds with change, fails, unrunnable or no machinery, withdraw (not delete) what fails, and rebuild what is missing. Its ledger is `CLEAN_HOUSE_LEDGER.md`.
- **ACA, AI construction artefact.** A result whose answer was supplied to the computation that produced it; the register is `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`.
- **Sedenion, zero divisor, box-kite.** The sedenions are the 16-dimensional algebra reached by doubling the reals, complex numbers, quaternions and octonions in turn; they contain nonzero numbers whose product is zero (zero divisors), organised in seven interlocking octahedra (the box-kites, de Marrais 2000) sharing 42 pairs (the assessors). Engines 1 and 5 to 7 live in this structure.
- **Ĥ_RB.** The operator the repository is named around, Ĥ_RB = Σ_p p^(−sigma_riemann) [ R̂_p ⊗ ∂̂_∂M + ∂̂†_∂M ⊗ B̂_p ], with the currents J_red and J_blue; engine 1.
- **d\\*.** A constant with four faces (0.24631 the Boundary, the renormalisation-group face, the taut face Ω/ln 10, and d*·ln 10); engine 0 holds all four values.
- **A_π, Ω_ζΣ, α.** A_π = W(1) = 0.5671 (the Lambert W fixed point), Ω_ζΣ = d* = 0.2463, α the fine-structure constant: the author's standing symbols (`@RCCM_SYMBOLS`).
""")
    a("### 2.6 Install\n")
    a("""```
git clone https://github.com/michaelrendier/ValaQuenta.git
cd ValaQuenta
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
python3 -m pytest tests -q
```

`requirements.txt` is in the repository and installs the same way on Linux, macOS and Windows; `INSTALL.md` lists the non-Python programs the repository calls (OpenSCAD, Blender, rsvg-convert and a browser for the galleries). The system Python of the author's machine is broken, so every command in this paper runs in the repository's own `.venv`. The notebooks under `notebooks/` are the executable form of each engine's results; the engineering paper itself is regenerated with `python3 paper/make_paper.py` and checked with `--check`.
""")
    a("### 2.7 Where the visuals are\n")
    a(f"""Every engine that has interactive pages has a gallery directory under `gallery/`, published at `https://michaelrendier.github.io/ValaQuenta/gallery/<engine>/` and listed together at [the engine gallery index]({PAGES_URL}index.html); each engine's section in this paper ends with a **Visualizations** list linking the pages. The pages are raw Canvas 2D or WebGL with no libraries and no network, and each page recomputes its numbers in the browser and compares them with the Python engine on load (the self-check line at its foot). A picture shows a structure; it is not evidence. The Clay Millennium Problems have a gallery of their own, [the Clay Millennium Problems gallery]({CLAY_URL}index.html), which is not part of the engine gallery index; it is listed on the central page of the author's repositories as a gallery in its own right. Locally, each gallery has a `serve_gallery.sh`.
""")
    # ── 3.0
    a("## 3. Engine 0 · `engine/constants.py` — the single source of constants `ESTABLISHED` (values) · `OURS` (names)\n")
    a(f"`engine/constants.py` ([source]({GH}engine/constants.py)) holds π, e, φ, τ, the three symbols and the four faces of d*. The author's ruling (2026-11-21, 2026-11-25) fixes the names: `ALPHA_FS` = α = 1/137.036 (fine-structure constant); `A_PI` = A_π = W(1) = 0.5671432904 (the Lambert W fixed point, Fermat side: inertia); `OMEGA_ZETA_SIGMA` = Ω_ζΣ = Ω_RZ = d* (Riemann side: entropy). `OMEGA_ZS` is kept as a deprecated alias of `A_PI`. `D_STAR` is always the value the code runs with, 0.24600; the other three faces are labelled and never substituted for it.\n")
    a(listing("the four faces of d*", "engine/constants.py: dstar_faces", [C.dstar_faces], "import math\nA_PI = 0.5671432904097838\nD_STAR = 0.24600\nD_STAR_TAUT = A_PI / math.log(10)\nD_STAR_LN10 = A_PI\nD_STAR_RG = 8\nD_STAR_STORY = 'Ainulindale/wiki/17_alpha_omega_d_star.md; ~/.clauderc_canonical_maths @RCCM_FOUR_DSTAR; FourthAgePapers/DStarRG'", "for k, v in dstar_faces().items():\n    print(k, v)"))
    a("The four faces chart ln(10) in radial complex spherical coordinates (Universal Native Space): d*_taut is the radial unit, d*_ln(10) the bridge between decimal and natural logarithm, d*_RG the centre (dimension 8, numeric value OPEN, no closed form). The closure d*_taut·ln10 = d*_ln(10) holds to 10⁻¹⁵ (`tests/test_h_rb_hat.py`). The working value's rounding residual is Δ = d*_ln(10) − d*·ln10 = " + f"{C.D_STAR_GAP:.12f}`:CALCULATED`; 1/(1000√2) = {1/(1000*math.sqrt(2)):.12f}, and Δ·1000·√2 = {C.D_STAR_GAP*1000*math.sqrt(2):.6f}.\n")
    a(f"**Standing rules (tooling).** `tools/dstar_block.py ENGINE [--apply]` audits and inserts the four-faces block; `tools/propagate.py ENGINE [--apply]` does so in every downstream file that uses the engine, skipping files with uncommitted changes and appending to `PROPAGATION_LEDGER.md`; a `post-commit` hook runs it for the engines a commit touched. Both are Convention A.\n")
    # ── 3.1
    a("## 4. Engine 1 · `h_rb_hat` — Ĥ_RB, the Noether Current Operator `THEORETICAL` (floor) · mechanisms `ESTABLISHED:CALCULATED`\n")
    a(f"Module [`modules/h_rb_hat/`]({GH}modules/h_rb_hat/): `maths.py` (the scalar operator, 16 equations), `oblique_sigma_rb.py` (the sigma_rb map), `sigma16.py` (exploratory), `tools.py` (`SigmaRBModule`). The operator, in the author's notation and in the code's:\n")
    a("```\nĤ_RB = Σ_p p^(−sigma_riemann) [ R̂_p ⊗ ∂̂_∂M + ∂̂†_∂M ⊗ B̂_p ]      R̂_p = xp (red_energy)      B̂_p = ½p² + ℘(x; g₂, g₃) (blue_energy)\nĤ_RB − Ĥ_BR = J_red + J_blue            J_red: the Noether current       J_blue: the Noether information current\n```\n")
    a("`Ĥ_RB` is the name in the mathematics; `0_RB` is the VAPMIP/Monad name of the same object as the Null Operator; `Σ_RB` is an older renotation that still appears in identifiers (`SigmaRBModule`, `sigma_rb_evaluate`; rename pending). The unified-field-theory readings are discussed per engine and are not made here.\n")
    # 3.1.1 scalar engine
    a("### 4.1 The scalar operator and its facets (`maths.py`) — Convention A\n")
    sf = data["scalar_facets_from_code"]
    a("`maths.py` is 1,127 lines: `geometric_coupling`, `euler_product`, `red_energy`, `blue_energy`, `sigma_rb_term`, `sigma_rb_evaluate`, `self_adjoint_demonstration`, six facet projections, `dark_matter_halo`, `precession_stroke`, `oblique_crank`, `trine_configuration`. A facet is a value of the real exponent sigma_riemann (Re s):\n")
    a("| facet | sigma_riemann | coupling sum (20 primes) `:CALCULATED` |\n|---|---|---|")
    for k, s0 in (("facet_general_relativity", "2"), ("facet_yang_mills", "1"), ("facet_navier_stokes", "1 (Im = 0)"), ("facet_quantum_mechanics", "½"), ("facet_riemann_zeta", "½")):
        a(f"| `{k}` | {s0} | {sf[k]:.10f} |")
    a("\nYang–Mills and Navier–Stokes share one value, and so do Quantum Mechanics and Riemann: at this level they are distinguished only by the imaginary part. Where Navier–Stokes is found in Ĥ_RB is the question equation space is built for; it is not answered here. Figures: gallery pages A2–A6, C1, C2.\n")
    # 3.1.2 sigma_rb map
    a("### 4.2 The sigma_rb map: ψ (16) in, sigma_rb (16) out — Convention B\n")
    a("The sedenion input ψ (16 real or native-complex components) goes in; the sedenion sigma_rb comes out. The pairing ⊕4 is 0↔4, 1↔5, 2↔6, 3↔7, 8↔12, 9↔13, 10↔14, 11↔15. The map is documented and tested in `ContextPlease/claude/scratchpad/2026-08-31_oblique-gear/` (7/7) and ported to the repository on 2026-11-25. `OURS`.\n")
    hdr = "SED = 16\nREP = (0, 1, 2, 3, 8, 9, 10, 11)"
    demo1 = ("import random\nr = random.Random(20260831)\npsi = [complex(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(16)]\n"
             "tilt, axis, s = tilt_axis(psi)\nprint('tilt', [round(x, 4) for x in tilt])\nprint('axis', [round(x, 4) for x in axis])\n"
             "print('max |sigma_rb[k+4] - conj sigma_rb[k]| =', max(abs(s[k ^ 4] - s[k].conjugate()) for k in range(16)))")
    a(listing("sigma_rb_map and tilt_axis", "modules/h_rb_hat/oblique_sigma_rb.py", [O.sigma_rb_map, O.tilt_axis], hdr, demo1))
    a("The output is two 8-vectors: `sigma_rb_tilt` = Re (⊕4-even, the driven part) and `sigma_rb_axis` = Im (⊕4-odd, the conserved anchor). The numbers are those recorded in `oblique_gear_output.txt` (2026-08-31). Sixteen components carry eight values; for a real ψ the output is real and still carries eight. Figures: R1, R2.\n")
    a(listing("a lone component is invisible; a ⊕4 pair is not", "modules/h_rb_hat/oblique_sigma_rb.py", [O.sigma_rb_map, O.p_red_blue, O.sigma_self], hdr,
              "import math\nlone = [0.0] * 16; lone[3] = 1.0\nprint('lone e3 : max |sigma_rb| =', max(abs(z) for z in sigma_rb_map(lone)), ' sigma_self =', sigma_self(lone)[0])\n"
              "for phase in (1.0, -1.0):\n    p = [0.0] * 16; p[3] = 1 / math.sqrt(2); p[7] = phase / math.sqrt(2)\n    nz = [k for k, z in enumerate(sigma_rb_map(p)) if abs(z) > 1e-12]\n    print('pair 3<->7, phase', phase, ': nonzero sigma_rb at', nz, ' sigma_self =', round(sigma_self(p)[0], 6))"))
    a("Cycling the input through the sedenion: every lone basis element sits at sigma_self = ½ with zero sigma_rb; a pair gives sigma_self = 1 (in phase) or 0 (antiphase) with support on exactly that pair (figure R3).\n")
    # 3.1.3 sigma_self and 1+7
    a("### 4.3 sigma_self and the 1 + 7 split — Convention B\n")
    a(listing("sigma_self = ½ + Σ tilt/(p_red + p_blue)", "modules/h_rb_hat/oblique_sigma_rb.py", [O.sigma_rb_map, O.tilt_axis, O.p_red_blue, O.sigma_self], hdr,
              demo1.split("tilt, axis, s")[0] + "tilt, axis, s = tilt_axis(psi)\nss, red, blue = sigma_self(psi)\nprint('sigma_self            =', round(ss, 9))\nprint('1/2 + sum(tilt)/(r+b) =', round(0.5 + sum(tilt) / (red + blue), 9))\n"
              "m = sum(tilt) / 8\nprint('tilt = mean', round(m, 5), '+ 7 struts', [round(x - m, 3) for x in tilt])"))
    a("sigma_self is the scalar point-shadow of the 16-vector: it keeps the mean of the tilt (one value) and discards seven struts. sigma_self = ½ exactly when Σ tilt = 0.\n")
    # 3.1.4 gear and balance
    a("### 4.4 Gear rotation and balance — Convention B\n")
    a(listing("rot_pair, balance_angle, balanced", "modules/h_rb_hat/oblique_sigma_rb.py", [O.sigma_rb_map, O.tilt_axis, O.p_red_blue, O.sigma_self, O.rot_pair, O.balance_angle, O.balanced],
              hdr + "\nimport math",
              demo1.split("tilt, axis, s")[0] + "t0, a0, _ = tilt_axis(psi)\nj = REP[2]\nth = 0.7\nt1, a1, _ = tilt_axis(rot_pair(psi, j, th))\nd2 = abs(psi[j]) ** 2 - abs(psi[j ^ 4]) ** 2\n"
              "print('axis[j] before, after rotation :', round(a0[2], 9), round(a1[2], 9))\nprint('tilt[j] after, law cos2t*tilt + 0.5 sin2t*d2 :', round(t1[2], 9), round(math.cos(2 * th) * t0[2] + 0.5 * math.sin(2 * th) * d2, 9))\n"
              "b = balanced(psi)\nprint('after balanced(): sum tilt =', round(sum(tilt_axis(b)[0]), 12), ' |axis| before/after =', round(math.hypot(*a0), 9), round(math.hypot(*tilt_axis(b)[1]), 9), ' sigma_self =', round(sigma_self(b)[0], 9))"))
    a("The axis of a rotated pair does not change; the tilt follows cos2θ·tilt + ½ sin2θ·(|ψ_j|² − |ψ_{j⊕4}|²). Rotating every pair to its zero-tilt angle gives Σ tilt = 0, sigma_self = ½ and an unchanged |axis|. Figures: R4–R6.\n")
    # 3.1.5 strut blindness
    a("### 4.5 Strut-blindness and the onset residual Δ — Convention D\n")
    a(f"Δ = A_π − d*·ln10 = {D:.12f}. Typed into the tilt as the mean across the eight struts with each pair energy fixed at E, sigma_self does not depend on how the tilt is distributed:\n")
    a(listing("sigma_self = ½ + Δ/E for any strut distribution", "modules/h_rb_hat/oblique_sigma_rb.py", [O.sigma_rb_map, O.p_red_blue, O.sigma_self, O.embed_tilt, O.onset_residual],
              hdr + "\nimport math\n\n\nclass _C:  # stands in for ValaQuenta.engine.constants\n    A_PI = 0.5671432904097838\n    D_STAR = 0.24600", "import random\nr = random.Random(0)\nD = onset_residual()\nfor n in range(3):\n    t = [r.uniform(-0.3, 0.3) for _ in range(8)]\n    m = sum(t) / 8\n    t = [x + D - m for x in t]\n    print('distribution', n, ': sigma_self =', round(sigma_self(embed_tilt(t, 1.0))[0], 12), '  1/2 + Delta =', round(0.5 + D, 12))"))
    a("The result lies on the sigma_riemann = ½ facet. The string / M-theory route recorded for Δ is the sigma-stratum argument (11 = 4 + 7, G₂), a different object from sigma_rb; feeding Δ into the tilt does not reach it (Ainulindale wiki 123 §2). The claim, made in earlier sessions by other models, that string theory is found at Δ in Ĥ_RB is **not reproduced** here: the repository defines no string observable to compute at Δ. `OPEN`.\n")
    a("**The rectifier law.** For the energy-unnormalised embedding ψ[k] = ±√|tilt_k|, sigma_self = ½ + 4Δ/Σ|Δ + λu_k|: flat (sigma_self = 1) below the first sign flip, then falling as 1/λ (log–log slope −1.00 over λ = 10²…10⁵; `tests/test_h_rb_hat_oblique.py::test_rectifier_law_slope`). Figure R8.\n")
    # 3.1.6 flow
    a("### 4.6 The gear flow: sigma_self = ½ is a saddle — Convention A (+ D)\n")
    a(f"`run_train` drives each pair by its own tilt. A midpoint integrator from the balanced state plus 10⁻⁹ noise grows exponentially with Lyapunov rate **{data['doc']['lambda']:.2f} per unit flow time** `:CALCULATED` (recorded 6.1 on 2026-08-31, `ANOMALY_CHASE.md`; test accepts 5.5–6.7); from a generic ψ the flow converges to Σ tilt = 0; |axis| is constant on both branches. Balance is a hyperbolic fixed point (a saddle), not a rest state. Figure R9.\n")
    # 3.1.7 chladni
    a("### 4.7 The hypercomplex Laplacian (TuringStack) — Convention A\n")
    a(f"The left-multiplication matrix L_w of the T₃₂/GF(2) algebra is the hypercomplex Laplacian; the trace-Laplacian Δ(w) = w·0xFFFFFFFF is zero exactly when w is nilpotent (`TuringStack/udeo_crypto/hypercomplex_laplacian.py`, `trace_laplacian`). SHA-1's five IV constants have spectral distance 0, its four round constants 32. The 496 composite bonds e_i + e_j of T₃₂ were regenerated from the engine: {sum(1 for r in data['chladni_496']['popcount'] for v in r if v == 0)} of 246,016 ordered pairs have product 0 (the figure legend of `sha1_chladni_stability.png` reports 7,440; the difference is not traced). Figures D1–D3. Method 2 of `TuringStack/RSA/RSA_DEMO.py` reads Ĥ_RB and Ĥ_BR as left- and right-multiplication by an element of T₂₅₆ and Δ = L − R as the J₂ asymmetry operator; it is an exploratory reading, scored at chance as a key-recovery method.\n")
    # 3.1.8 exploratory lifts
    a("### 4.8 Exploratory lifts (`sigma16.py`) — what they are and what they found\n")
    a("While preparing this draft the model wrote two lifts of the scalar Ĥ_RB to a sedenion input before reading the documented map: lift A (p^(−sigma_rb)·[E_red + E_blue] with sedenion exponential) and lift B (Ĥ_RB = L_C, Ĥ_BR = R_C with C = Σ p^(−sigma_rb)). They are **not** the documented sigma_rb map and are kept as exploratory data. Calculated under those definitions: L_C − R_C = β·ad_û exactly (β the imaginary part of the Dirichlet sum), so Ĥ_RB = Ĥ_BR for a real input; exactly 84 of the 210 directions (e_i ± e_j)/√2 are zero divisors (L nullity 4, ad rank 10) and the 15 basis directions are one class; |β| = c₁τ with c₁ = Σ p^(−½) ln p = 12.2034, with no feature at Δ. Figures S1–S7.\n")
    # 3.1.9 failures
    a("### 4.9 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| VQ-9 | `sigma_rb_term.balance` = E_red − E_blue contains no sigma_riemann; the docstring says it vanishes on the critical line. Identical at sigma_riemann = ½, 1, 2 (`tests/test_h_rb_hat_sigma16.py`) | open; not changed |\n"
      "| VQ-7 | `Σ_RB` identifiers (`SigmaRBModule`, `sigma_rb_evaluate`) predate the notation ruling | rename pending the author |\n"
      "| X-9 | the L_(I\\|O) integrand J_red·J_blue = e^(−E) is constant in sigma_riemann; the claimed maximum at ½ does not follow (figure B3) | open |\n"
      "| J_green sign | two conventions: J_red + J_blue + J_green = 0 and J_red + J_blue = J_green (opposite sign of J_green) | recorded (Ainulindale wiki 14 §2) |\n"
      "| strings at Δ | not reproduced; no observable defined | open |\n"
      "| 4 tests | `tests/test_registry.py`, `tests/test_docstrings.py` fail identically with and without this pass's changes | queued |\n"
      "| statistics | σ_self recorded 0.500707357179 in 2026-09-23; this paper's 0.500707357533 = ½ + Δ | recorded in wiki 123 |\n")
    a("The first four rows are failures of the code or its record and they stay in the paper as results. Pages not built: vortex lattice, regularity indicator, rename timeline, Fano channel view, Chladni at other scales (gallery `Pending`).\n")
    # ── 3.2 constants
    a("## 5. Engine 2 · `constants` — Tier 0: π, φ, e, √, i, A_π, α, d\\*, Λ read at their σ-facets `ESTABLISHED` (identities) · `THEORETICAL` (floor: α and the outputs reading)\n")
    a(f"Module [`modules/constants/`]({GH}modules/constants/) (0.130): eleven argument-free equations, one per constant plus `euler_identity` and `all_constants`, each returning the value with its σ-facet and a derivation chain. Convention A: the file is 1,300 lines; the page points at it. Two rulings from the record apply. **The identities are ESTABLISHED; the reading that the constants are outputs rather than inputs is THEORETICAL** (Ainulindale wiki 22 §6: π enters through the 2/π prefactor, i through the complex plane, e through the exponential flow, φ through the recursion; the derivations rewrite those inputs, they do not remove them), so the engine's confidence floor is THEORETICAL, set by `derive_alpha_fermat`. **`derive_d_star` returns the four faces** from `engine/constants.py` (§3); an earlier reading as a Cayley-Dickson tower sum d*_ℝ+d*_ℂ+d*_ℍ+d*_𝕆 → ln 10, and the label \"BAO first acoustic peak\" on d\\*·ln 10 = 0.56644, are withdrawn and named in the function's `superseded` key. What remains of that arithmetic is the working value's rounding residual, A_π − d\\*·ln 10 = {C.D_STAR_GAP:.6f}.\n")
    a(transcript("the four faces, read through the engine (executed cold)", "from ValaQuenta.modules.constants.maths import derive_d_star\nr = derive_d_star()\nprint({k: v['value'] for k, v in r['faces'].items() if isinstance(v, dict)})\nprint(r['residual']['A_π − d*·ln10'], r['confidence'])"))
    # ── 3.3 t32_nilpotency
    a("## 6. Engine 3 · `t32_nilpotency` — Hyperwebster address, T32/GF(2) multiplication, the square law `ESTABLISHED:CALCULATED` (primitives, law, detector) · uses `OPEN`\n")
    a(f"Module [`modules/t32_nilpotency/`]({GH}modules/t32_nilpotency/) (0.130): `maths.py` (15 public names), `tools.py` (`T32NilpotencyModule`, three equations: `prime_nilpotency_report`, `radical_census`, `nilpotency_control`). One verified implementation of the primitives, imported by `hypergon_constructibility` and by `FourthAgePapers/FermatMonster/engine/fermat_monster_engine.py` instead of being copied (an earlier pair of copies each carried a transcription bug, §6.6). The code flow chart derived from the source is [`docs/flowcharts/t32_nilpotency_flow.svg`]({GH}docs/flowcharts/t32_nilpotency_flow.svg); the interactive pages are in §6.5.\n")
    hw_hdr = "_HW_CHARS = " + repr(T32._HW_CHARS) + "\n_HW_IDX = {ch: i for i, ch in enumerate(_HW_CHARS)}\n_HW_N = len(_HW_CHARS)"
    a("### 6.1 The address: `hw_address`, `hw_to_t32` — Convention B\n")
    a("A decimal string is read as a bijective base-97 number over a 97-character QWERTY-row table (digits '1'…'9','0' have indices 1…10); the 0-based address is cut to its low 32 bits, which is the word. The table is copied by `repr()` from the module, not retyped.\n")
    a(listing("integer → Hyperwebster address → 32-bit word", "modules/t32_nilpotency/maths.py: hw_address, hw_to_t32", [T32.hw_address, T32.hw_to_t32], hw_hdr,
              "for n in (2, 11, 101, 99991):\n    print(n, hw_address(n), hex(hw_to_t32(n)))"))
    a("The mapping from integers to words is not injective once the address passes 2³² ≈ 4.3·10⁹: the largest five-digit address is below it (0.21 · 2³²) and every six-digit integer is above it (at least 2·97⁵ ≈ 1.7·10¹⁰), so the words of integers of six or more decimal digits are truncated. The windows of §6.4 stop at five digits and are not affected.\n")
    a("### 6.2 The multiplication: `t32_mul` — Convention B, with the whole small table (F)\n")
    a("Cayley-Dickson doubling over GF(2): a word of d bits is a pair of words of d/2 bits, and (a₁, a₂)(b₁, b₂) = (a₁b₁ ⊕ b₂a₂, b₂a₁ ⊕ a₂b₁), with the one-bit product being AND. This is the construction that gives ℝ → ℂ → ℍ → 𝕆 → 𝕊 over the reals, one doubling further, over a field of two elements.\n")
    a(listing("Cayley-Dickson multiplication over GF(2), and the whole table at d = 2", "modules/t32_nilpotency/maths.py: t32_mul", [T32.t32_mul], "",
              "for a in range(4):\n    print(' '.join(str(t32_mul(a, b, 2)) for b in range(4)))"))
    a("The whole d = 2 table is the exhaustive small case: four words, 16 products, 1 ordered pair of nonzero zero divisors (a = b = 3, since 3·3 = 0). At d = 4 there are 25 such pairs and at d = 8 there are 2,689; the algebra is commutative at d = 2, 4, 8 (checked for every pair, `tests/test_t32_nilpotency.py`).\n")
    a("### 6.3 The square law and the detector: `square_class`, `trace_laplacian`, `radical_census` — Convention B, then D\n")
    a("Every word w satisfies w·w ∈ {0, e₀} (e₀ is the word 1): w is nilpotent, or an involutory unit. The detector Δ(w) = w·𝟏, with 𝟏 the all-ones word, vanishes exactly when w·w = 0. 𝟏 is not an annihilator (e₀·𝟏 = 𝟏); the earlier lemma that it is, in the UDEO white paper, is retracted (2026-08-22).\n")
    a(listing("the square law, the detector, the census", "modules/t32_nilpotency/maths.py: ones, trace_laplacian, square_class, radical_census", [T32.t32_mul, T32.ones, T32.weight_parity, T32.trace_laplacian, T32.square_class, T32.radical_census], "",
              "for d in (2, 4, 8):\n    print(radical_census(d))\nimport random\nr = random.Random(1)\nws = [r.getrandbits(32) for _ in range(20000)]\nprint('d = 32, 20000 words: detector mismatches =', sum((trace_laplacian(w) == 0) != (square_class(w) == 'nilpotent') for w in ws), '; classes', sorted({square_class(w) for w in ws}))\nprint('d = 32: w*w == weight_parity(w) for all', all(t32_mul(w, w) == weight_parity(w) for w in ws), '; w*1 == parity*ones for all', all(trace_laplacian(w) == (ones(32) if weight_parity(w) else 0) for w in ws))"))
    a("**The rule behind the law, found by chasing the two-digit anomaly of §6.4 to its source** (`:CALCULATED`): w·w = (number of 1 bits of w, mod 2)·e₀. A word is nilpotent exactly when it has an even number of 1 bits. The weight parity is a ring homomorphism to GF(2) (parity(a·b) = parity(a)·parity(b), every pair at d ≤ 8), Δ(w) = parity(w)·𝟏, and the radical is its kernel: the even-weight words, closed under XOR, of dimension d − 1. Checked exhaustively at d ≤ 16 (every pair at d ≤ 8) and on 20,000 words at d = 32; not proved here. (An earlier draft of this section said no closed form was known; that is withdrawn, ledger X-63.) The nilpotency indicator of a Hyperwebster word is therefore the Thue-Morse sequence of the address.\n")
    a("### 6.4 The prime words and the control: `nilpotency_window`, `matched_prime_control` — Convention D\n")
    a("The earlier page compared the five Niemeier-gap primes (11, 17, 31, 47, 59), all nilpotent, with a \"70 % baseline\" that was the observed rate of the other Moonshine primes. That is not a chance rate. By the square law a random word is nilpotent half the time; the controls below are the magnitude-matched kind that the factoring use of this mechanism had failed (`hypergon_constructibility`).\n")
    nh = ("from typing import List\n" + hw_hdr)
    a(listing("primes against composites by decimal length, and the prime-matched control", "modules/t32_nilpotency/maths.py: sieve, t32_mul, is_nilpotent, hw_address, hw_to_t32, nilpotency_window, matched_prime_control",
              [T32.sieve, T32.t32_mul, T32.is_nilpotent, T32.hw_address, T32.hw_to_t32, T32.nilpotency_window, T32.matched_prime_control], nh,
              "for lo, hi in ((10, 100), (100, 1000), (1000, 10000)):\n    w = nilpotency_window(lo, hi)\n    print(lo, hi, {k: (v['nilpotent'], v['n']) for k, v in w.items() if isinstance(v, dict)})\nprint(matched_prime_control([11, 17, 31, 47, 59]))"))
    a("Reading, `:CALCULATED`: from three digits up, primes and composites are both nilpotent about half the time (over 2…100,000: primes 49.1 %, composites 50.0 %); the excess in the 16 sedenion basis primes (11 of 16) and the 15 Moonshine primes (12 of 15) is the two-digit window (primes 17/21, composites 29/69, composites ending 1, 3, 7, 9 only 4/15; for that one 90-number table the one-sided hypergeometric P is 0.0016, a window chosen after looking, so a look-elsewhere number). Against random primes up to 59, five of five is not rare (P = 0.127, 1 in 8, against 1 in 32 for random words); 12 of 15 Moonshine primes in a pool of 20 has P(≥ 12) = 0.36. The 16 sedenion basis primes are every prime up to 53, so their own control is vacuous. Why three digits wash the effect out is open; the author's reading, that three digits carry the three-part structure (inclination, declination, distance; Add:Scale:Sign), is consistent with the data and untested. Post-Hoc: Mauduit and Rivat (2010) find the binary digit sum of primes equidistributed; the address here is not the prime, so that is a parallel, not a proof. The same correction reaches `fermat_monster_engine.t32_nilpotency_check`, which now reports the baseline and the control.\n")
    a("### 6.5 Interactive visualizations\n")
    a("`gallery/t32_nilpotency/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/t32_nilpotency)): five pages, raw Canvas 2D, no libraries, no network. Each page is generated from one chrome by `build_pages.py`, carries an *About this visual* panel (what it is, how to read it, what it shows, what it does not show, the numbers to check), names its GitHub sources and cites its literature, and **checks its JavaScript port against the Python engine on load** (the page prints the result). The self-check caught one real fault on its first run: large integers in the baked data lost precision when parsed as JavaScript numbers (10 of 12 addresses matched); the addresses are now baked as strings.\n")
    a("| page | shows | measured on load |\n|---|---|---|\n| `canvas2d_radical_split.html` | every word of the algebra, blue nilpotent, orange involutory | d = 8: 128 \\| 128 (Python census matches) |\n| `canvas2d_square_law_detector.html` | w² and Δ(w) = w·𝟏 as two rows, a calculator for any word to 32 bits, a live 20,000-word test | 0 mismatches |\n| `canvas2d_prime_words.html` | prime → address → 32-bit word, the baseline beside the count, the character table | 11/16 and 12/15; control P(5 of 5) = 0.127 |\n| `canvas2d_primes_vs_composites.html` | nilpotent rate by decimal length, the 90 two-digit numbers, any window with its hypergeometric P | five lengths match Python |\n| `canvas2d_zero_divisor_pairs.html` | the a·b = 0 matrix | 1, 25, 2,689 pairs at d = 2, 4, 8 |\n")
    a("### 6.6 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| copies | two transcription bugs in a first copy of this code (a placeholder `hw_to_t32` claimed to match; a character table retyped from memory), caught only by raw-number mismatches | closed: one implementation, imported; the origin `TuringStack/RSA/fermat_sedenion_test.py` now points here |\n"
      "| baseline | the 70 % chance baseline for the gap primes was an observed rate | withdrawn; ledger X-60; control in §6.4 |\n"
      "| lemma | 𝟏 a global annihilator; the SHA-1 IVs a \"closed zero-ideal\" | retracted; the two `sha1_demonstration.md` copies still carried it until 2026-11-26 (ledger X-61) |\n"
      "| name | GenerationalLineage's `t32_nilpotency` toolset means a different \"nilpotent\" (an address ending in a zero digit) | note added in both places (ledger X-62) |\n"
      "| factoring | the mechanism as a factoring signal failed a magnitude-matched control | ARTIFACT (`hypergon_constructibility`); untouched here |\n"
      "| range | an excess of nilpotent primes exists only in the two-digit window (P = 0.0016 for that table, chosen after looking) | why three digits wash it out is open |\n"
      "| closed form | the class of a word was said to have no rule on its bits | wrong: weight parity (ledger X-63) |\n"
      "| truncation | the address is cut to 32 bits, so integers of six or more decimal digits (address above 2³²) are not distinguished by their word | stated; limits the use above |\n"
      "| tuning | Tuning-the-Engine phase 19 (2026-06-30) states a +26 pp nilpotent bias of primes against a 50 % baseline | never edited; ledger X-60 is its correction |\n"
      "| tests | `tests/test_registry.py` and `tests/test_docstrings.py` fail with and without this engine's changes | queued |\n")
    # ── engine 4
    a("## 7. Engine 4 · `hypergon_constructibility` — Gauss-Wantzel over the sixteen positions, the Niemeier gap `ESTABLISHED` (theorem) · `OURS`/`THEORETICAL` (its readings)\n")
    a(f"Module [`modules/hypergon_constructibility/`]({GH}modules/hypergon_constructibility/) (0.200): `maths.py` (14 public names), `tools.py` (`HypergonConstructibilityModule`, seven equations), tests `tests/test_hypergon_constructibility.py` (9). It asks which of the sixteen sedenion basis positions, each tied to a prime, are regular polygons one can construct, whether the nilpotency of §6 separates real factor pairs from random ones, and what is a theorem and what only arithmetic in the \"N-shape\" claim of `FourthAgePapers/FermatMonster`. The Gamma function reaches this engine through the n-ball in `bell_curve` (§7.5).\n")
    a("### 7.1 Gauss-Wantzel over the sixteen positions: `is_constructible`, `sedenion_hypergon_sweep` — Convention A for the theorem, B for the table (F)\n")
    a("A regular n-gon is constructible with straightedge and compass exactly when n = 2^k times a product of distinct Fermat primes (Gauss 1801, Wantzel 1837; `ESTABLISHED`, cited, not re-derived). The code applies it to the sixteen primes 2 … 53 and prints all sixteen rows, the exhaustive small case.\n")
    hg_hdr = "KNOWN_FERMAT_PRIMES = {3, 5, 17, 257, 65537}\nPRIMES16 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]"
    a(listing("the sixteen hyper-N-gons", "modules/hypergon_constructibility/maths.py: is_fermat_prime, is_power_of_two, sedenion_hypergon_sweep", [HG.is_fermat_prime, HG.is_power_of_two, HG.sedenion_hypergon_sweep], hg_hdr,
              "sweep = sedenion_hypergon_sweep()\nfor r in sweep['rows']:\n    print(r['channel'], r['prime'], 'constructible' if r['constructible'] else 'hole')\nprint(sweep['constructible_count'], 'of 16 constructible')"))
    tot = HG.totient_constructibility_check(70000)
    a(f"4 of 16 are constructible (e0 = 2, e1 = 3, e2 = 5, e6 = 17). The list of five Fermat primes is an input, so the engine also runs the theorem the other way, with no list: the n-gon is constructible exactly when Euler's φ(n) is a power of 2. `totient_constructibility_check` compares the two for every n up to 70,000: {len(tot['mismatches'])} disagreements, {tot['constructible']} constructible n ≥ 3 (`:CALCULATED`). The five known Fermat primes are therefore complete to 70,000; whether there are more is open.\n")
    a("### 7.2 The Niemeier gap: `niemeier_root_systems`, `niemeier_gap_theorem` — Convention B, then E\n")
    a("The claim under the N-shape is one finite fact about the numbers 24 and 16. Take every A/D/E root system of rank 24 whose irreducible components all have one Coxeter number h (A_n has h = n + 1, D_n has 2n − 2, E6, E7, E8 have 12, 18, 30). There are exactly 23 (Niemeier 1973; the Leech lattice has none). Reduce h modulo 16, the number of sedenion places.\n")
    a("**Theorem** (`ESTABLISHED`, proof below, and checked by the listing). h mod 16 is never 1, 11 or 15.\n")
    a("*Proof.* D_n and E_n have even Coxeter number, so an odd h forces every component to be A_(h−1); k copies of A_(h−1) have rank k(h − 1) = 24, so (h − 1) divides 24. The divisors of 24 are 1, 2, 3, 4, 6, 8, 12, 24, which give the odd h = 3, 5, 7, 9, 13, 25, congruent to 3, 5, 7, 9, 13, 9 modulo 16. An even h is never congruent to an odd residue. Hence the odd residues 1, 11, 15 are never reached. ∎\n")
    a("The listing does not type in the 23: it generates them from the defining condition (a coin-change over the components with a given h) and then checks each step of the proof against what it found.\n")
    a(listing("the 23 Niemeier root systems, generated, and the gap", "modules/hypergon_constructibility/maths.py: _components, niemeier_root_systems, niemeier_gap_theorem",
              [HG._components, HG.niemeier_root_systems, HG.niemeier_gap_theorem], "from typing import Any, Dict, List, Tuple",
              "t = niemeier_gap_theorem()\nprint(t['count'], 'root systems; h =', t['h_values'])\nprint('residues reached mod 16:', t['residues_reached'])\nprint('gap:', t['gap'])\nprint('odd h from (h-1) | 24:', t['proof']['odd_h_from_divisors'], '; odd h found:', t['proof']['odd_h_found'])\nprint('theorem holds:', t['theorem_holds'])"))
    a("The same construction at another rank has a different gap (`tests/test_hypergon_constructibility.py`): the gap is a fact about 24 and 16, not about root systems in general. The earlier argument in `FermatMonster` reached the same conclusion through mixed-h examples such as A₁₆A₇, which are not Niemeier root systems; it is replaced by the proof above (ledger X-65).\n")
    a("### 7.3 The Moonshine fill and its control — Convention D\n")
    a("The 15 primes that divide the order of the Monster (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 47, 59, 71; Ogg 1975) fall in the gap residues: 17 → 1; 11, 59 → 11; 31, 47 → 15. That is arithmetic on a published list. Whether it means anything is what the control asks, exactly and without sampling: every 14-subset of the 19 odd primes up to 71.\n")
    a(transcript("the fill and the exact control", "from ValaQuenta.modules.hypergon_constructibility import maths as hg\nfill = hg.moonshine_gap_fill()\nprint(fill['by_residue'])\nprint('gap filled:', fill['gap_filled'], '; all eight odd residues:', fill['odd_residues_all_covered'])\nc = hg.moonshine_fill_control()\nprint(c)\nprint('cover the gap: %.1f%%; cover all eight odd residues: %.1f%%' % (100 * c['p_cover_gap'], 100 * c['p_cover_all_odd']))"))
    a("`:CALCULATED`: 68 % of prime sets of that size cover the gap, so the fill is what a set that size does anyway. The statements \"the N-shape is Fermat's forbidden zone at e_k\" and \"generalized Fermat is the 71 holomorphic c = 24 theories\" have no definition in code and stay `THEORETICAL`; coverage of sixteen residues by 71 objects is not an identification (Schellekens 1993 gives the 71). The established meeting place of the generalized Fermat equation x^p + y^q = z^r and the ADE classification is the spherical signatures (2,2,n), (2,3,3), (2,3,4), (2,3,5) (Darmon–Granville 1995; Beukers 1998). It is the natural candidate for a definition and is not yet built.\n")
    a("### 7.4 The factoring test, explained — Convention D\n")
    a("`verify_nilpotent_split_conjecture` re-tests the old claim that the actual prime factors p, q of a composite sit in the nilpotent locus of §6 more than chance. Close pairs look elevated, far-apart pairs and a random control do not; the verdict is `ARTIFACT`. What is new is where the elevation comes from.\n")
    a(transcript("what the close pairs are made of", "from ValaQuenta.modules.hypergon_constructibility import maths as hg\nv = hg.verify_nilpotent_split_conjecture()\nfor k in ('close_prime_pairs', 'far_apart_prime_pairs', 'random_pair_control', 'close_pairs_distinct_primes'):\n    print(k, v[k])\nprint(v['survives_magnitude_matched_control'])"))
    a("The 110 close pairs are built from 25 distinct primes (7 to 107), each counted with the next nineteen, so the pairs are not independent draws; 18 of the 25 are nilpotent (72 %, P = 0.022 by a fair coin). They are the shortest Hyperwebster addresses, and among the one-digit numbers the odd primes are 18 of 23 nilpotent against 8 of 24 odd composites (hypergeometric P = 0.0022, `:CALCULATED`). That is the same small-number excess as §6.4 and, like it, a property of the address map: by the square law far-apart primes sit at 50 %, and they do (45–47 %). Why the odd primes of one digit have even weight is the open chase of ledger X-64.\n")
    a("### 7.5 The n-ball and the Gamma function: `bell_curve.nball_volume`, `nsphere_area`, `nball_peak` — Convention B\n")
    a("Gamma reaches this engine as the bookkeeping of a hypersphere. The Gaussian integral of e^(−|x|²) over R^n is (√π)^n; in spherical coordinates it equals (S/2)·Γ(n/2), where S is the area of the unit sphere. So S(n) = 2π^(n/2)/Γ(n/2) and the unit ball has volume V(n) = π^(n/2)/Γ(n/2 + 1) = S(n)/n, for every real n (`ESTABLISHED`). At n = 2 these are π and 2π, the circle. The three functions live in `bell_curve` because that engine is the one stdlib-only home of the special functions (`math.lgamma`), and every engine that uses Gamma imports it from there.\n")
    a(listing("the unit n-ball and its peak", "modules/bell_curve/maths.py: nball_volume, nsphere_area, nball_peak", [BC.nball_volume, BC.nsphere_area, BC.nball_peak], "import math",
              "for n in (1, 2, 3, 8, 16):\n    print(n, round(nball_volume(n), 6), round(nsphere_area(n), 6))\nprint('V peaks at n =', round(nball_peak('volume'), 7), '; S peaks at n =', round(nball_peak('area'), 7))"))
    a("`:CALCULATED`: V peaks at n = 5.2569464 (V = 5.2778) and S at n = 7.2569464; a 16-dimensional ball has volume 0.2353, less than the disc. 5.2569 is the \"n* ≈ 5.257\" of the Ainulindalë texts; its identification with the BAO freeze point stays `THEORETICAL` (ledger X-67). The poles of Γ at 0, −1, −2, … are part of the function, with residues (−1)^k/k!, and are drawn, not clipped away.\n")
    a("### 7.6 Interactive visualizations and the code flow chart\n")
    a("`gallery/hypergon_constructibility/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/hypergon_constructibility)): four pages, raw Canvas 2D, no libraries, no network, each with an *About this visual* panel and a self-check that recomputes its numbers in the browser and compares them with the Python engines (Gamma, the n-ball, the 139 constructible n ≤ 70,000, the 23 root systems and their gap).\n")
    a("| page | shows | measured on load |\n|---|---|---|\n| `canvas2d_ring.html` | the sixteen primes round the sedenion ring, blue constructible, orange hole; the polygon and the φ test for any n | 4 of 16; 139 constructible n ≤ 70,000 |\n| `canvas2d_niemeier_gap.html` | the 23 root systems by h mod 16, the Moonshine primes, the exact control, the rank switch | 23 systems, gap {1, 11, 15}; 68.0 % and 45.4 % |\n| `canvas2d_nball.html` | V and S at every real n, the sedenion dimensions, the peaks, \\|Γ\\| with its poles | peaks 5.256946 and 7.256946; Gamma to 10 digits at 8 points |\n| `canvas2d_frame3d.html` | an orthographic 3D frame: the curve in (n, V, S) and the gap as bars, with `hypergon_frame.scad` and two renders | the curve passes (2, π, 2π) |\n")
    a("The code flow chart of the engine is derived from the source by `ast` (`docs/flowcharts/hypergon_constructibility_flow.svg`): the registry class at the left, the seven equations, the Gauss–Wantzel helpers behind them and, in the right lane, the three functions of `t32_nilpotency` the factoring test calls.\n")
    a("### 7.7 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| N-shape | \"Fermat N-shape theorem — ESTABLISHED\" stood in the to-do lists with a proof argued through non-Niemeier examples | the Niemeier gap is a theorem with a four-line proof and an enumeration; the Fermat reading is `THEORETICAL` (ledger X-65) |\n"
      "| Moonshine | the fill of the gap by Moonshine primes was offered as support | 68 % of prime sets of that size do it (ledger X-66) |\n"
      "| pairs | the +26 points of close prime pairs counted 25 primes 110 times | corrected in the engine (ledger X-64) |\n"
      "| one digit | odd primes below 97 are 18/23 nilpotent against 8/24 odd composites (P = 0.0022) | open; shares its cause with the two-digit excess of §6.4 |\n"
      "| Gamma | the n-ball peak was quoted as 5.257 in several texts without code | computed in `bell_curve` 1.2; its BAO reading is `THEORETICAL` (ledger X-67) |\n"
      "| `vev` | `witches_hat.lagrangian_sm(vev=…)` accepts a vacuum expectation value it never uses (the brim radius is √(μ²/λ)) | documented; the Witch's Hat paper will settle it |\n"
      "| range | the totient check runs to 70,000 and the Fermat list is complete there only | stated; 2^32 + 1 = 641 · 6,700,417 is the next candidate |\n")
    # ── engine 5
    a("## 8. Engine 5 · `box_kite` — the 42 assessors, the seven box-kites, the associator and the labelled group `ESTABLISHED` (de Marrais) · `OURS` (the enumerations)\n")
    a(f"Module [`modules/box_kite/`]({GH}modules/box_kite/) (0.4): `maths.py` (the Cayley–Dickson table by doubling and everything derived from it), `tools.py` (`BoxKiteModule`), tests `tests/test_box_kite.py` (9), notebook `notebooks/engines/15_box_kite.ipynb`. The zero-divisors of the sedenions (the 16-dimensional Cayley–Dickson algebra) come in 42 planes called assessors, which fall into seven octahedral families, the box-kites (de Marrais 2000, `ESTABLISHED`; first named for these objects there). The engine derives all of it from the multiplication table: nothing is read from the literature, which is used as a check. Its distinguishing rule is that e₀ lies outside the geometry it generates.\n")
    a("### 8.1 The table, the associator and the census — Convention B\n")
    a("The product is built by doubling: a pair (a, b) of elements of the lower algebra multiplies as (a, b)(c, d) = (ac − d̄b, da + b c̄). Listing 14 is the doubling written as a function on indices (e_i · e_j = ± e_k), then the associator [e_i, e_j, e_k] = (e_i e_j) e_k − e_i (e_j e_k) the engine calls the curvature, then its census over all 16³ triples.\n")
    bk_hdr = "from typing import Dict, Tuple"
    a(listing("the sedenion table by doubling, the associator, the census", "modules/box_kite/maths.py: cd_multiplication_table, basis_mul, is_zero, associator, associator_census",
              [BKM.cd_multiplication_table, BKM.basis_mul, BKM.is_zero, BKM.associator, BKM.associator_census], bk_hdr,
              "_SED_TABLE, SEDENION_DIM = cd_multiplication_table(4)\nprint(basis_mul(1, 2), basis_mul(2, 1))\nprint(basis_mul(1, 9), basis_mul(9, 1))\nprint(associator_census())"))
    a("`:CALCULATED`: 1848 of the 4096 basis triples do not associate, and every one of them has norm exactly 2. The octonion block (all three indices below 8) is not flat: 168 of its 512 triples bend (the ordered triples of distinct imaginary units that do not lie on a Fano line); an earlier plan for the pictures called it flat, which the census does not support (ledger X-69). `tests/test_box_kite.py` checks the table against an independent recursive Cayley–Dickson product.\n")
    a("### 8.2 The counts, derived — Convention D\n")
    a(transcript("the counts the literature states, computed", "from ValaQuenta.modules.box_kite import maths as bk\nr = bk.verify_counts()\nprint({k: r[k] for k in ('assessors', 'diagonals', 'unit_points', 'ordered_zd_pairs', 'kills_per_diagonal', 'box_kites')})\nprint('strut of (3, 2) =', bk.strut(3, 2), '; kite 1 =', bk.box_kites()[1])"))
    a("42 assessors (49 planes span(e_a, e_(b+8)) with a, b in 1…7, minus the 7 with a = b), 84 diagonals, 168 unit points, 336 ordered pairs of diagonals whose product vanishes, each diagonal annihilating exactly four others, and seven box-kites keyed by the strut a XOR b, each of six assessors. Strut 1 is de Marrais's Box-Kite I.\n")
    a("### 8.3 The octahedron and its spectrum — Convention D\n")
    a(transcript("one box-kite is an octahedron", "from ValaQuenta.modules.box_kite import maths as bk\ng = bk.box_kite_graph(1)\nprint(g['vertices'])\nprint(len(g['edges']), 'edges; 4-regular:', g['is_4_regular'], '; octahedron:', g['is_octahedron'])\nprint(g['non_edges'])\nprint([round(x, 6) for x in bk.chart_spectrum(1)])"))
    a("The six assessors are the vertices, an edge joins two whose diagonals annihilate each other, and the three non-edges are the reversal pairs (a, b), (b, a): K₂,₂,₂, the octahedron. Its Laplacian spectrum {0, 4, 4, 4, 6, 6} is the same for all seven struts. The glued graph of all 42 has 84 edges and none between two kites, so its spectrum is the same seven times: how the kites are joined into one geometry is the engine's stated open item, and the pictures do not fake it.\n")
    a("### 8.4 The labelled group — Convention A for the function (long), D for the result\n")
    a("`labelled_automorphisms` (about 60 lines; not excerpted) tries every permutation of the seven imaginary units (5040), keeps the 168 that preserve the seven Fano lines, tries the 128 sign patterns on each, and keeps the signed permutations that preserve the table. `labelled_group_is_split` lifts a generating pair of the 168 in all 64 ways and generates the subgroup each spans.\n")
    a(transcript("the group of the labelled octonions", "from ValaQuenta.modules.box_kite import maths as bk\nr = bk.labelled_automorphisms()\nprint(r['signed_automorphisms'], '=', r['sign_kernel'], '*', r['quotient_order'])\nprint('extends to the sedenions:', r['extend_to_sedenions'], '; orbits on the', r['unit_points'], 'unit points:', r['orbits_on_unit_points'], '; stabiliser', r['point_stabiliser'])\ns = bk.labelled_group_is_split()\nprint(s['lift_pairs_tried'], 'lift pairs; subgroup orders', s['subgroup_orders'], '; split:', s['split'])"))
    a("`:CALCULATED`: the group is of order 1344 = 8 · 168; PSL(2,7) is its quotient, not the group, and it acts transitively on the 168 unit zero-divisor points with a stabiliser of order 8, so 168 is 1344 / 8 and not a regular PSL(2,7) action. The extension 2³·PSL(2,7) is non-split. Before this draft the engine stated that PSL(2,7) was the finite subgroup of G₂ preserving the labelling and `psl27_order()` returned the constant 168; both are replaced by the enumeration (ledger X-68, X-69).\n")
    a("### 8.5 Interactive visualizations and the code flow chart\n")
    a("`gallery/box_kite/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/box_kite)): five pages, raw Canvas 2D, no libraries, no network, each with an *About this visual* panel and a self-check that rebuilds the Cayley–Dickson table by doubling in the browser, recomputes every product, the 1848 non-associating triples, the 336 zero-divisor pairs, the seven octahedra and their spectra, the group of order 1344 and the non-split search, and compares them with the Python engine.\n")
    a("| page | shows | measured on load |\n|---|---|---|\n| `canvas2d_octahedron.html` | one box-kite as a rotatable octahedron, the diagonals a vertex annihilates, the spectrum | 336 pairs; {0,4,4,4,6,6} for all 7 |\n| `canvas2d_glued42.html` | the 42 assessors as seven octahedra at seven cube corners, e₀ at the eighth | 84 edges, 0 between kites |\n| `canvas2d_fano.html` | the Fano plane and PG(3,2); a strut is a Fano point and its three lines are the octahedron's axes | 15 / 35 / 15; 7 lines per point |\n| `canvas2d_associator.html` | the 16 × 16 associator map, one k at a time or counted over k | 1848 of 4096; norms 0 or 2 |\n| `canvas2d_group.html` | the group acting on the seven struts, cycle types, sign changes, the non-split search | 1344 = 8 × 168; 1+21+42+56+48 |\n")
    a("The OpenSCAD companion `gallery/box_kite/box_kite_octahedron.scad` is a printable octahedron for any strut with the six assessors on label plates (`STRUT`, `MODE` 0 for printing, 1 for the display with a corner gnomon); the STL and a render are beside it. The code flow chart is derived from the source by `ast` (`docs/flowcharts/box_kite_flow.svg`).\n")
    a("### 8.6 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| X-68 | \"PSL(2,7) is the finite subgroup of G₂ preserving the labelling\"; `psl27_order()` returned 168 | the group is of order 1344 with PSL(2,7) as quotient; the function counts |\n"
      "| X-69 | the extension 2³·PSL(2,7) \"not computed\"; the associator's octonion block \"flat\" | non-split by search; the block has 168 of 512 triples non-zero |\n"
      "| gluing | the seven kites are joined into one geometry only at e₀, which is outside them | open; the glued graph is a disjoint union and is shown as one |\n"
      "| layout | the cube positions on the glued page are the bits of the strut | a drawing choice, stated on the page |\n"
      "| copies | the appendix copies of the engine (`ScalarContextPropagation`, VAPMIP) still carry the 0.3 group sentence | verbatim snapshots, not edited; logged in `PROPAGATION_LEDGER.md` |\n"
      "| SCAD labels | label text is the same colour as its plate in the render | readable in the iso pose, which is the one rendered |\n")
    # ── engine 6
    a("## 9. Engine 6 · `add_scale_sign` — the tier-0 value type `ASS` `ESTABLISHED` (the group) · `OURS` (the datatype, the word and the Long Path)\n")
    a(f"Module [`modules/add_scale_sign/`]({GH}modules/add_scale_sign/) (0.3): `maths.py` (`ASS`, `ASSWord`, `group_laws_exact`), `tools.py` (`AddScaleSignModule`, 7 equations), tests `tests/test_add_scale_sign.py` (17; the engine had none before this pass). The type is an element of the affine group Aff(1, ℝ) = ℝ ⋊ (ℝ>0 × ℤ/2): the map x ↦ sign·scale·x + add, composed with `@` (the right factor fires first), inverted with `~`, applied by calling. The naming `ASS` (Add : Scale : Sign) is locked by the author (see the header of `maths.py`).\n")
    a("### 9.1 The group laws, exactly — Convention B\n")
    a("Convention A applies to the class itself (about 250 lines, `ASS` and `ASSWord`: not excerpted). What the paper shows is the one function that tests it: `group_laws_exact` builds eighteen elements from `fractions.Fraction` and checks associativity over all 5832 triples, identity, the two-sided inverse, that SIGN and SCALE commute, and that the group commutators of ADD with SCALE and with SIGN are pure translations. No float appears anywhere in it.\n")
    a(listing("the group laws on an exact grid", "modules/add_scale_sign/maths.py: group_laws_exact", [ASM.group_laws_exact],
              "from typing import Any, Dict\n\nfrom ValaQuenta.modules.add_scale_sign import ASS",
              "print(group_laws_exact())"))
    a("`:CALCULATED`: all seven laws hold on the 18 elements (5832 triples, none fail). Before version 0.2 the manifest claimed exact `Fraction` arithmetic and the inverse did not deliver it: `~` added `0.0` and divided by `1.0`, so a Fraction element came back as floats. The function above is the test that would have caught it, and `~` now keeps the type (ledger X-70).\n")
    a("### 9.2 The bracket — Convention D\n")
    a(transcript("the commutator of ADD with SCALE and with SIGN", "from ValaQuenta.modules.add_scale_sign import ASS\nA, S, G = ASS.ADD(3), ASS.SCALE(2), ASS.SIGN(-1)\ncomm = lambda x, y: ~x @ ~y @ x @ y\nprint(comm(A, S), comm(A, G), comm(S, G))\nprint(S @ A, A @ S)"))
    a("The group commutator x⁻¹y⁻¹xy of ADD(a) with SCALE(s) is the translation a·(1/s − 1) and of ADD(a) with SIGN(−1) the translation −2a, and SCALE commutes with SIGN. This is `[SCALE, ADD] = ADD` as a statement about the group: order matters at this tier only through the offset. (The other convention for the commutator gives the negated translation.)\n")
    a("### 9.3 The word is a readout, not a homomorphism — Convention D\n")
    a(transcript("u of a composite against the sum of u", "from ValaQuenta.modules.add_scale_sign import ASS\na, b = ASS(1.5, 2.0, 1), ASS(0.5, 3.0, -1)\nprint(round((a @ b).u(), 6), round(a.u() + b.u(), 6))\nw = (a @ b).lineage('chrono')\nprint(round(w.u_total(), 6), round(w.u_sum_of_steps(), 6), round(w.firing_defect(), 6))"))
    a("The word u = g·ln s + a is a number read off one element; it does not add under composition. The sum in the wiki's u = Σ[gₖ ln sₖ + aₖ] runs over the recorded steps (`u_sum_of_steps`), and the firing defect (g − 1)·ln s is zero exactly when g = +1 or s = 1. The wiki wording was corrected in this pass.\n")
    a("### 9.4 Interactive visualizations\n")
    a("`gallery/add_scale_sign/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/add_scale_sign)): five pages, raw Canvas 2D, no libraries, no network, each with an *About this visual* panel and a self-check that recomputes the word, the fold, both Smith coordinates, the group commutators, the Long Path of four words (chrono and zeta) and the exact grid in rational arithmetic, and compares them with the numbers the Python engine baked into `ass_data.js`.\n")
    a("| page | shows | measured on load |\n|---|---|---|\n| `canvas2d_plane.html` | two elements as lines, the composites X∘Y and Y∘X, fixed points, a cobweb | commutators agree at 9 parameter pairs |\n| `canvas2d_bracket.html` | the commutator walked on a number line; the translation a·(1/s − 1) against ln s | translation, identity cases |\n| `canvas2d_fold.html` | u, Γ, Γ_SCALE east–west, Γ_ADD north–south, the sign sheet, the firing defect | 32 points, max difference 9e-16 |\n| `canvas2d_longpath.html` | trajectory, collisions, the flip test, chrono against zeta order | 4 words, both orders |\n| `canvas2d_grouptable.html` | an exact 18-element window: commuting pairs, closure, offsets | 5832 triples, 76 / 324 commute, 84 inside |\n")
    a("### 9.5 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| X-70 | manifest: \"`fractions.Fraction` exact\"; `~` returned floats for Fraction input. Also `u` described as a sum over elements | fixed at 0.2 (type kept); `u` documented as a readout |\n"
      "| X-71 | `to_smith()` named its quadrants N/S by scale and E/W by add, the reverse of its docstring | found by the gallery's JavaScript self-check, fixed at 0.3, tested |\n"
      "| window | the exact grid is not a subgroup (84 of 324 products stay inside), so it is a census and not a Cayley table | stated on the page |\n"
      "| floats | the pages use JavaScript doubles except on the grid page, which uses exact rationals | stated; the engine's exactness is for `Fraction` input only, and u, Γ and the charts are floats |\n"
      "| CI | CI runs `Testing/` as well as `tests/`; one test there (`test_bell_curve`) still expected version 1.1 | fixed in this pass |\n")
    # ── engine 7
    a("## 10. Engine 7 · `bracketing_firing_order` — bracketing, firing order and set membership, on a 16-component vector `ESTABLISHED` (counts) · `OURS` (the four orderings, the plan layer)\n")
    a(f"Module [`modules/bracketing_firing_order/`]({GH}modules/bracketing_firing_order/) (0.2): `maths.py` (the three tools and the plan layer), `tools.py` (`BracketingFiringOrderModule`, 9 equations), tests `tests/test_bracketing_firing_order.py` (17; the engine had none before this pass). Three general tools, kept apart: **bracketing** (how many ways to group n things), **firing order** (how many ways to sequence them) and **set membership** (has a position been visited; is an operation in an object's own set). Version 0.2 adds the plan layer: brackets that carry firing orders, run on 16-component vectors in exact `Fraction` arithmetic, with the input and the output of every plan kept side by side. Ĥ_RB has the same shape: one 16-component σ_RB in, one 16-component sedenion out.\n")
    a("### 10.1 The sedenion product and the counts — Convention B\n")
    a("The element reading of a plan multiplies sedenions, so the module carries its own exact Cayley–Dickson product (module independence: no import from another engine). Listing 16 is that product on any power-of-two length; Listing 17 is the exact number of plans of each of the four kinds.\n")
    a(listing("the exact Cayley–Dickson product", "modules/bracketing_firing_order/maths.py: sedenion_mul (with its conjugate)", [BFM._conj, BFM.sedenion_mul],
              "from fractions import Fraction as F\nfrom typing import Any, Sequence, Tuple\n\nVec = Tuple[F, ...]",
              "e = lambda k: [int(i == k) for i in range(16)]\nprint([int(v) for v in sedenion_mul(e(1), e(2))])\nprint([int(v) for v in sedenion_mul(e(2), e(1))])"))
    a(listing("the number of plans of each kind", "modules/bracketing_firing_order/maths.py: mode_counts", [BFM.mode_counts],
              "import math\nfrom typing import Dict",
              "print(mode_counts(3))\nprint(mode_counts(4))\nprint(mode_counts(16))"))
    a("`:CALCULATED`: for n items, A bracketing is Catalan(n−1) plans, B firing order n!, C firing order of brackets Catalan(n−1)·2ⁿ⁻¹, and D bracketing of firing orders n!·Catalan(n−1) = (2n−2)!/(n−1)!. D is every ordered binary product of the n items, so A, B and C are contained in it (tested by value on random 16-vectors). The firing sequences the kinds can produce differ: A one, B and D all n!, C only the separable permutations (6 of 6, 22 of 24, 90 of 120 for n = 3, 4, 5).\n")
    a("### 10.2 The four orderings on a 16-component vector — Convention D\n")
    a(transcript("how many plans, and how many different outputs", "from ValaQuenta.modules.bracketing_firing_order import maths as bf\nfrom ValaQuenta.modules.bracketing_firing_order.tools import _A, _B, _C, _X\nel = bf.compare_modes([_A, _B, _C])\nop = bf.compare_modes([_A, _B, _C], 'operator', _X)\nprint({m: (el[m]['plans'], el[m]['distinct_outputs']) for m in 'ABCD'})\nprint({m: (op[m]['plans'], op[m]['distinct_outputs']) for m in 'ABCD'})\nprint([bf.reachable_orders([bf.Leaf(c) for c in 'ABCD'], m) for m in 'ABCD'])"))
    a("Two readings of every plan. In the **operator** reading each item is its left-multiplication matrix and a bracket composes them, first fired applied first; matrices associate, so the bracketing does nothing and only the firing order changes the output (above: one output for A, one per reachable firing order for the others). In the **element** reading a bracket is the sedenion product of its fired children, folded left to right; the sedenion product is not associative (252 of the 455 triples of distinct imaginary basis units do not associate), so the bracketing changes the output as well: for generic sedenions every plan gives its own output.\n")
    a("### 10.3 Watching the vector evolve — Convention D\n")
    a(transcript("the input, the vector after each item fires, the output", "from ValaQuenta.modules.bracketing_firing_order import maths as bf\nfrom ValaQuenta.modules.bracketing_firing_order.tools import _A, _B, _C, _X\nleaves = {n: bf.Leaf.of(n, v) for n, v in zip('ABC', (_A, _B, _C))}\nplan = bf.parse_plan('((A B | 2 1) C | 2 1)', leaves)\nsteps = bf.evolve_operator(plan, _X)\nprint(bf.notation(plan), 'fires', bf.fire_sequence(plan))\nfor name, v in steps:\n    print(name.ljust(6), [int(x) for x in v][:6], '...')\nprint([s[0] for s in bf.evolve_value(plan)])"))
    a("`evolve_operator` returns the input and the vector after each item fires; `evolve_value` returns every product of the element reading in the order it is computed. The last state is the output and the first the input; the gallery draws all of them as 16 bars on the axes e₀…e₁₅ so the change can be watched. Ĥ_RB lift B is the one-item plan x ↦ L_C x, and a test checks that its output is the product C·σ_RB.\n")
    a("### 10.4 Interactive visualizations\n")
    a("`gallery/bracketing_firing_order/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/bracketing_firing_order)): five pages, raw Canvas 2D, no libraries, no network, each with an *About this visual* panel and a self-check that recomputes the sedenion product, 217 plans with their outputs, the counts to n = 16 in BigInt, the reachable orders, the evolving vector, the Ĥ_RB leaf, Recamán's sequence and set membership, and compares them with `bf_data.js`.\n")
    a("| page | shows | measured on load |\n|---|---|---|\n| `canvas2d_evolve.html` | a 16-component input and the vector after every step of any plan, tabs A to D, both readings | 217 plans, outputs equal the engine's |\n| `canvas2d_allplans.html` | every plan of one kind with its output, agreeing plans framed alike | 5, 24, 40, 120 distinct of 5, 24, 40, 120 (generic, n = 4) |\n| `canvas2d_tree.html` | a plan as a tree with numbered firing order; click a bracket to flip it | kind named A, B, C or D |\n| `canvas2d_counts.html` | A, B, C, D, Bell and 2ⁿ⁻¹ to n = 16, exact | Bell(16) = 10,480,142,147; D(16) = 202,843,204,931,727,360,000 |\n| `canvas2d_membership.html` | Recamán's flip as a membership test, words of callables, the jurisdiction check | 40 Recamán terms equal the engine's; 8 of 8 verdicts |\n")
    a("### 10.5 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| scope | the engine carried tools 1–3 only; the plans lived in `SedenionSpectralRelativity` and, experimental, in `GenerationalLineage` | ported at 0.2 with a local exact product; the standalone copy gained the same functions |\n"
      "| wording | the Emerger's five named brackets were called a small subset of Bell(16); they are contiguous blocks (2¹⁵ = 32,768) | three counts named: Bell(16), 2¹⁵, Catalan(15) up to (2·16−2)!/15! |\n"
      "| expectation | a page text said Recamán's sequence never revisits a number; it does (only the down-step is tested) | corrected on the page and in the wiki |\n"
      "| scale | for 16-component plans of more than about 8 items the enumeration is impractical (D(8) = 17,297,280) | counts are exact at any n; listing refused beyond the ceiling |\n"
      "| input | the element reading has no separate input; the input enters only as an item | stated on the page |\n")
    # ── engine 8
    a("## 11. Engine 8 · `relativity` — four spaces, each with its own jurisdiction `ESTABLISHED` (the physics) · `THEORETICAL` (the prime-boost reading)\n")
    a(f"Module [`modules/relativity/`]({GH}modules/relativity/) (0.2): `maths.py` (the four spaces and `jurisdiction_check`), `minkowski.py`, `curved.py`, `tangent.py`, `metric.py`, `crossings.py`, `bridge.py`, `checks.py`, `tools.py` (`RelativityModule`, 37 equations), tests `Testing/test_relativity.py` (32). Special and general relativity are organised by **space**, not by field: Minkowski, curved spacetime, the tangent space and the space of metrics each declare their points, axes, motions, invariant, views and acceptance test, and a **jurisdiction**: the set of operations legal there. The test is set membership, the same `jurisdiction_violation` of `bracketing_firing_order`; an operation legal in one space and illegal in another is a *crossing*, and using one space's language in the other is the error.\n")
    a("### 11.1 What the engine computes — Convention A\n")
    a("Every mechanism here is textbook and cited, so the paper names the function and points at the file instead of reproducing it (Convention A of `cs-paper-code-conventions`): boosts, rapidity and the Thomas–Wigner rotation (`minkowski.py`; Wikipedia, \"Wigner rotation\"); curvature from any sympy metric, the Schwarzschild orbit equation u″ + u = M/L² + 3Mu² and the light equation u″ + u = 3Mu² integrated by `scipy` (`curved.py`; Misner–Thorne–Wheeler 1973); the lapse constraint of the minisuperspace slice (`metric.py`); Peters' (1964) decay formula (`curved.binary_pulsar_pdot`). `verify()` runs 18 numeric checks and `verify_symbolic()` 7 symbolic ones (Ricci = 0 and K = 48M²/r⁶ for Schwarzschild, the contracted Bianchi identity, the Friedmann equation from the lapse, gauge invariance); all pass.\n")
    a(transcript("the binary pulsar against the published tables", "from ValaQuenta.modules.relativity import curved as Cv\nr = Cv.binary_pulsar_pdot()\nprint(r['Pbdot'], r['published_GR_WNT2010'])\nprint(r['published_observed_raw_WH2016'], r['published_observed_intrinsic_WH2016'])"))
    a("### 11.2 The claim census — what was re-run in this pass\n")
    a("| claim | outcome |\n|---|---|\n"
      "| the four spaces declare eight fields and non-overlapping legal and illegal sets; 6 of 38 operations are crossings | HOLDS (tests, gallery self-check) |\n"
      "| boosts compose as Lorentz transformations, rapidities add, the lightcone scales by 1/k and k | HOLDS |\n"
      "| Thomas–Wigner: cos θ = (γ₁ + γ₂)/(1 + γ₁γ₂) from the product of two perpendicular boosts | HOLDS (residual 4e-16) |\n"
      "| Mercury 42.98″/century, solar limb 1.751″, GPS +38.5 µs/day | HOLDS |\n"
      "| perihelion advance → 6πM/p and light deflection → 4M/b (second order 15π/16) by numerical integration | HOLDS (ratio 1 + O(M/p)) |\n"
      "| binary-pulsar Ṗb = −2.40×10⁻¹² and the elements, written \"from memory\" | HOLDS-WITH-CHANGE: elements read from Weisberg–Nice–Taylor 2010; prediction −2.40256×10⁻¹² against the paper's −2.402531(14)×10⁻¹² (2.1σ, the rounding of the masses); the note \"observed about 2.40e-12\" was wrong: raw −2.423(1), Galactic-corrected −2.398(4)×10⁻¹² (Weisberg–Huang 2016) |\n"
      "| prime boosts: Doppler factor p gives β = (p²−1)/(p²+1) and the triple (p²−1, 2p, p²+1); boost(p)∘boost(q) = boost(pq) | HOLDS as arithmetic; its reading as the Null Operator's structure is `THEORETICAL` |\n")
    a("### 11.3 Visuals\n")
    a("`gallery/relativity/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/relativity)): four pages, raw Canvas 2D, no libraries, no network, each with an *About* panel, a favicon and a self-check of 213 values against the Python engine: the jurisdiction map, boosts with the Thomas–Wigner rotation on a Minkowski diagram, a Schwarzschild orbit and a bent light ray, and the pulsar decay with the recorded 2σ gap. Chosen by the author from a proposed list of five (the prime-boost bridge is the fifth, not yet built).\n")
    a("### 11.4 Failure modes and limits\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| X-72 | the pulsar note said the observed value is about 2.40e-12 and the elements were from memory | corrected 2026-11-28, test added, papers kept in `ContextPlease/claude/references/binary_pulsar_B1913/` |\n"
      "| scope | no derivation of relativity from the Null Operator; Kerr beyond the horizons, black-hole thermodynamics beyond T_H and cosmological perturbations are not built | stated in the wiki |\n"
      "| scale | the orbit pictures use M = 1, so the effects are hundreds of times larger than Mercury's | stated on the page |\n")
    # ── engine 9
    a("## 12. Engine 9 · `tier8_sedenion` — the D-CS sedenion paper, measured `ESTABLISHED` (the arithmetic) · `THEORETICAL` (the reading) · seven claims `FAIL`\n")
    a(f"Module [`modules/tier8_sedenion/`]({GH}modules/tier8_sedenion/) (0.2): `maths.py` (eight original engines and the Clean House measurements `gnarl_exact`, `zeta_mean_square`, `desitter_omega_lambda`, `acoustic_scale`, `claim_census`), `tools.py` (`Tier8SedenionModule`, 10 equations), tests `tests/test_tier8_sedenion.py` (16; the engine had none). The module was written in claude.ai sessions (June 2026) as a set of 'zero-free-parameter' demonstrations. This section is the record of re-running it: every headline claim against an independent computation or a cited reference. The original functions and their output stay (Prime Directive 2), with `Oops:` labels; the failures are pinned by tests.\n")
    a("### 12.1 The claim census — Convention D\n")
    a(transcript("the census, computed on each call", "from ValaQuenta.modules.tier8_sedenion import maths as T\nfor r in T.claim_census():\n    print(r['id'], r['outcome'][:30], '|', r['claim'][:70])"))
    a("| id | claim | measured | outcome |\n|---|---|---|---|\n"
      "| C1 | sixteen operators self-organise to σ = ½ by prime hash, zero free parameters | σ = hash/(10⁹+7) of a short name: mean 1.2×10⁻⁵; 10 of 16 dimensions; d\\* hard-coded 0.246 | **FAILS** |\n"
      "| C2 | the gnarl (max‖ab‖ < 1) is the zero-divisor locus, mean gain A_PI | exact singular values of L_a: max gain mean 1.32, minimum 1.13 (the locus is empty); min gain mean 0.47; octonions exactly 1 | **FAILS** |\n"
      "| C3a/b | mean of ‖ζ‖² on the critical line, and Ω_Λ asymptote, equal A_PI | 2.32 at T = 50, 3.68 at T = 200 (law ln(T/2π) + 2γ − 1); Ω_Λ → 1 | **FAIL** |\n"
      "| C3c | A_PI² = Planck Ω_m | 0.32165 against 0.3111 ± 0.0056: 1.9σ, no mechanism | OPEN |\n"
      "| C4 | H_n has n real zeros / scaled zeros on the unit circle / CMB peaks at ℓ = n(n+1) | holds / ±0.316 for H₂ / ℓ = 2, 6, 12, 20 against ℓ_A = 301.8 (Planck 2018 VI) | HOLDS / **FAILS** / **FAILS** |\n"
      "| C5 | GAP = A_PI − d\\* ln 10 | arithmetic with the working d\\*; exactly 0 with d\\*_taut | definitional |\n"
      "| C6–C7 | Leech roots 1104 + 97,152 + 98,304; 1104/196,560 = 23/4095; Golay [24, 12, 8] | exact | HOLD |\n"
      "| C9 | (e₁+e₁₀)/√2, (e₄+e₇)/√2 a zero-divisor pair | ‖ab‖ = 1; the true partners are e₄−e₁₅, e₅+e₁₄, e₆−e₁₃, e₇+e₁₂ | **FAILS**, corrected |\n"
      "| C8, C10 | the phase-gate reading; c = −¾ a Misiurewicz point with HD = 1 + d\\* | the first is an interpretation; the second is a parabolic point and the dimension is assigned, not computed | UNRUNNABLE |\n")
    a("### 12.2 Defects found and fixed\n")
    a("| id | finding | status |\n|---|---|---|\n"
      "| X-74 | the Hermite zero-finding bisection slid an exact zero at x = 0 to the grid edge (H₁: 0.004089, H₃: 0.003165) | fixed, tested |\n"
      "| X-75 | the named zero-divisor pair is not one (‖ab‖ = 1, printed beside the claim ab = 0); a copy remains in `tier6_physics` | fixed here, copy open |\n"
      "| X-77 | the setup cell of every tier-8 notebook used `A_PI` without defining it (`NameError`) | fixed for tier 8 and re-executed; six other notebooks open |\n"
      "| doc | the docstring said ‖ab‖ ≤ ‖a‖‖b‖ in 𝕊; the sedenions are not normed | labelled `Oops:` |\n")
    a("### 12.3 Visuals\n")
    a("`gallery/tier8_sedenion/` ([index](" + GH.replace("blob/main/", "tree/main/") + "gallery/tier8_sedenion)): four pages, raw Canvas 2D, no libraries, no network, each with an *About* panel, a favicon and a self-check of 66 values against the Python engine: the census, the gain spectrum, the zero-divisor partners and the two appearances of A_PI. Chosen by the author from five proposed (the Hermite wheel is the fifth, not built).\n")
    a("### 12.4 What survives\n")
    a("The arithmetic and the cited theorems: the Cayley–Dickson product, W(1) = Ω as the fixed point of x ↦ e⁻ˣ, Hermite orthogonality, the Leech and Golay counts. What does not survive is every statement that a number *self-organises* or *appears in six domains*: those were written values, not results. The tier's floor stays THEORETICAL, and `full_sedenion` is a bundle of runs, not a unification.\n")
    # ── engine 10: pi_derivations (Clean House pass, 2026-11-28)
    a("## 13. Engine 10 · `pi_derivations` — every route to π, emergent or constructed `ESTABLISHED` (the routes) · `INTERPRETATION` (the faces)\n")
    a(f"Module [`modules/pi_derivations/`]({GH}modules/pi_derivations/) (0.2): `maths.py` (43 routes, `KIND`, `FACE`, `NON_ROUTES`), `tools.py` (`PiDerivationsModule`), tests `tests/test_pi_derivations.py` (19). Written 2026-11-16 with 28 routes; this section is the record of the 2026-11-28 pass. Rule from the author: there are two kinds of π. **Emergent** π arrives with no circle drawn (a period, a zero, an exponent, an integral). **Constructed** π is built from a circle, a polygon, a ball or squares. Both are kept; the constructed routes are labelled, not discarded.\n")
    a("### 13.1 The two kinds, mechanically\n")
    a("`kind` is a map from the engine's older `circle_in` label (what of the circle the route's inputs already hold): `none`, `orbit`, `path`, `dual` → emergent; `constructed` → constructed. The label is bookkeeping, not a proof; the test that keeps it honest is in §13.3.\n")
    a(transcript("the audit, computed on each call", "from ValaQuenta.modules.pi_derivations import maths as PD\nka = PD.kind_audit()\nprint({k: len(v) for k, v in ka.items()})\nprint(ka['constructed'])"))
    a("### 13.2 One mechanism that is the paper's own: balls from slices — Convention B\n")
    a("The n-ball is built from the (n−1)-balls cut from it. Nothing in the recurrence is π; V₂ is the first place π appears, and V₄ = V₂²/2, V₆ = V₂³/6 are checks that no input was π.\n")
    a(listing("the volume curve by slicing", "modules/pi_derivations/maths.py `ball_volumes`", [PD.ball_volumes], "import numpy as np",
              "V = ball_volumes(8)\nprint([round(v, 6) for v in V])\nprint(V[4] / V[2] ** 2, V[6] / V[2] ** 3)"))
    a("### 13.3 Rules that keep a route honest (Prime Directive 5)\n")
    a("(1) No route reads `math.pi`: the source is searched, **and** a test sets `math.pi` and `numpy.pi` to 3.0 and checks that no route's value moves (a route that read either would). (2) A route that solves a scale from data is flagged `measured` and says why it is not a derivation: `zero_density` solves the scale of the Riemann–von Mangoldt count from 3,066 zeros and finds c/2 within 6e-7, but the shape of that law contains 2π, so it checks the data and derives nothing. (3) Two routes that are another route in disguise say so (`gauss_circle_divisors` is the Gregory–Leibniz series; `straight_line_sweep` is `oscillator_period` with a physical reading of the angle). (4) `face` carries the paper PiFromAbove §5's sorting (F, R, N) as that paper states it; it is an interpretation, recorded, not computed, and only routes the paper names carry one.\n")
    a("### 13.4 Routes that cannot exist\n")
    a("`PD.NON_ROUTES` records what was considered and refused, with the reason: `euclidean_horizon_period` (the period 8πM comes from the Hawking temperature, which contains π, and the smoothness condition has 2π as its input), `apollonian_area` (the gasket fills the disc up to a set of zero area, so Σ rᵢ² = R² and π cancels), `bao_ring` (Δk·r_s = 2π is the Fourier property of a spherical shell, circular), `retraction` (z → z/|z| is the pathway into fixed-point space, not a circle).\n")
    a("### 13.5 What the pass found and changed\n")
    a("`constants.derive_pi` said 'two independent derivations … no circle drawn' while running on `math.pi`; its (2/π)·π = 2 part is an identity and its Basel part is a dual route; it now says so and computes the emergent π (record ACA-003, `ContextPlease/INFRACTIONS.md`). The Circle Atlas that rests on these routes was corrected in the same pass: 14 FROM results written as success are now computed (12) or marked `STATED, not computed` (2: berry_keating, photon_sphere), each rewritten TO has a negative control, the photon sphere's critical orbit is measured by integrating rays (5.196 against 3√3 = 5.196), the BAO ring is measured with CAMB (r_drag 147.06 Mpc, the r²ξ peak at 150.5 Mpc; not the retracted `bao_mass_gap`), and the Apollonian gasket and the Smith chart are shown to be one Möbius map, Γ(z) = 1/(1 + 2z), with two cited images reproduced (the Descartes board example and the count 5629). Full account: `wiki/pi_derivations.md`, `wiki/circle_atlas.md`. Pictures: `gallery/pi_derivations/` (seven pages, raw Canvas 2D; each page recomputes its numbers in the browser and the self-check compares 98 values with the Python engine).\n")
    # ── engine 11: circle_atlas (Clean House pass, 2026-11-29)
    a("## 14. Engine 11 · `circle_atlas` — every way the project's mathematics meets a circle, with the way in and the way out measured `ESTABLISHED` (the closures) · `THEORETICAL` (the framing)\n")
    a(f"Module [`modules/circle_atlas/`]({GH}modules/circle_atlas/) (0.2): `maths.py` (25 viewports, `gasket_smith_chart`, `gasket_count`, `apollonian_area_identity`, the computed FROM helpers), `data/bao_camb.json`, `tools.py` (`CircleAtlasModule`), tests `tests/test_circle_atlas.py` (35), ledger `CLEAN_HOUSE_LEDGER.md`. Written 2026-11-16 as a map: each viewport (waveform, Hamiltonian, Lagrangian, Berry–Keating, cardioid, Smith chart, Apollonian gasket, inversion, Hopf fibre, sedenion, prime wheels, BAO ring, photon sphere, …) is run and answers two questions. **TO**: what takes it to a circle, and does the result close on |z| = 1 to numerical zero. **FROM**: what takes the circle back, and how many choices that needs; FROM is a relation, so the fibre is measured, not asserted.\n")
    a("### 14.1 What the Clean House pass found in the engine itself\n")
    a("Fourteen FROM results had been written as `\"ok\": True, \"residual\": 0.0` with a sentence beside them: success with no computation behind it. Twelve are now computed (a Jacobian rank, a count, an eigenspace distance, a homotopy that never meets 0) and two say `STATED, not computed` (`berry_keating`, `photon_sphere`); a test forbids any other FROM from saying ok without being computed. Every rewritten TO has a **negative control**, a case that must fail (a map that fixes no circle, a non-tangent triple, an orbit at 4M). A test sets `math.pi` to 3.0 and checks that no viewport's TO moves; it found that the module's own header (\"no `math.pi` is read\") was false, in four places, now fixed. Originals of every replaced statement: `ContextPlease/INFRACTIONS.md`.\n")
    a("### 14.2 The gap table, computed\n")
    a(transcript("the unrouted rings and the unchecked exits, computed on each call", "from ValaQuenta.modules.circle_atlas import maths as CA\ng = CA.gaps()\nprint(g['no_pi_route'])\nprint(g['from_stated_not_computed'])"))
    a("### 14.3 The Apollonian gasket and the Smith chart\n")
    a("The gasket is checked by independent constructions: the next circle by geometry (reflection in the circle through three tangency points) against Boyd's linear form d′ = 2(a+b+c) − d; tangency; the Descartes quadratic; integer bends; each circle as a unit vector of Minkowski space R³˙¹ with −1 for every tangent pair (Pedoe). Two cited images are reproduced: the chalkboard result (bends −1, 2, 2 give bend 3, centre −2i/3) and the caption \"5629 circles\" (5628 inside plus the outer, for bend ≤ 1499). Unwrapped at the tangency point of the two bend-2 circles by w = 1/z the gasket becomes a strip of unit circles whose bends, mapped back, are 4k² − 1; the Smith map Γ = w/(w+2) takes the strip to the region between two circles tangent at Γ = 1; the two maps compose to **Γ(z) = 1/(1 + 2z)**. The gasket has no π route: it fills the disc up to a null set, so Σ rᵢ² = R² and π cancels.\n")
    a(transcript("the gasket and the Smith chart, computed", "from ValaQuenta.modules.circle_atlas import maths as CA\ng = CA.gasket_smith_chart()\nprint(g['direct_map_gasket_to_smith_chart'], g['chain_bends'][:9])\nc = CA.gasket_count(1499)\nprint(c['inner_circles'], c['with_outer'])"))
    a("### 14.4 Measured physics inside the atlas\n")
    a("The photon sphere is measured by integrating rays u″ + u = 3u²: the critical impact parameter by bisection on capture and escape (5.196152423, against 3√3 = 5.196152423), the turning radius (3.001 M), the instability against cosh φ, and an orbit at 4M as the control. The BAO ring is the sound horizon, measured with CAMB 2.0.5 at Planck 2018 parameters (r_drag 147.059 Mpc; the peak of r²ξ at 150.5 Mpc); no π route exists for it (Δk·r_s = 2π is the Fourier property of a spherical shell). This is not the retracted `bao_mass_gap` (record ACA-001).\n")
    a("### 14.5 Shape of the exploration\n")
    a("Geometry and topology (Möbius maps, fibrations, Grassmannians, spectra of the circle) with a thin measured-physics layer. The author's readings of the horizon and the unwrapping are kept, as claims with refutation conditions and statuses, in `FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md`; two have test ids (HC-3, `relativity.schwarzschild_interior`; HC-6, `gasket_smith_chart`).\n")
    # ── engine 12: inversion (Clean House pass, 2026-11-29)
    a("## 15. Engine 12 · `inversion` — the map J_N, what it computes and what was claimed of it `THEORETICAL` · retractions recorded (ACA-006)\n")
    a(f"Module [`modules/inversion/`]({GH}modules/inversion/) (0.2): `maths.py` (`InversionMap`, `RecursionAttractor`, `GradientFlow`, `derive_horizon_rotation`), `tools.py`, tests `tests/test_inversion.py` (14; the engine had none), ledger `CLEAN_HOUSE_LEDGER.md`. The map is J_N: (r, θ) → (1/r, θ + π/2), that is z → i/z̄: the inversion z → 1/z̄ followed by a quarter turn.\n")
    a("### 15.1 What it computes\n")
    a(transcript("the order and the fixed set of J_N, computed on each call", "from ValaQuenta.modules.inversion import maths as IV\nim = IV.InversionMap()\nprint(im.order())\nf = im.fixed_set(90)\nprint(f['fixed_points'], round(f['min_displacement'], 4), f['unit_circle_invariant'])"))
    a("J_N∘J_N(z) = −z, so r closes after two strokes but θ has moved by π: J_N has order exactly 4 and is not an involution. It has no fixed point (every point moves by at least √2); the unit circle is invariant, rotated by a quarter turn. The circle fixed pointwise belongs to the inversion without the quarter turn.\n")
    a("### 15.2 What was claimed, and why it fails (Prime Directive 5)\n")
    a("`derive_horizon_rotation()` (2026-07-22) replaced an honest note, \"the rotation is a bare input, proof open\", by a function that derives φ = π/2 from Hurwitz's theorem and the Basel π and labelled it ESTABLISHED. It computes φ = 2π/n with n the order that J_N is *required* to have; requiring order 4 is the assumption that yields π/2, and the comparison it reports is against `C.PI/2`, built from the same π. Perturbed, the output follows the input:\n")
    a(transcript("the perturbation: n = 3, 4, 5", "from ValaQuenta.modules.inversion import maths as IV\nfor n in (3, 4, 5):\n    print(n, round(IV.derive_horizon_rotation(n_division_algebras=n)['phi_derived'], 6))"))
    a("The honest status of φ = π/2 is an assigned input (the quarter turn). Four more statements fail the same way: \"H/4 = (π/2)ħ_NN confirmed\" is an identity of the definition ħ = H/2π; \"gradient flow with a Noether action\" is the recursion r → 1 + 1/r; the classifier `coordinate_regime` had two unreachable labels; the \"fixed set r = 1 is the critical line, Wiles closed\" row has no code and a mechanism that is false for J_N as defined. The recursion's convergence to φ holds and is tested. Every function stays, labelled; originals are in `ContextPlease/INFRACTIONS.md`; the record is ACA-006.\n")
    a("### 15.3 Pictures\n")
    a("`gallery/inversion/` (four pages, raw Canvas 2D; the self-check compares 29 values with the Python engine): a circle becoming an exactly flat line, the four strokes of J_N beside the pure inversion, the Smith chart as the home of the flat boundary and of the inside-out map, and the curvature at a horizon as a number.\n")
    a("### 15.4 Shape of the exploration\n")
    a("Dynamics and algebra of one map: its order, invariant set and attractor. The physical readings (four horizons) are a table of claims; the one that is standard GR (the exchange of t and r inside the Schwarzschild horizon) is computed in `relativity`, not here.\n")
    # ── engine 13: berry_keating (Clean House pass, 2026-11-29)
    a("## 16. Engine 13 · `berry_keating` — the xp operator, what it computes and what was claimed of it `OPEN:CALCULATED` · retractions recorded (ACA-007)\n")
    a(f"Module [`modules/berry_keating/`]({GH}modules/berry_keating/) (0.2): `maths.py`, `tools.py`, tests `tests/test_berry_keating.py` (11; the engine had none), notebook `notebooks/core/07_berry_keating.ipynb` (re-executed), ledger `CLEAN_HOUSE_LEDGER.md`, record `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-007). The engine does not decide the Riemann hypothesis: it computes the quantities named below from a data file of 3,066 zeros (`modules/pi_derivations/data/zeros_1_to_3600.csv`).\n")
    a("### 16.1 What it computes\n")
    a(transcript("the xp spectrum on a periodic log-box, computed", "from ValaQuenta.modules.berry_keating import maths as BK\nfor L in (10.0, 20.0, 40.0):\n    d = BK.dilation_spectrum(L)\n    print(L, round(d['mean_spacing'], 6), round(d['two_pi_hbar_over_L'], 6))"))
    a("With ψ(x) = x^(−1/2) φ(u), u = ln x, the symmetric xp operator is −iħ∂ᵤ; on a periodic box of length L its eigenvalues are 2πħk/L, so the spacing 2πħ/L falls as the box grows and E = 0 belongs to the spectrum. There is no ladder ħ(n + ½).\n")
    a(transcript("the cutoff phase-space count against the smooth zero count and the zeros", "from ValaQuenta.modules.berry_keating import maths as BK\nc = BK.count_comparison()\nfor r in c['rows']:\n    print(r['E'], round(r['cutoff_minus_smooth'], 6), r['zeros'])"))
    a("The count is the area under xp < E with x > ℓx, p > ℓp, divided by 2πħ: (E/2π)(ln(E/2π) − 1) + 1 when ℓxℓp = 2πħ. Against the smooth count θ(E)/π + 1 (mpmath) the difference is 0.12487, 0.12497, 0.124993, 0.124998 at E = 50, 200, 1000, 3000, approaching 1/8 from below. The product ℓxℓp = 2πħ is an input; with 3 the difference is 117 at E = 1000 (a test). The zeros themselves form an integer staircase about the smooth count. This is a count law, not a construction of an operator whose spectrum is the zeros.\n")
    a("### 16.2 What was claimed, and why it fails (Prime Directive 5)\n")
    a("`h_nn_eigenvalues` returned the harmonic-oscillator ladder ħ(n + ½) as the spectrum of the symmetric xp operator, with mean spacing ħ by construction; `xp_spectrum_discrete` called the hyperbola xp = E a torus at the input E = d*·ħ; the module header and `T_map_scaffold` carried \"RESOLVED / CLOSED: T_transform = Eichler–Shimura = Wiles 1995\" with no code behind it; and four functions worked on the 0.000707 \"open gap\", which is the rounding of d* = 0.246 (ACA-001), with eleven candidate expressions and no look-elsewhere count. Each is kept, labelled RETRACTED with a `retracted` key in its result, and pinned by a specimen test. The circle atlas keeps the raw hyperbola residual as a data point and records its Wick-rotated circle as closing by construction.\n")
    a("### 16.3 The reflection of the functional equation\n")
    a(transcript("s → 1 − s̄ is the pure inversion, by two routes", "from ValaQuenta.modules.inversion import maths as IV\nr = IV.critical_line_reflection()\nprint(r['n_samples'], r['reflection_vs_inversion_residual'] < 1e-12, round(r['J_N_min_displacement_on_the_line_images'], 4))"))
    a("Under the Cayley map z = (u − 1)/(u + 1), u = s − ½, the reflection s → 1 − s̄ becomes z → 1/z̄ and the line Re s = ½ becomes the unit circle. The pure inversion fixes that circle pointwise; J_N (the quarter turn added) does not. This is a statement about two maps of the plane. It places no zero: that the nontrivial zeros lie on the line is the Riemann hypothesis, which a computer-science engine does not decide. Reported in the literature as verified in Lean (Alpöge and Claude, November 2026; the repository keeps a local copy as a control group and builds nothing toward it).\n")
    a("### 16.4 Shape of the exploration\n")
    a("Spectra and counting: an operator's spectrum on a box, and a phase-space area over 2πħ against a smooth count. The author's readings (the clock built in, the cymatic nodal line) are claims, kept in the wiki as written and not computed here.\n")
    # ── engine 14: derivation_chain (Clean House pass, 2026-11-29)
    a("## 17. Engine 14 · `derivation_chain` — the author's chain of claims, what was computed and what failed `CONJECTURE:CALCULATED` · retractions recorded (ACA-008)\n")
    a(f"Module [`modules/derivation_chain/`]({GH}modules/derivation_chain/) (0.2): `maths.py`, `tools.py` (25 equations), tests `tests/test_derivation_chain.py` (31; the engine had none), notebook `notebooks/core/02_derivation_chain.ipynb` (re-executed), ledger `CLEAN_HOUSE_LEDGER.md`, record `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-008). The engine holds the author's Tiers 1–5 as written; the interpretive statements are claims DC-1 … DC-14 (`maths.CLAIMS`), none with machinery here. It does not decide the Riemann hypothesis, the Yang–Mills mass gap, Navier–Stokes regularity, Langlands or BSD.\n")
    a("### 17.1 What it computes\n")
    a(transcript("the functional equations, computed independently", "from ValaQuenta.modules.derivation_chain import maths as DC\nfe = DC.functional_equation_census()\nprint(fe['xi_residual'] < 1e-15, fe['conjugate_symmetry'], round(fe['truncated_euler_at_gamma1'], 4))\nprint(fe['pari']['zeta']['centre'], fe['pari']['E_x3_minus_x']['centre'])"))
    a("ξ(s) = ξ(1−s) holds to 9e-20 (mpmath). The engine's own check compared |E(½+iγ)| with |E(½−iγ)|, a complex number with its conjugate, which holds for every Dirichlet series with real coefficients (0.0 for a series built from sin n). PARI gives the symmetry of ζ about ½ and of the L-function of y² = x³ − x about 1: the same kind of symmetry, not the same equation.\n")
    a(transcript("the rounding of d*, and the ranks", "from ValaQuenta.modules.derivation_chain import maths as DC\nfor r in DC.d_star_rounding()['rows']:\n    print(round(r['d_star'], 7), '%+.3e' % r['gap'])\nfor r in DC.bsd_curve_table()['rows']:\n    print(r['curve'], r['conductor'], r['rank_lower'], r['analytic_rank'], r['typed_rank'])"))
    a("The \"mass gap\" A_PI − d*·ln 10 equals ln 10 times the rounding of the typed d* = 0.246 (ACA-001) and is 0 at d* = Ω/ln 10. Ranks come from PARI (cypari): y² = x³ − x (conductor 32) rank 0, y² + y = x³ − x (37) rank 1, y² + y = x³ − 7x + 6 (5077) rank 3, each equal to its analytic rank; the curve typed as rank 1, y² = x³ − x² − 2x, has conductor 96 and rank 0. The explicit formula for ψ(x) with the 3,066 bundled zeros agrees with Σ ln p to within 0.07 at x ≤ 300.5. A look-elsewhere count over thirteen simple weight functions gives a closest distance of 0.157 from ln 10, and 59% of random targets in [1, 4] are reached as closely: the d* tower sum equal to ln 10 stays an open claim (DC-13) with no evidence from the search.\n")
    a(listing("the rounding of d*, as a function", "modules/derivation_chain/maths.py: d_star_rounding", [DCM.d_star_rounding], "import math\nA_PI = 0.5671432904097838\nLN10 = math.log(10.0)\nGAP = A_PI - 0.246 * LN10", "r = d_star_rounding()\nprint(round(GAP, 9), r['identity_residual'] < 1e-15, round(r['d_star_taut'], 10))\nprint([round(x['gap'], 7) for x in r['rows']])"))
    a(f"Listing {_listing[0]} is the whole mechanism: one subtraction, taken as a function of the typed d*. It is a straight line of slope −ln 10 through zero at Ω/ln 10, so the sign of the \"gap\" is the sign of a rounding.\n")
    a(listing("scale invariance does not single out xp", "modules/derivation_chain/maths.py: scale_invariant_candidates", [DCM.scale_invariant_candidates], "import math", "r = scale_invariant_candidates()\nprint(r['n_invariant'], r['xp_is_unique'])\nprint({k: v for k, v in r['invariant'].items()})"))
    a(f"Listing {_listing[0]} runs the test: five of the nine functions of (x, p) tested are invariant under x → λx, p → p/λ; every function of the product xp is. The old uniqueness table was a list of literals.\n")
    a("### 17.2 What was claimed, and why it fails (Prime Directive 5)\n")
    a("Six \"drop-outs\" were labelled ESTABLISHED or THEORETICAL, with `code_verified=True` on all 14 equations. The gap is a rounding; H = xp is one of many scale-invariant functions (any function of the product xp is); the Noether balance is zero because J_G is defined as −(J_R + J_B), and the claimed minimum at σ = ½ does not exist; the Navier–Stokes \"standing wave\" is a phase wave with |ψ| = 1 and no node; the Langlands flag is a literal `True`; the BSD curve rank was typed wrongly; the observer's \"spectrum {γ_n}\" is the list handed to the function. In the last tier \"one decade = one Hubble time\" is false by the code's own equation (a decade is ln 10 time units), the printed residuals contradicted \"linear dimension is closest\", and ħ/d* divides J·s by a number. Each is kept, labelled RETRACTED with a `retracted` key, and pinned by a specimen test; five statements false by their own arithmetic were corrected in place, with the originals in `ContextPlease/INFRACTIONS.md`.\n")
    a("### 17.3 Pictures\n")
    a("`gallery/derivation_chain/` (index and five pages, raw Canvas 2D, no libraries; `serve_gallery.sh`, port 8801; the self-check compares 30 values with the Python engine on load): the check that cannot see a zero (|ξ| against the truncated Euler product), the \"gap\" as a straight line in the typed d*, the tower look-elsewhere count, ranks of four curves with the two functional-equation centres (PARI), and a first draft of ln 10 as a landscape in radial complex spherical polar coordinates: the four values of d* as the terrace run (Flow), the rise and slope (Translator), the equatorial ring (Boundary) and the centre (Stability, which has no number), with an isometric rotatable view. The landscape is the author's reading; the page computes only the identities among the four values and the spiral x^(1+i d*).\n")
    a("### 17.4 Shape of the exploration\n")
    a("A chain of claims over many kinds of mathematics (functional equations, scale symmetry, elliptic curves, a sum over strata), held together by one operator, H_RB, written down as a definition. What the code can test is each link taken alone; the tests show which links carry a number and which carry a label.\n")
    # ── engine 15: oblique_gear (Clean House pass, 2026-11-29)
    a("## 18. Engine 15 · `oblique_gear` — one angle against another, with a real-world gauge `OPEN:CALCULATED` · retractions recorded (ACA-009)\n")
    a(f"Module [`modules/oblique_gear/`]({GH}modules/oblique_gear/) (0.2): `maths.py`, `tools.py` (14 equations), tests `tests/test_oblique_gear.py` (23; the engine had none), notebook `notebooks/engines/31_oblique_gear.ipynb` (new, executed), ledger `CLEAN_HOUSE_LEDGER.md`, record `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-009). The engine compares two angles: a design angle set by the typed constant d* (θ_crank = arctan d*, 13.820°) and the tangent of the galaxy rotation curve (2/π) arctan(r/r_t) at r = r_t (arctan(1/π), 17.657°).\n")
    a("### 18.1 What it computes\n")
    a(transcript("the two angles, and the comparison as a gauge", "from ValaQuenta.modules.oblique_gear import maths as OG\nc = OG.crank_vs_galaxy_tangent_check()\nprint(round(c['theta_crank_deg'], 4), round(c['theta_galaxy_at_rt_deg'], 4), round(c['difference_deg'], 4))\ng = OG.engine_gauge_check()\nprint(round(g['tolerance_deg'], 4), round(g['ratio']), g['accept'])"))
    a("The angles differ by 3.836°, a data point; the tolerance that the three-digit rounding of d* alone allows is 0.027°, so the deviation is 142 times the tolerance and a gauge would reject. The comparison has the shape of a gear inspection, where a measured helix is compared with the design helix inside a tolerance class (ISO 1328). Listing 21 is the same inspection on a Wankel gear: an internal ring gear of pitch radius 3E on a fixed pinion of radius 2E gives one rotor turn for three shaft turns, and the ratio is checked by moving the mechanism, not by re-deriving it.\n")
    a(listing("the Wankel gear ratio, checked by moving the mechanism", "modules/oblique_gear/maths.py: wankel_contact_speed", [OGM.wankel_contact_speed], "import math", "print(round(wankel_contact_speed(1/3), 9), round(wankel_contact_speed(0.5), 6))"))
    a("The point of the ring gear that touches the pinion is at rest (speed 1.6e-10) for the ratio 1/3 and moves (speed 0.5) for 1/2.\n")
    a("### 18.2 What was claimed, and why it fails (Prime Directive 5)\n")
    a("The galaxy side was labelled \"ESTABLISHED, confirmed against SPARC: mean 0.249 against the prediction 0.246, p = 0.794, 175 galaxies\". The number reproduces from the SPARC tables (N = 97, mean 0.24900, p = 0.794) and is the baryonic velocity fraction, not the transition radius. It follows the assumed stellar mass-to-light ratio almost linearly and equals 0.246 at M/L = 0.4905, its 95% interval [0.226, 0.272] also holds 1/4 and 1/φ³, the Q = 2 galaxies give 0.299, and the script records that the form of the prediction was changed after the data. The more careful tests of 2026-11-14 give median r_t/R200 = 0.028, outside the target. The arctan profile itself fits SPARC well (BIC against NFW in 153 of 175). Each retracted status is kept with a `retracted` key and a specimen test (the SPARC tests skip when the public tables are not on the machine).\n")
    a("### 18.3 Pictures\n")
    a("`gallery/oblique_gear/` (index and five pages, raw Canvas 2D, no libraries; `serve_gallery.sh`, port 8802; the self-check compares 20 values with the Python engine on load): a Wankel rotor with its 3:2 gear and three chambers (shaft speed in rpm with a slow-motion divisor, and a gear-ratio slider that makes the contact point slip); the waveform a fixed sensor would see on an oscilloscope, with the chamber volume computed from the geometry and the pressure a labelled ideal-cycle model (a four-stroke cycle in each chamber, one pulse per shaft revolution; speed, timebase and sensor controls); the two angles on a gauge; the SPARC fraction against the assumed mass-to-light ratio; and a helical gear with a probe trace and a tolerance. No oscilloscope capture of a real engine is shown, and the pressure is not a measurement.\n")
    a("### 18.4 Shape of the exploration\n")
    a("Geometry and measurement: an angle set by a constant against an angle measured from a curve, and the discipline of a tolerance. Both kinds of number depend on a typed input (d*, and the assumed stellar M/L), and the sensitivity to that input is the computed quantity.\n")
    # ── engine 16: angular_rank (Clean House pass, 2026-11-29)
    a("## 19. Engine 16 · `angular_rank` — angular content and kernel occupancy on a frozen datum `THEORETICAL:CALCULATED` · retractions recorded (ACA-010)\n")
    a(f"Module [`modules/angular_rank/`]({GH}modules/angular_rank/) (0.2): `maths.py`, `tools.py` (15 equations), tests `tests/test_angular_rank.py` (15; the engine had none), notebook `notebooks/engines/16_angular_rank.ipynb` (37 cells, executed), ledger `CLEAN_HOUSE_LEDGER.md`, record `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-010). A signal is embedded in 16 dimensions and frozen into a content-stamped datum; three numbers are read from it: the angular residual (how much direction is left after the common mode), the numerical rank, and the fraction of energy inside the kernel of L_a, the left multiplication by a sedenion zero divisor a.\n")
    a("### 19.1 What it computes\n")
    a(transcript("the {4,8,4} split of L_a, and the null for \"internal\"", "import math\nfrom ValaQuenta.modules.angular_rank import maths as AR\nv = AR.verify_null_space()\nprint(v['nullity'], v['rank'], v['singular_counts'], v['matches_published'])\na = [0.0] * 16\na[1] = a[10] = 1 / math.sqrt(2)\nr = AR.internal_channel_check(a)\nprint(r['antisymmetry_max'], r['internal_kernel_fraction'] < 1e-28, r['isotropic_kernel_fraction'])"))
    a("The split is reproduced with a second Cayley–Dickson product written by the doubling formula (the same matrix to 0.0), and 84 of the 210 vectors (e_i ± e_j)/√2 are zero divisors, each of nullity 4. L_a is antisymmetric, so the image of L_a is orthogonal to its kernel and an internal output has kernel energy zero; an isotropic field has 4/16.\n")
    a("### 19.2 What was claimed, and what was measured (Prime Directive 5)\n")
    a("Four statements did not hold as written. (1) \"The two applications are the same measurement\": identical vectors inside the kernel give residual 0 and kernel excess +0.75, and an isotropic field projected out of the kernel gives residual 0.93 and excess −0.25, so the two numbers are independent. (2) \"A kernel fraction near 0.25 is evidence of nothing\": 0.25 is the null for \"concentrated in the kernel\"; for \"internal\" the null is 0 and 0.25 refutes it. (3) `reportable = fraction > 0.25` fired on isotropic noise 48–52% of the time; the exact Beta(2n, 6n) tail at 0.05 fires 5%. (4) \"The phonetic face is the only construction with real angular content (0.4020)\": re-measured 0.385 on the 23 words and 0.310 over 123,455 dictionary entries, and a column-shuffled copy of the same vectors gives 0.385 ± 0.004. The residual of nonnegative features is the geometry of one shared direction. The thresholds that turn a residual into a verdict are assigned by hand. A band-energy embedding of white noise reads kernel fraction 0.486 against the isotropic 0.25; against a matched shuffle null the excess is 2e-5. The old wording is kept under RETRACTED labels, the old rule under a dated key, and the specimen tests pin each point.\n")
    a("### 19.3 Shape of the exploration\n")
    a("Linear algebra on a fixed 16-dimensional algebra: the kernel and image of one operator, and the discipline of a null for each question asked of a number. The new functions are nulls (`internal_channel_check`, `null_occupancy_matched`, `angular_residual_null`); no function was removed.\n")
    # ── engine 17: inductive_onset_residual (Clean House pass, 2026-11-29)
    a("## 20. Engine 17 · `inductive_onset_residual` — the rate of x ↦ e^(−x) against the typed d* `OPEN:CALCULATED` · checks relabelled (ACA-011)\n")
    a(f"Module [`modules/inductive_onset_residual/`]({GH}modules/inductive_onset_residual/) (0.3): `maths.py`, `tools.py` (13 equations), tests `tests/test_inductive_onset_residual.py` (19; 8 before), notebook `notebooks/core/19_inductive_onset_residual.ipynb` (13 cells, executed), ledger `CLEAN_HOUSE_LEDGER.md`, record `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-011). Iterating x ↦ e^(−x) converges to W(1) = 0.5671…, gaining −log₁₀ W(1) digits per step; because ln W(1) = −W(1) that rate is W(1)/ln 10 = 0.24631, which this repository defines as d* (Boundary). The engine compares that rate with the three-digit 0.246 the code runs with; their difference Δ = 0.000707 is the rounding of the typed d*.\n")
    a("### 20.1 What it computes\n")
    a(transcript("the induced rate, and the residual against the typed d*", "from ValaQuenta.modules.inductive_onset_residual import maths as IO\nr = IO.induction()\nprint(round(r['digits_per_step_exact'], 10), round(r['omega_by_induction'], 12))\nd = IO.delta_vs_typed_d_star()\nprint(round(d['delta'][0.246], 9), round(d['delta'][0.2463], 9), round(d['delta'][0.24631], 9))"))
    a("The rate agrees with an independent mpmath computation of W(1) to 3e-17 and the measured error ratio is 0.5671433. Δ moves with the typed value: 7.07e-4 at 0.246, 1.7e-5 at 0.2463, −6.4e-6 at 0.24631; half a unit of the last typed digit moves it by 1.15e-3.\n")
    a("### 20.2 What was claimed, and what was measured (Prime Directive 5)\n")
    a("The validate function said each check compares two independently computed quantities and the wiki said none compares a constant to itself; five of the ten checks are independent, two are definitional (the hub weight), two are self-comparisons (the running value against its own copy, and 2^(−½) against the same expression) and one is loose, and each is now labelled. The explicit-formula check (a tolerance of 0.5 at x = 10.5) is one point away from the jumps of ψ; over 30 non-integer x the rms error falls from 0.62 to 0.37 as the zeros used grow from 10 to 60 and the maximum stays near 1.5. The near match of Δ·10³ = 0.70736 to 1/√2 = 0.70711 is a relative gap of 3.5e-4, 4,600 times smaller than the input uncertainty, and a family of 36 such forms matches about 1.4% of log-spaced targets. The census counts quoted in the wiki (about 120 and about 15 files) were stale (267 and 54), and one source path did not exist. The BAO, Yang–Mills and compactification readings were retracted on 2026-11-28 (ACA-001) and stay recorded.\n")
    a("### 20.3 Shape of the exploration\n")
    a("A fixed-point iteration, its contraction rate, and the discipline of reading a residual against the precision of the typed constant it is a residual of. The side tables (hub weight, couplings, explicit formula, census, symbol record) share the constants and not the computation.\n")
    # ── next engines + measurements
    # ── 21 clay_millennium
    cc = clay_cards()
    cl = lambda key: "\n".join(f"- [{t}]({CLAY_URL}{h})" for h, t in cc.get(key, []))
    a("## 21. Engine 18 · `clay_millennium` — the seven Clay Millennium Problems: a statement, a label on every step, and computations `OPEN` (floor) · one theorem (Poincaré) cited · every Σ_RB derivation retracted (ACA-012 to ACA-018)\n")
    a(f"Module [`modules/clay_millennium/`]({GH}modules/clay_millennium/): `maths.py` (the seven records and about sixty computing functions), `tools.py` (the registry, 49 equations), version 0.2. The engine was written in June 2026 to restate each Clay problem as a \"facet\" of the operator Ĥ_RB. The Clean House pass of 2026-11-29/30 reran it and found that none of the seven restatements computed the object its problem is about: the Riemann record tabulated the primes, the Yang–Mills record the couplings p⁻¹, the Navier–Stokes record a sound speed, the P versus NP record defined the two classes by a Red and a Blue channel, the Hodge record one algebraic cycle per prime, the BSD record a \"Blue Euler product\", and the Poincaré record declared that the solved theorem validated the framework. Each old function is kept, labelled, as `<problem>_before_2026_11_29` with a `retracted` key and its old confidence; the original wording is in `ContextPlease/INFRACTIONS.md`; and each problem is rebuilt as the statement, a label on every step (ESTABLISHED, cited, computed `:CALCULATED`, or `OPEN`), and the computations that the problem's own mathematics asks for. The engine is based on the author's work, not on the Alpöge–Claude proof of the Riemann hypothesis; no scope reminder is attached to any problem, and a computed-result honesty (the register, the nulls, the perturbation tests) stays.\n")
    a("Each problem has its own paper and its own code flow chart in [`paper/clay/<problem>/`]({GH}paper/clay/), generated like this one with a `--check` mode, and its own box in the Clay gallery: the box opens with the statement of the problem and holds that problem's pages. This section summarises the seven; the problem papers carry the listings and transcripts.\n".replace("{GH}", GH))
    a(transcript("a cheap computation from each of five problems, fresh", "from ValaQuenta.modules.clay_millennium import maths as CM\nr = CM.ym_instanton()\nprint(round(r['action'], 6), round(r['eight_pi_squared'], 6), r['charge'])\ncl = CM.sat_random_3sat(20, 80, 3)\nd = CM.sat_dpll(cl, 20)\nprint(d['satisfiable'], d['nodes'], d['literal_evaluations'], CM.sat_verify(cl, d['assignment'])['literal_evaluations'])\nh = CM.hodge_hypersurface(2, 4)\nprint(h['hodge'], h['euler_from_hodge_numbers'], h['euler_from_chern_classes'])\nprint([CM.ec_ap(CM.EC_CURVES['37a1'], p) for p in (2, 3, 5, 7, 11, 13)])\nfor name, (ng, rels) in CM.PC_GROUPS.items():\n    print(name, CM.pc_todd_coxeter(ng, rels)['index'], CM.pc_abelianization(ng, rels)['factors'])"))
    a("### 21.1 Riemann — Convention D\n")
    a("`riemann_hypothesis()` returns the statement, the label of each step (`RH_STEPS`; step 4, a self-adjoint operator whose spectrum is the zeros, is `OPEN`) and computed blocks from mpmath: the π-factor symmetry of ξ, the Hardy Z-function phase, the Gram points (Gram's law first fails at n = 126, a data point kept as found), the ξ′/ξ flow sign, the Hadamard constant, the Cayley equator, and the ledger of the `RiemannHypothesisProof` repository (14 of 14 items reproduced when that repository is present). The earlier `rh_proof_*` functions are updated, not compared. Retracted: ACA-012. Paper: [`paper/clay/riemann/PAPER.md`](" + GH + "paper/clay/riemann/PAPER.md).\n\nVisualizations (the Clay gallery):\n\n" + cl("riemann") + "\n")
    a("### 21.2 Yang–Mills — Convention D\n")
    a("`yang_mills_mass_gap()`: the BPST instanton (action 8π², charge 1, self-duality residual 0), the one-loop running coupling with its Λ, the 2D U(1) lattice against its exact Bessel-function answer (a Monte Carlo bug, a proposal applied to all links, was caught by this comparison and pinned by a specimen test), the SU(2) lattice with Metropolis updates and the area law, and the strong-coupling expansion. The continuum limit on ℝ⁴ and the mass gap are `OPEN`. Retracted: ACA-013 (the \"gap = min p⁻¹\" derivation). Paper: [`paper/clay/yangmills/PAPER.md`](" + GH + "paper/clay/yangmills/PAPER.md).\n\nVisualizations:\n\n" + cl("yangmills") + "\n")
    a("### 21.3 Navier–Stokes — Convention D\n")
    a("`navier_stokes_existence()`: the 2D Taylor–Green vortex as an exact solution (residual 5e-9, energy decay rate 4ν), viscous Burgers by the exact Hopf–Cole integral against a spectral solver (a Bessel-series route fails by cancellation near the shock and is kept as the second route), a 3D pseudo-spectral Taylor–Green simulation with the identity dE/dt = −2νZ, the 2D vorticity, and the scaling of the L^p norms. Three-dimensional regularity is `OPEN`. Retracted: ACA-014 (a blow-up projected from Yang–Mills; an eddy period from the speed of sound). Paper: [`paper/clay/navierstokes/PAPER.md`](" + GH + "paper/clay/navierstokes/PAPER.md).\n\nVisualizations:\n\n" + cl("navierstokes") + "\n")
    a("### 21.4 P versus NP — Convention D\n")
    a("`p_vs_np()`: a seeded random 3-SAT generator that the gallery reproduces in JavaScript, a deterministic DPLL solver with its search tree, the cost of checking a certificate (at most 3m literal evaluations) against the cost of finding one in the same unit (the transcript above: 130 against 4,406 on one instance), model counts by two routes, the satisfiability threshold, WalkSAT and the energy landscape on the hypercube. P = NP is `OPEN`. Retracted: ACA-015 (P and NP defined by a Red and a Blue channel, concluding P ≠ NP while the status said OPEN). Paper: [`paper/clay/pnp/PAPER.md`](" + GH + "paper/clay/pnp/PAPER.md).\n\nVisualizations:\n\n" + cl("pnp") + "\n")
    a("### 21.5 Hodge — Convention D\n")
    a("`hodge_conjecture()`: the Hodge numbers of smooth hypersurfaces from Griffiths' Jacobian ring, checked against the Euler characteristic from Chern classes (the K3 surface h^{1,1} = 20, the quintic threefold h^{1,2} = 101), the rational Hodge classes of Fermat varieties by counting Galois orbits of characters (the quintic surface has rank 37 of h^{1,1} = 45), and the Hodge classes of E × E (rank 3, or 4 with complex multiplication). The conjecture for 2 ≤ k ≤ dim X − 2 is `OPEN`. Retracted: ACA-016 (one algebraic cycle per prime). Paper: [`paper/clay/hodge/PAPER.md`](" + GH + "paper/clay/hodge/PAPER.md).\n\nVisualizations:\n\n" + cl("hodge") + "\n")
    a("### 21.6 Birch and Swinnerton-Dyer — Convention D\n")
    a("`birch_swinnerton_dyer()`: the traces a_p of four curves of rank 0 to 3 (11a3, 37a1, 389a1, 5077a1) by point counts, the L-function by the approximate functional equation with the root number found from the independence of the cut-off, the analytic ranks 0, 1, 2, 3, the regulators from canonical heights by repeated doubling in exact arithmetic, the real period by quadrature, and the BSD quotient, which comes out 1.000000000, 1.000000002, 1.0000052 and 1.0000004 with the rank found independently (a specimen test using a non-generator gives 1/4). Rank = analytic rank for every curve is `OPEN`. Retracted: ACA-017 (a \"Blue Euler product\"). Paper: [`paper/clay/bsd/PAPER.md`](" + GH + "paper/clay/bsd/PAPER.md).\n\nVisualizations:\n\n" + cl("bsd") + "\n")
    a("### 21.7 Poincaré — Convention D\n")
    a("`poincare_conjecture()` is a theorem (Perelman, 2002–2003; cited, not recomputed). The engine computes around it: the order of a group from a presentation by Todd–Coxeter coset enumeration and its H₁ by Smith normal form (the transcript above: the Poincaré homology sphere has H₁ = 0 and a fundamental group of order 120, so homology does not decide), the round 3-sphere under Ricci flow in closed form, and a Runge–Kutta finite-difference Ricci flow of a rotationally symmetric metric on S² × S¹ whose neck pinches with dφ²/dt = −1.88 against the cylinder's −2 (a first solver with ghost cells at the poles of S³ was unstable and was dropped). Retracted: ACA-018 (\"the solved problem validates the framework\"). Paper: [`paper/clay/poincare/PAPER.md`](" + GH + "paper/clay/poincare/PAPER.md).\n\nVisualizations:\n\n" + cl("poincare") + "\n")
    a("### 21.8 Failure modes and limits\n")
    a("The engine computes the objects the problems are about; it decides none of the six open ones, and the label on each step says which steps are cited, which are computed and which are `OPEN`. The computations that could only be checked against the engine itself are marked as such in the ledger; the independent checks (Euler characteristic against Chern classes, Monte Carlo against the exact two-dimensional answer, Hopf–Cole against the spectral solver, the BSD quotient with a non-generator, the Ricci flow against the exact cylinder and Hamilton's volume identity) are the ones that carry the claims. Not built, by problem: a self-adjoint operator for the zeros; a continuum limit and a glueball mass; a three-dimensional blow-up search; a lower bound or a clause-learning solver; explicit algebraic cycles; descent and additive reduction; Ricci flow with surgery. The tests are `tests/test_clay_millennium.py` (about seventy); the ledger is `CLEAN_HOUSE_LEDGER.md`.\n")
    a("## 22. Engines to come (dependency order)\n")
    a("The remaining engines and the top-level files. Order and rationale: `RESTRUCTURE_CHANGELOG.md`.\n")
    a("## 23. Measurements and where they live\n")
    a("| what | where |\n|---|---|\n"
      "| tests for engines 0–9 | `tests/test_h_rb_hat.py` (5), `tests/test_h_rb_hat_sigma16.py` (8), `tests/test_h_rb_hat_oblique.py` (9), `tests/test_constants.py` (7), `tests/test_t32_nilpotency.py` (16), `tests/test_hypergon_constructibility.py` (9), `tests/test_nball.py` (5), `tests/test_box_kite.py` (9), `tests/test_add_scale_sign.py` (17), `tests/test_bracketing_firing_order.py` (17): 102 passing |\n"
      "| interactive pages (engine 3) | `gallery/t32_nilpotency/` (index, five pages, `build_data.py`, `build_pages.py`, `serve_gallery.sh`) |\n"
      "| interactive pages (engine 4) | `gallery/hypergon_constructibility/` (index, four pages, `hypergon_frame.scad` and its renders, `build_data.py`, `build_pages.py`, `build_scad.py`, `serve_gallery.sh`) |\n"
      "| interactive pages (engine 7) | `gallery/bracketing_firing_order/` (index, five pages, `build_data.py`, `build_pages.py`, `serve_gallery.sh`) |\n"
      "| interactive pages (engine 6) | `gallery/add_scale_sign/` (index, five pages, `build_data.py`, `build_pages.py`, `serve_gallery.sh`) |\n"
      "| interactive pages (engine 5) | `gallery/box_kite/` (index, five pages, `box_kite_octahedron.scad` with its STL and render, `build_data.py`, `build_pages.py`, `build_scad.py`, `serve_gallery.sh`) |\n"
      "| code flow charts (all engines, derived by `ast`) | `docs/flowcharts/` (`tools/flowchart.py`; the charts of `t32_nilpotency`, `hypergon_constructibility`, `box_kite`, `add_scale_sign` and `bracketing_firing_order` are final, the others are first-pass) |\n"
      "| data behind every figure | `gallery/hrb/experiments.py` → `gallery/hrb/data/hrb_data.json` |\n"
      "| figures (34 pages) | `gallery/hrb/index.html` (R1–R9 documented map; S1–S7 exploratory; A, B, C, D, F) |\n"
      "| reference census (1,064 files) | `docs/HRB_REFERENCE_CENSUS.md` |\n"
      "| symbol disambiguation | `wiki/DISAMBIGUATION_NOTES.md` |\n"
      "| change record | `RESTRUCTURE_CHANGELOG.md`, `PROPAGATION_LEDGER.md` |\n")
    a("## 24. Related work\n")
    a("| work | relation |\n|---|---|\n| Moreno (1998), zero divisors of the Cayley–Dickson algebras | the 84 zero-divisor directions of the sedenions; unit zero divisors homeomorphic to G₂ |\n| Baez (2002), The octonions | the Fano structure behind the ⊕4 and box-kite organisation |\n| Noether (1918), Invariante Variationsprobleme | the conserved-current balance J_red + J_blue |\n| Berry & Keating (1999), H = xp and the Riemann zeros | the red operator R̂ = xp |\n| Stevens et al. (2017), the first SHA-1 collision | the SHA-1 retrospective of the hypercomplex Laplacian |\n")
    a("## 25. Conclusion\n")
    a("Engine 0 fixes the constants once; engine 1 documents Ĥ_RB through the sigma_rb map (ψ in, sigma_rb out), its tests, its flow and its failure modes; engine 2 reads the Tier 0 constants at their σ-facets and withdraws what the record withdrew; engine 3 is the one implementation of the Hyperwebster address and the T32/GF(2) algebra, with its square law, its detector and, for the claim it once carried, the control it lacked; engine 4 proves the one finite theorem under the \"N-shape\" claim (the Niemeier gap) and records, with exact controls, what around it is only arithmetic; engine 5 derives the 42 assessors and seven box-kites from the Cayley–Dickson table alone, replaces a quoted group order by the enumerated one (1344 = 8 · 168, non-split), and shows five pictures that recompute their own numbers. Each later engine is added the same way and regenerated by `paper/make_paper.py`.\n")
    a("## References\n")
    for r in ["Berry, M. V., Keating, J. P. (1999). H = xp and the Riemann zeros. In Supersymmetry and Trace Formulae, Plenum, 355–367.",
              "Baez, J. C. (2002). The octonions. Bull. Amer. Math. Soc. 39, 145–205.",
              "Moreno, G. (1998). The zero divisors of the Cayley–Dickson algebras over the real numbers. Bol. Soc. Mat. Mexicana 4, 13–28.",
              "Noether, E. (1918). Invariante Variationsprobleme. Nachr. Ges. Wiss. Göttingen, 235–257.",
              "Schafer, R. D. (1966). An Introduction to Nonassociative Algebras. Academic Press.",
              "Stevens, M., Bursztein, E., Karpman, P., Albertini, A., Markov, Y. (2017). The first collision for full SHA-1. CRYPTO 2017, LNCS 10401, 570–596.",
              "Post-Hoc: Mauduit, C., Rivat, J. (2010). Sur un problème de Gelfond: la somme des chiffres des nombres premiers. Ann. of Math. 171, 1591–1646.",
              "Conway, J. H., Norton, S. P. (1979). Monstrous moonshine. Bull. London Math. Soc. 11, 308–339.",
              "Niemeier, H.-V. (1973). Definite quadratische Formen der Dimension 24 und Diskriminante 1. J. Number Theory 5, 142–178.",
              "de Marrais, R. P. C. (2000). The 42 Assessors and the Box-Kites They Fly. arXiv:math/0011260.",
              "Post-Hoc: none yet listed for this draft."]:
        a("- " + r)
    a("\n## Appendix A. What in ContextPlease was used, and what ContextPlease is\n")
    a("ContextPlease is the author's archive of context files, skills, scratchpads and history, kept in a repository so that any model can be brought up to speed with historical access: it holds the canonical maths, the standing rulings and the working notes that the repositories cite.\n")
    a("| item | used for |\n|---|---|\n| `~/.clauderc_canonical_maths` (`@RCCM_SYMBOLS`, `@RCCM_FOUR_DSTAR`, `@RCCM_HBAR_HAT`) | symbol rulings, the four faces of d* |\n| `claude/scratchpad/2026-08-31_oblique-gear/` (`oblique_gear_test.py`, `oblique_gear_output.txt`, `ANOMALY_CHASE.md`) | the documented sigma_rb map and its tests; the saddle |\n| `claude/skills/cs-paper-code-conventions` | the paper conventions |\n| `claude/skills/html-spatial-awareness` | the gallery conventions |\n| `Ainulindale/wiki` 14, 17, 25, 43, 99, 123, 135 | the narrative record read per engine |\n")
    return insert_visuals("\n".join(P))


if __name__ == "__main__":
    text = build()
    if "--check" in sys.argv:
        ok = os.path.exists(OUT) and open(OUT, encoding="utf-8").read() == text
        print("paper is in sync with the engines" if ok else "DRIFT: regenerate with make_paper.py")
        sys.exit(0 if ok else 1)
    open(OUT, "w", encoding="utf-8").write(text)
    print("wrote", OUT, len(text.splitlines()), "lines;", _listing[0], "listings")
