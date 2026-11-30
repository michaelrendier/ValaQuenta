#!/usr/bin/env python3
"""build_pages.py -- writes the seven canvas2d_*.html pages and index.html of the pi_derivations gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in pd.js, checked against pd_data.js (baked by build_data.py from the Python engines).
The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs; the address is not stored in this file.
Run:  python3 build_pages.py        (PD_CONTACT_EMAIL=<address> python3 build_pages.py   to include the address)"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/foundations/pi_derivations/maths.py", "ValaQuenta/engines/foundations/pi_derivations/maths.py", "the 43 routes, KIND, FACE and NON_ROUTES"),
    (f"{GH}/ValaQuenta/blob/main/wiki/pi_derivations.md", "ValaQuenta/wiki/pi_derivations.md", "the record page: what each route is, what the pass found"),
    (f"{GH}/ValaQuenta/blob/main/engines/foundations/circle_atlas/maths.py", "ValaQuenta/engines/foundations/circle_atlas/maths.py", "the Circle Atlas: gasket, Smith chart, inversion, photon sphere, BAO ring"),
    (f"{GH}/ValaQuenta/blob/main/wiki/circle_atlas.md", "ValaQuenta/wiki/circle_atlas.md", "the record page for the atlas pass of 2026-11-28"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_pi_derivations.py", "ValaQuenta/tests/test_pi_derivations.py", "the tests (19), among them the one that makes math.pi wrong"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_circle_atlas.py", "ValaQuenta/tests/test_circle_atlas.py", "the atlas tests (35), negative controls included"),
    (f"{GH}/FourthAgePapers/blob/main/PiFromAbove/paper_draft.md", "FourthAgePapers/PiFromAbove/paper_draft.md", "section 5, the faces; and the notes file beside it"),
    (f"{GH}/ContextPlease/blob/main/INFRACTIONS.md", "ContextPlease/INFRACTIONS.md", "every statement replaced in this pass, with its original text"),
]
REFS = [
    ("Wikipedia, \"Approximations of π\": Archimedes' inscribed polygon and the other classical routes.", "https://en.wikipedia.org/wiki/Approximations_of_%CF%80"),
    ("Wikipedia, \"Pi\" (with the Leibniz formula, the Wallis product, the Basel problem, Machin-like formulae, Viète's formula and the Gauss–Legendre algorithm).", "https://en.wikipedia.org/wiki/Pi"),
    ("Wikipedia, \"Gauss circle problem\" and \"Jacobi's four-square theorem\": the lattice counts by divisor sums.", "https://en.wikipedia.org/wiki/Gauss_circle_problem"),
    ("Wikipedia, \"Volume of an n-ball\": V_n = π^(n/2)/Γ(n/2+1); the slice recurrence; the peak near n = 5.26.", "https://en.wikipedia.org/wiki/Volume_of_an_n-ball"),
    ("Wikipedia, \"Riemann–von Mangoldt formula\": N(T) = (T/2π) ln(T/2π) − T/2π + 7/8 + S(T).", "https://en.wikipedia.org/wiki/Riemann%E2%80%93von_Mangoldt_formula"),
    ("Wikipedia, \"Photon sphere\" and \"Schwarzschild geodesics\": u'' + u = 3Mu², the critical impact parameter 3√3 M.", "https://en.wikipedia.org/wiki/Photon_sphere"),
    ("Wikipedia, \"Hopf fibration\".", "https://en.wikipedia.org/wiki/Hopf_fibration"),
    ("J. Kocik, \"On a Diophantine equation that generates all integral Apollonian gaskets\", arXiv:2008.04440 (2020): Descartes, Boyd's linear form d₁ + d₂ = 2(a+b+c), circles as vectors of Minkowski space R^{3,1}.", "https://arxiv.org/abs/2008.04440"),
    ("Planck Collaboration, \"Planck 2018 results. VI\", arXiv:1807.06209; CAMB, A. Lewis, A. Challinor, A. Lasenby, ApJ 538, 473 (2000), arXiv:astro-ph/9911177 (the BAO ring entry of the atlas).", "https://arxiv.org/abs/1807.06209"),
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
 "canvas2d_map.html": about_card(
    "All 43 routes to π in the engine, one row each. The bar is how many digits the route reaches (−log₁₀ of its error against the comparison value); the colour is the kind: emergent (π arrives with no circle drawn), constructed (a circle, polygon, ball or squares are built first), library, identity.",
    "Filter by kind. Click a row for what the route needs and its circle_in label. The face letters (F, R, N) are PiFromAbove §5's sorting, recorded as that paper states it; only 8 routes carry one.",
    "That the two kinds are both present and both kept: 30 emergent, 11 constructed, 1 library, 1 identity. The identity row, (2/π)·π = 2, returns no value because it holds for any π. The measured route (zero_density) is marked.",
    "Whether a route is a deep derivation: the kind label is bookkeeping, not a proof. A route that reaches 16 digits is not more fundamental than one that reaches 5.",
    "emergent 30, constructed 11, library 1, identity 1 (43). cos_zero 8.9e-16; zero_density 5.9e-7 (measured, one scale solved from 3,066 zeros)."),
 "canvas2d_series.html": about_card(
    "Seven classical routes as they converge: the error of each partial result against the number of terms, both on log scales. The dot on each curve is where the animation has reached.",
    "Press play (or drag the slider) to add terms. Tick the routes to compare. The numbers are recomputed in your browser by the same recurrences as the Python engine, and the page checks them against the engine.",
    "How different the speeds are: Leibniz gains one digit per tenfold terms (error ≈ 1/n), Wallis the same, Basel about two, Madhava about half a digit per term, Machin and Viète roughly one and a half digits per term, the Gauss–Legendre mean doubles its correct digits at every step.",
    "Anything about why these series contain π, or that they are independent of the circle: Leibniz is arctan(1), Machin is arctan, Viète is half-angle cosines (the engine labels it constructed).",
    "Leibniz at 1000 terms: 3.14159…; Basel at 1000 terms: 3.14159265…; Gauss–Legendre after 3 iterations: error about 1e-9 (after 4: 8.9e-16)."),
 "canvas2d_geometry.html": about_card(
    "Three constructed routes. (a) Archimedes: the half-perimeter of an inscribed polygon whose sides are doubled. (b) Lattice points: the integer points in a disc, counted directly and by the divisor sum (the Gregory–Leibniz series in another guise). (c) Balls built from slices: V_n from the (n−1)-balls cut from it, starting from V₀ = 1.",
    "Drag the sliders. In (c) the curve is V_n for n = 0…14; π first appears as V₂, and V₄ = V₂²/2 is a check that nothing put π in.",
    "That the lattice count by a divisor sum equals the direct count exactly, that the polygon route gains about 0.6 digits per doubling, and that the n-ball volume curve rises to n = 5 and falls (balls of different sizes, one per dimension).",
    "That a constructed route is a derivation of π from nothing: each is built on a circle, a polygon or a ball. They are kept and labelled constructed.",
    "6 sides: 3; V₂ = 3.14159265, V₃ = 4.18879, V₄ = 4.93480 = V₂²/2, peak at V₅ = 5.26379."),
 "canvas2d_orbits.html": about_card(
    "Four emergent routes where the circle is an orbit. x″ = −x (the oscillator); the Hopf fibre of a point of S³; exp(θa) for a zero-divisor a of the sedenions; the exponential series to −1 (the Sign half-turn of ADD:SCALE:SIGN).",
    "Choose the flow and press play. The readout is the time (or parameter) of first return. In the Hopf view the two complex planes show z₁ and z₂ turning together while their Hopf image stays fixed.",
    "That the circle arrives as the orbit of a generator: no radius or angle is given. In the zero-divisor view the circle survives in an algebra that is not normed: a² = −1 although a·b = 0 for a partner b.",
    "Anything about the physical meaning of the sedenion circles; and a flow route is the same series as cos_zero seen in another place (the engine says so).",
    "oscillator first return of x: π/2 (reported ×2 = π); Hopf fibre: half the return time; zero-divisor circle error 1.8e-14; Sign half-turn 3.141592653589793."),
 "canvas2d_sweeps.html": about_card(
    "A ray of light from infinity passing a mass M (units G = c = 1), in the plane. The equation is u″ + u = 3Mu² (u = 1/r, the angle φ); with M = 0 it is a straight line sweeping exactly π. The dashed circle is the photon sphere r = 3M, the grey disc the horizon r = 2M.",
    "Move the impact parameter b. Above b = 3√3 M = 5.196 M the ray escapes; below it the ray falls in. The right plot shows the swept angle against M/b; the Richardson extrapolation to M/b → 0 gives π.",
    "That π is the b → ∞ limit of the sweep (extrapolated, nothing fitted), that the sweep diverges at the photon sphere, and that the capture and escape labels swap under time reversal while b_c does not.",
    "That we are inside a white hole, or any claim about the far future: those are the author's claims (HC-1, HC-2 in FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md), untested, and nothing here tests them.",
    "flat sweep 3.14159265358…; critical impact parameter 3√3 = 5.196152…; the sweep is about π + 4M/b for large b; Richardson limit with 4 levels: error 7e-10."),
 "canvas2d_integrals.html": about_card(
    "Three emergent routes through integrals and counts. (a) The Planck integral ∫x³/(eˣ−1)dx = Γ(4)ζ(4) = π⁴/15 (PiFromAbove §5, all three faces). (b) ζ(2n) by the exact Bernoulli number against the direct sum. (c) The count of Riemann zeros up to T against the smooth law, whose one scale is measured.",
    "(a) the area under the curve is I; π = (15 I)^¼. (b) pick n; π = ½(2ζ(2n)(2n)!/|B₂ₙ|)^(1/2n), B₂ₙ exact. (c) the staircase is the zeros, the curve is (T/c)(ln(T/c) − 1) + 7/8 with c from the zeros.",
    "Three independent computations that meet at π. In (b) the Bernoulli number and the zeta value are computed separately and neither contains π. In (c) the scale c solved from the zeros comes out near 2π.",
    "That (c) is a derivation: the shape of the law contains 2π, so the page only checks that the zeros' density has that scale (the engine flags the route as measured). Nothing here says the zeros are a heartbeat of anything.",
    "I = 6.49393940…; (15 I)^¼ = 3.14159265358979…; ζ(20) route error 4.4e-16; c/2 from the zeros: error 5.9e-7 with 3,066 zeros (the page uses the first 400)."),
 "canvas2d_unwrapping.html": about_card(
    "The Apollonian gasket (bends −1, 2, 2, 3, …), then the same circles after two Möbius maps. The two bend-2 circles touch at the origin (NOW). Stage 1, w = 1/z, sends that point to infinity: the gasket becomes a strip between two parallel lines (an Apollonian strip). Stage 2, Γ = w/(w+2), is the Smith chart map: the strip becomes the region between two circles tangent at Γ = 1.",
    "Drag the stage slider from 0 to 2 or press play. At the end the Smith chart's constant-r circles and constant-x circles are drawn over the gasket's images. The two maps compose to the single map Γ(z) = 1/(1 + 2z).",
    "That the unwrapping of the gasket at its tangency point is the Smith chart (the composite is checked to 1e-12 in the self-check), that the chain of circles in the strip has bends 4k² − 1 = −1, 3, 15, 35, … and that neighbouring tangencies land on the r = 1 circle at reactance ±1, ±3, ±5, ….",
    "Anything about a horizon, a plasma or a cavitation: HC-6 in the notes (the unwrapping is the Smith chart) is supported by this computation; HC-9 (that it causes a cavitation) is untested and not touched here.",
    "Circles of bend ≤ 1499: 5628 inside + the outer = 5629, which is the count in the caption of a published image; chain bends (|bend|): 1, 3, 15, 35, 63, 99, 143, 195."),
}


def page(fname, title, sub, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="pd.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: pd.js. Data: pd_data.js, baked by build_data.py from the Python engines (pi_derivations 0.2, circle_atlas 0.2). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← π derivations gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Every route shown is recomputed in the browser by <code>pd.js</code> with the same recurrences as the Python engine and compared with <code>pd_data.js</code> (baked by <code>build_data.py</code>). No route reads <code>Math.PI</code>; it appears only as the comparison value and in axis labels.</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="pd_data.js"></script><script src="pd.js"></script><script>
const K=window.PD, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n), PI=K.REF;
function axes(g,L,T,W,H){g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);}
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", fname[:-5]).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the map of all routes
page("canvas2d_map.html", "Every route to π, by kind",
     "All 43 routes of the engine: how many digits each reaches, and whether π arrives emergent or constructed.",
     """<div class="card"><div class="row"><label>show <select id="f"><option value="">all</option><option>emergent</option><option>constructed</option><option>library</option><option>identity</option></select></label>
