#!/usr/bin/env python3
"""build_pages.py -- writes the five canvas2d_*.html pages and index.html of the derivation_chain gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in dc.js, checked against dc_data.js (baked by build_data.py from the Python engine).
The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs; the address is not stored in this file.
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/riemann_and_primes/derivation_chain/maths.py", "ValaQuenta/engines/riemann_and_primes/derivation_chain/maths.py", "the chain as written (retracted lines kept and labelled), the computed functions, CLAIMS and OUTCOMES"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_derivation_chain.py", "ValaQuenta/tests/test_derivation_chain.py", "the tests (31): the computed results and the specimen tests that pin the retractions"),
    (f"{GH}/ValaQuenta/blob/main/wiki/derivation_chain.md", "ValaQuenta/wiki/derivation_chain.md", "the record page: computed tables, claims DC-1 to DC-14, outcome of each function"),
    (f"{GH}/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-008: what was claimed in this engine and why it fails"),
    (f"{GH}/ValaQuenta/blob/main/engine/constants.py", "ValaQuenta/engine/constants.py", "the code root: A_PI, D_STAR = 0.246 (the working value) and the four faces of d*"),
    (f"{GH}/RiemannHypothesisProof/blob/main/docs/four_dstar_2026-11-12.md", "RiemannHypothesisProof/docs/four_dstar_2026-11-12.md", "the four d* values against what was measured: the identities used on the landscape page"),
    (f"{GH}/ValaQuenta/blob/main/wiki/d_star_rg.md", "ValaQuenta/wiki/d_star_rg.md", "d*_RG: the renormalisation-group face (dimension 8; protocol only; no numeric value)"),
]
REFS = [
    ("Wikipedia, \"Riemann xi function\": ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) and ξ(s) = ξ(1−s).", "https://en.wikipedia.org/wiki/Riemann_xi_function"),
    ("Wikipedia, \"Lambert W function\": W(1) = 0.5671432904… (the omega constant).", "https://en.wikipedia.org/wiki/Lambert_W_function"),
    ("LMFDB, elliptic curve 37.a1 (y² + y = x³ − x): conductor 37, rank 1, the curve of smallest conductor with positive rank.", "https://www.lmfdb.org/EllipticCurve/Q/37.a1"),
    ("The PARI/GP project (ellrank, ellanalyticrank, lfunlambda: used through cypari).", "https://pari.math.u-bordeaux.fr/"),
    ("Wikipedia, \"Modularity theorem\": the L-function of an elliptic curve over ℚ is that of a weight-2 newform; its functional equation is s ↔ 2 − s.", "https://en.wikipedia.org/wiki/Modularity_theorem"),
    ("T. Tao, \"Finite time blowup for an averaged three-dimensional Navier–Stokes equation\", J. Amer. Math. Soc. 29 (2016) 601–674 (cited in the engine).", "https://www.ams.org/jams/2016-29-03/S0894-0347-2015-00838-4/"),
    ("MDN Web Docs, Canvas API.", "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API"),
]
_EMAIL = os.environ.get("PD_CONTACT_EMAIL", "").strip()
CT = ('<div class="ct"><b>Michael Rendier</b> ' + (f'<a href="mailto:{html.escape(_EMAIL)}">✉ {html.escape(_EMAIL)}</a> · ' if _EMAIL else '') +
      '<a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a> · <a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener">ORCID 0009-0007-7239-6760</a></div>')


def about_card(looking, read, shows, not_shows, numbers):
    return ('<div class="card"><b>About this visual</b>'
            f'<p><b>What you are looking at.</b> {looking}</p><p><b>How to read it.</b> {read}</p>'
            f'<p><b>What it shows.</b> {shows}</p><p><b>What it does not show.</b> {not_shows}</p><p><b>Numbers to check.</b> {numbers}</p></div>')


ABOUT = {
 "canvas2d_conjugate_blind.html": about_card(
    "Two curves over t from 0 to 40. Blue: |ξ(½ + it)|, the completed zeta function on the critical line (log scale, from mpmath). Orange: the truncated Euler product over the first k primes at s = ½ + it, which is what the engine's old check used. The dark dashed curve lies exactly on the orange one: it is the same product at s = ½ − it. Dotted verticals are the engine's first zeros.",
    "Slide the number of primes from 1 to 15: the orange curve changes and never dips at a zero, while the blue curve plunges at every dotted line. Switch the dark dashed curve on and off: nothing moves. Move the cursor t₀ for the three numbers.",
    "That the engine's \"verification\" (|E(½+iγ)| = |E(½−iγ)|, labelled R†=B) compares a complex number with its conjugate, so it holds for every function whose coefficients are real, and that the truncated Euler product does not converge on the critical line, so it cannot see a zero. The real functional equation ξ(s) = ξ(1−s) is reproduced by an independent computation (table below).",
    "That the Riemann hypothesis is true or false: this page and the engine do not decide it (it is reported verified in Lean by Alpöge and Claude; the repository keeps a local copy as a control group). It does not show an operator R̂ whose adjoint is B̂ (claim DC-1: no operator is built).",
    "ξ(0.3 + 14i) = (1.6618e−4, −3.2022e−4) = ξ(0.7 − 14i); the 15-prime product at γ₁ = 14.134725 is 0.1026 while |ζ(½ + iγ₁)| = 1.1e−7; |E(½ + it)| − |E(½ − it)| is 0.0 at every t. All 401 products and four ξ pairs are checked on load."),
 "canvas2d_gap_rounding.html": about_card(
    "The quantity the engine called a \"Yang–Mills mass gap\": A_PI − d*·ln 10, plotted against the value of d* that is typed into the code. A_PI = W(1) = 0.5671432904 is computed on the page by Newton's method.",
    "Drag d*. The line is straight with slope −ln 10. It crosses zero at d* = Ω/ln 10 = 0.2463072015 (the Flow face); at the working value 0.246 the \"gap\" is 7.0736e−4; to the right of the crossing it is negative.",
    "That the \"gap\" is ln 10 times the rounding of d*: it follows the typed value one for one, it is zero exactly when d* = Ω/ln 10, and it is positive only when d* is typed below that value. A \"mass gap\" that changes sign when you retype a constant is not a spectral quantity.",
    "Any physical gap. No Yang–Mills spectrum is computed anywhere in the engine; the working value 0.246 is the one the code runs with (engine/constants.py), and this page makes no claim about why it was chosen.",
    "d* = 0.2460: +7.074e−4; 0.2461: +4.771e−4; 0.24631: −6.444e−6; 0.2463072015: 0; 0.2464: −2.137e−4. Thirty-one values are checked on load against the engine, and W(1) against the baked mpmath value to 1e−15."),
 "canvas2d_tower_null.html": about_card(
    "The claim d*_ℝ + d*_ℂ + d*_ℍ + d*_𝕆 = ln 10, tested the way a coincidence claim is tested. Left: thirteen simple weight functions w(dim) over the dimensions 1, 2, 4, 8 of the Cayley–Dickson strata; each bar is d* × Σ w(dim). The vertical line is the target. Right: for a grid of 3,000 targets between 1 and 4, how close the nearest of the thirteen bars comes.",
    "Move the target (default ln 10). The readout gives the distance to the nearest bar and the share of all targets in [1, 4] that the same thirteen bars reach as closely. Change d* between the working value and the Flow value: the bars barely move.",
    "That ln 10 is not singled out: the closest bar is 0.157 from it, and 58.5% of targets in [1, 4] are reached at least as closely. Among the three weights the engine itself tried, log₂(dim+1) is closest (1.987, residual 0.316), not the linear one as the old derivation text said.",
    "That no weight function exists: the claim DC-13 stays open. The thirteen weights are a family chosen for this check, not an exhaustive one; the null shows the search gives no evidence, it does not show the sum is not ln 10.",
    "bars at d* = 0.246: d 3.690, d² 20.91, √d 1.782, ln(d+1) 1.377, log₂(d+1) 1.987, log₂ d 1.476, ln d 1.023, 1 0.984, d ln d 5.797, 1/d 0.461, d+1 4.674, log₂ d + 1 2.460, ln d + 1 2.007. The grid fraction 0.585 (the engine's random draw of 20,000 gives 0.590); the histogram is recomputed on load."),
 "canvas2d_curve_ranks.html": about_card(
    "Left: the real points of an elliptic curve with its rational points marked (the generators from PARI and their multiples, and the torsion points). Right: the completed L-function Λ(s) of ζ and of the curve y² = x³ − x, with its mirror image about the centre of its functional equation.",
    "Choose a curve. The table gives its conductor, its rank, its analytic rank (the order of vanishing of L at the centre) and the rank the engine had typed. On the right, switch between ζ and E: the dashed mirror lies on the solid curve only when it is reflected about the centre of that function's own equation.",
    "That rank equals analytic rank on these four curves (computed, not a proof), that the curve the engine typed as rank 1, y² = x³ − x² − 2x, has rank 0 (conductor 96), and that the rank-1 curve is y² + y = x³ − x (conductor 37). Also that ζ is symmetric about ½ and an elliptic-curve L-function about 1: the same kind of symmetry, not the same equation.",
    "The Birch and Swinnerton-Dyer conjecture in general, or any link from rank to a \"Blue eigenspace\" (claim DC-8): the engine's blue energies take no curve at all (g₂, g₃ = 1, 0 on every call).",
    "ranks: y² = x³ − x (32): 0; y² + y = x³ − x (37): 1; y² + y = x³ − 7x + 6 (5077): 3; y² = x³ − x² − 2x (96): 0 (typed 1). Leading coefficients of L at the centre: 0.6555, 0.3060, 10.391, 1.0011. Every plotted rational point is checked on the curve equation on load."),
 "canvas2d_ln10_landscape.html": about_card(
    "A first draft of the author's chart of ln 10 in radial complex spherical polar coordinates (Universal Native Space): horizontal radius = decimal digits r (the native metric ds = d·log₁₀), azimuth = the complex phase, height = natural-log nats. The cone z = ln 10 · r is the landscape; the terraces under it are steps of run d*_taut (one step of r) and rise Ω. The grey base disk is the equatorial plane σ_ζ = ½ (the Boundary). The ring at the centre is d*_RG (the Stability).",
    "Drag to rotate, wheel to zoom, double-click to reset; the buttons give the isometric view, the view down the axis and the side view. Tick the second staircase to see the working value 0.246 build its terraces: the slider multiplies the difference from the Flow value so the miss can be seen. Play grows the spiral T: x → x^(1+i d*) up the cone.",
    "How the four faces fit one picture: Flow is the terrace run (0.24631 digits), the Translator is the rise per step (Ω = 0.56714 nats) and also the slope (Ω / d*_taut = ln 10), the Boundary is the first ring, at r = d* = log₁₀ e^Ω, where the crossing X* = e^Ω = 1.7632 sits at height Ω, and the Stability is the centre. One decade is 4.0600 steps. With the working value 0.246 the staircase misses the cone by 7.07e−4 nats per step: the rounding of d*.",
    "A value for d*_RG: it has none (dimension 8, numeric OPEN, no closed form; the wiki's \"≈ 0.24631\" is its stated target, and nothing is drawn at that radius for it). That this chart is the right coordinate system for the zeta zeros: it is the author's reading (claim), and the page computes only the identities among the four values and the spiral.",
    "d*_taut = 0.2463072015, Ω = 0.5671432904, ln 10 = 2.3025850930, Ω / d*_taut = ln 10, 1 / d*_taut = 4.0600 steps per decade, X* = 1.7632 with log₁₀ X* = 0.24631 and ln X* = 0.56714; bearing of x^(1+i d*) = atan d* = 13.84°. All checked on load, with the 241 spiral points."),
}


def page(fname, title, sub, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="dc.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: dc.js. Data: dc_data.js, baked by build_data.py from the Python engine (derivation_chain 0.2; mpmath, PARI). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Derivation chain gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Every number shown is recomputed in the browser by <code>dc.js</code> with the same formulas as the Python engine and compared with <code>dc_data.js</code> (baked by <code>build_data.py</code>; ξ from mpmath, curves and L-functions from PARI).</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="dc_data.js"></script><script src="dc.js"></script><script>
const K=window.DC, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n), PI=K.PI;
function axes(g,L,T,W,H){g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);}
function loop(btn,step,ms){let timer=null;btn.onclick=()=>{if(timer){clearInterval(timer);timer=null;btn.textContent='play';return;}btn.textContent='pause';timer=setInterval(step,ms||40);};}
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", fname[:-5]).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the check that cannot see a zero
page("canvas2d_conjugate_blind.html", "A check that cannot see a zero",
     "|E(½+it)| = |E(½−it)| holds for any real series; ξ(s) = ξ(1−s) is a different statement.",
     """<div class="card"><div class="row"><label>primes in the product <input type="range" id="np" min="1" max="15" value="15"></label><span id="npv" class="mono"></span>
