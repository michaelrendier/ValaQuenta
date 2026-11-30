#!/usr/bin/env python3
"""build_pages.py -- writes the five canvas2d_*.html pages and index.html of the circle_atlas gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in ca.js, checked against ca_data.js (baked by build_data.py from the Python engines).
The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs; the address is not stored in this file.
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/foundations/circle_atlas/maths.py", "ValaQuenta/engines/foundations/circle_atlas/maths.py", "the 25 viewports, TO and FROM, the computed fibres"),
    (f"{GH}/ValaQuenta/blob/main/wiki/circle_atlas.md", "ValaQuenta/wiki/circle_atlas.md", "the record page: what was wrong in 0.1, what is measured now"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_circle_atlas.py", "ValaQuenta/tests/test_circle_atlas.py", "the tests (35): negative controls, measured fibres, no math.pi"),
    (f"{GH}/ValaQuenta/blob/main/CLEAN_HOUSE_LEDGER.md", "ValaQuenta/CLEAN_HOUSE_LEDGER.md", "one line per viewport claim: outcome and evidence"),
    (f"{GH}/ValaQuenta/blob/main/engines/foundations/pi_derivations/maths.py", "ValaQuenta/engines/foundations/pi_derivations/maths.py", "the π routes the viewports use (residue_inversion, hopf_fibre_period, …)"),
    (f"{GH}/ValaQuenta/blob/main/gallery/pi_derivations/index.html", "ValaQuenta/gallery/pi_derivations/", "the sister gallery: 43 routes to π, and the gasket unwrapped into the Smith chart"),
    (f"{GH}/ContextPlease/blob/main/INFRACTIONS.md", "ContextPlease/INFRACTIONS.md", "every statement replaced in this pass, with its original text"),
]
REFS = [
    ("Wikipedia, \"Hopf fibration\": S³ → S², the fibres are great circles, any two are linked; stereographic projection to R³.", "https://en.wikipedia.org/wiki/Hopf_fibration"),
    ("Wikipedia, \"Grassmannian\": Gr(2, N) has dimension 2(N − 2); \"Circle inversion\".", "https://en.wikipedia.org/wiki/Grassmannian"),
    ("Wikipedia, \"Inversive geometry\": z → 1/z̄ swaps the inside and the outside of the unit circle and sends circles to circles.", "https://en.wikipedia.org/wiki/Inversive_geometry"),
    ("Wikipedia, \"Photon sphere\" and \"Schwarzschild geodesics\": u'' + u = 3Mu², the critical impact parameter 3√3 M.", "https://en.wikipedia.org/wiki/Photon_sphere"),
    ("Wikipedia, \"Constructible polygon\": the regular n-gon is constructible iff φ(n) is a power of 2 (Gauss–Wantzel).", "https://en.wikipedia.org/wiki/Constructible_polygon"),
    ("Planck Collaboration, \"Planck 2018 results. VI\", arXiv:1807.06209; CAMB, A. Lewis, A. Challinor, A. Lasenby, ApJ 538, 473 (2000), arXiv:astro-ph/9911177 (the BAO ring numbers).", "https://arxiv.org/abs/1807.06209"),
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
    "The Circle Atlas as a table of roads. Every row is a viewport (a way the project's mathematics meets a circle). TO is the road into fixed-point space (a circle): the bar is how many digits the circle closes to. FROM is the road out: green if the exit was computed (a rank, a count, a homotopy), hatched if it is only stated. The dot marks a viewport with a negative control, a case that must fail.",
    "Press the tour button to walk through the viewports one at a time: the page reads out the transformation into the circle and the fibre of choices out of it. Filter by kind of π route.",
    "That 24 of 25 viewports close on the circle to numerical zero (Berry–Keating xp does not; its Wick-rotated orbit closes by construction, since |eⁱˢ| = 1 is supplied by the substitution), that 23 of 25 exits are computed, and which two are still stated. FROM is a relation: its fibre (how many choices it needs) is measured where it can be.",
    "That a closed circle means anything physical: each viewport is a map into a circle, not evidence about the thing mapped. The two stated exits (berry_keating, photon_sphere) are not tested.",
    "25 viewports; 24 TO ok; 23 FROM computed, 2 stated. berry_keating raw TO residual 6.4; apollonian residual about 1e-10; inversion about 3e-15."),
 "canvas2d_grassmannian.html": about_card(
    "The road OUT of a circle, counted. A circle on a sphere is a plane through the centre plus a starting point. Left: S² with great circles. Two points that are not antipodal fix exactly one great circle; two antipodal points leave a one-parameter family (the animation sweeps it). Right: the dimension of the set of all great circles in R^N, the Grassmannian Gr(2, N), measured as the rank of a Jacobian, against 2(N − 2).",
    "Choose the pair of points (non-antipodal or antipodal) and press play. In the bars, the heights are the measured ranks; the markers are the formula 2(N − 2). N = 4, 8, 16 are the spheres S³, S⁷ and S¹⁵ (the complex numbers' neighbours: quaternions, octonions, sedenions).",
    "That the number of choices needed to go from a circle back to a point of the space is a measurable dimension: 2 for S², 4 for S³, 12 for S⁷, 28 for S¹⁵. The sedenion unit sphere is a sphere of circles but not a group.",
    "That every great circle is a physical orbit, or anything about the sedenion's product beyond the dimension count.",
    "rank of the projector's Jacobian: N = 3: 2, 4: 4, 8: 12, 16: 28 (formula 2(N − 2), all 14 values N = 3…16 are checked on load)."),
 "canvas2d_hopf.html": about_card(
    "The Hopf fibration S³ → S², seen in R³ by stereographic projection. Each coloured circle is a fibre: the set of points of S³ that map to ONE point of S². The dots move along their fibres; the inset shows the base points on S², which do not move.",
    "Press play to turn the picture and run the dots along their fibres (e^{iφ} acts on both complex coordinates at once). Drag the φ slider by hand; the view turns by itself unless you untick it.",
    "That the way out of a point of S² is a circle (dimension 3 − 2 = 1), that the circles are linked and nested, and that moving along a fibre does not move the Hopf image: the image printed below stays fixed to the last digit.",
    "That the fibration is physical; the picture is a projection (distance is not preserved by stereographic projection). Rotating only z₁ instead of both (not a fibre) moves the image: that negative control is in the engine and its tests.",
    "Hopf image of the sample point: constant to better than 1e-12 along all 360 sampled angles; fibre dimension 1 (Jacobian rank 2 of the map on the tangent space of S³)."),
 "canvas2d_inversion.html": about_card(
    "Inversion z → 1/z̄: the definition of inside and outside of the unit circle. Left: points of the plane; the unit circle is the fixed set (the brim). Right: a square loop and the same loop after inversion, with the integral Im ∮ dz/z / 2 around it, which is π when the loop encloses the origin and 0 when it does not (the inside/outside test made computable).",
    "Drag the large point; its image moves on the same ray, inside when you are outside. The morph slider moves every point along its ray from r to 1/r: the blue points (inside at the start) end outside. On the right, slide the loop's centre across: the value flips from π to 0 when the origin leaves the loop.",
    "That inversion swaps the interior and the exterior of the circle and fixes the circle pointwise, that it sends circles to circles, that it is an involution, and that the winding of a loop around the origin is the inside/outside count (route residue_inversion gives π to 3e-9).",
    "That inversion is a physical map; and an engine claim about the family of all inversions (3 parameters: the circles of the plane) is in the atlas, not drawn here.",
    "Inside the loop: 3.14159265…; outside (centre at 3): 0 to 1e-9; swapped fraction 1.0 over 4,000 random points (the engine), and 20 sampled images are checked on load."),
 "canvas2d_rays.html": about_card(
    "Three measured pieces of the photon sphere and the BAO ring. (a) A ray from infinity past a mass M, u″ + u = 3u² (units M = 1): above b = 3√3 M it escapes, below it falls in; near the critical value it winds around r = 3M. (b) The instability of the circular orbit: a small push grows as cosh φ. (c) The BAO ring: the sound horizon from a Boltzmann code, and the constructed Alcock–Paczyński stretch that makes the circle an ellipse.",
    "(a) Move b or press play (b decreases from 9 M through the critical value). (b) The curve is the nonlinear integration, the dashed curve is cosh φ. (c) Drag the stretch to see the circle become an ellipse; the page recovers the stretch from the contour.",
    "That the capture/escape threshold is found by integrating, not assumed (5.196152 against 3√3 = 5.196152), that the circular orbit at 3M is unstable with the linearised growth, and that the BAO ring is a circle (a sphere in real space) of radius r_drag = 147.06 Mpc with the correlation peak at 150.5 Mpc.",
    "That we are inside a white hole or that the exit is a sphere in the far future (claims HC-1, HC-2 in FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md: untested; the gravastar and boundary-crossing work belongs to the Witch's Hat paper). The stretch in (c) is a constructed model, not survey data; there is no π route from the BAO ring.",
    "b_crit by bisection 5.196152423; turning radius 3.001 M; growth / cosh φ = 1 to 1e-7; r_drag 147.059 Mpc, r²ξ peak 150.525 Mpc (ratio 1.0236); a stretch of 1.10 is recovered as 1.0995 from the constructed contour (grid resolution)."),
}


def page(fname, title, sub, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="ca.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: ca.js. Data: ca_data.js, baked by build_data.py from the Python engines (circle_atlas 0.2, pi_derivations 0.2). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Circle Atlas gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Every number shown that is not marked as baked is recomputed in the browser by <code>ca.js</code> with the same recurrences as the Python engine and compared with <code>ca_data.js</code> (baked by <code>build_data.py</code>). The CAMB numbers of the BAO ring are baked (they come from a Boltzmann code that is not reimplemented here).</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="ca_data.js"></script><script src="ca.js"></script><script>
const K=window.CA, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n), PI=K.PI;
function axes(g,L,T,W,H){g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);}
function loop(btn,step,ms){let timer=null;btn.onclick=()=>{if(timer){clearInterval(timer);timer=null;btn.textContent='play';return;}btn.textContent='pause';timer=setInterval(step,ms||40);};}
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", fname[:-5]).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the map of roads in and out
page("canvas2d_map.html", "Into and out of the circle: 25 viewports",
     "The road in (TO), the road out (FROM, computed or only stated) and the π route of every viewport of the atlas.",
     """<div class="card"><div class="row"><button id="pl">tour</button><label>π route <select id="f"><option value="">all</option><option>emergent</option><option>constructed</option><option value="none">no route</option></select></label>
