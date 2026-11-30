#!/usr/bin/env python3
"""build_pages.py -- writes the four canvas2d_*.html pages and index.html of the inversion gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in iv.js, checked against iv_data.js (baked by build_data.py from the Python engines).
The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs; the address is not stored in this file.
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/operators/inversion/maths.py", "ValaQuenta/engines/operators/inversion/maths.py", "J_N, its order and fixed set (computed), the retracted functions kept and labelled"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_inversion.py", "ValaQuenta/tests/test_inversion.py", "the tests (14): the true statements and the specimen tests that pin the retractions"),
    (f"{GH}/ValaQuenta/blob/main/wiki/inversion.md", "ValaQuenta/wiki/inversion.md", "the record page, with the retraction banner and the Clean House section"),
    (f"{GH}/ValaQuenta/blob/main/engines/foundations/circle_atlas/maths.py", "ValaQuenta/engines/foundations/circle_atlas/maths.py", "the inversion viewport (the quarter-turn-free inversion that fixes the circle) and the gasket and Smith chart"),
    (f"{GH}/ValaQuenta/blob/main/gallery/pi_derivations/canvas2d_unwrapping.html", "ValaQuenta/gallery/pi_derivations/canvas2d_unwrapping.html", "the gasket unwrapped into the Smith chart by two Möbius maps"),
    (f"{GH}/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-006: what was claimed of J_N and why it fails"),
    (f"{GH}/FourthAgePapers/blob/main/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md", "FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md", "the author's claims HC-13 to HC-15 (flat boundary, Smith traversal, few layers) with their status"),
]
REFS = [
    ("Wikipedia, \"Inversive geometry\": inversion in a circle swaps the inside and the outside, fixes the circle, sends circles and lines to circles and lines; a circle through the centre becomes a line.", "https://en.wikipedia.org/wiki/Inversive_geometry"),
    ("Wikipedia, \"Smith chart\": Γ = (z − 1)/(z + 1); the imaginary axis of the normalised impedance plane is the unit circle |Γ| = 1; moving along a lossless line rotates Γ, a half wavelength per turn.", "https://en.wikipedia.org/wiki/Smith_chart"),
    ("Wikipedia, \"Möbius transformation\": the Cayley transform; the group acting on circles and lines.", "https://en.wikipedia.org/wiki/M%C3%B6bius_transformation"),
    ("Wikipedia, \"Schwarzschild metric\" and \"Kretschmann scalar\": K = 48 G²M²/(c⁴ r⁶), finite at r = 2GM/c².", "https://en.wikipedia.org/wiki/Kretschmann_scalar"),
    ("Wikipedia, \"Rindler coordinates\": the near-horizon region of a large black hole approaches flat space with a plane horizon.", "https://en.wikipedia.org/wiki/Rindler_coordinates"),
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
 "canvas2d_sphere_to_plane.html": about_card(
    "Left: the unit circle (grey) and its image (orange) under an inversion about a point P that you move. When P is outside or inside the circle the image is a circle; when P is ON the circle the image is a straight line, exactly. In three dimensions the same statement is: a sphere through the centre of inversion becomes a plane. Right: a patch of a circle of radius R seen over a fixed width; as R grows the patch is indistinguishable from a straight line.",
    "Press play, or drag the distance of P from the circle's centre toward 1. The readout gives the radius and the curvature of the image circle: the curvature reaches 0 exactly at d = 1. On the right, drag R: the height of the arc over the patch (the sagitta) falls as 1/(2R).",
    "That 'exactly flat' is exactly true in the inverted picture (a circle through the centre of inversion maps to a line), and that 'locally flat' before inversion is a number: the sagitta of a patch shrinks like 1/R. The two pictures are the two senses of flat.",
    "That the event horizon is such a circle or sphere: it is a sphere of radius 2M in the Schwarzschild geometry, flat only to order 1/M² over a patch (page 4), and exactly flat only in the large-M limit or after an inversion. The page shows the geometry of inversion, not of a black hole.",
    "the image radius is 1/|d² − 1|: d = 2 gives radius 0.3333 (curvature 3); d = 1.2 gives 2.2727 (0.44); d = 1.05 gives 9.7561 (0.1025); d = 1 is a line (curvature 0). Eight image circles and lines are checked on load against the engine's helpers."),
 "canvas2d_four_strokes.html": about_card(
    "J_N: (r, θ) → (1/r, θ + π/2), that is z → i/z̄: an inversion in the unit circle followed by a quarter turn. The page runs the four strokes one at a time. The four coloured markers sit on the unit circle; the orange point is a point off it.",
    "Press play (or drag the stroke slider). Each stroke inverts r → 1/r while turning by 90°. Tick 'pure inversion' to remove the quarter turn: then the markers on the circle do not move at all.",
    "That J_N has exactly four layers (order 4: J∘J(z) = −z, J⁴ = identity), that it has no fixed point (every point moves by at least √2), and that the unit circle is invariant but rotated by a quarter turn per stroke. The circle is fixed pointwise only by the inversion without the quarter turn. This is the correction of the claim that J_N is an involution with fixed point r = 1 (ACA-006).",
    "Any physical reading of the four strokes (the four horizons are a table of claims, untested). Nothing here relates J_N to Wiles or to the critical line.",
    "orbit of (r, θ) = (1.3, 0.4): (1.3, 0.4), (0.769, 1.971), (1.3, 3.541), (0.769, 5.112), (1.3, 6.683); order 4; minimum displacement 1.4146 on the 90 × 90 grid of the page (the true minimum is √2 = 1.41421, reached on the unit circle)."),
 "canvas2d_smith_inside_out.html": about_card(
    "The Smith chart as the home of the inside-out map. Left: the plane of a normalised impedance z = r + jx; the imaginary axis (Re z = 0) is a perfectly flat boundary, the passive side (Re z > 0) is shaded. Right: the same point as a reflection coefficient Γ = (z − 1)/(z + 1). The flat line becomes the circle |Γ| = 1; the passive half-plane becomes the disc; the active half-plane (Re z < 0) becomes the exterior |Γ| > 1.",
    "Press play: a point walks across the flat boundary and the same instant crosses the circle on the right. Tick 'inside-out' to add the image under Γ → 1/Γ̄ (the inversion), which sends the passive disc to the active exterior. The line-length slider walks Γ along a lossless line: a rotation at constant |Γ|; an eighth of a wavelength is a quarter turn, four of them (half a wavelength) return Γ.",
    "That the flat boundary and the chart's own circle are the same boundary seen through the Cayley map (checked to 1e-12), that the inside-out map exchanges the passive disc and the active exterior, and that the quarter turn of J_N is an eighth of a wavelength of line, so J_N's four strokes are half a wavelength: why the traversal closes.",
    "That a walk across a horizon is a walk across this boundary: that is the author's claim (HC-14), supported only as a statement about the maps. The page does not model any physical crossing, and the line-length picture is the standard transmission-line reading, not a derivation of anything about horizons.",
    "z = 0.8j on the imaginary axis gives |Γ| = 1; z = 1.4 − 0.8j gives Γ = 0.25 − 0.25j (|Γ| = 0.3536, passive); the quarter turn multiplies Γ by i; four steps return it (all checked on load)."),
 "canvas2d_flat_horizon.html": about_card(
    "How flat is a horizon, as a number. Left: a patch of the horizon sphere (radius 2M) seen over a fixed width, drawn with its height exaggerated by the factor shown; as M grows the arc lies down on the straight line. Right: the Kretschmann curvature at the horizon, K = 48M²/r⁶ at r = 2M, which is 3/(4M⁴), against M on log scales.",
    "Press play or drag the mass. The readout gives the curvature K, the Gaussian curvature 1/(2M)² of the horizon sphere, and the sagitta of the patch.",
    "That nothing singular happens at the horizon (K is finite there) and that 'locally flat' is quantitative: the curvature falls as M⁻⁴ (a large hole's horizon is nearly a plane). Together with page 1: exactly flat after inversion, flat to a stated order before it.",
    "That the horizon is exactly a plane: for any finite M the horizon is a sphere with Gaussian curvature 1/(4M²). 'Exactly flat' is the large-M limit (a Rindler horizon) or the inverted picture. Light cones, the interior and anything about crossing are not drawn here.",
    "M = 1: K = 0.75, Gaussian curvature 0.25; M = 10: K = 7.5e-5; M = 50: K = 1.2e-7 (six masses are checked on load against the engine's closed form, which the relativity engine verifies symbolically)."),
}


def page(fname, title, sub, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="iv.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: iv.js. Data: iv_data.js, baked by build_data.py from the Python engines (inversion 0.2, circle_atlas 0.2). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Inversion gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Every number shown is recomputed in the browser by <code>iv.js</code> with the same formulas as the Python engine and compared with <code>iv_data.js</code> (baked by <code>build_data.py</code>).</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="iv_data.js"></script><script src="iv.js"></script><script>
const K=window.IV, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n), PI=K.PI;
function axes(g,L,T,W,H){g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);}
function loop(btn,step,ms){let timer=null;btn.onclick=()=>{if(timer){clearInterval(timer);timer=null;btn.textContent='play';return;}btn.textContent='pause';timer=setInterval(step,ms||40);};}
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", fname[:-5]).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 sphere to plane
page("canvas2d_sphere_to_plane.html", "A circle becomes a line: exactly flat, exactly",
     "Inversion about a point on the circle sends the circle to a straight line.",
     """<div class="card"><div class="row"><label>distance of P from the centre <input type="range" id="d" min="60" max="300" value="200"></label><span id="dd" class="mono"></span><button id="pl">play</button></div>