<label><input type="checkbox" id="sx" checked> |ξ(½+it)|</label><label><input type="checkbox" id="sp" checked> |E(½+it)|</label><label><input type="checkbox" id="sn" checked> |E(½−it)| (dashed)</label><label><input type="checkbox" id="sz" checked> zeros</label></div>
<div class="row"><label>cursor t₀ <input type="range" id="t0" min="0" max="400" value="141"></label></div>
<canvas id="c1" width="940" height="430"></canvas><div class="info mono pre" id="info"></div>
<table class="mono" id="tb"></table></div>""",
     r"""
const C=D.conj,cv=$('c1');
function draw(){const k=+$('np').value,t0=+$('t0').value/10,P=C.primes.slice(0,k);$('npv').textContent=k+' prime'+(k>1?'s':'');
 const g=K.fit(cv,940,430),L=60,T=14,W=860,H=370,lo=-14,hi=1.2,X=t=>L+W*t/40,Y=v=>T+H*(hi-Math.max(lo,Math.min(hi,v)))/(hi-lo);g.clearRect(0,0,940,430);axes(g,L,T,W,H);
 g.font='11px system-ui';g.fillStyle=css('--mut');g.textAlign='right';for(let e=-14;e<=0;e+=2){g.fillText('10^'+e,L-6,Y(e)+4);g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,Y(e));g.lineTo(L+W,Y(e));g.stroke();}
 g.textAlign='center';for(let t=0;t<=40;t+=5)g.fillText('t = '+t,X(t),T+H+16);
 if($('sz').checked){g.strokeStyle=css('--mut');g.setLineDash([2,4]);C.zeros.filter(z=>z<=40).forEach(z=>{g.beginPath();g.moveTo(X(z),T);g.lineTo(X(z),T+H);g.stroke();});g.setLineDash([]);}
 const line=(arr,col,w,dash)=>{g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash||[]);g.beginPath();arr.forEach((v,i)=>{const x=X(C.t[i]),y=Y(Math.log10(Math.max(v,1e-300)));i?g.lineTo(x,y):g.moveTo(x,y);});g.stroke();g.setLineDash([]);g.lineWidth=1;};
 const Ep=C.t.map(t=>K.eulerAbs(.5,t,P)),En=C.t.map(t=>K.eulerAbs(.5,-t,P));
 if($('sx').checked)line(C.xi_abs,css('--nil'),2.2);if($('sp').checked)line(Ep,css('--inv'),2.4);if($('sn').checked)line(En,css('--zero'),1.2,[5,4]);
 g.strokeStyle=css('--acc');g.beginPath();g.moveTo(X(t0),T);g.lineTo(X(t0),T+H);g.stroke();
 const i=Math.round(t0*10),ep=K.eulerAbs(.5,t0,P),en=K.eulerAbs(.5,-t0,P);
 $('info').textContent='t₀ = '+t0.toFixed(1)+'   |ξ(½+it₀)| = '+C.xi_abs[i].toExponential(3)+'\n|E(½+it₀)| = '+ep.toExponential(6)+'   |E(½−it₀)| = '+en.toExponential(6)+'   difference = '+Math.abs(ep-en).toExponential(1)+' (the old "R†=B verified")\nblue plunges at every dotted zero; orange (the '+k+'-prime product) does not: it is not ζ on the critical line.';}
