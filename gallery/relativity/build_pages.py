#!/usr/bin/env python3
"""build_pages.py -- writes the four canvas2d_*.html pages and index.html of the relativity gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in rel.js, checked against rel_data.js (baked by build_data.py from the Python engine).
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/physics/relativity/maths.py", "ValaQuenta/engines/physics/relativity/maths.py", "the four spaces and their jurisdictions (SPACES, jurisdiction_check, crossing_table)"),
    (f"{GH}/ValaQuenta/blob/main/engines/physics/relativity/minkowski.py", "ValaQuenta/engines/physics/relativity/minkowski.py", "boosts, rapidity, the Thomas-Wigner rotation"),
    (f"{GH}/ValaQuenta/blob/main/engines/physics/relativity/curved.py", "ValaQuenta/engines/physics/relativity/curved.py", "the orbit and light-ray equations, Peters' formula and BINARY_PULSAR_REFERENCE"),
    (f"{GH}/ValaQuenta/blob/main/wiki/relativity.md", "ValaQuenta/wiki/relativity.md", "the record page, including the 2026-11-28 binary-pulsar finding"),
    (f"{GH}/ValaQuenta/blob/main/Testing/test_relativity.py", "ValaQuenta/Testing/test_relativity.py", "the tests (32)"),
    (f"{GH}/Ainulindale/blob/main/wiki/143_relativity_four_spaces.md", "Ainulindale/wiki/143_relativity_four_spaces.md", "the narrative page"),
]
REFS = [
    ("J. M. Weisberg, D. J. Nice, J. H. Taylor, \"Timing Measurements of the Relativistic Binary Pulsar PSR B1913+16\", ApJ 722, 1030 (2010), arXiv:1011.0718.", "https://arxiv.org/abs/1011.0718"),
    ("J. M. Weisberg, Y. Huang, \"Relativistic Measurements from Timing the Binary Pulsar PSR B1913+16\", ApJ 829, 55 (2016), arXiv:1606.02744.", "https://arxiv.org/abs/1606.02744"),
    ("P. C. Peters, \"Gravitational Radiation and the Motion of Two Point Masses\", Phys. Rev. 136, B1224 (1964).", "https://doi.org/10.1103/PhysRev.136.B1224"),
    ("Wikipedia, \"Lorentz transformation\" and \"Wigner rotation\" (Thomas-Wigner rotation).", "https://en.wikipedia.org/wiki/Wigner_rotation"),
    ("Wikipedia, \"Schwarzschild geodesics\": the orbit equation u'' + u = M/L² + 3Mu² and the light equation u'' + u = 3Mu².", "https://en.wikipedia.org/wiki/Schwarzschild_geodesics"),
    ("Wikipedia, \"Tests of general relativity\": Mercury 42.98 arcsec/century, the solar limb 1.75 arcsec.", "https://en.wikipedia.org/wiki/Tests_of_general_relativity"),
    ("C. W. Misner, K. S. Thorne, J. A. Wheeler, Gravitation (Freeman, 1973), ch. 25 and 40: the orbit and light equations.", "https://archive.org/details/gravitation0000misn"),
    ("MDN Web Docs, Canvas API.", "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API"),
]
CT = ('<div class="ct"><b>Michael Rendier</b> <a href="mailto:the.wandering.god@gmail.com">✉ the.wandering.god@gmail.com</a> · '
      '<a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a> · <a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener">ORCID 0009-0007-7239-6760</a></div>')


def about_card(looking, read, shows, not_shows, numbers):
    """The information panel every visual carries."""
    return ('<div class="card"><b>About this visual</b>'
            f'<p><b>What you are looking at.</b> {looking}</p><p><b>How to read it.</b> {read}</p>'
            f'<p><b>What it shows.</b> {shows}</p><p><b>What it does not show.</b> {not_shows}</p><p><b>Numbers to check.</b> {numbers}</p></div>')


ABOUT = {
 "canvas2d_jurisdiction.html": about_card(
    "The four spaces of relativity (Minkowski, curved, tangent, metric) as columns and every operation the engine names as rows. A green ✓ means the operation is legal in that space, a red ✗ that the space declares it illegal, a grey · that the space says nothing.",
    "Click a row for its verdicts and whether it is a crossing (legal in one space, illegal in another). Click a column header for the space's own declaration. The test is plain set membership: is the operation in the space's legal set.",
    "That the same words are not the same operations in different spaces: a global boost, adding vectors at different events, global simultaneity are legal in flat space and a violation in curved spacetime. The crossings are where using one space's language in another is the error.",
    "Any physics: nothing here is computed from a metric. A grey · is silence, not permission.",
    "Rows: 38 operations. Crossings are recomputed in the browser and compared with the Python engine's crossing_table; the self-check line at the foot reports the match."),
 "canvas2d_boosts.html": about_card(
    "A Minkowski spacetime diagram (time up, space across, the speed of light at 45°) and the boosted frame drawn over it, with the two hyperbolae that calibrate the units, and below it the Thomas-Wigner rotation of two perpendicular boosts.",
    "Move the speed β: the primed axes close towards the light cone, the hyperbolae x² − (ct)² = ±1 stay put and the unit ticks slide along them. Click the diagram to place an event and read its coordinates in both frames. In the second panel set two perpendicular speeds and read the angle between the product of the boosts and a pure boost.",
    "That a boost is a hyperbolic rotation (rapidity adds, speeds do not: β₁ ⊕ β₂ = (β₁ + β₂)/(1 + β₁β₂)) and that two boosts that are not along one line leave a net rotation.",
    "Dynamics, gravity or the light cone of curved spacetime. The diagram is flat space only: curved spacetime is the next page.",
    "β₁ = β₂ = 0.5 (perpendicular): cos θ = (γ₁ + γ₂)/(1 + γ₁γ₂) = 0.98974, θ = 8.213°. β₁ = β₂ = 0.9: cos θ = 0.73259, θ = 42.90°. β₁ = 0.8, β₂ = 0.3: θ = 8.780°. The self-check compares four such pairs with minkowski.thomas_wigner."),
 "canvas2d_orbit.html": about_card(
    "An orbit around a mass M (units G = c = 1) from the Schwarzschild orbit equation u'' + u = M/L² + 3Mu², u = 1/r, drawn with the Newtonian ellipse dashed for comparison; and a light ray passing the mass from the null equation u'' + u = 3Mu².",
    "Move the semi-latus rectum p (in M) and the eccentricity e: the periapsis turns forward each orbit by a small angle. Move the impact parameter b: the ray bends towards the mass. The readouts give the measured values beside the closed forms.",
    "That the extra 3Mu² term makes the ellipse open into a rosette, with advance per orbit → 6πM/p as p grows (ratio 1 + O(M/p)), and bends light by 4M/b to first order (second order 4M/b · (1 + 15πM/16b)).",
    "A real planet: M = 1 makes the effect hundreds of times larger than Mercury's. The solar numbers are the engine's, quoted beside the picture, not drawn.",
    "p = 100, e = 0.2: advance 0.20412 rad against 6π/100 = 0.18850 (ratio 1.083, the O(M/p) correction). p = 200, e = 0.5: 0.098098 against 0.094248. b = 1000: deflection 4.0118e-3 against 4e-3. b = 50: 0.085083 against 0.08. Mercury 42.98 arcsec/century and the solar limb 1.751 arcsec are the engine's values from the same formulas."),
 "canvas2d_pulsar.html": about_card(
    "The orbital decay of the binary pulsar PSR B1913+16 against Peters' formula. Left: the predicted period derivative against orbital eccentricity at the pulsar's period and masses, with the enhancement factor f(e). Right: a zoom at e = 0.6171334 with the published values.",
    "On the zoom, the blue dot is this engine's prediction and its bar is how far the stated mass errors alone move it. The bands are the published values: the general-relativity prediction of each paper, the raw observed Ṗb and the Galactic-corrected one.",
    "That gravitational-wave emission at e = 0.617 is 11.86 times the circular-orbit value, and that the prediction lands within 1.1 σ of the corrected observation (−2.398 ± 0.004) × 10⁻¹². The raw observed value, −2.423(1) × 10⁻¹², is 0.84 % lower: the Galactic acceleration term.",
    "That the engine's number equals the paper's to every digit: it differs by 2.9 × 10⁻¹⁷ (2.1 σ of the paper's own error) because the masses are rounded to four decimals. Recorded as measured, nothing adjusted.",
    "Prediction −2.40256 × 10⁻¹². WNT 2010 GR value −2.402531(14) × 10⁻¹². WH 2016 GR value −2.40263(5) × 10⁻¹². Intrinsic observed −2.398(4) × 10⁻¹². Raw observed −2.423(1) × 10⁻¹²."),
}


def page(fname, title, sub, kind, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="rel.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: rel.js. Data: rel_data.js, baked by build_data.py from the Python engine (relativity 0.2). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Relativity gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Everything shown is recomputed in the browser by <code>rel.js</code> (boosts, the Thomas-Wigner rotation, the orbit and light equations by RK4, Peters' formula, set membership) and compared with <code>rel_data.js</code>, which <code>build_data.py</code> bakes from the Python engine. No library, no network request.</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="rel_data.js"></script><script src="rel.js"></script><script>
const K=window.REL, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n);
const SP=['minkowski','curved','tangent','metric'];
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", kind).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the jurisdiction map
page("canvas2d_jurisdiction.html", "The four spaces and their jurisdictions",
     "Which operations are legal where: Minkowski, curved, tangent and metric space, as set membership.", "canvas2d_jurisdiction",
     """<div class="card"><div class="row"><label><input type="checkbox" id="cr"> crossings only</label><span class="sub" id="cnt"></span></div>