<span class="sw" style="background:var(--ok)"></span>FROM computed<span class="sw" style="background:repeating-linear-gradient(45deg,var(--bad),var(--bad) 3px,transparent 3px,transparent 6px)"></span>FROM only stated<span class="tag">●</span>negative control</div>
<canvas id="cv" width="940" height="540"></canvas><div class="info mono pre" id="info">Click a row, or press tour.</div></div>""",
     r"""
const cv=$('cv');let sel=null,rows=[];
function draw(){const f=$('f').value;rows=D.viewports.filter(v=>!f||(f==='none'?!v.pi_route:v.pi_kind===f));const g=K.fit(cv,940,Math.max(200,rows.length*19+50)),L=150,T=34,rh=19,W1=250,X2=L+W1+40;g.clearRect(0,0,940,cv.height);g.font='11px system-ui';
 g.fillStyle=css('--mut');g.textAlign='left';g.fillText('TO: digits of closure',L,T-12);g.fillText('FROM',X2,T-12);g.fillText('π route (kind, digits)',X2+120,T-12);
 rows.forEach((v,i)=>{const y=T+i*rh,on=sel===v.id;if(on){g.fillStyle=css('--card');g.fillRect(4,y-2,932,rh);g.strokeStyle=css('--acc');g.strokeRect(4,y-2,932,rh);}
  g.fillStyle=css('--fg');g.textAlign='right';g.fillText(v.id,L-8,y+11);
  const dg=Math.max(0,Math.min(16,-Math.log10(Math.max(v.to_residual,1e-16))));g.fillStyle=v.to_ok?css('--nil'):css('--bad');g.globalAlpha=.85;g.fillRect(L,y+2,Math.max(2,dg/16*W1),rh-6);g.globalAlpha=1;
  if(v.controls.length){g.fillStyle=css('--fg');g.textAlign='left';g.fillText('●',L+W1+6,y+11);}
  if(v.from_checked){g.fillStyle=css('--ok');g.fillRect(X2,y+3,100,rh-8);g.fillStyle=css('--bg');g.textAlign='left';g.fillText('computed',X2+6,y+12);}
  else{g.strokeStyle=css('--bad');g.lineWidth=2;for(let k=0;k<100;k+=7){g.beginPath();g.moveTo(X2+k,y+rh-5);g.lineTo(X2+k+rh-8,y+3);g.stroke();}g.lineWidth=1;g.fillStyle=css('--fg');g.textAlign='left';g.fillText('stated',X2+30,y+12);}
  g.fillStyle=v.pi_route?(v.pi_kind==='emergent'?css('--nil'):css('--inv')):css('--mut');g.textAlign='left';g.fillText(v.pi_route?v.pi_route+' ('+v.pi_kind+(v.pi_measured?', measured':'')+', '+Math.round(-Math.log10(Math.max(v.pi_error,1e-16)))+' d)':'no route',X2+120,y+12);});
 cv._rows=rows;cv._T=T;cv._rh=rh;}