<div class="pair"><canvas id="c1" width="460" height="460"></canvas><canvas id="c2" width="460" height="460"></canvas></div>
<div class="row"><label>patch: circle radius R <input type="range" id="R" min="0" max="200" value="30"></label><span id="rr" class="mono"></span></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');
function drawA(){const d=+$('d').value/100,P=[d,0],g=K.fit(c1,460,460),cx=230,cy=230,S=70,X=z=>cx+S*z[0],Y=z=>cy-S*z[1];$('dd').textContent='d = '+d.toFixed(2)+(Math.abs(d-1)<.005?'   (P is ON the circle)':'');g.clearRect(0,0,460,460);
 g.strokeStyle=css('--line');g.beginPath();g.moveTo(0,cy);g.lineTo(460,cy);g.moveTo(cx,0);g.lineTo(cx,460);g.stroke();
 g.strokeStyle=css('--mut');g.lineWidth=2;g.beginPath();g.arc(cx,cy,S,0,7);g.stroke();g.lineWidth=1;
 const im=K.imageOfUnitCircle(P);g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();let msg;
 if(im.line){const a=[im.point[0]-6*im.dir[0],im.point[1]-6*im.dir[1]],b=[im.point[0]+6*im.dir[0],im.point[1]+6*im.dir[1]];g.moveTo(X(a),Y(a));g.lineTo(X(b),Y(b));msg='the image is a straight line: curvature 0 (exactly flat)';}
 else{g.arc(X(im.c),Y(im.c),im.r*S,0,7);msg='the image is a circle of radius '+im.r.toFixed(4)+': curvature '+(1/im.r).toFixed(4);}
 g.stroke();g.lineWidth=1;
 for(let k=0;k<12;k++){const t=k/12*2*PI+.3,z=[Math.cos(t),Math.sin(t)],q=K.invAbout(z,P);g.fillStyle=css('--nil');g.beginPath();g.arc(X(z),Y(z),3.5,0,7);g.fill();if(Math.abs(q[0])<7&&Math.abs(q[1])<7){g.fillStyle=css('--inv');g.beginPath();g.arc(X(q),Y(q),3.5,0,7);g.fill();}}
 g.fillStyle=css('--bad');g.beginPath();g.arc(X(P),Y(P),7,0,7);g.fill();g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('grey: the unit circle; orange: its image; red: the centre P of inversion',8,16);
 drawB(msg);}