<canvas id="cv" width="940" height="300"></canvas></div><div class="card info"><span id="info" class="mono pre">Click a row (an operation) or a column header (a space).</span></div>""",
     r"""
const cv=$('cv');let sel=null,selSp=null;const RH=22,LX=330,CW=150,TOP=34;
function rows(){let o=K.operations();if($('cr').checked)o=o.filter(K.isCrossing);return o;}
function draw(){const ops=rows(),g=K.fit(cv,940,TOP+ops.length*RH+8),fg=css('--fg'),mut=css('--mut'),line=css('--line'),acc=css('--acc'),ok=css('--ok'),bad=css('--bad');
 g.font='13px system-ui';g.textBaseline='middle';
 SP.forEach((s,i)=>{g.fillStyle=s===selSp?acc:fg;g.font='bold 13px system-ui';g.textAlign='center';g.fillText(s,LX+i*CW+CW/2,TOP/2);});
 ops.forEach((op,r)=>{const y=TOP+r*RH;if(op===sel){g.fillStyle=acc;g.globalAlpha=.16;g.fillRect(0,y,940,RH);g.globalAlpha=1;}
  g.fillStyle=K.isCrossing(op)?acc:fg;g.font=(K.isCrossing(op)?'bold ':'')+'13px ui-monospace,monospace';g.textAlign='left';g.fillText(op.replace(/_/g,' '),8,y+RH/2);
  SP.forEach((s,i)=>{const v=K.verdict(s,op);g.textAlign='center';g.font='bold 15px system-ui';g.fillStyle=v==='legal'?ok:v==='illegal'?bad:mut;g.fillText(v==='legal'?'✓':v==='illegal'?'✗':'·',LX+i*CW+CW/2,y+RH/2);});
  g.strokeStyle=line;g.beginPath();g.moveTo(0,y+RH);g.lineTo(940,y+RH);g.stroke();});
 $('cnt').textContent=ops.length+' of '+K.operations().length+' operations; '+K.operations().filter(K.isCrossing).length+' are crossings (blue, bold)';}