['np','sx','sp','sn','sz','t0'].forEach(id=>$(id).oninput=draw);['sx','sp','sn','sz'].forEach(id=>$(id).onchange=draw);
$('tb').innerHTML='<tr><th>s</th><th>ξ(s)</th><th>ξ(1−s)</th><th>|difference|</th></tr>'+C.xipairs.map(p=>'<tr><td>'+p.s[0]+(p.s[1]<0?' − ':' + ')+Math.abs(p.s[1])+'i</td><td>'+p.xi[0].toExponential(4)+(p.xi[1]<0?' − ':' + ')+Math.abs(p.xi[1]).toExponential(4)+'i</td><td>'+p.xi_1ms[0].toExponential(4)+(p.xi_1ms[1]<0?' − ':' + ')+Math.abs(p.xi_1ms[1]).toExponential(4)+'i</td><td>'+Math.hypot(p.xi[0]-p.xi_1ms[0],p.xi[1]-p.xi_1ms[1]).toExponential(1)+'</td></tr>').join('');
draw();
""")

# ------------------------------------------------------------------ 2 the gap is the rounding of d*
page("canvas2d_gap_rounding.html", "The \"gap\" follows the typed d*",
     "A_PI − d*·ln 10 as a function of the value typed for d*: a straight line through zero at Ω/ln 10.",
     """<div class="card"><div class="row"><label>d* <input type="range" id="d" min="24550" max="24700" value="24600" style="width:380px"></label><span id="dv" class="mono"></span>
