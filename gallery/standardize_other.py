#!/usr/bin/env python3
"""gallery/standardize_other.py -- the standard page style (vq_lib/vq.css, page.js) for the interactive galleries of the other repositories: RiemannHypothesisProof/visualizations/javascript (index and the Aizawa-vs-zeta page)
and the flow player. Each repository keeps its own copy of the three standard files beside its pages (a repository's Pages site must not depend on another repository).   Run:  python3 gallery/standardize_other.py"""
import os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import standardize as S
PLACE = os.path.dirname(os.path.dirname(HERE))
def lib(dst):
    for f in ("vq.css", "page.js"): shutil.copy(os.path.join(S.LIB, f), os.path.join(dst, f))
    shutil.copy(os.path.join(S.LIB, "favicon.png"), os.path.join(dst, "favicon.png"))
def app(f, nav):
    """A single-page application (own panels and scripts): the standard head links, contact bar, header and footer; its own <style>, panels and scripts are left as written."""
    s = open(f, encoding="utf-8").read()
    if S.MARK in s: return False
    m = re.search(r"<header[^>]*>(.*?)</header>", s, re.S); hd = m.group(1); h1 = re.search(r"<h1[^>]*>(.*?)</h1>", hd, re.S).group(1).strip()
    sub = " ".join(re.findall(r'<div class="sub"[^>]*>(.*?)</div>', hd, re.S)); lead = f'<p class="lead" style="max-width:1100px;margin:6px auto;padding:0 16px">{sub}</p>' if sub else ""
    links = '<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="vq.css"><script src="page.js"></script>'
    s = re.sub(r'<link rel="icon"[^>]*>', "", s); i = s.index("<style"); s = s[:i] + links + s[i:]
    header = f'<header class="pg"><img src="favicon.png" alt=""><div><h1>{h1}</h1></div><span class="sp"></span><nav>{nav}</nav><button id="th" title="light / dark">☾ / ☀</button></header>'
    s = s.replace(m.group(0), S.MARK + S.CT_BAR + header + lead, 1); s = s.replace("</body>", S.CT_FOOT + "</body>", 1); open(f, "w", encoding="utf-8").write(s); return True
def main():
    d = os.path.join(PLACE, "RiemannHypothesisProof", "visualizations", "javascript"); lib(d)
    nav = '<a href="index.html">Visualizations index</a><a href="https://michaelrendier.github.io/gallery/RiemannHypothesisProof.html">← RiemannHypothesisProof (repository page)</a><a href="https://michaelrendier.github.io/">All galleries</a>'
    print("rhp index", S.page(os.path.join(d, "index.html"), base="", extra_nav=nav, d="rhp_js"), "aizawa", app(os.path.join(d, "webgl_aizawa_vs_zeta_uns.html"), nav))
main()