function info(){let t='';if(sel){const c=D.crossing[sel];t='operation: '+sel+'\nlegal in:   '+(c.legal_in.join(', ')||'nowhere')+'\nillegal in: '+(c.illegal_in.join(', ')||'nowhere declared')+'\ncrossing:   '+(K.isCrossing(sel)?'yes: legal in one space and illegal in another, so using one space\'s language in the other is the error':'no');}
 else if(selSp){const s=D.spaces[selSp];t='space: '+selSp+'\npoints: '+s.points+'\ninvariant: '+s.invariant+'\nstatus: '+s.status+'\nlegal: '+s.legal.length+' operations, illegal (declared): '+s.illegal.length;}
 else t='Click a row (an operation) or a column header (a space).';$('info').textContent=t;}
cv.addEventListener('click',e=>{const r=cv.getBoundingClientRect(),x=(e.clientX-r.left)*940/r.width,y=(e.clientY-r.top)*(parseFloat(cv.style.height)/r.height);
 if(y<TOP){const i=Math.floor((x-LX)/CW);selSp=i>=0&&i<4?SP[i]:null;sel=null;}else{const ops=rows(),i=Math.floor((y-TOP)/RH);sel=ops[i]||null;selSp=null;}draw();info();});
$('cr').onchange=()=>{sel=null;draw();info();};draw();
""")

# ------------------------------------------------------------------ 2 boosts and Thomas-Wigner
page("canvas2d_boosts.html", "Boosts and the Thomas-Wigner rotation",
     "A Minkowski diagram with the boosted frame, rapidity, and the rotation two perpendicular boosts leave behind.", "canvas2d_boosts",
     """<div class="card"><div class="row"><label>β <input type="range" id="b" min="-0.95" max="0.95" step="0.01" value="0.5"> <span id="bv" class="mono"></span></label>