<button id="b1">working 0.24600</button><button id="b2">Flow Ω/ln 10</button><button id="b3">0.2464</button></div>
<canvas id="c1" width="940" height="400"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const G=D.gap,cv=$('c1');
function draw(){const d=+$('d').value/1e5,g=K.fit(cv,940,400),L=70,T=20,W=840,H=330,x0=.2455,x1=.2470,y0=-.0025,y1=.0025,X=x=>L+W*(x-x0)/(x1-x0),Y=y=>T+H*(y1-y)/(y1-y0);
 g.clearRect(0,0,940,400);axes(g,L,T,W,H);g.font='11px system-ui';g.fillStyle=css('--mut');g.textAlign='right';[-.002,-.001,0,.001,.002].forEach(y=>{g.fillText(y.toFixed(3),L-6,Y(y)+4);g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,Y(y));g.lineTo(L+W,Y(y));g.stroke();});
 g.textAlign='center';for(let x=.2455;x<=.2470001;x+=.0003)g.fillText(x.toFixed(4),X(x),T+H+16);
 g.fillStyle=css('--ok');g.globalAlpha=.08;g.fillRect(L,Y(y1),X(G.taut)-L,Y(0)-Y(y1));g.fillStyle=css('--bad');g.fillRect(X(G.taut),Y(0),L+W-X(G.taut),Y(y0)-Y(0));g.globalAlpha=1;
 g.strokeStyle=css('--inv');g.lineWidth=2.6;g.beginPath();G.d.forEach((x,i)=>{const px=X(x),py=Y(K.gap(x));i?g.lineTo(px,py):g.moveTo(px,py);});g.stroke();g.lineWidth=1;
 g.setLineDash([4,4]);g.strokeStyle=css('--mut');[[.246,'working 0.246'],[G.taut,'Ω/ln 10']].forEach(([x,l])=>{g.beginPath();g.moveTo(X(x),T);g.lineTo(X(x),T+H);g.stroke();g.fillStyle=css('--mut');g.textAlign='left';g.fillText(l,X(x)+4,T+12);});g.setLineDash([]);
 g.fillStyle=css('--bad');g.beginPath();g.arc(X(d),Y(K.gap(d)),7,0,7);g.fill();g.fillStyle=css('--mut');g.textAlign='left';g.fillText('A_PI − d*·ln 10  (positive: left of the crossing; negative: right of it)',L+8,T+H-8);
 const gp=K.gap(d);$('dv').textContent='d* = '+d.toFixed(5);
 $('info').textContent='A_PI = W(1) = '+K.lambertW1().toFixed(10)+' (Newton)   ln 10 = '+K.LN10.toFixed(10)+'   Ω/ln 10 = '+G.taut.toFixed(10)+'\ngap = A_PI − d*·ln 10 = '+gp.toExponential(4)+'   ln 10 × (Ω/ln 10 − d*) = '+(K.LN10*(G.taut-d)).toExponential(4)+'   (the same number)\n'+(gp>0?'positive: d* is typed below Ω/ln 10':(Math.abs(gp)<5e-9?'zero: d* = Ω/ln 10':'negative: d* is typed above Ω/ln 10'))+'   slope = −ln 10 = '+(-K.LN10).toFixed(6)+'   the working value 0.246 gives '+K.gap(.246).toExponential(4);}
$('d').oninput=draw;$('b1').onclick=()=>{$('d').value=24600;draw();};$('b2').onclick=()=>{$('d').value=Math.round(G.taut*1e5);draw();};$('b3').onclick=()=>{$('d').value=24640;draw();};draw();
""")

# ------------------------------------------------------------------ 3 the d* tower, look-elsewhere count
page("canvas2d_tower_null.html", "The d* tower against ln 10: a look-elsewhere count",
     "Thirteen simple weights over the strata 1, 2, 4, 8; how close a random target comes.",
     """<div class="card"><div class="row"><label>d* <input type="range" id="ds" min="24550" max="24700" value="24600"></label><span id="dsv" class="mono"></span>