function show(v){sel=v.id;$('info').textContent=v.id+'  ('+v.tier+')  '+v.name+'\nTO  '+(v.to_ok?'closes':'does not close raw')+', residual '+v.to_residual.toExponential(2)+(v.controls.length?'   negative control: '+v.controls.join(', '):'')+'\n    '+v.to_transform+'\nFROM '+(v.from_checked?'computed':'STATED, not computed')+'\n    '+v.from_fibre+'\nπ   '+(v.pi_route?v.pi_route+': '+v.pi_why:'no honest route: '+v.pi_why);draw();}
cv.onclick=e=>{const b=cv.getBoundingClientRect(),y=(e.clientY-b.top)*(cv.height/(window.devicePixelRatio||1))/b.height,i=Math.floor((y-cv._T)/cv._rh),v=cv._rows[i];if(v)show(v);};
$('f').onchange=()=>{sel=null;draw();};let ti=0;loop($('pl'),()=>{const v=rows[ti%rows.length];ti++;show(v);},1800);draw();
""")

# ------------------------------------------------------------------ 2 Grassmannians: how many choices to go out of a circle
page("canvas2d_grassmannian.html", "The way out of a circle: how many choices",
     "Great circles through two points, and the dimension of the set of all of them.",
     """<div class="card"><div class="row"><label>points <select id="md"><option value="non">two points, not antipodal</option><option value="anti">two antipodal points</option></select></label><button id="pl">play</button><label>turn <input type="range" id="sl" min="0" max="360" value="0"></label><span id="rd" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="420"></canvas><canvas id="c2" width="460" height="420"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');let cam=0.5;