<span id="cnt" class="sub"></span><span class="sw" style="background:var(--nil)"></span>emergent<span class="sw" style="background:var(--inv)"></span>constructed<span class="sw" style="background:var(--mut)"></span>library / identity</div>
<canvas id="cv" width="940" height="560"></canvas></div><div class="card info"><span id="info" class="mono pre">Click a bar.</span></div>""",
     r"""
const cv=$('cv');let sel=null,rows=[];
function colour(k){return k==='emergent'?css('--nil'):k==='constructed'?css('--inv'):css('--mut');}
function draw(){const f=$('f').value;rows=D.routes.filter(r=>!f||r.kind===f);const g=K.fit(cv,940,Math.max(200,rows.length*12+40)),L=190,R=900,T=18,rh=12;g.clearRect(0,0,940,cv.height);g.font='11px system-ui';
 const digits=r=>r.error===null?0:r.error===0?17:Math.min(17,-Math.log10(r.error));
 g.strokeStyle=css('--line');for(let d=0;d<=16;d+=4){const x=L+d/17*(R-L);g.beginPath();g.moveTo(x,T-4);g.lineTo(x,T+rows.length*rh);g.stroke();g.fillStyle=css('--mut');g.textAlign='center';g.fillText(d+' digits',x,T-6);}
 rows.forEach((r,i)=>{const y=T+i*rh;g.fillStyle=css('--fg');g.textAlign='right';g.fillText(r.id+(r.face?' ['+r.face+']':'')+(r.measured?' *':''),L-6,y+9);
  g.fillStyle=colour(r.kind);g.globalAlpha=sel===r.id?1:.8;g.fillRect(L,y+1,Math.max(2,digits(r)/17*(R-L)),rh-3);g.globalAlpha=1;});
 $('cnt').textContent=rows.length+' of '+D.routes.length+' routes · [F/R/N] = face of PiFromAbove §5 · * = measured, not derived ';
 cv._rows=rows;cv._T=T;cv._rh=rh;}
