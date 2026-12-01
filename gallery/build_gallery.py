#!/usr/bin/env python3
"""gallery/build_gallery.py -- the ValaQuenta galleries in the one gallery style of michaelrendier.github.io (the VAPMIP gallery page): gallery/index.html (every engine) and
gallery/clay_millennium/index.html (the Clay Millennium Problems, a gallery of its own). Uses the shared template ContextPlease/claude/galleries/image_gallery_template.html.

Every engine gets a card (its code flow chart, what it does, links to wiki, toolbox, notebook, paper); every interactive page of an engine gallery gets a card with its thumbnail
(gallery/thumbs/pages/, made by build_thumbs.py --pages) and opens in the lightbox as the live page. Groups are the engine categories. Nav: back to the ValaQuenta repository page,
GitHub, all galleries. Run:  python3 gallery/build_gallery.py   (from the ValaQuenta directory or anywhere)"""
import base64, datetime, glob, html, importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); PLACE = os.path.dirname(ROOT)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, PLACE)
import build_index as bi  # noqa: E402
import restructure as R  # noqa: E402
from ValaQuenta.engine.layout import engine_dirs  # noqa: E402
GAL = os.path.join(PLACE, "ContextPlease", "claude", "galleries"); sys.path.insert(0, GAL)
import contact  # noqa: E402
GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
NAV = [dict(label="← ValaQuenta (repository page)", url="https://michaelrendier.github.io/gallery/ValaQuenta.html"), dict(label="GitHub", url="https://github.com/michaelrendier/ValaQuenta"),
       dict(label="All galleries", url="https://michaelrendier.github.io/")]
GALDIR = {name: d for d, n, name in bi.ENGINES}
CATTITLE = {"foundations": "Foundations", "sedenion_algebra": "Sedenion algebra", "operators": "Operators (Ĥ_RB family)", "riemann_and_primes": "Riemann zeros and primes", "physics": "Physics",
            "number_theory_and_crypto": "Number theory and crypto", "language_and_semantics": "Language and semantics", "statistics_and_signal": "Statistics and signal", "chemistry": "Chemistry"}
CATBLURB = {"foundations": "The tier-0 datatypes, constants, units and the circle.", "sedenion_algebra": "Sedenion zero-divisor geometry, brackets and firing order.", "operators": "The Ĥ_RB operator family and its balance.",
            "riemann_and_primes": "Riemann zeros, the two trees, primes and the Clay problems.", "physics": "Relativity, Lagrangians, Noether, cosmology and lensing.", "number_theory_and_crypto": "Factors, the Monster, Fermat, diagonal arguments, key recovery.",
            "language_and_semantics": "Words as addresses.", "statistics_and_signal": "Statistics, probability and sonification.", "chemistry": "Algebraic signatures of molecules."}
DONE = {"constants", "h_rb_hat", "t32_nilpotency", "hypergon_constructibility", "box_kite", "add_scale_sign", "bracketing_firing_order", "relativity", "tier8_sedenion", "pi_derivations", "circle_atlas", "inversion",
        "berry_keating", "derivation_chain", "oblique_gear", "angular_rank", "inductive_onset_residual", "clay_millennium", "nightmare_group", "two_trees"}
fav = open(os.path.join(GAL, "favicon_datauri.txt")).read().strip()
def page_thumb(d, h): return f"thumbs/pages/{d}__{h[:-5]}.jpg"
def build(out, name, tagline, groups, items, base, nav, slug_title):
    for k, x in enumerate(items): x["id"] = k
    order = {g["name"]: i for i, g in enumerate(groups)}; items.sort(key=lambda x: (order.get(x["group"], 99), x.get("o", 0))); [x.update(id=i) for i, x in enumerate(items)]
    for g in groups: g["count"] = sum(1 for x in items if x["group"] == g["name"])
    groups = [g for g in groups if g["count"]]
    data = dict(name=name, tagline=tagline, built=datetime.date.today().isoformat(), thumb_bright=False, repo="ValaQuenta", nav=nav, base=base, groups=groups, items=items, port=0)
    tpl = open(os.path.join(GAL, "image_gallery_template.html"), encoding="utf-8").read()
    tpl = tpl.replace("%%TITLE%%", html.escape(slug_title)).replace("/*DATA*/", json.dumps(data, ensure_ascii=False)).replace("%%FAVICON%%", "favicon.png").replace("%%CT_CSS%%", contact.CSS).replace("%%CT_TOP%%", contact.top()).replace("%%CT_BOTTOM%%", contact.bottom())
    open(out, "w", encoding="utf-8").write(tpl); print(out, len(items), "cards in", len(groups), "groups")