function drawB(msg){const e=+$('R').value/200,R=Math.pow(10,e*3),g=K.fit(c2,460,460),L=40,T=30,W=380,H=380;g.clearRect(0,0,460,460);axes(g,L,T,W,H);$('rr').textContent='R = '+R.toFixed(R<10?2:0);
 const sag=R-Math.sqrt(R*R-1),f=Math.max(1,Math.min(1e6,.28/Math.max(sag,1e-12)));g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,T+H*.75);g.lineTo(L+W,T+H*.75);g.stroke();
 g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();for(let k=0;k<=100;k++){const x=-1+2*k/100,y=R-Math.sqrt(R*R-x*x);const px=L+W/2+x*W/2.2,py=T+H*.75-y*f*H/2.2*0+(-y*f*(H*.45));k?g.lineTo(px,py):g.moveTo(px,py);}g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText('a patch of width 2 of a circle of radius R, height exaggerated ×'+(f>=10?f.toFixed(0):f.toFixed(1)),L+6,T+16);g.fillText('straight line (grey) for comparison',L+6,T+32);
 $('info').textContent=msg+'\npatch of width 2 on a circle of radius '+R.toFixed(R<10?3:1)+': sagitta (height of the arc over the chord) = '+sag.toExponential(3)+' ≈ 1/(2R) = '+(1/(2*R)).toExponential(3)+' : the arc rises '+(sag/2).toExponential(2)+' of the chord length above the line.\nexactly flat: inversion about a point of the circle (left). Flat to a stated order: a large circle seen locally (right).';}