function draw(){const g=K.fit(c1,460,420),md=$('md').value,a=+$('sl').value*PI/180,cx=230,cy=210,R=170;g.clearRect(0,0,460,420);
 g.strokeStyle=css('--line');g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();
 const P=[0,0,1],Q=md==='non'?[Math.sin(1.1),0,Math.cos(1.1)]:[0,0,-1];
 // plane through p and q: for the antipodal pair the plane contains the z axis and is rotated by a; otherwise it is fixed
 const dir=md==='non'?[0,1,0]:[Math.cos(a),Math.sin(a),0];
 const ortho=md==='non'?(()=>{const d=Q[0]*P[0]+Q[1]*P[1]+Q[2]*P[2],v=[Q[0]-d*P[0],Q[1]-d*P[1],Q[2]-d*P[2]],n=Math.hypot(...v);return v.map(x=>x/n);})():dir;
 const pr=p=>K.proj(p,cam,0.35),dot=(p,col,r)=>{const q=pr(p);g.fillStyle=col;g.globalAlpha=q[2]>=0?1:.35;g.beginPath();g.arc(cx+R*q[0],cy-R*q[1],r,0,7);g.fill();g.globalAlpha=1;};
 const circ=(u,v,col,w,al)=>{g.strokeStyle=col;g.lineWidth=w;for(let s=0;s<120;s++){const t0=s/120*2*PI,t1=(s+1.5)/120*2*PI,p0=pr([Math.cos(t0)*u[0]+Math.sin(t0)*v[0],Math.cos(t0)*u[1]+Math.sin(t0)*v[1],Math.cos(t0)*u[2]+Math.sin(t0)*v[2]]),p1=pr([Math.cos(t1)*u[0]+Math.sin(t1)*v[0],Math.cos(t1)*u[1]+Math.sin(t1)*v[1],Math.cos(t1)*u[2]+Math.sin(t1)*v[2]]);g.globalAlpha=(p0[2]>=0?1:.25)*al;g.beginPath();g.moveTo(cx+R*p0[0],cy-R*p0[1]);g.lineTo(cx+R*p1[0],cy-R*p1[1]);g.stroke();}g.globalAlpha=1;g.lineWidth=1;};
 if(md==='anti'){for(let k=0;k<12;k++){const al2=k/12*PI;circ(P,[Math.cos(al2),Math.sin(al2),0],css('--mut'),1,.45);}}
 circ(P,ortho,css('--inv'),2.5,1);dot(P,css('--nil'),6);dot(Q,css('--ok'),6);
 $('rd').textContent=md==='non'?'rank 2: one plane':'rank 1: a one-parameter family (angle '+(a*180/PI).toFixed(0)+'°)';
 $('info').textContent=md==='non'?'p and q are not antipodal: they span a plane (rank 2), so exactly one great circle passes through both (orange).':'p and −p span only a line (rank 1): every plane containing it gives a great circle through both (grey: twelve of them; orange: the one at the current angle). The fibre has dimension 1.';
 const g2=K.fit(c2,460,420);g2.clearRect(0,0,460,420);const L=48,T=34,W=400,H=326;axes(g2,L,T,W,H);g2.font='11px system-ui';const Ns=Object.keys(D.grassmannian).map(Number),mx=28;
 Ns.forEach((N,i)=>{const r=D.grassmannian[N],x=L+(i+.5)/Ns.length*W,h=r/mx*H,sp=[4,8,16].includes(N);g2.fillStyle=sp?css('--inv'):css('--nil');g2.globalAlpha=.85;g2.fillRect(x-W/Ns.length/2+3,T+H-h,W/Ns.length-6,h);g2.globalAlpha=1;g2.fillStyle=css('--mut');g2.textAlign='center';g2.fillText('N='+N,x,T+H+14);g2.fillText(r,x,T+H-h-4);
  g2.strokeStyle=css('--fg');g2.beginPath();g2.arc(x,T+H-2*(N-2)/mx*H,4,0,7);g2.stroke();});
 g2.fillStyle=css('--mut');g2.textAlign='left';g2.fillText('bars: measured rank of the Jacobian; circles: formula 2(N − 2)',L,T-18);g2.fillText('orange: N = 4, 8, 16 = S³, S⁷, S¹⁵',L,T-5);}