<label><input type="checkbox" id="hy" checked> hyperbolae</label><span class="sub">click the diagram to place an event</span></div>
<canvas id="cv" width="520" height="460"></canvas><div class="info mono pre" id="info"></div></div>
<div class="card"><b>Two perpendicular boosts</b><div class="row"><label>β₁ (along x) <input type="range" id="b1" min="0" max="0.99" step="0.01" value="0.5"> <span id="b1v" class="mono"></span></label>
<label>β₂ (along y) <input type="range" id="b2" min="0" max="0.99" step="0.01" value="0.5"> <span id="b2v" class="mono"></span></label></div>
<canvas id="cv2" width="300" height="300"></canvas><div class="info mono pre" id="info2"></div></div>""",
     r"""
const cv=$('cv');let ev=[0.8,1.2];                            // the event (x, ct) in the unprimed frame
function draw(){const b=+$('b').value,g=K.fit(cv,520,460),W=520,H=460,cx=W/2,cy=H-40,S=190,fg=css('--fg'),mut=css('--mut'),line=css('--line'),acc=css('--acc'),inv=css('--inv');
 const P=(x,t)=>[cx+x*S/1.6,cy-t*S/1.6*1.0-0];$('bv').textContent=b.toFixed(2)+'  γ = '+K.gamma(b).toFixed(4)+'  rapidity φ = '+Math.atanh(b).toFixed(4);
 g.clearRect(0,0,W,H);g.lineWidth=1;g.strokeStyle=line;g.beginPath();g.moveTo(0,cy);g.lineTo(W,cy);g.moveTo(cx,0);g.lineTo(cx,H);g.stroke();
 g.strokeStyle=mut;g.setLineDash([4,4]);g.beginPath();[[1,1],[-1,1]].forEach(([sx,st])=>{g.moveTo(...P(-sx*3,-st*3));g.lineTo(...P(sx*3,st*3));});g.stroke();g.setLineDash([]);
 g.fillStyle=mut;g.font='12px system-ui';g.fillText('light cone',W-70,34);g.fillText('x',W-14,cy-6);g.fillText('ct',cx+6,12);
 if($('hy').checked){g.strokeStyle=inv;g.globalAlpha=.7;[[1,0],[0,1]].forEach(([k])=>{});
  for(const s of [1,-1]){g.beginPath();for(let i=-2.2;i<=2.2;i+=.02){const x=s*Math.cosh(i),t=Math.sinh(i);const q=P(x,t);i===-2.2?g.moveTo(...q):g.lineTo(...q);}g.stroke();
   g.beginPath();for(let i=-2.2;i<=2.2;i+=.02){const x=Math.sinh(i),t=s*Math.cosh(i);const q=P(x,t);i===-2.2?g.moveTo(...q):g.lineTo(...q);}g.stroke();}g.globalAlpha=1;}
 g.strokeStyle=fg;g.lineWidth=2;g.beginPath();g.moveTo(...P(0,-1.4));g.lineTo(...P(0,1.4));g.moveTo(...P(-1.4,0));g.lineTo(...P(1.4,0));g.stroke();
 g.strokeStyle=acc;g.beginPath();g.moveTo(...P(-1.4*b,-1.4));g.lineTo(...P(1.4*b,1.4));g.moveTo(...P(-1.4,-1.4*b));g.lineTo(...P(1.4,1.4*b));g.stroke();  // ct' axis (x = b ct), x' axis (ct = b x)
 g.fillStyle=acc;g.fillText("ct'",...P(1.42*b,1.42));g.fillText("x'",...P(1.42,1.42*b));g.fillStyle=fg;
 const gm=K.gamma(b),xp=gm*(ev[0]-b*ev[1]),tp=gm*(ev[1]-b*ev[0]),q=P(ev[0],ev[1]);g.fillStyle=inv;g.beginPath();g.arc(q[0],q[1],5,0,7);g.fill();
 const L=K.boost([b,0,0]),chk=K.mv(L,[ev[1],ev[0],0,0]);
 $('info').textContent='event (x, ct) = ('+ev[0].toFixed(3)+', '+ev[1].toFixed(3)+')   interval x² − (ct)² = '+(ev[0]*ev[0]-ev[1]*ev[1]).toFixed(4)+'\n'+"primed frame:   (x', ct') = ("+xp.toFixed(3)+', '+tp.toFixed(3)+')   interval = '+(xp*xp-tp*tp).toFixed(4)+'  (same: the boost preserves it)\n'+'boost matrix check (K.boost): ct\' '+chk[0].toFixed(3)+', x\' '+chk[1].toFixed(3)+'\nvelocity addition: '+b.toFixed(2)+' ⊕ '+b.toFixed(2)+' = '+K.velAdd(b,b).toFixed(4)+'   (rapidities add: 2φ = '+(2*Math.atanh(b)).toFixed(4)+', atanh of that speed = '+Math.atanh(K.velAdd(b,b)).toFixed(4)+')';}