cv.onclick=e=>{const b=cv.getBoundingClientRect(),y=(e.clientY-b.top)*(cv.height/(window.devicePixelRatio||1))/b.height,i=Math.floor((y-cv._T)/cv._rh),r=cv._rows[i];if(!r)return;sel=r.id;
 $('info').textContent=r.id+'  kind: '+r.kind+'  (circle_in '+r.circle_in+')  face: '+(r.face||'none')+(r.measured?'  MEASURED':'')+'\n'+r.name+'\nneeds: '+r.needs+'\nerror against the comparison value: '+(r.error===null?'no value':r.error.toExponential(2));draw();};
$('f').onchange=draw;draw();
""")

# ------------------------------------------------------------------ 2 series
page("canvas2d_series.html", "Series and products: the speed of convergence",
     "Seven classical routes as they gain digits.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>terms <input type="range" id="sl" min="0" max="100" value="0"></label><span id="n" class="mono"></span></div>
<div class="row" id="chk"></div><canvas id="cv" width="940" height="400"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv'),R=[['gregory_leibniz',K.leibniz,'Leibniz'],['wallis',K.wallis,'Wallis'],['basel',K.basel,'Basel (ζ(2))'],['madhava',K.madhava,'Madhava'],['machin',K.machin,'Machin'],['viete',K.viete,'Viète'],['gauss_legendre',K.agm,'Gauss–Legendre AGM (iterations, 1 to 6)']];
const cols=['#c2600f','#2b6cb0','#237a3b','#b42318','#7a3fb0','#8a6d00','#888'];const on=R.map(()=>true);
$('chk').innerHTML=R.map((r,i)=>'<label><input type="checkbox" id="c'+i+'" checked> <span class="sw" style="background:'+cols[i]+'"></span>'+r[2]+'</label>').join('');R.forEach((r,i)=>$('c'+i).onchange=()=>{on[i]=$('c'+i).checked;draw();});
const NS=[];for(let e=0;e<=4.7;e+=.1)NS.push(Math.max(1,Math.round(Math.pow(10,e))));const ns=[...new Set(NS)];
const err=(f,n)=>{const v=f(n);return Math.max(1e-17,Math.abs(v-PI));};
const curves=R.map(r=>(r[0]==='gauss_legendre'?[1,2,3,4,5,6]:ns).map(n=>[n,err(r[1],n)]));
function draw(){const g=K.fit(cv,940,400),L=60,Rr=910,T=20,B=360,pos=+$('sl').value/100,lim=Math.pow(10,pos*4.7);g.clearRect(0,0,940,400);g.font='11px system-ui';g.fillStyle=css('--mut');
 for(let e=0;e<=4;e++){const x=L+e/4.7*(Rr-L);g.strokeStyle=css('--line');g.beginPath();g.moveTo(x,T);g.lineTo(x,B);g.stroke();g.textAlign='center';g.fillText('10^'+e+' terms',x,B+14);}
 for(let d=0;d<=16;d+=2){const y=T+d/17*(B-T);g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,y);g.lineTo(Rr,y);g.stroke();g.textAlign='right';g.fillStyle=css('--mut');g.fillText('1e-'+d,L-6,y+4);}
 let txt='terms ≈ '+Math.round(lim)+'\n';R.forEach((r,i)=>{if(!on[i])return;g.strokeStyle=cols[i];g.lineWidth=2;g.beginPath();let last=null;curves[i].forEach(([n,e],j)=>{if(n>lim)return;const x=L+Math.log10(n)/4.7*(Rr-L),y=T+(-Math.log10(e))/17*(B-T);j?g.lineTo(x,y):g.moveTo(x,y);last=[x,y,n,e];});g.stroke();g.lineWidth=1;if(last){g.fillStyle=cols[i];g.beginPath();g.arc(last[0],last[1],4,0,7);g.fill();txt+=r[2].padEnd(22)+' at '+String(last[2]).padStart(6)+' terms: error '+last[3].toExponential(2)+'\n';}});
 $('n').textContent=Math.round(lim)+' terms';$('info').textContent=txt;}
$('sl').oninput=draw;let timer=null;$('pl').onclick=()=>{if(timer){clearInterval(timer);timer=null;$('pl').textContent='play';return;}$('pl').textContent='pause';timer=setInterval(()=>{let v=+$('sl').value+1;if(v>100){v=0;}$('sl').value=v;draw();},120);};
$('sl').value=100;draw();
""")