$('d').oninput=drawA;$('R').oninput=()=>drawA();let dir=-1;loop($('pl'),()=>{let v=+$('d').value+dir*2;if(v<=60){v=60;dir=1;}if(v>=300){v=300;dir=-1;}$('d').value=v;drawA();});drawA();
""")

# ------------------------------------------------------------------ 2 the four strokes of J_N
page("canvas2d_four_strokes.html", "J_N: four strokes, four layers",
     "Inversion plus a quarter turn: order 4, no fixed point, the circle invariant.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>stroke <input type="range" id="sl" min="0" max="400" value="0"></label><span id="st" class="mono"></span><label><input type="checkbox" id="pure"> pure inversion (no quarter turn)</label></div>
<canvas id="cv" width="940" height="480"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv');const cols=['#c2600f','#2b6cb0','#237a3b','#b42318'];
function pos(z0,s,pure){ // continuous: during each stroke r → r^(1−2u), θ → θ + uπ/2 (u from 0 to 1)
 const k=Math.min(3,Math.floor(s)),u=s>=4?1:s-k;let r=z0[0],t=z0[1];for(let i=0;i<k;i++){r=1/r;t+=pure?0:PI/2;}const rr=Math.pow(r,1-2*u),tt=t+(pure?0:u*PI/2);if(s>=4){return K.rect(Math.pow(r,-1),t+(pure?0:PI/2));}return K.rect(rr,tt);}
function draw(){const s=+$('sl').value/100,pure=$('pure').checked,g=K.fit(cv,940,480),cx=300,cy=240,S=110,X=z=>cx+S*z[0],Y=z=>cy-S*z[1];$('st').textContent='stroke '+s.toFixed(2)+' of 4';g.clearRect(0,0,940,480);
 g.strokeStyle=css('--line');g.beginPath();g.moveTo(0,cy);g.lineTo(600,cy);g.moveTo(cx,0);g.lineTo(cx,480);g.stroke();g.strokeStyle=css('--fg');g.lineWidth=2;g.beginPath();g.arc(cx,cy,S,0,7);g.stroke();g.lineWidth=1;
 const z0=[1.3,.4];
 // the orbit's four points (faint) and the moving point with its trail
 for(let k=0;k<4;k++){const z=pos(z0,k,pure);g.fillStyle=cols[k];g.globalAlpha=.35;g.beginPath();g.arc(X(z),Y(z),9,0,7);g.fill();g.globalAlpha=1;g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('J^'+k,X(z)+11,Y(z)-8);}
 g.strokeStyle=css('--inv');g.lineWidth=2;g.beginPath();for(let q=0;q<=Math.round(s*60);q++){const z=pos(z0,q/60,pure);q?g.lineTo(X(z),Y(z)):g.moveTo(X(z),Y(z));}g.stroke();g.lineWidth=1;
 const z=pos(z0,s,pure);g.fillStyle=css('--inv');g.beginPath();g.arc(X(z),Y(z),7,0,7);g.fill();
 // four markers on the unit circle, carried along (each turns by the quarter turn per completed stroke)
 for(let k=0;k<4;k++){const mk=pos([1,k*PI/2],s,pure);g.fillStyle=cols[k];g.beginPath();g.arc(X(mk),Y(mk),6,0,7);g.fill();}
 g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('orange: a point off the circle, (r, θ) = (1.3, 0.4); coloured dots: four points of the unit circle',8,18);
 // right panel: the readout table of the orbit
 let t=z0[0],th=z0[1];let txt='orbit of (r, θ) = (1.3, 0.4) under '+(pure?'the pure inversion (1/r, θ)':'J_N (1/r, θ + π/2)')+':\n';for(let k=0;k<=4;k++){txt+='  J^'+k+':  r = '+t.toFixed(4)+'   θ = '+th.toFixed(4)+'\n';t=1/t;th+=pure?0:PI/2;}
 const fs=K.fixedSet(90);txt+='\n'+(pure?'pure inversion: the circle is fixed pointwise (the four coloured dots do not move); it is an involution (order 2).':'computed: order of J_N = '+K.order()+'; minimum displacement |J_N(z) − z| = '+fs.min.toFixed(4)+' (no fixed point); on the unit circle '+fs.circle.toFixed(5)+' = √2;\nJ_N∘J_N(z) = −z: the second point is opposite the first; the circle is invariant, turned by π/2 per stroke.');
 $('info').textContent=txt;}
$('sl').oninput=draw;$('pure').onchange=draw;loop($('pl'),()=>{let v=+$('sl').value+3;if(v>400)v=0;$('sl').value=v;draw();});draw();
""")