cv.addEventListener('click',e=>{const r=cv.getBoundingClientRect(),W=520,S=190,x=((e.clientX-r.left)*W/r.width-W/2)*1.6/S,t=((460-40)-(e.clientY-r.top)*(460/r.height))*1.6/S;ev=[x,t];draw();});
const c2=$('cv2');
function draw2(){const b1=+$('b1').value,b2=+$('b2').value,w=K.thomasWigner(b1,b2),g=K.fit(c2,300,300),cx=150,cy=150,r=110,mut=css('--mut'),fg=css('--fg'),acc=css('--acc'),line=css('--line');
 $('b1v').textContent=b1.toFixed(2);$('b2v').textContent=b2.toFixed(2);g.clearRect(0,0,300,300);g.strokeStyle=line;g.beginPath();g.arc(cx,cy,r,0,7);g.stroke();
 g.strokeStyle=fg;g.lineWidth=2;g.beginPath();g.moveTo(cx-r,cy);g.lineTo(cx+r,cy);g.moveTo(cx,cy+r);g.lineTo(cx,cy-r);g.stroke();
 const th=Math.atan2(w.R[2][1],w.R[1][1]);g.strokeStyle=acc;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+r*Math.cos(th),cy-r*Math.sin(th));g.moveTo(cx,cy);g.lineTo(cx-r*Math.sin(th),cy-r*Math.cos(th));g.stroke();
 g.fillStyle=mut;g.font='12px system-ui';g.fillText('x',cx+r+4,cy+4);g.fillText('y',cx-3,cy-r-4);g.fillStyle=acc;g.fillText("x' after the rotation",cx+8,cy-r*Math.sin(th)-14);
 $('info2').textContent='product L = B(y, β₂) B(x, β₁); strip the boost: R = B⁻¹ L\nrotation read from R:  θ = '+(th*180/Math.PI).toFixed(4)+'°   cos θ = '+w.cosMeasured.toFixed(6)+'\nformula (γ₁ + γ₂)/(1 + γ₁γ₂) = '+w.cosFormula.toFixed(6)+'   difference '+Math.abs(w.cosMeasured-w.cosFormula).toExponential(1);}
['b','hy'].forEach(i=>$(i).oninput=draw);['b1','b2'].forEach(i=>$(i).oninput=draw2);draw();draw2();
""")

# ------------------------------------------------------------------ 3 orbit and light
page("canvas2d_orbit.html", "A Schwarzschild orbit and a bent light ray",
     "The orbit and light equations integrated in the browser, beside their closed forms.", "canvas2d_orbit",
     """<div class="card"><b>Orbit</b> <div class="row"><label>p (in M) <input type="range" id="p" min="1.3" max="2.6" step="0.01" value="2"> <span id="pv" class="mono"></span></label>