# ------------------------------------------------------------------ 3 geometry
page("canvas2d_geometry.html", "Constructed routes: polygons, lattice points, balls from slices",
     "Where a circle, a polygon or a ball is built first.",
     """<div class="card"><b>(a) Archimedes</b><div class="row"><label>doublings <input type="range" id="d" min="0" max="10" value="3"></label><span id="ad" class="mono"></span></div><div class="pair"><canvas id="c1" width="460" height="300"></canvas><canvas id="c2" width="460" height="300"></canvas></div><div class="mono pre" id="i1"></div></div>
<div class="card"><b>(b) Lattice points in the disc x² + y² ≤ M</b><div class="row"><label>M <input type="range" id="m" min="10" max="2000" value="400"></label><span id="mm" class="mono"></span></div><canvas id="c3" width="460" height="460"></canvas><div class="mono pre" id="i2"></div></div>
<div class="card"><b>(c) Balls from slices: V_n = ∫ V_(n−1) (1 − t²)^((n−1)/2) dt, V₀ = 1</b><canvas id="c4" width="940" height="300"></canvas><div class="mono pre" id="i3"></div></div>""",
     r"""
(function(){const c1=$('c1'),c2=$('c2');function a(){const dd=+$('d').value,N=6*Math.pow(2,dd),v=K.archimedes(dd);$('ad').textContent=N+' sides';
 let g=K.fit(c1,460,300);g.clearRect(0,0,460,300);const cx=230,cy=150,r=120;g.strokeStyle=css('--line');g.beginPath();g.arc(cx,cy,r,0,7);g.stroke();g.strokeStyle=css('--inv');g.lineWidth=2;g.beginPath();for(let k=0;k<=N;k++){const t=k/N*2*PI;const x=cx+r*Math.cos(t),y=cy-r*Math.sin(t);k?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();g.lineWidth=1;
 g=K.fit(c2,460,300);g.clearRect(0,0,460,300);axes(g,50,20,390,250);g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='right';for(let d=0;d<=16;d+=4)g.fillText('1e-'+d,44,20+d/17*250+4);g.textAlign='center';g.fillText('doublings 0 → 10',245,288);
 g.strokeStyle=css('--inv');g.beginPath();for(let k=0;k<=10;k++){const e=Math.max(1e-17,Math.abs(K.archimedes(k)-PI)),x=50+k/10*390,y=20+(-Math.log10(e))/17*250;k?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();const e=Math.max(1e-17,Math.abs(v-PI));g.fillStyle=css('--inv');g.beginPath();g.arc(50+dd/10*390,20+(-Math.log10(e))/17*250,5,0,7);g.fill();
 $('i1').textContent=N+' sides: half-perimeter '+v.toFixed(12)+'   error '+Math.abs(v-PI).toExponential(2)+'   (the circle is drawn first: CONSTRUCTED)';}
 $('d').oninput=a;a();})();
(function(){const cv=$('c3');function b(){const M=+$('m').value,g=K.fit(cv,460,460),r=Math.floor(Math.sqrt(M)),s=420/(2*r+2);g.clearRect(0,0,460,460);let c=0;for(let x=-r;x<=r;x++)for(let y=-r;y<=r;y++)if(x*x+y*y<=M){c++;g.fillStyle=css('--inv');g.fillRect(230+x*s-s/2.6,230-y*s-s/2.6,s/1.3,s/1.3);}
 g.strokeStyle=css('--line');g.beginPath();g.arc(230,230,Math.sqrt(M)*s,0,7);g.stroke();const d=K.discCountDivisors(M);$('mm').textContent='M = '+M;
 $('i2').textContent='direct count '+c+'   by the divisor sum 1 + 4Σ(−1)^((d−1)/2)⌊M/d⌋ = '+d+'   π ≈ count/M = '+(d/M).toFixed(6)+'  (error '+Math.abs(d/M-PI).toExponential(2)+')\nthe two counts agree exactly; the disc is the counting test, so the route is CONSTRUCTED (the sum is the Gregory–Leibniz series)';}
 $('m').oninput=b;b();})();
(function(){const cv=$('c4'),g=K.fit(cv,940,300),V=K.ballVolumes(14,60);g.clearRect(0,0,940,300);const L=50,W=860,T=20,H=230,mx=Math.max(...V);g.font='11px system-ui';g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 V.forEach((v,n)=>{const x=L+(n+.5)/V.length*W,h=v/mx*H;g.fillStyle=n===5?css('--bad'):n===2?css('--ok'):css('--inv');g.globalAlpha=.85;g.fillRect(x-W/V.length/2+4,T+H-h,W/V.length-8,h);g.globalAlpha=1;g.fillStyle=css('--mut');g.textAlign='center';g.fillText('V'+n,x,T+H+14);g.fillText(v.toFixed(3),x,T+H-h-4);});
 $('i3').textContent='V₂ = '+V[2].toFixed(12)+' is the first place π appears (green); V₄/V₂² = '+(V[4]/V[2]**2).toFixed(12)+' (must be 1/2); V₆/V₂³ = '+(V[6]/V[2]**3).toFixed(12)+' (must be 1/6); the largest volume is V₅ = '+V[5].toFixed(6)+' (red).\nthe ball |x| ≤ 1 is the constraint: CONSTRUCTED. The slice of an n-ball at height t is an (n−1)-ball of radius √(1−t²): balls of every size in every dimension.';})();
""")