const sl=$('sl');sl.oninput=()=>{draw();};$('md').onchange=draw;loop($('pl'),()=>{sl.value=(+sl.value+3)%360;cam+=.012;draw();});draw();
""")

# ------------------------------------------------------------------ 3 Hopf fibres, rotating
page("canvas2d_hopf.html", "The Hopf fibres: the road out of a point of S²",
     "Each coloured circle is the preimage of one point of S²; the dots run along them while the base stays put.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>φ <input type="range" id="sl" min="0" max="628" value="0"></label><span id="ph" class="mono"></span><label><input type="checkbox" id="rot" checked> turn the view</label></div>
<div class="pair"><canvas id="c1" width="560" height="500"></canvas><canvas id="c2" width="360" height="360"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');let yaw=.6,pitch=.35;const base=[];
for(const lat of [-65,-30,0,28])for(let k=0;k<6;k++){const la=lat*PI/180,lo=(k+(lat>0?.5:0))/6*2*PI;base.push([Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la),lo]);}
function pre(b){const eta=Math.acos(Math.max(-1,Math.min(1,b[2])))/2,chi=Math.atan2(b[1],b[0]);return [[Math.cos(eta)*Math.cos(chi),Math.cos(eta)*Math.sin(chi)],[Math.sin(eta),0]];}
const fib=base.map(b=>{const [z1,z2]=pre(b);return {b,z1,z2,pts:Array.from({length:121},(_,i)=>{const ph=i/120*2*PI,a=K.rotc(z1,ph),c=K.rotc(z2,ph);return K.stereo([a[0],a[1],c[0],c[1]]);})};});
function draw(){const ph=+$('sl').value/100,g=K.fit(c1,560,500),cx=280,cy=250,S=46;g.clearRect(0,0,560,500);$('ph').textContent='φ = '+ph.toFixed(3);
 const items=[];fib.forEach((f,i)=>{const hue=(f.b[3]/(2*PI))*320,pp=f.pts.map(p=>K.proj(p,yaw,pitch));items.push({z:pp.reduce((s,p)=>s+p[2],0)/pp.length,f,i,hue,pp});});items.sort((a,b)=>a.z-b.z);
 const dark=css('--bg').toLowerCase().startsWith('#0');
 items.forEach(it=>{g.strokeStyle='hsl('+it.hue+',70%,'+(dark?'65%':'42%')+')';g.lineWidth=1.6;g.beginPath();let on=false;it.pp.forEach((q,j)=>{const p=it.f.pts[j];if(Math.hypot(...p)>9){on=false;return;}const x=cx+S*q[0],y=cy-S*q[1];on?g.lineTo(x,y):g.moveTo(x,y);on=true;});g.stroke();
  const a=K.rotc(it.f.z1,ph),c=K.rotc(it.f.z2,ph),s=K.stereo([a[0],a[1],c[0],c[1]]);if(Math.hypot(...s)<9){const q=K.proj(s,yaw,pitch);g.fillStyle='hsl('+it.hue+',80%,'+(dark?'70%':'35%')+')';g.beginPath();g.arc(cx+S*q[0],cy-S*q[1],5,0,7);g.fill();}});
 g.lineWidth=1;
 const g2=K.fit(c2,360,360);g2.clearRect(0,0,360,360);const R=150,x0=180,y0=180;g2.strokeStyle=css('--line');g2.beginPath();g2.arc(x0,y0,R,0,7);g2.stroke();g2.beginPath();g2.ellipse(x0,y0,R,R*.35,0,0,7);g2.stroke();
 let maxd=0;base.forEach((b,i)=>{const f=fib[i],a=K.rotc(f.z1,ph),c=K.rotc(f.z2,ph),h=K.hopf(a,c);maxd=Math.max(maxd,Math.hypot(h[0]-b[0],h[1]-b[1],h[2]-b[2]));const q=K.proj([h[0],h[2],h[1]],0.4,.5);const hue=(b[3]/(2*PI))*320;g2.fillStyle='hsl('+hue+',80%,'+(dark?'70%':'40%')+')';g2.globalAlpha=q[2]>=0?1:.35;g2.beginPath();g2.arc(x0+R*q[0],y0-R*q[1],5,0,7);g2.fill();g2.globalAlpha=1;});
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';g2.fillText('the base S²: the Hopf image of each moving dot',x0,18);
 const f0=fib[0],h0=K.hopf(K.rotc(f0.z1,ph),K.rotc(f0.z2,ph));$('info').textContent=base.length+' fibres. At φ = '+ph.toFixed(3)+' the Hopf image of fibre 0 is ('+h0.map(v=>v.toFixed(12)).join(', ')+'),\nthe largest distance of any dot\'s image from its base point is '+maxd.toExponential(2)+': moving along a fibre does not move the image.\nthe fibre over a point of S² is a circle (dimension 3 − 2 = 1); the starting point on it is the U(1)-torsor choice. Stereographic projection from (1,0,0,0): distances are not preserved.';}
$('sl').oninput=draw;loop($('pl'),()=>{$('sl').value=(+$('sl').value+4)%629;if($('rot').checked)yaw+=.01;draw();});draw();
""")