# ------------------------------------------------------------------ 3 the Smith chart, inside out
page("canvas2d_smith_inside_out.html", "The Smith chart, inside out: a flat line and its circle",
     "The imaginary axis is the chart's boundary circle; the inversion swaps the passive disc and the active exterior.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>walk <input type="range" id="sl" min="0" max="1000" value="0"></label><label>reactance x₀ <input type="range" id="x0" min="-200" max="200" value="80"></label><label><input type="checkbox" id="io" checked> inside-out (Γ → 1/Γ̄)</label></div>
<div class="row"><label>line length l/λ <input type="range" id="ll" min="0" max="500" value="0"></label><span id="lv" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="460"></canvas><canvas id="c2" width="460" height="460"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');
function draw(){const u=+$('sl').value/1000,x0=+$('x0').value/100,io=$('io').checked,l=+$('ll').value/1000;$('lv').textContent='l/λ = '+l.toFixed(3)+'  (rotation of Γ: '+(720*l).toFixed(0)+'°; λ/8 = 0.125 is 90°)';
 const z=[1.8-3.6*u,x0],gm=K.cayley(z),Zs=70,cx1=230,cy1=230;const g=K.fit(c1,460,460);g.clearRect(0,0,460,460);
 g.fillStyle=css('--nil');g.globalAlpha=.10;g.fillRect(cx1,0,230,460);g.globalAlpha=1;g.strokeStyle=css('--line');g.beginPath();g.moveTo(0,cy1);g.lineTo(460,cy1);g.stroke();
 g.strokeStyle=css('--fg');g.lineWidth=3;g.beginPath();g.moveTo(cx1,0);g.lineTo(cx1,460);g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('z = r + jx (normalised impedance)',8,16);g.fillText('passive (Re z > 0)',cx1+10,32);g.fillText('active (Re z < 0)',10,32);g.fillText('the flat boundary Re z = 0',cx1+6,450);
 const pz=[cx1+Zs*z[0],cy1-Zs*z[1]];g.fillStyle=css('--bad');g.beginPath();g.arc(pz[0],pz[1],7,0,7);g.fill();
 g.strokeStyle=css('--bad');g.setLineDash([3,3]);g.beginPath();g.moveTo(cx1+Zs*1.8,cy1-Zs*x0);g.lineTo(cx1-Zs*1.8,cy1-Zs*x0);g.stroke();g.setLineDash([]);
 const g2=K.fit(c2,460,460),G=64,cx=230,cy=230,X=q=>cx+G*q[0],Y=q=>cy-G*q[1];g2.clearRect(0,0,460,460);
 g2.fillStyle=css('--nil');g2.globalAlpha=.10;g2.beginPath();g2.arc(cx,cy,G,0,7);g2.fill();g2.globalAlpha=1;
 g2.strokeStyle=css('--line');g2.beginPath();g2.moveTo(0,cy);g2.lineTo(460,cy);g2.moveTo(cx,0);g2.lineTo(cx,460);g2.stroke();
 g2.save();g2.beginPath();g2.arc(cx,cy,G,0,7);g2.clip();g2.strokeStyle=css('--mut');g2.globalAlpha=.4;[.2,.5,1,2,5].forEach(r=>{g2.beginPath();g2.arc(X([r/(1+r),0]),Y([r/(1+r),0]),G/(1+r),0,7);g2.stroke();});[.2,.5,1,2,5].forEach(x=>{[1,-1].forEach(s=>{g2.beginPath();g2.arc(X([1,s/x]),Y([1,s/x]),G/x,0,7);g2.stroke();});});g2.globalAlpha=1;g2.restore();
 g2.strokeStyle=css('--fg');g2.lineWidth=3;g2.beginPath();g2.arc(cx,cy,G,0,7);g2.stroke();g2.lineWidth=1;
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('Γ = (z − 1)/(z + 1): the disc is passive, the circle is the image of the flat line',8,16);g2.fillText('outside the circle: active (|Γ| > 1)',8,32);
 const inside=Math.hypot(...gm)<1,sh=q=>Math.hypot(...q)<3.4;
 if(sh(gm)){g2.fillStyle=css('--bad');g2.beginPath();g2.arc(X(gm),Y(gm),7,0,7);g2.fill();}
 const gi=K.invAbout(gm,[0,0]);
 if(io&&Math.hypot(...gm)>1e-6){const q=gi;if(sh(q)){g2.fillStyle=css('--acc');g2.beginPath();g2.arc(X(q),Y(q),6,0,7);g2.fill();g2.strokeStyle=css('--acc');g2.setLineDash([4,3]);g2.beginPath();g2.moveTo(X(gm),Y(gm));g2.lineTo(X(q),Y(q));g2.stroke();g2.setLineDash([]);}}
 // a walk along a lossless line: rotation by 4π l/λ at constant |Γ| (toward the generator: clockwise)
 const ang=-4*PI*l,wr=K.cmul(gm,[Math.cos(ang),Math.sin(ang)]);if(l>0&&sh(wr)){g2.strokeStyle=css('--ok');g2.lineWidth=2;g2.beginPath();const m=Math.hypot(...gm),a0=Math.atan2(gm[1],gm[0]);for(let k=0;k<=60;k++){const a=a0+ang*k/60;k?g2.lineTo(X([m*Math.cos(a),m*Math.sin(a)]),Y([m*Math.cos(a),m*Math.sin(a)])):g2.moveTo(X(gm),Y(gm));}g2.stroke();g2.lineWidth=1;g2.fillStyle=css('--ok');g2.beginPath();g2.arc(X(wr),Y(wr),6,0,7);g2.fill();}
 const back=K.cayleyInv(gm);$('info').textContent='z = '+z[0].toFixed(3)+' '+(z[1]<0?'−':'+')+' j'+Math.abs(z[1]).toFixed(3)+'   →   Γ = '+gm[0].toFixed(4)+' '+(gm[1]<0?'−':'+')+' j'+Math.abs(gm[1]).toFixed(4)+'   |Γ| = '+Math.hypot(...gm).toFixed(4)+'  ('+(Math.abs(Math.hypot(...gm)-1)<1e-3?'ON the circle: the point is on the flat boundary':inside?'inside the disc: passive':'outside the disc: active')+')\n'+(io?'inside-out: Γ → 1/Γ̄ = '+gi[0].toFixed(4)+' '+(gi[1]<0?'−':'+')+' j'+Math.abs(gi[1]).toFixed(4)+'  (|Γ| → 1/|Γ|: the passive disc and the active exterior are exchanged, the circle is fixed)\n':'')+'back through the inverse Cayley map: z = '+back[0].toFixed(6)+' '+(back[1]<0?'−':'+')+' j'+Math.abs(back[1]).toFixed(6)+'\nline walk (green): Γ·e^{−j4πl/λ}, |Γ| unchanged; at l = λ/8 the turn is 90° (one stroke of J_N), four of them (l = λ/2) return Γ.';}
['sl','x0','io','ll'].forEach(id=>$(id).oninput=draw);$('io').onchange=draw;loop($('pl'),()=>{let v=+$('sl').value+6;if(v>1000)v=0;$('sl').value=v;draw();});draw();
""")

# ------------------------------------------------------------------ 4 how flat is a horizon
page("canvas2d_flat_horizon.html", "How flat is a horizon? A number",
     "The curvature at the Schwarzschild horizon falls as M⁻⁴; exactly flat is a limit.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>mass M <input type="range" id="m" min="0" max="200" value="40"></label><span id="mm" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="400"></canvas><canvas id="c2" width="460" height="400"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');
function draw(){const M=Math.pow(10,-.3+(+$('m').value/200)*2),rho=2*M,K0=K.kretschmann(M,2*M),G0=1/(rho*rho);$('mm').textContent='M = '+M.toFixed(M<10?2:1)+'  (geometric units; horizon radius 2M = '+rho.toFixed(2)+')';
 const g=K.fit(c1,460,400),L=30,T=30,W=400,H=330;g.clearRect(0,0,460,400);axes(g,L,T,W,H);
 const sag=rho-Math.sqrt(rho*rho-.25),f=Math.max(1,Math.min(1e7,.3/Math.max(sag,1e-14)));g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,T+H*.75);g.lineTo(L+W,T+H*.75);g.stroke();
 g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();for(let k=0;k<=100;k++){const x=-.5+k/100,y=rho-Math.sqrt(rho*rho-x*x);const px=L+W/2+x*W/1.2,py=T+H*.75-y*f*(H*.9);k?g.lineTo(px,py):g.moveTo(px,py);}g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('a patch of the horizon sphere of width 1, height exaggerated ×'+(f>=10?f.toFixed(0):f.toFixed(1)),L+6,T+16);
 const g2=K.fit(c2,460,400);g2.clearRect(0,0,460,400);axes(g2,50,30,380,330);const lm=x=>Math.log10(x);
 g2.strokeStyle=css('--nil');g2.lineWidth=2;g2.beginPath();for(let k=0;k<=80;k++){const m=Math.pow(10,-.3+k/80*2),kk=K.kretschmann(m,2*m),x=50+(lm(m)+.3)/2*380,y=30+(lm(kk)-lm(K.kretschmann(.5,1)))/(lm(K.kretschmann(100,200))-lm(K.kretschmann(.5,1)))*330;k?g2.lineTo(x,y):g2.moveTo(x,y);}g2.stroke();g2.lineWidth=1;
 const px=50+(lm(M)+.3)/2*380,py=30+(lm(K0)-lm(K.kretschmann(.5,1)))/(lm(K.kretschmann(100,200))-lm(K.kretschmann(.5,1)))*330;g2.fillStyle=css('--bad');g2.beginPath();g2.arc(px,py,6,0,7);g2.fill();
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('K(r = 2M) = 3/(4M⁴) against M (log–log, M from 0.5 to 100): slope −4',58,48);
 $('info').textContent='Kretschmann curvature at the horizon K = 48M²/(2M)⁶ = 3/(4M⁴) = '+K0.toExponential(3)+'   (finite: nothing singular happens at r = 2M)\nGaussian curvature of the horizon sphere 1/(2M)² = '+G0.toExponential(3)+'   sagitta of a width-1 patch = '+sag.toExponential(3)+'\nexactly flat only as M → ∞ (a Rindler horizon) or after an inversion (page 1); for any finite M it is a sphere. Light cones and the interior are not drawn here.';}
$('m').oninput=draw;loop($('pl'),()=>{let v=+$('m').value+1;if(v>200)v=0;$('m').value=v;draw();});draw();
""")