# ------------------------------------------------------------------ 4 orbits
page("canvas2d_orbits.html", "Emergent routes where the circle is an orbit",
     "A flow closes; the time of first return is the half-turn.",
     """<div class="card"><div class="row"><label>flow <select id="fl"><option value="osc">x'' = −x</option><option value="hopf">Hopf fibre of a point of S³</option><option value="zd">exp(θa), a a zero divisor of the sedenions</option><option value="sign">Sign: exp(iθ) series to −1</option></select></label><button id="pl">play</button><label>θ <input type="range" id="sl" min="0" max="1000" value="0"></label><span id="th" class="mono"></span></div>
<canvas id="cv" width="940" height="360"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv'),ua=(()=>{const u=Array(16).fill(0);u[1]=u[10]=1/Math.SQRT2;return u;})();
function frame(g,cx,cy,r){g.strokeStyle=css('--line');g.beginPath();g.moveTo(cx-r*1.2,cy);g.lineTo(cx+r*1.2,cy);g.moveTo(cx,cy-r*1.2);g.lineTo(cx,cy+r*1.2);g.stroke();g.beginPath();g.arc(cx,cy,r,0,7);g.stroke();}
function expSeries(th){let sx=0,sy=0,tx=1,ty=0;const path=[[0,0]];for(let k=0;k<40;k++){sx+=tx;sy+=ty;const nx=-ty*th/(k+1),ny=tx*th/(k+1);tx=nx;ty=ny;path.push([sx,sy]);}return {sx,sy,path};}
function draw(){const kind=$('fl').value,p=+$('sl').value/1000,g=K.fit(cv,940,360);g.clearRect(0,0,940,360);const tmax=2*PI,th=p*tmax;$('th').textContent='θ = '+th.toFixed(4);let msg='';
 if(kind==='osc'){frame(g,200,180,140);g.strokeStyle=css('--nil');g.lineWidth=2;g.beginPath();const h=1e-3;let t=0,first=null,y=[1,0];const f=v=>[v[1],-v[0]],n=Math.round(th/h);for(let i=0;i<n;i++){const yn=K.rk4(f,y,h);if(yn[0]<=0&&y[0]>0&&first===null)first=2*(t+h*y[0]/(y[0]-yn[0]));y=yn;t+=h;if(i%20===0)(i?g.lineTo(200+140*y[0],180-140*y[1]):g.moveTo(200+140*y[0],180-140*y[1]));}g.stroke();g.lineWidth=1;g.fillStyle=css('--inv');g.beginPath();g.arc(200+140*y[0],180-140*y[1],6,0,7);g.fill();
  g.strokeStyle=css('--mut');g.beginPath();for(let i=0;i<=200;i++){const tt=i/200*tmax;i?g.lineTo(480+tt/tmax*420,180-70*Math.cos(tt)):g.moveTo(480,110);}g.stroke();g.fillStyle=css('--mut');g.fillText('x(t)',486,100);g.fillStyle=css('--inv');g.beginPath();g.arc(480+th/tmax*420,180-70*y[0],5,0,7);g.fill();
  msg='the point (x, v) traces the orbit of x″ = −x from (1, 0). First zero of x at t = '+(first===null?'(not yet reached)':(first/2).toFixed(9))+'; the engine reports twice that: '+(first===null?'…':first.toFixed(9))+' (the half-turn).   Python oscillator_period(): the same RK4.';}
 else if(kind==='hopf'){frame(g,200,180,120);frame(g,480,180,120);const n0=Math.hypot(.5,-.3,.7,.2),z1=[.5/n0,-.3/n0],z2=[.7/n0,.2/n0],rot=(z,t)=>[z[0]*Math.cos(t)-z[1]*Math.sin(t),z[0]*Math.sin(t)+z[1]*Math.cos(t)],a=rot(z1,th),b=rot(z2,th);
  g.strokeStyle=css('--mut');g.beginPath();for(let i=0;i<=100;i++){const q=rot(z1,i/100*tmax);i?g.lineTo(200+120*q[0]/Math.hypot(...z1)*Math.hypot(...z1)*1,180-120*q[1]):g.moveTo(200+120*q[0],180-120*q[1]);}g.stroke();g.beginPath();for(let i=0;i<=100;i++){const q=rot(z2,i/100*tmax);i?g.lineTo(480+120*q[0],180-120*q[1]):g.moveTo(480+120*q[0],180-120*q[1]);}g.stroke();
  g.fillStyle=css('--inv');g.beginPath();g.arc(200+120*a[0],180-120*a[1],6,0,7);g.fill();g.fillStyle=css('--nil');g.beginPath();g.arc(480+120*b[0],180-120*b[1],6,0,7);g.fill();g.fillStyle=css('--mut');g.fillText('z₁ plane',160,40);g.fillText('z₂ plane',440,40);
  const h=[2*(a[0]*b[0]+a[1]*b[1]),2*(a[1]*b[0]-a[0]*b[1]),a[0]*a[0]+a[1]*a[1]-b[0]*b[0]-b[1]*b[1]];g.fillStyle=css('--fg');g.fillText('Hopf image (a point of S²):',640,100);g.fillText('('+h.map(v=>v.toFixed(5)).join(', ')+')',640,120);
  msg='(z₁, z₂) turn together by e^{iθ}; the Hopf image (2 Re z₁z̄₂, 2 Im z₁z̄₂, |z₁|²−|z₂|²) does not move. Engine: the orbit first returns at θ = '+(K.hopfPeriod(1e-3)*2).toFixed(6)+'; half of it is '+K.hopfPeriod(1e-3).toFixed(9)+' (RK4 step 1e-3).';}
 else if(kind==='zd'){const e=K.expRe(ua,th);frame(g,200,180,120);g.fillStyle=css('--inv');g.beginPath();g.arc(200+120*e[0],180-120*e[1]*Math.SQRT2,6,0,7);g.fill();
  g.strokeStyle=css('--mut');g.beginPath();for(let i=0;i<=120;i++){const tt=i/120*tmax,q=K.expRe(ua,tt);i?g.lineTo(480+tt/tmax*420,180-70*q[0]):g.moveTo(480,110);}g.stroke();g.fillStyle=css('--inv');g.beginPath();g.arc(480+th/tmax*420,180-70*e[0],5,0,7);g.fill();
  const comp=e.map((v,i)=>Math.abs(v)>1e-9?'e'+i+' '+v.toFixed(4):null).filter(Boolean).join('   ');msg='a = (e₁ + e₁₀)/√2 is a zero divisor (a·(e₄ − e₁₅)/√2 = 0) and a² = −1, so exp(θa) = cos θ + a sin θ lies on a circle. At θ = '+th.toFixed(4)+': '+comp+'.\nreal part first returns to 0 at half the engine value: zero_divisor_circle() = '+K.zeroDivisorCircle().toFixed(12)+' (twice that zero).';}
 else{frame(g,200,180,140);const r=expSeries(th);g.strokeStyle=css('--nil');g.lineWidth=2;g.beginPath();r.path.forEach(([x,y],i)=>{i?g.lineTo(200+140*x,180-140*y):g.moveTo(200+140*x,180-140*y);});g.stroke();g.lineWidth=1;g.fillStyle=css('--inv');g.beginPath();g.arc(200+140*r.sx,180-140*r.sy,6,0,7);g.fill();
  g.strokeStyle=css('--mut');g.beginPath();for(let i=0;i<=100;i++){const q=expSeries(i/100*tmax);i?g.lineTo(480+i/100*420,180-70*q.sy):g.moveTo(480,180);}g.stroke();g.fillStyle=css('--mut');g.fillText('Im e^{iθ}',486,100);g.fillStyle=css('--inv');g.beginPath();g.arc(480+p*420,180-70*r.sy,5,0,7);g.fill();
  msg='the partial sums of Σ (iθ)^k / k! at θ = '+th.toFixed(4)+' (blue path) land on e^{iθ} = '+r.sx.toFixed(5)+' '+(r.sy<0?'−':'+')+' '+Math.abs(r.sy).toFixed(5)+'i. Sign is multiplication by −1, the half-turn: the first θ > 0 at which the imaginary part returns to 0 is '+K.signHalfTurn().toFixed(15)+'.';}
 $('info').textContent=msg;}
$('fl').onchange=()=>{$('sl').value=0;draw();};$('sl').oninput=draw;let timer=null;$('pl').onclick=()=>{if(timer){clearInterval(timer);timer=null;$('pl').textContent='play';return;}$('pl').textContent='pause';timer=setInterval(()=>{let v=+$('sl').value+6;if(v>1000)v=0;$('sl').value=v;draw();},40);};
draw();
""")