<label>target <input type="range" id="tg" min="1000" max="4000" value="2303" style="width:320px"></label><span id="tgv" class="mono"></span><button id="bt">target = ln 10</button></div>
<div class="pair"><canvas id="c1" width="520" height="440"></canvas><canvas id="c2" width="400" height="440"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const T=D.tower,c1=$('c1'),c2=$('c2'),NG=T.grid_n;let tgx=K.LN10;
function draw(){const ds=+$('ds').value/1e5,tg=tgx!==null?tgx:+$('tg').value/1000,v=K.towerValues(ds);if(tgx!==null)$('tg').value=Math.round(tgx*1000);$('dsv').textContent='d* = '+ds.toFixed(5);$('tgv').textContent='target = '+tg.toFixed(4);
 const dist=v.map(x=>Math.abs(x-tg)),bi=dist.indexOf(Math.min(...dist)),best=dist[bi];
 const g=K.fit(c1,520,440),L=120,Tp=14,W=380,H=380,mx=6,X=x=>L+W*Math.min(x,mx)/mx,row=H/13;g.clearRect(0,0,520,440);axes(g,L,Tp,W,H);g.font='12px system-ui';
 v.forEach((x,i)=>{const y=Tp+i*row;g.fillStyle=i===bi?css('--inv'):css('--nil');g.globalAlpha=i===bi?1:.55;g.fillRect(L,y+3,X(x)-L,row-6);g.globalAlpha=1;g.fillStyle=css('--fg');g.textAlign='right';g.fillText(T.names[i],L-6,y+row/2+4);g.textAlign='left';g.fillText(x.toFixed(3)+(x>mx?' (off scale)':''),Math.min(X(x)+4,L+W-(x>mx?105:48)),y+row/2+4);});
 g.strokeStyle=css('--bad');g.lineWidth=2;g.beginPath();g.moveTo(X(tg),Tp);g.lineTo(X(tg),Tp+H);g.stroke();g.lineWidth=1;g.fillStyle=css('--bad');g.textAlign='center';g.fillText('target',X(tg),Tp+H+16);
 const gr=Array.from({length:NG},(_,k)=>1+3*k/(NG-1)),near=gr.map(x=>Math.min(...v.map(w=>Math.abs(w-x)))),frac=near.filter(x=>x<=best+1e-12).length/NG;
 const h=new Array(30).fill(0);near.forEach(x=>h[Math.min(29,Math.floor(x/.02))]++);
 const g2=K.fit(c2,400,440),L2=40,T2=30,W2=340,H2=340,hm=Math.max(...h);g2.clearRect(0,0,400,440);axes(g2,L2,T2,W2,H2);
 h.forEach((c,i)=>{const bw=W2/30;g2.fillStyle=(i*.02<=best+1e-12)?css('--ok'):css('--nil');g2.globalAlpha=.75;g2.fillRect(L2+i*bw+1,T2+H2-H2*c/hm,bw-2,H2*c/hm);g2.globalAlpha=1;});
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='left';g2.fillText('nearest-bar distance (0 → 0.6), 3,000 targets in [1, 4]',L2,18);
 g2.strokeStyle=css('--bad');g2.lineWidth=2;g2.beginPath();g2.moveTo(L2+W2*Math.min(best,.6)/.6,T2);g2.lineTo(L2+W2*Math.min(best,.6)/.6,T2+H2);g2.stroke();g2.lineWidth=1;
 g2.fillStyle=css('--fg');g2.fillText('green: targets reached at least as closely as yours',L2,T2+H2+20);
 $('info').textContent='nearest bar to the target: '+T.names[bi]+' = '+v[bi].toFixed(4)+', distance '+best.toFixed(4)+'\nshare of the 3,000 targets in [1, 4] reached at least as closely by these thirteen weights: '+(100*frac).toFixed(1)+'%'+(Math.abs(tg-K.LN10)<1e-12?'   (for ln 10 at d* = 0.246 the engine\'s grid count is '+(100*T.fraction_grid).toFixed(1)+'% and its random draw '+(100*T.fraction_random_python).toFixed(1)+'%)':'')+'\nthe engine\'s own three: '+T.engine_three.map(e=>e[0]+' '+e[1].toFixed(3)+' (residual '+e[2].toFixed(3)+')').join(';  ');}
$('ds').oninput=draw;$('tg').oninput=()=>{tgx=null;draw();};$('bt').onclick=()=>{tgx=K.LN10;draw();};draw();
""")

# ------------------------------------------------------------------ 4 curves, ranks, centres of the functional equation
page("canvas2d_curve_ranks.html", "Ranks of four curves, and two functional equations",
     "Computed with PARI: rank, analytic rank, the rank the engine typed; ζ has centre ½, an elliptic curve centre 1.",
     """<div class="card"><div class="row tabs" id="tabs"></div><div class="pair"><canvas id="c1" width="460" height="430"></canvas><canvas id="c2" width="460" height="430"></canvas></div>
<div class="row"><label><input type="radio" name="L" value="zeta"> Λ_ζ(s), centre ½</label><label><input type="radio" name="L" value="E32" checked> Λ_E(s) for y² = x³ − x, centre 1</label><label><input type="checkbox" id="mw"> also mirror about ½ (the wrong centre)</label></div>
<div class="info mono pre" id="info"></div><table class="mono" id="tb"></table></div>""",
     r"""
const R=D.ranks,c1=$('c1'),c2=$('c2');let sel=1;
R.curves.forEach((c,i)=>{const b=document.createElement('button');b.textContent=c.label+'  (N = '+c.conductor+')';b.onclick=()=>{sel=i;draw();};b.id='tab'+i;$('tabs').appendChild(b);});
function drawCurve(){const c=R.curves[sel],a=c.ainvs,g=K.fit(c1,460,430),L=10,T=10,W=440,H=410,x0=-3.2,x1=7.4,y0=-22,y1=22,X=x=>L+W*(x-x0)/(x1-x0),Y=y=>T+H*(y1-y)/(y1-y0);g.clearRect(0,0,460,430);axes(g,L,T,W,H);
 g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.moveTo(X(0),T);g.lineTo(X(0),T+H);g.stroke();
 g.strokeStyle=css('--nil');g.lineWidth=2;[1,2].forEach(j=>{g.beginPath();let prev=null;c.branches.forEach(b=>{const x=b[0],y=b[j];if(prev!==null&&x-prev>.0151){g.stroke();g.beginPath();}(prev===null||x-prev>.0151)?g.moveTo(X(x),Y(y)):g.lineTo(X(x),Y(y));prev=x;});g.stroke();});g.lineWidth=1;
 // close the oval: join the two branches at the ends of each bounded run
 g.strokeStyle=css('--nil');g.lineWidth=2;let runs=[],cur=[];c.branches.forEach((b,i)=>{if(cur.length&&b[0]-cur[cur.length-1][0]>.0151){runs.push(cur);cur=[];}cur.push(b);});if(cur.length)runs.push(cur);runs.forEach(r=>{if(r[0][0]>-2.99){g.beginPath();g.moveTo(X(r[0][0]),Y(r[0][1]));g.lineTo(X(r[0][0]),Y(r[0][2]));g.stroke();}});g.lineWidth=1;
 c.points.forEach(p=>{g.fillStyle=css('--inv');g.beginPath();g.arc(X(p.x),Y(p.y),5,0,7);g.fill();g.fillStyle=css('--fg');g.font='10px system-ui';g.textAlign='left';g.fillText('('+p.xs+', '+p.ys+')',Math.min(X(p.x)+7,L+W-130),Y(p.y)+(c.points.indexOf(p)%2?16:-8));});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText(c.label+':  orange = rational points (PARI generators, multiples, torsion)',L+6,T+14);}