# ------------------------------------------------------------------ 4 inversion
page("canvas2d_inversion.html", "Inversion: the definition of inside and outside",
     "z → 1/z̄ swaps the interior and the exterior of the circle and fixes the circle.",
     """<div class="card"><div class="row"><label>morph r → 1/r <input type="range" id="mo" min="0" max="100" value="0"></label><button id="pl">play</button><label>loop centre x <input type="range" id="sh" min="-400" max="400" value="0"></label><span id="rv" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="460"></canvas><canvas id="c2" width="460" height="460"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');let P=[1.4,.6];const rng=K.data.inversion.points;let dragging=false;
const R0=(()=>{let s=12345;const r=()=>{s=(s*1664525+1013904223)%4294967296;return s/4294967296;};return Array.from({length:500},()=>{const a=r()*2*PI,rr=Math.sqrt(r())*2.4+.05;return [rr*Math.cos(a),rr*Math.sin(a)];});})();
function mapR(z,t){const r=Math.hypot(...z),a=Math.atan2(z[1],z[0]),rt=Math.pow(r,1-2*t);return [rt*Math.cos(a),rt*Math.sin(a)];}
function draw(){const t=+$('mo').value/100,g=K.fit(c1,460,460),cx=230,cy=230,S=85;g.clearRect(0,0,460,460);const X=z=>cx+S*z[0],Y=z=>cy-S*z[1];
 g.strokeStyle=css('--line');g.beginPath();g.moveTo(0,cy);g.lineTo(460,cy);g.moveTo(cx,0);g.lineTo(cx,460);g.stroke();g.strokeStyle=css('--fg');g.lineWidth=2;g.beginPath();g.arc(cx,cy,S,0,7);g.stroke();g.lineWidth=1;
 let swapped=0,inside0=0;R0.forEach(z=>{const in0=Math.hypot(...z)<1;if(in0)inside0++;const q=mapR(z,t);if(Math.abs(Math.hypot(...q)-1)>1e-9&&(Math.hypot(...q)<1)!==in0)swapped++;g.fillStyle=in0?css('--nil'):css('--inv');g.globalAlpha=.65;g.beginPath();g.arc(X(q),Y(q),2.2,0,7);g.fill();});g.globalAlpha=1;
 // a circle and its image
 g.strokeStyle=css('--ok');g.lineWidth=1.6;g.beginPath();for(let k=0;k<=200;k++){const a=k/200*2*PI,z=[.5+.45*Math.cos(a),.35+.45*Math.sin(a)],q=mapR(z,t);k?g.lineTo(X(q),Y(q)):g.moveTo(X(q),Y(q));}g.stroke();g.lineWidth=1;
 // the draggable point and its image
 const Pq=K.inv(P);g.strokeStyle=css('--mut');g.setLineDash([4,3]);g.beginPath();g.moveTo(cx,cy);g.lineTo(X(P),Y(P));g.stroke();g.setLineDash([]);g.fillStyle=css('--bad');g.beginPath();g.arc(X(P),Y(P),8,0,7);g.fill();g.fillStyle=css('--acc');g.beginPath();g.arc(X(Pq),Y(Pq),6,0,7);g.fill();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('drag the red point; blue = its inversion image',8,16);
 const sh=+$('sh').value/100,g2=K.fit(c2,460,460),S2=70;g2.clearRect(0,0,460,460);const X2=z=>230+S2*(z[0]-sh*0.0)+0,Y2=z=>230-S2*z[1];
 const sq=[[1,1],[-1,1],[-1,-1],[1,-1],[1,1]],place=z=>[z[0]+sh,z[1]];const drawLoop=(fn,col)=>{g2.strokeStyle=col;g2.lineWidth=2;g2.beginPath();let first=true;for(let s=0;s<4;s++)for(let k=0;k<=60;k++){const a=sq[s],b=sq[s+1],z=[a[0]+(b[0]-a[0])*k/60,a[1]+(b[1]-a[1])*k/60],q=fn(place(z));const x=230+S2*q[0],y=230-S2*q[1];if(Math.hypot(...q)>6){first=true;continue;}first?g2.moveTo(x,y):g2.lineTo(x,y);first=false;}g2.stroke();g2.lineWidth=1;};
 g2.strokeStyle=css('--line');g2.beginPath();g2.moveTo(0,230);g2.lineTo(460,230);g2.moveTo(230,0);g2.lineTo(230,460);g2.stroke();g2.fillStyle=css('--fg');g2.beginPath();g2.arc(230,230,4,0,7);g2.fill();
 drawLoop(z=>z,css('--inv'));drawLoop(K.inv,css('--nil'));
 const inside=Math.abs(sh)<1,val=K.enclosure([sh,0],8000,false),val2=K.enclosure([sh,0],8000,true);$('rv').textContent='loop centre '+sh.toFixed(2)+': origin '+(inside?'inside':'outside')+' the loop';
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('square loop (orange) and its inversion image (blue); black dot = the origin',8,16);
 $('info').textContent='point '+P.map(v=>v.toFixed(3)).join(', ')+' → image '+Pq.map(v=>v.toFixed(3)).join(', ')+'  (|z|·|1/z̄| = '+(Math.hypot(...P)*Math.hypot(...Pq)).toFixed(6)+': the circle is where in meets out)\nmorph '+t.toFixed(2)+': '+swapped+' of '+inside0+' initially-inside points are now outside (at the end all of them)\nIm ∮ dz/z / 2 over the loop: '+val.toFixed(8)+' (original), '+val2.toFixed(8)+' (inversion image): π when the origin is inside the loop, 0 when it is not.';}
function pt(e){const b=c1.getBoundingClientRect(),x=(e.clientX-b.left)*(460/b.width),y=(e.clientY-b.top)*(460/b.height);return [(x-230)/85,-(y-230)/85];}
c1.onpointerdown=e=>{dragging=true;c1.setPointerCapture(e.pointerId);P=pt(e);draw();};c1.onpointermove=e=>{if(dragging){P=pt(e);draw();}};c1.onpointerup=()=>{dragging=false;};
$('mo').oninput=draw;$('sh').oninput=draw;let dir=1;loop($('pl'),()=>{let v=+$('mo').value+dir*2;if(v>=100){v=100;dir=-1;}if(v<=0){v=0;dir=1;}$('mo').value=v;draw();});draw();
""")