# ------------------------------------------------------------------ 5 ray sweeps
page("canvas2d_sweeps.html", "A ray past a mass: the sweep angle is π in the limit",
     "u″ + u = 3Mu²; the photon sphere is where the sweep diverges.",
     """<div class="card"><div class="row"><label>b / M <input type="range" id="b" min="520" max="4000" value="2000"></label><span id="bb" class="mono"></span><button id="pl">play</button></div>
<div class="pair"><canvas id="c1" width="460" height="420"></canvas><canvas id="c2" width="460" height="420"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2'),BC=3*Math.sqrt(3);
const eps=[];for(let e=0.18;e>0.001;e*=0.8)eps.push(e);
const data=eps.map(e=>{const r=K.schwSweep(e,2e-3);return {e,s:r.sweep};}).filter(d=>d.s!==null);
const LIM=K.richardson(4e-3,4,1e-3),FLAT=K.flatSweep(1e-3);
function draw(){const b=+$('b').value/100,e=1/b;$('bb').textContent='b = '+b.toFixed(2)+' M';let g=K.fit(c1,460,420);g.clearRect(0,0,460,420);const cx=230,cy=210,S=7;
 g.strokeStyle=css('--line');g.beginPath();g.arc(cx,cy,3*S,0,7);g.setLineDash([4,3]);g.stroke();g.setLineDash([]);g.fillStyle=css('--mut');g.globalAlpha=.5;g.beginPath();g.arc(cx,cy,2*S,0,7);g.fill();g.globalAlpha=1;
 g.strokeStyle=css('--mut');g.setLineDash([2,3]);g.beginPath();g.moveTo(0,cy-b*S);g.lineTo(460,cy-b*S);g.stroke();g.setLineDash([]);
 const r=K.sweepPath(y=>[y[1],3*y[0]*y[0]-y[0]],[0,e],5e-4,60,.5);g.strokeStyle=r.captured?css('--bad'):css('--inv');g.lineWidth=2;g.beginPath();let first=true;r.pts.forEach(([ph,u])=>{if(u<=1e-4)return;const rr=1/u,x=cx+rr*Math.cos(ph)*S,y=cy-rr*Math.sin(ph)*S;if(Math.abs(x-cx)>400||Math.abs(y-cy)>400){return;}first?g.moveTo(x,y):g.lineTo(x,y);first=false;});g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText('photon sphere r = 3M (dashed)',10,16);g.fillText('horizon r = 2M',10,32);g.fillText('straight line for M = 0 (dotted)',10,48);
 g=K.fit(c2,460,420);g.clearRect(0,0,460,420);const L=60,T=30,W=380,H=340;axes(g,L,T,W,H);g.font='11px system-ui';g.fillStyle=css('--mut');g.textAlign='center';g.fillText('M/b',L+W/2,T+H+28);for(let v=0;v<=.2;v+=.05){g.fillText(v.toFixed(2),L+v/.2*W,T+H+14);}g.textAlign='right';for(let v=3;v<=4.2;v+=.4)g.fillText(v.toFixed(1),L-6,T+H-(v-3)/1.4*H+4);g.save();g.translate(14,T+H/2);g.rotate(-PI/2);g.textAlign='center';g.fillText('swept angle',0,0);g.restore();
 g.strokeStyle=css('--inv');g.beginPath();data.forEach((d,i)=>{const x=L+d.e/.2*W,y=T+H-(d.s-3)/1.4*H;i?g.lineTo(x,y):g.moveTo(x,y);});g.stroke();data.forEach(d=>{g.fillStyle=css('--inv');g.beginPath();g.arc(L+d.e/.2*W,T+H-(d.s-3)/1.4*H,2.5,0,7);g.fill();});
 g.strokeStyle=css('--ok');g.setLineDash([5,4]);g.beginPath();g.moveTo(L,T+H-(PI-3)/1.4*H);g.lineTo(L+W,T+H-(PI-3)/1.4*H);g.stroke();g.setLineDash([]);g.fillStyle=css('--ok');g.textAlign='left';g.fillText('π (comparison)',L+6,T+H-(PI-3)/1.4*H-5);
 if(!r.captured){g.fillStyle=css('--fg');g.beginPath();g.arc(L+Math.min(e,.2)/.2*W,T+H-(r.sweep-3)/1.4*H,6,0,7);g.fill();}
 $('info').textContent=(r.captured?'b = '+b.toFixed(3)+' M < 3√3 M = '+BC.toFixed(6)+' M: the ray is captured (u reaches 1/2).':'sweep angle at M/b = '+e.toFixed(5)+': '+r.sweep.toFixed(8)+'  (π + 4M/b = '+(PI+4*e).toFixed(8)+')')+'\nRichardson limit of the sweep as M/b → 0 (4 levels from M/b = 0.004): '+LIM.toFixed(10)+'   error '+Math.abs(LIM-PI).toExponential(2)+'\nflat space (M = 0): '+FLAT.toFixed(10)+'   critical impact parameter 3√3 M = '+BC.toFixed(10)+' M\ntime reversal swaps captured and escaped; b_c is the same.';}
$('b').oninput=draw;let timer=null;$('pl').onclick=()=>{if(timer){clearInterval(timer);timer=null;$('pl').textContent='play';return;}$('pl').textContent='pause';timer=setInterval(()=>{let v=+$('b').value-25;if(v<520)v=4000;$('b').value=v;draw();},60);};draw();
""")