function drawL(){const which=document.querySelector('input[name=L]:checked').value,Lm=R.lambda[which],k=Lm.k,g=K.fit(c2,460,430),Lx=46,T=24,W=400,H=370,mw=$('mw').checked;g.clearRect(0,0,460,430);axes(g,Lx,T,W,H);
 const ss=Lm.s,vv=Lm.Lambda,s0=ss[0],s1=ss[ss.length-1],lo=Math.min(...vv)-.05*Math.abs(Math.min(...vv))-.05,hi=Math.max(...vv)*1.08+.05,X=s=>Lx+W*(s-s0)/(s1-s0),Y=v=>T+H*(hi-v)/(hi-lo);
 g.strokeStyle=css('--nil');g.lineWidth=2.4;g.beginPath();ss.forEach((s,i)=>{i?g.lineTo(X(s),Y(vv[i])):g.moveTo(X(s),Y(vv[i]));});g.stroke();g.lineWidth=1;
 const mirror=c=>{g.beginPath();let first=true;ss.forEach((s,i)=>{const sm=c-s;if(sm<s0-1e-9||sm>s1+1e-9)return;first?g.moveTo(X(sm),Y(vv[i])):g.lineTo(X(sm),Y(vv[i]));first=false;});g.stroke();};
 g.setLineDash([6,4]);g.strokeStyle=css('--inv');g.lineWidth=2;mirror(k);g.setLineDash([]);if(mw){g.strokeStyle=css('--bad');g.setLineDash([2,3]);mirror(1);if(which==='E32')mirror(1);g.setLineDash([]);}
 if(mw&&which==='E32'){g.strokeStyle=css('--bad');g.setLineDash([2,3]);g.beginPath();let f=true;ss.forEach((s,i)=>{const sm=1-s;if(sm<s0-1e-9||sm>s1+1e-9)return;f?g.moveTo(X(sm),Y(vv[i])):g.lineTo(X(sm),Y(vv[i]));f=false;});g.stroke();g.setLineDash([]);}
 g.lineWidth=1;g.strokeStyle=css('--mut');g.setLineDash([3,4]);const ctr=k/2*(which==='zeta'?1:2)/ (which==='zeta'?1:2);const cc=which==='zeta'?.5:1;g.beginPath();g.moveTo(X(cc),T);g.lineTo(X(cc),T+H);g.stroke();g.setLineDash([]);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText((which==='zeta'?'Λ_ζ(s) = π^(−s/2) Γ(s/2) ζ(s)':'Λ_E(s) = N^(s/2) (2π)^(−s) Γ(s) L(E,s)')+'   blue: Λ(s); orange dashed: Λ(k − s), k = '+k,Lx+6,T+14);g.fillText('red dotted: Λ(1 − s)'+(which==='zeta'?' (the same curve)':' (not the same curve)'),Lx+6,T+30);g.textAlign='center';for(let s=Math.ceil(s0*5)/5;s<=s1;s+=.2)g.fillText(s.toFixed(1),X(s),T+H+14);
 const i4=Lm.s.findIndex(s=>Math.abs(s-(which==='zeta'?.3:.4))<1e-9),j=Lm.s.findIndex(s=>Math.abs(s-(which==='zeta'?.7:.6))<1e-9);return 'Λ('+Lm.s[i4].toFixed(2)+') = '+vv[i4].toFixed(6)+'   Λ('+Lm.s[j].toFixed(2)+') = '+vv[j].toFixed(6)+'   '+(which==='zeta'?'(equal: centre ½)':'(not equal: the centre is not ½)');}
function draw(){drawCurve();const note=drawL(),c=R.curves[sel];
 $('info').textContent=c.label+': conductor '+c.conductor+', rank '+(c.rank_lo===c.rank_hi?c.rank_lo:c.rank_lo+'–'+c.rank_hi)+', analytic rank '+c.analytic_rank+', the engine typed rank '+c.typed+(c.typed===c.rank_lo?' (correct)':'  ← WRONG (retracted row, ACA-008)')+'\n'+note;
 R.curves.forEach((_,i)=>$('tab'+i).style.outline=i===sel?'2px solid '+css('--acc'):'none');}
document.querySelectorAll('input[name=L]').forEach(e=>e.onchange=draw);$('mw').onchange=draw;
$('tb').innerHTML='<tr><th>curve</th><th>conductor</th><th>rank</th><th>analytic rank</th><th>typed in the engine</th><th>typed correct</th></tr>'+R.curves.map(c=>'<tr><td>'+c.label+'</td><td>'+c.conductor+'</td><td>'+c.rank_lo+'</td><td>'+c.analytic_rank+'</td><td>'+c.typed+'</td><td class="'+(c.typed===c.rank_lo?'ok':'bad')+'">'+(c.typed===c.rank_lo?'yes':'no')+'</td></tr>').join('');
draw();
""")

# ------------------------------------------------------------------ 5 ln 10 in radial complex spherical polar coordinates: four values of d*
page("canvas2d_ln10_landscape.html", "ln 10 as a landscape: the four values of d*",
     "Radial complex spherical polar coordinates (Universal Native Space): digits out, phase round, nats up. A first draft of the author's reading.",
     """<div class="card"><div class="row"><button id="iso">isometric</button><button id="top">down the axis</button><button id="side">side (equatorial)</button><button id="rs">reset</button>