<label>e <input type="range" id="e" min="0" max="0.9" step="0.01" value="0.4"> <span id="ev" class="mono"></span></label><label>orbits drawn <select id="N"><option>3</option><option selected>6</option><option>12</option></select></label></div>
<canvas id="cv" width="520" height="460"></canvas><div class="info mono pre" id="info"></div></div>
<div class="card"><b>Light ray</b> <div class="row"><label>b (in M) <input type="range" id="bb" min="1.0" max="2.7" step="0.01" value="1.15"> <span id="bv" class="mono"></span></label></div>
<canvas id="cv2" width="520" height="300"></canvas><div class="info mono pre" id="info2"></div></div>""",
     r"""
const cv=$('cv'),c2=$('cv2');function draw(){const p=Math.pow(10,+$('p').value),e=+$('e').value,N=+$('N').value;$('pv').textContent=p.toFixed(1);$('ev').textContent=e.toFixed(2);
 const g=K.fit(cv,520,460),cx=260,cy=230,fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),inv=css('--inv'),line=css('--line'),rmax=p/(1-e)*1.05,S=205/rmax;g.clearRect(0,0,520,460);
 g.strokeStyle=line;g.beginPath();g.moveTo(0,cy);g.lineTo(520,cy);g.moveTo(cx,0);g.lineTo(cx,460);g.stroke();
 g.strokeStyle=mut;g.setLineDash([5,4]);g.beginPath();for(let i=0;i<=400;i++){const f=i/400*2*Math.PI,r=p/(1+e*Math.cos(f));i?g.lineTo(cx+r*Math.cos(f)*S,cy-r*Math.sin(f)*S):g.moveTo(cx+r*Math.cos(f)*S,cy-r*Math.sin(f)*S);}g.stroke();g.setLineDash([]);
 const pts=K.orbitPath(p,e,N);g.strokeStyle=acc;g.lineWidth=1.2;g.beginPath();pts.forEach(([f,u],i)=>{const r=1/u,x=cx+r*Math.cos(f)*S,y=cy-r*Math.sin(f)*S;i?g.lineTo(x,y):g.moveTo(x,y);});g.stroke();
 g.fillStyle=inv;g.beginPath();g.arc(cx,cy,4,0,7);g.fill();g.fillStyle=mut;g.font='12px system-ui';g.fillText('mass M (dot); solid: Schwarzschild path; dashed: Newtonian ellipse',8,16);
 const o=K.orbit(p,e);$('info').textContent='measured advance of periapsis per orbit: '+o.advance.toFixed(6)+' rad = '+(o.advance*180/Math.PI).toFixed(4)+'°\nclosed form 6πM/p:               '+o.formula.toFixed(6)+' rad    ratio '+(o.advance/o.formula).toFixed(5)+'  (→ 1 as p grows; first correction O(M/p))\nthe engine for Mercury (a, e, T of the real orbit): '+D.mercury_arcsec_per_century.toFixed(2)+' arcsec per century';}
function draw2(){const b=Math.pow(10,+$('bb').value),g=K.fit(c2,520,300),fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),inv=css('--inv'),line=css('--line');$('bv').textContent=b.toFixed(1);
 const r=K.light(b),cx=260,cy=250,S=70/Math.max(b,1)*1,sc=Math.min(220/(b*6),3);g.clearRect(0,0,520,300);g.strokeStyle=line;g.beginPath();g.moveTo(0,cy);g.lineTo(520,cy);g.stroke();
 // the ray in the plane: x = r cos(phi) turned so it comes from the left; clipped to r < 6 b
 g.strokeStyle=acc;g.lineWidth=1.5;g.beginPath();let first=true;r.pts.forEach(([f,u])=>{if(u<=0)return;const rr=1/u;if(rr>6*b)return;const x=cx-rr*Math.cos(f)*sc*1,y=cy-rr*Math.sin(f)*sc;first?g.moveTo(x,y):g.lineTo(x,y);first=false;});g.stroke();
 g.strokeStyle=mut;g.setLineDash([5,4]);g.beginPath();g.moveTo(cx-6*b*sc,cy-b*sc);g.lineTo(cx+6*b*sc,cy-b*sc);g.stroke();g.setLineDash([]);
 g.fillStyle=inv;g.beginPath();g.arc(cx,cy,4,0,7);g.fill();g.fillStyle=mut;g.font='12px system-ui';g.fillText('mass M (dot); dashed: the undeflected line at impact parameter b',8,16);
 $('info2').textContent='measured deflection: '+r.deflection.toExponential(5)+' rad\nfirst order 4M/b:    '+r.first.toExponential(5)+' rad    ratio '+(r.deflection/r.first).toFixed(5)+'\nsecond order 4M/b(1 + 15πM/16b): '+r.second.toExponential(5)+' rad    ratio '+(r.deflection/r.second).toFixed(5)+'\nthe engine for a ray at the Sun\'s limb: '+D.solar_limb_arcsec.toFixed(3)+' arcsec';}