# ------------------------------------------------------------------ 6 integrals
page("canvas2d_integrals.html", "Integrals, Bernoulli numbers and the zeros",
     "Three emergent routes that meet at π.",
     """<div class="card"><b>(a) The Planck integral</b> <canvas id="c1" width="940" height="260"></canvas><div class="mono pre" id="i1"></div></div>
<div class="card"><b>(b) ζ(2n) by the exact Bernoulli number</b><div class="row"><label>n <input type="range" id="n" min="2" max="10" value="10"></label><span id="nn" class="mono"></span></div><canvas id="c2" width="940" height="220"></canvas><div class="mono pre" id="i2"></div></div>
<div class="card"><b>(c) The zero count, with its one scale measured</b><div class="row"><label>zeros shown <input type="range" id="z" min="20" max="400" value="400"></label><span id="zz" class="mono"></span></div><canvas id="c3" width="940" height="400"></canvas><div class="mono pre" id="i3"></div></div>""",
     r"""
(function(){const g=K.fit($('c1'),940,260),L=50,W=860,T=14,H=200,X=20;g.clearRect(0,0,940,260);const f=K.planck;let mx=0;for(let x=0;x<=X;x+=.05)mx=Math.max(mx,f(x));g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.fillStyle=css('--nil');g.globalAlpha=.35;g.beginPath();g.moveTo(L,T+H);for(let x=0;x<=X;x+=.05)g.lineTo(L+x/X*W,T+H-f(x)/mx*H);g.lineTo(L+W,T+H);g.fill();g.globalAlpha=1;g.strokeStyle=css('--nil');g.lineWidth=2;g.beginPath();for(let x=0;x<=X;x+=.05){const px=L+x/X*W,py=T+H-f(x)/mx*H;x?g.lineTo(px,py):g.moveTo(px,py);}g.stroke();g.lineWidth=1;g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';[0,5,10,15,20].forEach(v=>g.fillText(v,L+v/X*W,T+H+14));g.fillText('x = hν/kT (shown to 20; the integral is taken to 100)',L+W/2,T+H+30);
 const I=K.simpson(K.planck,0,100,20000);$('i1').textContent='I = ∫₀^100 x³/(eˣ−1) dx = '+I.toFixed(12)+'   (15 I)^¼ = '+Math.pow(15*I,.25).toFixed(13)+'   error '+Math.abs(Math.pow(15*I,.25)-PI).toExponential(2)+'\nΓ(4)ζ(4) = π⁴/15: π is read from the area, not put in.';})();
(function(){const cv=$('c2');function d(){const n=+$('n').value,g=K.fit(cv,940,220);g.clearRect(0,0,940,220);const L=50,W=860,T=14,H=160;g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.font='11px system-ui';
 for(let k=2;k<=10;k++){const v=K.zetaEven(k),e=Math.max(1e-17,Math.abs(v-PI)),x=L+(k-1.5)/9*W,h=(-Math.log10(e))/17*H;g.fillStyle=k===n?css('--bad'):css('--nil');g.globalAlpha=.8;g.fillRect(x-30,T+H-h,60,h);g.globalAlpha=1;g.fillStyle=css('--mut');g.textAlign='center';g.fillText('n='+k,x,T+H+14);g.fillText(Math.round(-Math.log10(e))+' digits',x,T+H-h-4);}
 const B=K.bernoulli(2*n)[2*n];$('nn').textContent='n = '+n;$('i2').textContent='B_'+(2*n)+' = '+B[0]+'/'+B[1]+' (exact fractions)   π = ½ (2 ζ('+2*n+') ('+2*n+')! / |B_'+(2*n)+'|)^(1/'+2*n+') = '+K.zetaEven(n).toFixed(15)+'   error '+Math.abs(K.zetaEven(n)-PI).toExponential(2)+'\nζ('+2*n+') is the direct sum Σk⁻'+(2*n)+' (2000 terms); B is the exact recurrence: two independent computations that meet at π.';}
 $('n').oninput=d;d();})();
(function(){const cv=$('c3');const Z=D.zero_density.zeros;function d(){const m=+$('z').value,g=K.fit(cv,940,400),L=50,W=860,T=14,H=240,Tm=Z[m-1];$('zz').textContent=m+' zeros (T = '+Tm.toFixed(1)+')';g.clearRect(0,0,940,400);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 const ce=K.cEstimate(Z.slice(0,m));const c=ce.c,N=(t)=>(t/c)*(Math.log(t/c)-1)+7/8;g.strokeStyle=css('--nil');g.lineWidth=2;g.beginPath();Z.slice(0,m).forEach((t,i)=>{const x=L+t/Tm*W,y1=T+H-(i)/m*H,y2=T+H-(i+1)/m*H;i?g.lineTo(x,y1):g.moveTo(x,y1);g.lineTo(x,y2);});g.stroke();g.lineWidth=1;
 g.strokeStyle=css('--inv');g.beginPath();for(let t=15;t<=Tm;t+=Tm/300){const x=L+t/Tm*W,y=T+H-N(t)/m*H;t===15?g.moveTo(x,y):g.lineTo(x,y);}g.stroke();g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText('staircase: the zeros (blue)   curve: (T/c)(ln(T/c) − 1) + 7/8 with c measured (orange)',L+8,T+16);
 const T2=T+H+34,H2=90;g.strokeStyle=css('--line');g.strokeRect(L,T2,W,H2);g.beginPath();g.moveTo(L,T2+H2/2);g.lineTo(L+W,T2+H2/2);g.stroke();g.strokeStyle=css('--nil');g.beginPath();let zi=0;for(let k=0;k<=W;k+=2){const t=15+(Tm-15)*k/W;while(zi<m&&Z[zi]<=t)zi++;const rr=zi-N(t),y=T2+H2/2-rr/2*(H2/2);k?g.lineTo(L+k,y):g.moveTo(L+k,y);}g.stroke();g.fillStyle=css('--mut');g.fillText('count − law (the fluctuation S(T), in units of 1; band ±2)',L+8,T2+12);
 $('i3').textContent='c solved from the zeros (second half averaged) = '+c.toFixed(8)+'   c/2 = '+(c/2).toFixed(8)+'   error against the comparison value '+Math.abs(c/2-PI).toExponential(2)+'\nMEASURED, not derived: the shape of the law contains 2π, so this checks that the zeros\' density has that scale. With 3,066 zeros the engine reaches 5.9e-7; with the '+m+' shown here the error is as printed.';}
 $('z').oninput=d;d();})();
""")