<label><input type="checkbox" id="c2" checked> terraces (Flow run, Translator rise)</label><label><input type="checkbox" id="wk"> working-value staircase 0.246</label>
<label>exaggerate the working-value difference × <input type="range" id="ex" min="1" max="400" value="1"></label><span id="exv" class="mono"></span></div>
<div class="row"><label><input type="checkbox" id="sp" checked> spiral x^(1+i d*)</label><button id="pl">play</button><label>spiral length <input type="range" id="sl" min="0" max="100" value="100"></label><label>terraces <input type="range" id="nn" min="1" max="6" value="6"></label></div>
<canvas id="cv" width="940" height="640"></canvas>
<div class="row"><span class="sw" style="background:var(--inv)"></span>terraces: run = Flow d*_taut, rise = Translator Ω (slope ln 10) <span class="sw" style="background:var(--nil)"></span>staircase with the working value 0.246 <span class="sw" style="background:var(--ok)"></span>Boundary: the equatorial plane, first ring r = d*, X*, spiral for d*_taut <span class="sw" style="background:var(--acc)"></span>spiral for 0.246 <span class="sw" style="background:var(--bad)"></span>Stability: the centre, no number</div>
<div class="info mono pre" id="info"></div></div>""",
     r"""
const Ld=D.land,cv=$('cv'),W1=K.lambertW1(),LN=K.LN10,TAU=W1/LN;
let yaw=PI/4,pitch=Math.asin(1/Math.sqrt(3)),zoom=1,drag=null;
const ISO=[PI/4,Math.asin(1/Math.sqrt(3))];
function setView(y,p){yaw=y;pitch=p;draw();}
$('iso').onclick=()=>setView(ISO[0],ISO[1]);$('top').onclick=()=>setView(PI/4,PI/2-1e-3);$('side').onclick=()=>setView(PI/4,.0);$('rs').onclick=()=>{zoom=1;setView(ISO[0],ISO[1]);};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointerup=()=>drag=null;
cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(-.1,Math.min(PI/2-1e-3,drag[3]+(e.clientY-drag[1])*.008));draw();};
cv.addEventListener('wheel',e=>{e.preventDefault();zoom=Math.max(.4,Math.min(4,zoom*(e.deltaY<0?1.1:.91)));draw();},{passive:false});cv.ondblclick=()=>{zoom=1;setView(ISO[0],ISO[1]);};
['c2','wk','ex','sp','sl','nn'].forEach(id=>$(id).oninput=draw);['c2','wk','sp'].forEach(id=>$(id).onchange=draw);
loop($('pl'),()=>{let v=+$('sl').value+1;if(v>100)v=0;$('sl').value=v;draw();},60);
function draw(){const N=+$('nn').value,k=+$('ex').value,dw=TAU+k*(Ld.working-TAU),g=K.fit(cv,940,640),sc=215*zoom,cx=470,cy=360;$('exv').textContent='× '+k+(k===1?'  (true size)':'  (exaggerated)');
 g.clearRect(0,0,940,640);const P=(r,ph,z)=>K.proj([r*Math.cos(ph),r*Math.sin(ph),z-1.6],yaw,pitch,sc*.62,cx,cy-34),R=N*TAU;
 const poly=(pts,close)=>{g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));if(close)g.closePath();};
 const ring=(r,z,col,w,dash)=>{const q=[];for(let i=0;i<=72;i++)q.push(P(r,2*PI*i/72,z));g.strokeStyle=col;g.lineWidth=w||1;g.setLineDash(dash||[]);poly(q,false);g.stroke();g.setLineDash([]);g.lineWidth=1;};
 // base disk: the equatorial plane σ_ζ = ½
 {const q=[];for(let i=0;i<=72;i++)q.push(P(R*1.04,2*PI*i/72,0));g.fillStyle=css('--ok');g.globalAlpha=.07;poly(q,true);g.fill();g.globalAlpha=1;}
 for(let n=1;n<=N;n++)ring(n*TAU,0,n===1?css('--ok'):css('--line'),n===1?2.6:1);ring(R*1.04,0,css('--ok'),1.4);
 for(let i=0;i<12;i++){const a=2*PI*i/12;g.strokeStyle=css('--line');poly([P(0,0,0),P(R*1.04,a,0)],false);g.stroke();}
 // the cone z = ln10·r (meridians and rings)
 for(let i=0;i<16;i++){const a=2*PI*i/16;g.strokeStyle=css('--mut');g.globalAlpha=.35;poly([P(0,a,0),P(R,a,LN*R)],false);g.stroke();g.globalAlpha=1;}
 for(let n=1;n<=N;n++)ring(n*TAU,n*W1,css('--mut'),1,[2,3]);
 // terraces of the Flow run and the Translator rise
 const stair=(d,col,w,fill)=>{for(let n=1;n<=N;n++){const rin=(n-1)*d,rout=n*d,zl=(n-1)*W1,zh=n*W1;
   if(fill){const tl=[];for(let i=0;i<=48;i++)tl.push(P(rout,2*PI*i/48,zh));for(let i=48;i>=0;i--)tl.push(P(rin,2*PI*i/48,zh));g.fillStyle=col;g.globalAlpha=.10;poly(tl,true);g.fill();g.globalAlpha=1;}
   ring(rin,zh,col,w);ring(rout,zh,col,w);for(let i=0;i<24;i++){const a=2*PI*i/24;g.strokeStyle=col;g.lineWidth=.8;poly([P(rin,a,zl),P(rin,a,zh)],false);g.stroke();}g.lineWidth=1;}};
 if($('c2').checked)stair(TAU,css('--inv'),1.6,true);
 if($('wk').checked)stair(dw,css('--nil'),1.4,false);
 // the Boundary crossing X* on the cone at r = d* = log10 X*, height Ω
 {const q=P(TAU,0.3,W1);g.fillStyle=css('--ok');g.beginPath();g.arc(q[0],q[1],6,0,7);g.fill();g.fillStyle=css('--fg');g.font='12px system-ui';g.textAlign='left';g.fillText('X* = e^Ω = '+Ld.X_star.toFixed(4)+': log₁₀ X* = d* , ln X* = Ω',q[0]+9,q[1]-8);}
 // the centre: d*_RG
 {const q=P(0,0,0);ring(.045,0,css('--bad'),2.6);g.fillStyle=css('--bad');g.font='12px system-ui';g.textAlign='left';g.fillText('d*_RG (Stability): dimension 8, no numeric value',q[0]+14,q[1]+22);}
 // the spiral T: x → x^(1+i d*)
 if($('sp').checked){const frac=+$('sl').value/100;Ld.spiral.forEach((s,j)=>{const n=Math.round(240*frac*N/6),q=[];for(let i=0;i<=n;i++){const p=s.pts[i];q.push(P(p[0],p[1],p[2]));}if(q.length<2)return;g.strokeStyle=j===0?css('--ok'):css('--acc');g.lineWidth=2.4;g.setLineDash(j===0?[]:[5,4]);poly(q,false);g.stroke();g.setLineDash([]);g.lineWidth=1;});}
 // gizmo (corner): three axes in the view's own rotation
 {const o=[96,560],ax=[[1,0,0,'Re (digits)'],[0,1,0,'Im (digits)'],[0,0,1,'ln (nats)']];ax.forEach(a=>{const q=K.proj([a[0],a[1],a[2]],yaw,pitch,44,o[0],o[1]),q0=K.proj([0,0,0],yaw,pitch,44,o[0],o[1]),dx=q[0]-q0[0],dy=q[1]-q0[1];g.strokeStyle=css('--fg');g.lineWidth=1.6;poly([q0,q],false);g.stroke();g.fillStyle=css('--fg');g.font='11px system-ui';g.textAlign=dx<-4?'right':(dx>4?'left':'center');g.fillText(a[3],q[0]+(dx<-4?-5:(dx>4?5:0)),q[1]+(Math.abs(dy)>Math.abs(dx)&&dy<0?-6:12));});g.lineWidth=1;}
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText('grey disk = equatorial plane σ_ζ = ½ (Boundary); cone z = ln 10 · r; green ring r = d*; drag to rotate, wheel to zoom',12,18);
 const nmiss=[1,2,3,4,5,6].map(n=>LN*n*Ld.working-n*W1);
 $('info').textContent='Flow  d*_taut = Ω/ln 10 = '+TAU.toFixed(10)+' digits per step    Translator  rise per step Ω = '+W1.toFixed(10)+' nats = d*_taut · ln 10 = '+(TAU*LN).toFixed(10)+'\nslope Ω / d*_taut = '+(W1/TAU).toFixed(10)+' = ln 10   steps per decade 1 / d*_taut = '+(1/TAU).toFixed(4)+'   crossing X* = e^Ω = '+Math.exp(W1).toFixed(4)+'\nworking value '+Ld.working+': the terrace edge n sits '+nmiss.map((m,i)=>(i+1)+': '+m.toExponential(2)).join(', ')+' nats from the cone (= n × '+(LN*Ld.working-W1).toExponential(3)+', the rounding of d*)'+(k>1?'\ndrawn with the difference d*_taut − 0.246 multiplied by '+k+' so that it can be seen':'')+'\nview: yaw '+(yaw*180/PI).toFixed(0)+'°  pitch '+(pitch*180/PI).toFixed(1)+'° (isometric = 45°, 35.3°)';}
