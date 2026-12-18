#!/usr/bin/env python3
"""build_index.py -- writes gallery/index.html, the page that lists every ValaQuenta engine gallery with its pages. It reads each engine gallery's own index.html (title, sub-title,
page links), so the list cannot drift from the galleries. The Clay Millennium Problems gallery is NOT listed here: it is a gallery of its own (gallery/clay_millennium/) and has its own
entry in the central page. The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs.   Run:  python3 build_index.py"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
# (directory, engine number in the white paper, engine name)
ENGINES = [("hrb", 1, "h_rb_hat"), ("t32_nilpotency", 3, "t32_nilpotency"), ("hypergon_constructibility", 4, "hypergon_constructibility"), ("box_kite", 5, "box_kite"),
           ("add_scale_sign", 6, "add_scale_sign"), ("bracketing_firing_order", 7, "bracketing_firing_order"), ("relativity", 8, "relativity"), ("tier8_sedenion", 9, "tier8_sedenion"),
           ("pi_derivations", 10, "pi_derivations"), ("circle_atlas", 11, "circle_atlas"), ("inversion", 12, "inversion"), ("derivation_chain", 14, "derivation_chain"),
           ("oblique_gear", 15, "oblique_gear"), ("nightmare_group", 19, "nightmare_group"), ("two_trees", 20, "two_trees"), ("phase_operator", 21, "phase_operator"), ("uns", 22, "uns"), ("demarrais_boxkite", 23, "demarrais_boxkite")]
PURPOSE = {
    "hrb": "Ĥ_RB, the Noether Current Operator: a 16-component vector ψ goes in, the sigma_rb tilt and axis come out, with the currents J_red and J_blue (Ĥ_RB − Ĥ_BR = J_red + J_blue).",
    "t32_nilpotency": "The Hyperwebster address and the T32/GF(2) algebra: every word is nilpotent or an involutory unit (the square law), with a detector and a prime control.",
    "hypergon_constructibility": "Gauss–Wantzel constructibility of the sixteen sedenion hypergons (4 of 16 constructible), the Niemeier gap {1, 11, 15} with its Moonshine control, and the n-ball.",
    "box_kite": "The sedenion zero-divisor geometry made visible and exactly enumerable: the 42 assessors in seven box-kites, the Fano plane and PG(3,2), the associator, the labelled group.",
    "add_scale_sign": "The tier-0 value type: elements of the affine group Aff(1, ℝ) = ADD ⋊ (SCALE × SIGN), with its bracket, the fold and the word readout.",
    "bracketing_firing_order": "Bracketing, firing order and set membership on a 16-component sedenion vector: the four orderings, and how the vector evolves under each.",
    "relativity": "Special and general relativity as four spaces, each with its jurisdiction (the operations legal there): Minkowski, curved spacetime, tangent and metric spaces.",
    "tier8_sedenion": "The claude.ai-era D-CS sedenion paper, measured: the claim census (7 of 14 fail), the gain spectrum of a unit sedenion, and what survives.",
    "pi_derivations": "Every route to π run from its own inputs and classed emergent or constructed, with the value compared with math.pi only at the end.",
    "circle_atlas": "Every viewport through which the project's mathematics meets a circle, with the way in and the way out measured and the gaps listed.",
    "inversion": "The (I|O) inversion map J_N: (r, θ) → (1/r, θ + π/2), of order 4 with no fixed point: what it computes and what was claimed of it.",
    "nightmare_group": "The Monster and its 70 siblings: the 71 holomorphic c = 24 VOAs, the lattices and modular forms behind them, the Monster from its degrees, and the Fermat side.",
    "two_trees": "Telperion (the primes) and Laurelin (the factors): the crossings, the split of zeta, the sedenion zero divisors, the zeros, and the nine views of the AbrikosovTree header.",
    "uns": "The arena as a coordinate system (a distance and two angles, and the n-dimensional form) with the ten curves of the author's graph placed on its equator: rotate it with the mouse.",
    "phase_operator": "One object, two depictions: the offset and the gate of G(phi) = exp(phi J): winding, the unit n-ball volume as an offset, a triangle's angle sum, the tier-0 lineage of the gate and the arena change, the scalar phase scaling function, and the sedenion tower where the gate stops being an isometry.",
    "derivation_chain": "The author's derivation chain as a chain of claims with computed checks: what was computed, what was labelled, and what failed.",
    "demarrais_boxkite": "De Marrais's box-kites from the doubling rule up: the 16-D space under projections you set, zoom from the whole structure to the bits, all closed zero-product chains, twists, PSL(2,7) and a probe.",
    "oblique_gear": "One angle against another: the black-hole crank angle against the galaxy rotation-curve tangent angle (a data point), with a Wankel gear and a helix gauge as real-world checks.",
}
_EMAIL = os.environ.get("PD_CONTACT_EMAIL", "").strip()
CT = ('<div class="ct"><b>Michael Rendier</b> ' + (f'<a href="mailto:{html.escape(_EMAIL)}">✉ {html.escape(_EMAIL)}</a> · ' if _EMAIL else '') +
      '<a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a> · <a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener">ORCID 0009-0007-7239-6760</a></div>')
CSS = """.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin:12px 0}.grid .card{margin:0;padding:0;overflow:hidden;display:flex;flex-direction:column}
.hdr{display:block;height:150px;overflow:hidden;background:#151a33}.hdr img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}.body{padding:10px 14px 12px;display:flex;flex-direction:column;gap:6px;flex:1}
.body h3{margin:0;font-size:16px}.body p{margin:0;font-size:14px}.flow{display:flex;gap:10px;align-items:center;border-top:1px solid var(--line);padding-top:8px;font-size:13px}.flow img{width:96px;height:58px;object-fit:contain;background:#fff;border:1px solid var(--line);border-radius:4px}
.btn{display:inline-block;background:var(--acc);color:var(--bg);border-radius:8px;padding:4px 12px;text-decoration:none;font-size:13px;margin:0 6px 0 0}.btn.o{background:none;color:var(--acc);border:1px solid var(--acc)}details{font-size:13px}details summary{cursor:pointer;color:var(--mut)}details ul{margin:4px 0 0;padding-left:18px}
:root{--bg:#f4f6fb;--fg:#1b2033;--mut:#4d5775;--card:#fff;--line:#d9deee;--acc:#2f4fc4}
@media (prefers-color-scheme:dark){:root{--bg:#0d1020;--fg:#e6e9f5;--mut:#a9b3d4;--card:#161b33;--line:#2a3257;--acc:#9fb3ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif}header,main,footer{max-width:1000px;margin:0 auto;padding:12px 16px}h1{font-size:22px;margin:6px 0 2px}
.sub{color:var(--mut)}a{color:var(--acc)}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 16px;margin:12px 0}.card h2{font-size:17px;margin:0 0 2px}
.card ul{margin:6px 0 4px;padding-left:20px}.ct{background:#151a33;color:#c9d1ff;font-size:13px;text-align:center;padding:6px 16px}.ct a{color:#9fb3ff;text-decoration:none;margin:0 8px}
.vqnav{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 8px}.vqnav a{border:1px solid var(--line);border-radius:8px;padding:3px 10px;font-size:13px;text-decoration:none;background:var(--card);color:var(--acc)}.vqnav a:hover{border-color:var(--acc)}
footer{color:var(--mut);font-size:13px}.tag{display:inline-block;font:12px monospace;border:1px solid var(--line);border-radius:5px;padding:0 6px;color:var(--mut)}"""


def strip(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t)).strip()


def read(d):
    s = open(os.path.join(HERE, d, "index.html"), encoding="utf-8").read()
    title = strip(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    m = re.search(r'<div class="sub">(.*?)</div>', s, re.S)
    sub = strip(m.group(1)) if m else ""
    if not sub:
        m = re.search(r'<p class="lead">(.*?)</p>', s, re.S)
        sub = strip(m.group(1)) if m else ""
    pages, seen = [], set()
    for href, txt in re.findall(r"""<a href=['"]([^'"#?]+\.html)['"][^>]*>(.*?)</a>""", s, re.S):
        if href not in seen and href != "index.html" and not href.startswith(("http", "..")):
            seen.add(href)
            pages.append((href, strip(txt)))
    return title, sub, pages


def main():
    import json
    cards, total = [], 0
    for d, n, name in ENGINES:
        title, sub, pages = read(d)
        total += len(pages)
        man = json.load(open(os.path.join(__import__("glob").glob(os.path.join(HERE, "..", "engines", "*", name))[0], "manifest.json"), encoding="utf-8"))
        flow = f"../docs/flowcharts/{name}_flow.svg"
        has_flow = os.path.exists(os.path.join(HERE, "thumbs", f"{d}_flow.png"))
        img = f'<a class="hdr" href="{d}/index.html"><img src="thumbs/{d}.jpg" alt="{html.escape(title)}"></a>' if os.path.exists(os.path.join(HERE, "thumbs", f"{d}.jpg")) else f'<a class="hdr" href="{d}/index.html"></a>'
        fl = (f'<div class="flow"><a href="{flow}"><img src="thumbs/{d}_flow.png" alt="code flow chart of {name}"></a><span><a href="{flow}">Code flow chart</a><br>derived from the source by <code>tools/flowchart.py</code></span></div>' if has_flow else "")
        li = "".join(f'<li><a href="{d}/{h}">{html.escape(t)}</a></li>' for h, t in pages)
        cards.append(f'<div class="card" id="{d}">{img}<div class="body"><h3>{html.escape(title)}</h3><div class="sub">engine {n} · <code>{name}</code> · v{man.get("version", "?")} · floor {man.get("confidence_floor", "?")} · {len(pages)} pages</div>'
                     f'<p>{html.escape(PURPOSE[d])}</p>{fl}<div><a class="btn" href="{d}/index.html">Open gallery</a><a class="btn o" href="https://github.com/michaelrendier/ValaQuenta/blob/main/wiki/{name}.md" target="_blank" rel="noopener">Wiki</a></div>'
                     f'<details><summary>The {len(pages)} pages</summary><ul>{li}</ul></details></div></div>')
    out = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ValaQuenta engine galleries</title>
<link rel="icon" type="image/png" href="favicon.png"><style>{CSS}</style><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_index.py from the engine galleries' own index pages and manifests; thumbnails by build_thumbs.py. --></head><body>{CT}
<header><nav class="vqnav"><a href="https://michaelrendier.github.io/gallery/ValaQuenta.html">← ValaQuenta (repository page)</a><a href="https://michaelrendier.github.io/">All galleries</a></nav><h1>ValaQuenta: the engine galleries</h1><div class="sub">{len(ENGINES)} engines, {total} pages. One box per engine: a picture from its gallery, what the engine is for, its code flow chart, and the pages. Each page recomputes its numbers in the browser and compares them with the Python engine of the same name; a picture shows a structure, it is not evidence. Raw Canvas 2D or WebGL, no libraries, no network. The engineering paper (<a href="https://github.com/michaelrendier/ValaQuenta/blob/main/paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md" target="_blank" rel="noopener">paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md</a>) links each engine's section to its pages.</div></header>
<main><div class="grid">{"".join(cards)}</div></main>
<footer><p><b>GitHub source.</b> <a href="https://github.com/michaelrendier/ValaQuenta/tree/main/gallery" target="_blank" rel="noopener">ValaQuenta/gallery</a>: one directory per engine, each with <code>build_data.py</code> and <code>build_pages.py</code> (or the equivalents), the pages, and <code>serve_gallery.sh</code>. Documentation: <a href="https://michaelrendier.github.io/ValaQuenta/" target="_blank" rel="noopener">the API pages</a>.</p></footer></body></html>"""
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(out)
    print("wrote index.html:", len(ENGINES), "engines,", total, "pages")


if __name__ == "__main__":
    main()