# ------------------------------------------------------------------ 7 unwrapping: gasket -> strip -> Smith chart
page("canvas2d_unwrapping.html", "The gasket, unwrapped into the Smith chart",
     "Two Möbius maps: w = 1/z at the tangency point NOW, then Γ = w/(w + 2).",
     """<div class="card"><div class="row"><label>stage <input type="range" id="st" min="0" max="200" value="0" style="width:320px"></label><span id="stn" class="mono"></span><button id="pl">play</button><label><input type="checkbox" id="gr" checked> Smith chart grid</label></div>
<canvas id="cv" width="940" height="620"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv'),C=K.gasketCircles(260,5000);
const mm=(A,B)=>[K.cadd(K.cmul(A[0],B[0]),K.cmul(A[1],B[2])),K.cadd(K.cmul(A[0],B[1]),K.cmul(A[1],B[3])),K.cadd(K.cmul(A[2],B[0]),K.cmul(A[3],B[2])),K.cadd(K.cmul(A[2],B[1]),K.cmul(A[3],B[3]))];
function mat(st){ // st in [0,2]: stage 1 rotates I toward the map z -> 1/z (det 1 all the way), stage 2 applies the Smith map w/(w+2) (det 1+s > 0 all the way)
 const R=t=>[[Math.cos(t),0],[0,Math.sin(t)],[0,Math.sin(t)],[Math.cos(t),0]],S=s=>[[1,0],[0,0],[s,0],[1+s,0]];
 return st<=1?R(st*PI/2):mm(S(st-1),R(PI/2));}
function draw(){const st=+$('st').value/100,M=mat(st);const g=K.fit(cv,940,620);g.clearRect(0,0,940,620);const half=st<=1?1.3+1.9*st:3.2-2.05*(st-1),cx=470,cy=310,s=300/half;
 const X=z=>cx+z[0]*s,Y=z=>cy-z[1]*s;$('stn').textContent='stage '+st.toFixed(2)+(st<1?'  (rotating toward z → 1/z)':st<2?'  (the Smith map is being applied)':'  (Γ = 1/(1+2z): the Smith chart)');
 g.save();g.beginPath();g.rect(10,10,920,600);g.clip();
 if($('gr').checked&&st>1){const a=Math.min(1,(st-1)*1.5);g.save();g.beginPath();g.arc(X([0,0]),Y([0,0]),s,0,7);g.clip();g.globalAlpha=.35*a;g.strokeStyle=css('--mut');[0,.2,.5,1,2,5].forEach(r=>{g.beginPath();g.arc(X([r/(1+r),0]),Y([r/(1+r),0]),s/(1+r),0,7);g.stroke();});
  [.2,.5,1,2,5].forEach(x=>{[1,-1].forEach(sg=>{g.beginPath();g.arc(X([1,sg/x]),Y([1,sg/x]),s/x,0,7);g.stroke();});});g.beginPath();g.moveTo(X([-1.2,0]),Y([0,0]));g.lineTo(X([1.2,0]),Y([0,0]));g.stroke();g.globalAlpha=1;g.restore();}
 const dark=css('--bg').toLowerCase().startsWith('#0');C.forEach(c=>{const im=K.imageCircle(M,c.z,Math.abs(1/c.k));if(!im||im.r*s>1500||im.r*s<.4)return;const hue=Math.max(0,Math.min(1,Math.log(Math.abs(c.k))/Math.log(260)));g.strokeStyle=c.k<0?css('--bad'):'hsl('+(30+hue*190)+',65%,'+(dark?'62%':'38%')+')';g.lineWidth=c.k<0?2.2:1.2;g.beginPath();g.arc(X(im.c),Y(im.c),im.r*s,0,7);g.stroke();});
 g.restore();
 const origin=K.moebius(M,[1e-9,0]);g.fillStyle=css('--ok');g.beginPath();g.arc(X(origin),Y(origin),5,0,7);g.fill();g.fillStyle=css('--mut');g.font='11px system-ui';const rightEdge=X(origin)>700;g.textAlign=rightEdge?'right':'left';g.fillText('NOW: the image of the tangency point z = 0',X(origin)+(rightEdge?-10:8),Y(origin)-10);
 const chain=[];for(let k=0;k<=7;k++){const im=K.imageCircle([[0,0],[1,0],[1,0],[0,0]],[0,2*k],1);chain.push(Math.round(Math.abs(1/im.r)));}
 const q=K.cdiv([1,0],K.cadd([1,0],[.6,.4]));
 $('info').textContent='matrix of the map (a b; c d), entries as complex numbers: '+M.map(m=>'('+m[0].toFixed(3)+(m[1]<0?'':'+')+m[1].toFixed(3)+'i)').join(', ')+'\n'+C.length+' circles of the gasket (bends up to 260); red = the outer circle (negative bend); colour = log bend.\nthe strip chain (end of stage 1), mapped back to the z-plane, has |bends| 4k² − 1 for k = 0…7: '+chain.join(', ')+'\ncomposite check: Γ(z) = 1/(1 + 2z) at z = 0.3+0.2i is '+q[0].toFixed(6)+' '+(q[1]<0?'−':'+')+' '+Math.abs(q[1]).toFixed(6)+'i';}
{const q=new URLSearchParams(location.search);if(q.get('st'))$('st').value=q.get('st');}
$('st').oninput=draw;$('gr').onchange=draw;let timer=null;$('pl').onclick=()=>{if(timer){clearInterval(timer);timer=null;$('pl').textContent='play';return;}$('pl').textContent='pause';timer=setInterval(()=>{let v=+$('st').value+2;if(v>200)v=0;$('st').value=v;draw();},40);};
draw();
""")

# ------------------------------------------------------------------ index
cards = [("canvas2d_map.html", "Every route to π, by kind", "All 43 routes: digits reached, emergent or constructed, the faces, the measured one."),
         ("canvas2d_series.html", "Series and products: the speed of convergence", "Leibniz, Wallis, Basel, Madhava, Machin, Viète and the Gauss–Legendre mean, animated."),
         ("canvas2d_geometry.html", "Constructed routes: polygons, lattice points, balls from slices", "Archimedes, the disc's lattice count by a divisor sum, and the volume curve built from slices."),
         ("canvas2d_orbits.html", "Emergent routes where the circle is an orbit", "x″ = −x, the Hopf fibre, exp(θa) with a a zero divisor, and the Sign half-turn."),
         ("canvas2d_sweeps.html", "A ray past a mass: the sweep angle is π in the limit", "Flat and Schwarzschild rays, the photon sphere at b = 3√3 M, the Richardson limit."),
         ("canvas2d_integrals.html", "Integrals, Bernoulli numbers and the zeros", "The Planck integral, ζ(2n) from exact Bernoulli numbers, and the zero count with its measured scale."),
         ("canvas2d_unwrapping.html", "The gasket, unwrapped into the Smith chart", "Two Möbius maps: the Apollonian gasket becomes a strip, then the Smith chart.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>π derivations gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="pd.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>π derivations · two kinds of π, shown</h1><div class="sub">ValaQuenta engines <code>pi_derivations</code> 0.2 and <code>circle_atlas</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>The engine holds 43 routes to π. <b>Emergent</b> π arrives with no circle drawn (a period, a zero, an exponent, an integral); <b>constructed</b> π is built from a circle, a polygon, a ball or squares. Both are kept; the constructed ones are labelled. Each page groups the routes that share a picture. Routes that are a number and nothing more (the Heegner formula, the Chudnovsky and Ramanujan series, the BBP digits) are on the map page only: there is nothing to draw but the error. The Apollonian gasket has no route (its area closes and π cancels), and appears as the unwrapping into the Smith chart.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote 7 pages and index.html")