const Q=new URLSearchParams(location.search);if(Q.get('wk')==='1')$('wk').checked=true;if(Q.get('ex'))$('ex').value=Math.max(1,Math.min(400,+Q.get('ex')));if(Q.get('sp')==='0')$('sp').checked=false;if(Q.get('n'))$('nn').value=Math.max(1,Math.min(6,+Q.get('n')));
if(Q.get('view')==='top'){yaw=PI/4;pitch=PI/2-1e-3;}else if(Q.get('view')==='side'){yaw=PI/4;pitch=0;}
draw();
""")

cards = [("canvas2d_conjugate_blind.html", "A check that cannot see a zero", "The old \"R†=B verified\" compares a number with its conjugate; ξ(s) = ξ(1−s) is a different statement, and the truncated Euler product never sees a zero."),
         ("canvas2d_gap_rounding.html", "The \"gap\" follows the typed d*", "A_PI − d*·ln 10 is a straight line in d* through zero at Ω/ln 10: the rounding of a constant, not a spectral quantity."),
         ("canvas2d_tower_null.html", "The d* tower against ln 10: a look-elsewhere count", "Thirteen weights over the strata 1, 2, 4, 8; how often a random target is reached as closely as ln 10."),
         ("canvas2d_curve_ranks.html", "Ranks of four curves, and two functional equations", "PARI: ranks, the typed rank that was wrong, and the two centres ½ and 1."),
         ("canvas2d_ln10_landscape.html", "ln 10 as a landscape: the four values of d*", "A rotatable isometric view of ln 10 in radial complex spherical polar coordinates: the Flow run, the Translator rise and slope, the Boundary ring, the Stability centre.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Derivation chain gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="dc.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>The derivation chain · what was computed, what was labelled, and ln 10 as a landscape</h1><div class="sub">ValaQuenta engine <code>derivation_chain</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>The engine holds the author's Tiers 1–5 as written. The Clean House pass of 2026-11-29 (ACA-008) found that several of its \"drop-outs\" were checks that could not fail or numbers that follow a typed constant; the first four pages show those computations. The last page is a first draft of the author's chart of ln 10 using all four values of d*; it is the author's reading, and the page computes only the identities among the four values and the spiral. The Riemann hypothesis, the Yang–Mills mass gap, Navier–Stokes regularity, Langlands and BSD are not decided here.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote", len(cards), "pages and index.html")