['p','e','N'].forEach(i=>$(i).oninput=draw);$('bb').oninput=draw2;draw();draw2();
""")

# ------------------------------------------------------------------ 4 binary pulsar
page("canvas2d_pulsar.html", "PSR B1913+16: orbital decay against Peters' formula",
     "The predicted decay of the Hulse-Taylor binary pulsar's orbit, with the published values beside it.", "canvas2d_pulsar",
     """<div class="card"><div class="row"><label>m₁ (M☉) <input type="number" id="m1" step="0.0001" style="width:6.5em"></label><label>m₂ <input type="number" id="m2" step="0.0001" style="width:6.5em"></label>
<label>e <input type="number" id="ee" step="0.0001" style="width:6.5em"></label><button id="rs">published WNT 2010 elements</button></div>
<canvas id="cv" width="940" height="360"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv'),Pb=D.pulsar.Pb_s,REF=D.pulsar.reference;
function reset(){$('m1').value=D.pulsar.m1;$('m2').value=D.pulsar.m2;$('ee').value=D.pulsar.e0;}
function vals(){return [+$('m1').value||1.4,+$('m2').value||1.4,Math.min(.97,Math.max(0,+$('ee').value||0))];}
function draw(){const [m1,m2,e]=vals(),g=K.fit(cv,940,360),fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),inv=css('--inv'),line=css('--line'),ok=css('--ok'),bad=css('--bad');g.clearRect(0,0,940,360);
 const pred=K.pbdot(Pb,e,m1,m2);let lo=1e9,hi=-1e9;[[-2e-4,-2e-4],[-2e-4,2e-4],[2e-4,-2e-4],[2e-4,2e-4]].forEach(([a,b])=>{const v=K.pbdot(Pb,e,m1+a,m2+b);lo=Math.min(lo,v);hi=Math.max(hi,v);});
 // left panel: -Pbdot against e
 const L=60,T=30,PW=380,PH=290;g.strokeStyle=line;g.strokeRect(L,T,PW,PH);g.fillStyle=mut;g.font='12px system-ui';g.fillText('−Ṗb (10⁻¹²) against eccentricity e, at Pb = '+(Pb/86400).toFixed(9)+' d and the masses above',L,T-10);
 const ymax=12;for(let k=0;k<=12;k+=2){const y=T+PH-k/ymax*PH;g.fillStyle=mut;g.textAlign='right';g.fillText(k,L-6,y+4);g.strokeStyle=line;g.beginPath();g.moveTo(L,y);g.lineTo(L+PW,y);g.stroke();}
 g.textAlign='center';for(let k=0;k<=.9;k+=.1){g.fillText(k.toFixed(1),L+k/.9*PW,T+PH+16);}g.textAlign='left';
 g.strokeStyle=acc;g.lineWidth=2;g.beginPath();for(let i=0;i<=90;i++){const ee=i/100,v=-K.pbdot(Pb,ee,m1,m2)*1e12,x=L+ee/.9*PW,y=T+PH-Math.min(v,ymax)/ymax*PH;i?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();g.lineWidth=1;
 g.fillStyle=inv;g.beginPath();g.arc(L+e/.9*PW,T+PH+0-(-pred*1e12)/ymax*PH,5,0,7);g.fill();g.fillStyle=fg;g.fillText('f(e) = '+K.fe(e).toFixed(3)+' times the circular value',L+8,T+16);
 // right panel: zoom on -2.43 .. -2.39
 const L2=540,PW2=360,y0=-2.43,y1=-2.39,Y=v=>T+PH-(v*1e12-y0)/(y1-y0)*PH;g.strokeStyle=line;g.strokeRect(L2,T,PW2,PH);g.fillStyle=mut;g.fillText('zoom: Ṗb (10⁻¹²) near the prediction',L2,T-10);
 for(let v=-2.43;v<=-2.3899;v+=.01){const y=Y(v*1e-12);g.strokeStyle=line;g.beginPath();g.moveTo(L2,y);g.lineTo(L2+PW2,y);g.stroke();g.fillStyle=mut;g.textAlign='right';g.fillText(v.toFixed(2),L2-6,y+4);}g.textAlign='left';
 const band=(v,err,col,label,row)=>{g.fillStyle=col;g.globalAlpha=.22;g.fillRect(L2,Y(v+err*1e-12),PW2,Y(v-err*1e-12)-Y(v+err*1e-12)||1.5);g.globalAlpha=1;g.strokeStyle=col;g.beginPath();g.moveTo(L2,Y(v));g.lineTo(L2+PW2,Y(v));g.stroke();g.fillStyle=col;g.fillText(label,L2+6,Y(v)+(row?13:-4));};
 band(REF.WNT2010.Pbdot_GR,0.000014,ok,'GR, WNT 2010: −2.402531(14)',1);band(REF.WH2016.Pbdot_GR,0.00005,ok,'GR, WH 2016: −2.40263(5)',0);
 band(REF.WH2016.Pbdot_intr,0.004,inv,'observed, Galactic-corrected: −2.398(4)',0);band(REF.WH2016.Pbdot_obs,0.001,bad,'observed, raw: −2.423(1)',0);
 g.strokeStyle=acc;g.lineWidth=3;g.beginPath();g.moveTo(L2+PW2*.5,Y(lo));g.lineTo(L2+PW2*.5,Y(hi));g.stroke();g.fillStyle=acc;g.beginPath();g.arc(L2+PW2*.5,Y(pred),5,0,7);g.fill();g.lineWidth=1;
 g.fillStyle=acc;g.fillText('this engine, bar = stated mass errors',L2+PW2*.5+8,Y(pred)+18);
 $('info').textContent='prediction (Peters 1964):      '+(pred*1e12).toFixed(5)+' × 10⁻¹²     enhancement f(e) = '+K.fe(e).toFixed(4)+'\nmass-error bar (±0.0002 each):   '+(lo*1e12).toFixed(5)+' … '+(hi*1e12).toFixed(5)+'\nWNT 2010 GR value:              −2.402531 × 10⁻¹²   difference '+((pred-REF.WNT2010.Pbdot_GR)*1e12).toFixed(5)+' × 10⁻¹² ('+((pred-REF.WNT2010.Pbdot_GR)/REF.WNT2010.Pbdot_GR_error).toFixed(1)+' σ of the paper\'s own error)\nobserved, Galactic-corrected:    −2.398(4) × 10⁻¹²   difference '+((pred-REF.WH2016.Pbdot_intr)/REF.WH2016.Pbdot_intr_error).toFixed(2)+' σ\nobserved, raw:                   −2.423(1) × 10⁻¹²   (0.84 % below the prediction: the Galactic acceleration term, Weisberg & Huang 2016 §4.1)';}