# ------------------------------------------------------------------ 5 rays, the unstable circle, and the BAO ring
page("canvas2d_rays.html", "The photon sphere and the BAO ring, measured",
     "A ray decides between in and out at b = 3√3 M; a circular orbit at 3M grows as cosh φ; the BAO ring is a sphere of radius r_s.",
     """<div class="card"><b>(a) A ray from infinity</b><div class="row"><label>b / M <input type="range" id="b" min="300" max="900" value="800"></label><span id="bb" class="mono"></span><button id="pl">play</button></div>
<div class="pair"><canvas id="c1" width="460" height="460"></canvas><canvas id="c2" width="460" height="460"></canvas></div><div class="info mono pre" id="i1"></div></div>
<div class="card"><b>(c) The BAO ring</b><div class="row"><label>stretch α∥ <input type="range" id="ap" min="100" max="130" value="110"></label><span id="aa" class="mono"></span></div><canvas id="c3" width="940" height="360"></canvas><div class="info mono pre" id="i3"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2'),c3=$('c3'),BC=3*Math.sqrt(3);
const gr=[];for(let k=0;k<=30;k++){const ph=k/30*3;gr.push([ph,K.growth(Math.max(ph,1e-3),2000)]);}
function drawA(){const b=+$('b').value/100,g=K.fit(c1,460,460),cx=230,cy=230,S=8;$('bb').textContent='b = '+b.toFixed(3)+' M   (critical 3√3 = '+BC.toFixed(3)+')';g.clearRect(0,0,460,460);
 g.fillStyle=css('--mut');g.globalAlpha=.5;g.beginPath();g.arc(cx,cy,2*S,0,7);g.fill();g.globalAlpha=1;g.strokeStyle=css('--line');g.setLineDash([4,3]);g.beginPath();g.arc(cx,cy,3*S,0,7);g.stroke();g.setLineDash([]);
 const r=K.rayPath(b,5e-4);g.strokeStyle=r.captured?css('--bad'):css('--inv');g.lineWidth=2;g.beginPath();let first=true,turns=0;r.pts.forEach(([ph,u])=>{if(u<=1e-3)return;const rr=1/u,x=cx+rr*Math.cos(ph)*S,y=cy-rr*Math.sin(ph)*S;if(Math.abs(x-cx)>230||Math.abs(y-cy)>230){first=true;return;}first?g.moveTo(x,y):g.lineTo(x,y);first=false;turns=ph;});g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('photon sphere r = 3M (dashed), horizon r = 2M',8,16);
 $('i1').textContent=(r.captured?'captured: u reaches 1/2 (the horizon) after sweeping '+turns.toFixed(2)+' rad':'escaped after sweeping '+turns.toFixed(3)+' rad ('+(turns/PI).toFixed(3)+' π)')+'\nnear b = '+BC.toFixed(6)+' the sweep grows without bound: the ray winds around the circle at 3M. Capture and escape swap under time reversal; b_c does not.';
 const g2=K.fit(c2,460,460),L=50,T=30,W=390,H=380;g2.clearRect(0,0,460,460);axes(g2,L,T,W,H);g2.font='11px system-ui';g2.fillStyle=css('--mut');g2.textAlign='center';g2.fillText('(b) δ(φ)/ε: the circular orbit at r = 3M is unstable',L+W/2,T-10);g2.fillText('φ',L+W/2,T+H+28);
 const ymax=Math.cosh(3);g2.strokeStyle=css('--ok');g2.setLineDash([5,4]);g2.beginPath();for(let k=0;k<=60;k++){const ph=k/60*3,x=L+ph/3*W,y=T+H-Math.cosh(ph)/ymax*H;k?g2.lineTo(x,y):g2.moveTo(x,y);}g2.stroke();g2.setLineDash([]);
 g2.strokeStyle=css('--inv');g2.lineWidth=2;g2.beginPath();gr.forEach(([ph,v],i)=>{const x=L+ph/3*W,y=T+H-v/ymax*H;i?g2.lineTo(x,y):g2.moveTo(x,y);});g2.stroke();g2.lineWidth=1;g2.fillStyle=css('--mut');g2.textAlign='left';g2.fillText('orange: nonlinear integration (δ = u − 1/3, ε = 1e-8)',L+6,T+14);g2.fillText('dashed green: cosh φ (the two lie on each other)',L+6,T+28);for(let v=0;v<=10;v+=2){g2.textAlign='right';g2.fillText(v,L-6,T+H-v/ymax*H+4);}for(let ph=0;ph<=3;ph+=1){g2.textAlign='center';g2.fillText(ph,L+ph/3*W,T+H+14);}}
$('b').oninput=drawA;loop($('pl'),()=>{let v=+$('b').value-4;if(v<300)v=900;$('b').value=v;drawA();});
function drawC(){const al=+$('ap').value/100,g=K.fit(c3,940,360),cx=700,cy=180,S=1.05;$('aa').textContent='α∥ = '+al.toFixed(2);g.clearRect(0,0,940,360);const B=D.bao,rd=B.rdrag_Mpc,rp=B.r2xi_peak_Mpc;
 g.fillStyle=css('--nil');g.globalAlpha=.18;g.beginPath();g.ellipse(cx,cy,rp*S,rp*S*al,0,0,7);g.ellipse(cx,cy,rd*S,rd*S*al,0,0,7,true);g.fill('evenodd');g.globalAlpha=1;
 g.strokeStyle=css('--nil');g.lineWidth=2;g.beginPath();g.arc(cx,cy,rd*S,0,7);g.stroke();g.strokeStyle=css('--inv');g.beginPath();g.arc(cx,cy,rp*S,0,7);g.stroke();g.lineWidth=1;
 g.strokeStyle=css('--bad');g.setLineDash([5,4]);g.beginPath();g.ellipse(cx,cy,rd*S,rd*S*al,0,0,7);g.stroke();g.setLineDash([]);
 g.fillStyle=css('--fg');g.font='12px system-ui';g.textAlign='left';g.fillText('blue: r_drag = '+rd.toFixed(3)+' Mpc (CAMB background)',16,24);g.fillText('orange: peak of r²ξ(r) = '+rp.toFixed(3)+' Mpc (linear P(k), CAMB)',16,42);g.fillText('red dashed: a circle of radius r_drag stretched by α∥ (the Alcock–Paczyński model;',16,60);g.fillText('the engine\'s model ring has its own radius and units: a model, not data)',16,76);
 const m=K.apRatio(al);$('i3').textContent='the ring is a sphere of radius r_s in real space; a slice through its centre is a circle. r²ξ peak / r_drag = '+(rp/rd).toFixed(4)+' (measured, not asserted: the known percent-level shift of the linear peak).\nthe stretch recovered from the constructed contour: '+m.toFixed(4)+' for α∥ = '+al.toFixed(2)+'.   BAKED: the two CAMB 2.0.5 numbers (Planck 2018 parameters). No π route exists for the ring: Δk·r_s = 2π is the Fourier property of a spherical shell, circular.';}
$('ap').oninput=drawC;drawA();drawC();
""")