cards = [("canvas2d_sphere_to_plane.html", "A circle becomes a line: exactly flat, exactly", "Inversion about a point on the circle gives a straight line; a patch of a large circle is nearly one."),
         ("canvas2d_four_strokes.html", "J_N: four strokes, four layers", "Order 4, no fixed point, the circle invariant; the pure inversion beside it."),
         ("canvas2d_smith_inside_out.html", "The Smith chart, inside out: a flat line and its circle", "The flat boundary and the chart's circle are the same boundary; the inversion swaps passive and active; an eighth of a wavelength is a quarter turn."),
         ("canvas2d_flat_horizon.html", "How flat is a horizon? A number", "The curvature at the horizon falls as M⁻⁴; exactly flat is a limit or an inversion.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Inversion gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="iv.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>The inside-out map · inversion, J_N and the flat boundary</h1><div class="sub">ValaQuenta engine <code>inversion</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>Inversion z → 1/z̄ is the definition of inside and outside of a circle. The engine's map J_N adds a quarter turn (z → i/z̄); computed, it has order 4 and no fixed point, which corrects the earlier claim that it is an involution with fixed point r = 1 (ACA-006). These pages show the operators: a circle becoming an exactly flat line, the four strokes of J_N, the Smith chart as the home of the flat boundary and of the inside-out map, and how flat a horizon is as a number. The author's accounts of crossing a horizon (what lies on the other side, the flash, the galaxies) are claims, kept in <code>FourthAgePapers/PiFromAbove/NOTES_2026-11-28_horizon_unwrapping.md</code> (HC-13 to HC-17); the crossing and the gravastar belong to the Witch's Hat paper, and none of it is drawn here.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote 4 pages and index.html")