['m1','m2','ee'].forEach(i=>$(i).oninput=draw);$('rs').onclick=()=>{reset();draw();};reset();draw();
""")

# ------------------------------------------------------------------ index
cards = [("canvas2d_jurisdiction.html", "The four spaces and their jurisdictions", "Which operations are legal in Minkowski, curved, tangent and metric space, and which are crossings."),
         ("canvas2d_boosts.html", "Boosts and the Thomas-Wigner rotation", "A Minkowski diagram, rapidity, and the rotation two perpendicular boosts leave behind."),
         ("canvas2d_orbit.html", "A Schwarzschild orbit and a bent light ray", "Periapsis advance against 6πM/p and light deflection against 4M/b, integrated live."),
         ("canvas2d_pulsar.html", "PSR B1913+16: orbital decay", "Peters' formula against the published tables, with the recorded 2σ gap.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Relativity gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="rel.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>Relativity: four spaces, four pictures</h1><div class="sub">ValaQuenta engine <code>relativity</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>Four visuals for the relativity engine: the jurisdictions (which operations are legal in which space), boosts and the Thomas-Wigner rotation, a Schwarzschild orbit and a bent light ray, and the binary pulsar's orbital decay against the published tables. Each page carries its own About panel and a self-check line.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote 4 pages and index.html")