# ------------------------------------------------------------------ index
cards = [("canvas2d_map.html", "Into and out of the circle: 25 viewports", "The road in, the road out (computed or only stated) and the π route of every viewport; a guided tour."),
         ("canvas2d_grassmannian.html", "The way out of a circle: how many choices", "Great circles through two points, the family through an antipodal pair, and Gr(2, N) of dimension 2(N − 2)."),
         ("canvas2d_hopf.html", "The Hopf fibres: the road out of a point of S²", "Linked circles in R³, rotating, with dots running along them while the base stays put."),
         ("canvas2d_inversion.html", "Inversion: the definition of inside and outside", "The point swap, circles to circles, the morph r → 1/r, and the winding that is π inside and 0 outside."),
         ("canvas2d_rays.html", "The photon sphere and the BAO ring, measured", "A ray from infinity near the critical b, the cosh φ instability, and the BAO ring with its stretch."),
         ("../pi_derivations/canvas2d_unwrapping.html", "The gasket, unwrapped into the Smith chart (sister gallery)", "Two Möbius maps: the Apollonian gasket becomes a strip, then the Smith chart.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Circle Atlas gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="ca.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>The Circle Atlas · the way in and the way out</h1><div class="sub">ValaQuenta engine <code>circle_atlas</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>The Circle Atlas runs every way the project's mathematics meets a circle and asks two questions of each: <b>TO</b>, what takes it into fixed-point space (a circle), and <b>FROM</b>, what takes the circle back out and how many choices that needs. These pages animate the roads: the map of all 25, the count of choices out of a circle (Grassmannians), the Hopf fibres, inversion as the definition of in and out, and the photon sphere and the BAO ring. The exploration of these spaces is meant to be usable by anyone; the author's claims about horizons and what lies past them are kept separately, as claims, in <code>FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md</code>, and the gravastar and boundary-crossing work belongs to the Witch's Hat paper.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote 5 pages and index.html")