def engines():
    dirs = engine_dirs(); items = []
    for name, p in sorted(dirs.items()):
        cat = os.path.basename(os.path.dirname(p)); mf = os.path.join(p, "manifest.json"); man = json.load(open(mf)) if os.path.exists(mf) else {}
        if name == "clay_millennium": continue
        flow = f"../docs/flowcharts/{name}_flow.png"
        if not os.path.exists(os.path.join(ROOT, "docs", "flowcharts", f"{name}_flow.png")): continue
        d = GALDIR.get(name); head = f"thumbs/{d}.jpg" if d and os.path.exists(os.path.join(HERE, "thumbs", f"{d}.jpg")) else flow
        pv = man.get("provenance", {}) if isinstance(man.get("provenance"), dict) else {}
        links = [dict(label="Wiki", url=GH + f"wiki/{name}.md"), dict(label="Code flow chart (SVG)", url=f"../docs/flowcharts/{name}_flow.svg")]
        nb = pv.get("notebook")
        if nb: links.append(dict(label="Notebook", url="https://github.com/michaelrendier/" + nb))
        tb = glob.glob(os.path.join(ROOT, "wiki", "toolbox", f"*_{name}.md"))
        if tb: links.append(dict(label="Toolbox (every equation)", url=GH + "wiki/toolbox/" + os.path.basename(tb[0])))
        links.append(dict(label="Source", url=f"https://github.com/michaelrendier/ValaQuenta/tree/main/engines/{cat}/{name}"))
        status = "cleaned (Clean House)" if name in DONE else "not yet cleaned: see ENGINE_ACCOUNTING.md"
        desc = f"**{man.get('display', name)}.** {man.get('summary', '')}\n- version {man.get('version', '?')} · confidence floor {man.get('confidence_floor', '?')} · {status}"
        if d: desc += f"\n- {len(bi.read(d)[2])} interactive pages in this gallery"
        items.append(dict(path=f"engines/{cat}/{name}", url=head, title=(man.get("display") or name), group=CATTITLE[cat], type="engine", w=0, h=0, frames=1, bytes=0, mtime="", added="", commit="", commit_msg="",
                          also=[], generated_by=[], referenced_in=[], desc=desc, links=links, o=(0, name), page=None))
    for d, n, name in bi.ENGINES:
        try: cat = R.NEW[name]
        except KeyError: cat = "operators" if name == "h_rb_hat" else None
        if name == "h_rb_hat": cat = "operators"
        for k, (h, t) in enumerate(bi.read(d)[2]):
            th = page_thumb(d, h)
            if not os.path.exists(os.path.join(HERE, th)): continue
            items.append(dict(path=f"gallery/{d}/{h}", url=th, page=f"{d}/{h}", title=t, group=CATTITLE[cat], type="page", w=0, h=0, frames=1, bytes=0, mtime="", added="", commit="", commit_msg="", also=[],
                              generated_by=[], referenced_in=[], desc=f"Interactive page of the `{name}` gallery (raw Canvas 2D or WebGL, no libraries, no network).", links=[dict(label="Engine gallery page list", url=f"{d}/index.html")], o=(1, d, k)))
    return items
def main():
    import standardize; standardize.main()      # every page of every engine gallery in the one standard style (idempotent)
    items = engines()
    for it in items: it["o"] = list(it["o"])
    groups = [dict(name=CATTITLE[c], blurb=CATBLURB[c]) for c in CATTITLE]
    build(os.path.join(HERE, "index.html"), "ValaQuenta engine galleries", "Every ValaQuenta engine as a card with its code flow chart, what it does and links to its wiki, toolbox, notebook and source, and every interactive page of the engine galleries. Pictures show a space or a machinery; they are not evidence.", groups, items, "", NAV, "ValaQuenta engine galleries")
    # Clay
    cd = os.path.join(HERE, "clay_millennium"); sys.path.insert(0, cd)
    keys = ["riemann", "yangmills", "navierstokes", "pnp", "hodge", "bsd", "poincare"]; citems, cgroups = [], []
    for key in keys:
        mod = importlib.import_module(f"pages_{key}"); pr = mod.PROBLEM
        cgroups.append(dict(name=pr["title"], blurb=html.unescape(__import__("re").sub(r"<[^>]+>", "", pr["statement"]))[:600]))
        for k, pg in enumerate(mod.PAGES):
            th = f"../thumbs/pages/clay_millennium__{pg['fname'][:-5]}.jpg"
            citems.append(dict(path=f"gallery/clay_millennium/{pg['fname']}", url=th, page=pg["fname"], title=pg["title"], group=pr["title"], type="page", w=0, h=0, frames=1, bytes=0, mtime="", added="", commit="", commit_msg="", also=[],
                               generated_by=[], referenced_in=[], desc=pg["sub"], links=[dict(label="Statement of the problem", url=pr["stmt_url"][0])], o=[k]))
    build(os.path.join(cd, "index.html"), "Clay Millennium Problems", "The seven Clay Millennium Problems as ValaQuenta engine `clay_millennium` computes them: one group per problem, each page a live computation (raw Canvas 2D, no libraries, no network). This gallery stands apart from the engine galleries.", cgroups, citems, "", NAV, "Clay Millennium Problems gallery")
main()
