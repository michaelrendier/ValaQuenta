#!/usr/bin/env python3
"""build_pages.py -- writes the five canvas2d_*.html pages and index.html of the oblique_gear gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in og.js, checked against og_data.js (baked by build_data.py from the Python engine and the public SPARC tables).
The contact bar shows the author's e-mail address only if the environment variable PD_CONTACT_EMAIL is set when this script runs; the address is not stored in this file.
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/operators/oblique_gear/maths.py", "ValaQuenta/engines/operators/oblique_gear/maths.py", "the comparison, the Wankel geometry and waveform functions, the SPARC re-measurement; retracted lines kept and labelled"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_oblique_gear.py", "ValaQuenta/tests/test_oblique_gear.py", "the tests (23): the computed results and the specimen tests that pin the retractions"),
    (f"{GH}/ValaQuenta/blob/main/wiki/oblique_gear.md", "ValaQuenta/wiki/oblique_gear.md", "the record page, with the real-world example and its sources"),
    (f"{GH}/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-009: what was claimed of the SPARC premise and why it fails"),
    (f"{GH}/ContextPlease/blob/main/claude/scratchpad/2026-11-29_oblique_gear/og_sparc_census.py", "ContextPlease/claude/scratchpad/2026-11-29_oblique_gear/og_sparc_census.py", "the SPARC re-measurement script and its output"),
    (f"{GH}/ValaQuenta/blob/main/galactic_cavity.py", "ValaQuenta/galactic_cavity.py", "the galaxy-side rotation curve, with the retraction labels"),
]
REFS = [
    ("Wikipedia, \"Wankel engine\": the rotor turns once for three turns of the eccentric shaft; a 2:3 epitrochoid housing.", "https://en.wikipedia.org/wiki/Wankel_engine"),
    ("US patent 7,281,513 \"Inverted Wankel\": ring-gear radius 3E on a fixed pinion of radius 2E (E the eccentricity); K = R/E fixes the epitrochoid.", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7281513"),
    ("Wolfram Demonstrations, \"Wankel Rotary Engine: Epitrochoidal Envelopes\".", "https://demonstrations.wolfram.com/WankelRotaryEngineEpitrochoidalEnvelopes/"),
    ("Gear Technology, helix and lead inspection (helix deviation = measured minus design helix; lead = axial advance per revolution).", "https://geartechnology.com/articles/topic/280"),
    ("AGMA, ANSI/AGMA/ISO 1328 (accuracy classes for finished cylindrical gears: profile, pitch, helix).", "https://ik.imagekit.io/agmamedia/gt/issues/0916x/standard.pdf"),
    ("S. Lelli, S. McGaugh, J. Schombert (2016), SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves, Astron. J. 152, 157 (the tables used for the M/L page).", "http://astroweb.cwru.edu/SPARC/"),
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
 "canvas2d_wankel_rotor.html": about_card(
    "A three-apex rotor on an eccentric shaft inside its two-lobe epitrochoid housing (K = R/E = 7, the ratio of Mazda production rotors, 105 mm to 15 mm, according to a search summary of Wikipedia's Mazda Wankel engine page; the page itself was not read). The rotor's internal ring gear (pitch radius 3E, centred on the rotor) rolls on a fixed pinion (radius 2E, centred on the shaft axis); the marked point is where they touch. The three chambers are shaded; their volumes are in units of the swept volume of one chamber (compression ratio 9 assumed, as an input).",
    "Press play. Use the speed control: the shaft speed in rpm, and a slow-motion divisor so that the motion can be followed (the page tells you how many times slower than real time it is running). Drag the gear-ratio slider away from 1/3: the apexes leave the housing, the contact point slips, and the readout gives its speed.",
    "That the rotor turns once for three turns of the shaft because of the gear radii (the ratio is solved from equal arcs and checked by moving the mechanism: the contact point is at rest at 1/3, speed 1.6e-10, and moves at 1/2, speed 0.5), that the apexes trace the housing, that the three chamber areas always sum to the same value, and that each chamber's volume passes through a minimum and a maximum every 270° of shaft angle: the four strokes in 1080°.",
    "A real engine: the rotor flank is drawn as the straight chord between apexes (a real rotor has a recess that sets the compression ratio, here an input), there are no seals, ports, gas or friction, and K = 7 is a ratio taken from a search summary, not a measurement made here.",
    "swept area per chamber 0.742303 against 3√3·R·E = 0.742307 (K = 7; the closed form is found by matching, no source for it was found); minimum and maximum chamber area 0.3071 and 1.0494; extrema at 90°, 360°, 630°, 900°. All checked on load."),
 "canvas2d_wankel_scope.html": about_card(
    "An oscilloscope-style view of a Wankel engine. Trace 1 (orange): what a pressure sensor fixed in the housing would see; trace 2 (blue): the volume of the chamber under the sensor, from the geometry; optional thin lines: the volumes of the three chambers. The lower plot is one chamber over its whole cycle (1080° of shaft angle) with the four strokes marked, and the window of that cycle that the sensor sees.",
    "Set the shaft speed (rpm): the time axis is in milliseconds and the pulse rate is rpm/60 hertz. Move the sensor along the housing, or change the model's compression ratio, polytropic exponent and pressure rise. Press run to sweep the trace; the playback speed slows the motion without changing the time axis.",
    "That the three chambers tile the housing, so one chamber is under a fixed sensor at any moment and the waveform repeats every 360° of shaft angle: a four-stroke cycle in each chamber (1080°) but one pressure pulse per shaft revolution, the firing rate of a two-stroke. That the chamber volume (computed) is what shapes the waveform, and that each apex passing the sensor switches the chamber it sees.",
    "A measurement. The volume trace is geometry, computed. The pressure trace is a MODEL: an ideal cycle (polytropic compression and expansion, an instantaneous pressure rise at top dead centre, blow-down at the end of expansion) with assumed inputs. A real trace has heat release over a crank-angle interval, leakage past the apex seals, port flow and a transducer response, none of which is modelled. I have no real oscilloscope capture of a Wankel to show.",
    "at the default inputs (compression ratio 9, exponent 1.3, rise 3.5) the pressure at the end of compression is 9^1.3 = 17.4 times the intake pressure and 60.9 after the rise; the chamber extrema are 270° apart; the sensor signal has period 360° (checked). 14 chamber volumes, 14 pressures and 15 sensor values are compared with the engine on load."),
 "canvas2d_two_angles_gauge.html": about_card(
    "The engine's comparison drawn as an inspection. Left: the galaxy curve y = (2/π) arctan x with its tangent at x = 1 (the measured angle, 17.657°) beside the design angle arctan d* (13.820°). Right: a gauge reading the deviation of the measured angle from the design angle, with the tolerance band, which you can set.",
    "Drag d*, then the tolerance. The default tolerance is the angle that half a unit of the last typed digit of d* moves arctan d* (0.027°): the most the input can justify. The needle is far outside it. Mark the matching radius x = 1.2601 on the curve: its band is the movement of x under the same rounding.",
    "That the two angles differ by 3.836°, 142 times the tolerance the input allows, so a gauge would reject; and that the near match of the matching radius to cbrt 2 (gap 1.9e−4) is inside the movement of x under the rounding of d* (2.1e−3), so it carries no information.",
    "That the two angles ought to match: that was one formulation of a claim, and the result is a data point. Nothing here says anything about a black-hole crank or a galactic mechanism; the page compares two numbers.",
    "13.8203° at d* = 0.246, 13.8369° at Ω/ln 10; arctan(1/π) = 17.6568°; deviation 3.8364°; tolerance 0.0270°; x = 1.26011. All recomputed on load."),
 "canvas2d_sparc_ml.html": about_card(
    "The SPARC baryonic velocity fraction v_bar²/v² over the outer three points of each rotation curve (Lelli, McGaugh, Schombert 2016), for the 97 high-quality galaxies the engine cited. Top: the histogram of the 97 fractions with the mean, its 95% interval and the value 0.246. Bottom: the mean as the assumed stellar mass-to-light ratio is varied.",
    "Drag the mass-to-light ratio (disk = bulge, or set the bulge separately). At 0.5 the mean is 0.249, as cited; at 0.4905 it is 0.246; at 0.3 it is 0.186; at 1.0 it is 0.407. Switch the subsample: Q = 2 gives 0.299, all 175 galaxies 0.298.",
    "That the cited number reproduces (N = 97, mean 0.24900, p = 0.794 against 0.246) and that it follows the assumed M/L almost linearly (slope 0.317 per unit M/L), so the \"agreement\" is a choice of M/L; that the 95% interval [0.226, 0.272] also contains 1/4 and 1/φ³, so failing to reject 0.246 is not specific to it.",
    "That the SPARC galaxies disagree with the Witches Hat geometry or agree with it: the page re-measures one cited number. The more careful operational tests (median r_t/R200 = 0.028, V_flat/V_max,bar = 1.66) are in the Witch's Hat paper's directory and are not redrawn here. The arctan profile itself fits SPARC well; this page does not test that.",
    "N = 97, mean 0.24900, sd 0.113, median 0.2236; M/L 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0 give means 0.154, 0.186, 0.217, 0.249, 0.281, 0.312, 0.344, 0.407; M/L at the target 0.4905. All 175 galaxies' outer points are in the baked data and every value is recomputed on load."),
 "canvas2d_helix_lead.html": about_card(
    "A helical (oblique) gear unrolled: a right triangle with the circumference π d along one side and the lead L, the axial advance for one revolution, along the other; the helix angle β = arctan(π d / L). A probe travels along the face width and records the measured helix against the design helix.",
    "Set the pitch diameter and the lead; add a lead error (as a percentage of the lead) and a runout; set the tolerance. Press play to run the probe, with the speed control. The trace is the deviation along the face: a straight line when the helix is a clean helix with only a slope error.",
    "How a helix angle is obtained from two lengths, how helix deviation (measured minus design) is read against a tolerance, and that a deviation inside the tolerance is accepted and outside it is not: the same logic as the engine's check of one angle against another.",
    "Any specific gear, tolerance class or standard: the tolerance here is a number you set, and no value from ISO 1328 is quoted. How worn or out-of-tolerance gears are repaired or replaced: the searches behind this page found nothing citable on that, so nothing is claimed.",
    "d = 100, L = 1000 gives β = 17.4406°; d = 50, L = 500 gives the same angle (only the ratio matters); d = 80, L = 250 gives 45.17°; d = 120, L = 2000 gives 10.65°. Checked on load."),
}


def page(fname, title, sub, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="og.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: og.js. Data: og_data.js, baked by build_data.py from the Python engine (oblique_gear 0.2) and the public SPARC tables. Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Oblique gear gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> Every number shown is recomputed in the browser by <code>og.js</code> with the same formulas as the Python engine and compared with <code>og_data.js</code> (baked by <code>build_data.py</code>).</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="og_data.js"></script><script src="og.js"></script><script>
const K=window.OG, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n), PI=K.PI, Q=new URLSearchParams(location.search);
function axes(g,L,T,W,H){g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);}
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", fname[:-5]).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the rotor
page("canvas2d_wankel_rotor.html", "A Wankel rotor: gear ratio, chambers, four strokes",
     "A fixed pinion 2E and a ring gear 3E give one rotor turn for three shaft turns; the three chambers tile the housing.",
     """<div class="card"><div class="row"><button id="pl">pause</button><button id="st">step 10°</button><button id="rz">reset</button>
<label>shaft speed <input type="range" id="rpm" min="0" max="100" value="45" style="width:260px"></label><span id="rpmv" class="mono"></span>
<label>slow motion ÷ <input type="range" id="slow" min="0" max="100" value="60"></label><span id="slowv" class="mono"></span></div>
<div class="row"><label>gear ratio (rotor turns per shaft turn) <input type="range" id="ratio" min="200" max="500" value="333" style="width:300px"></label><span id="rv" class="mono"></span><button id="r13">set 1/3</button><label><input type="checkbox" id="gr" checked> gear circles</label><label><input type="checkbox" id="vl" checked> volumes</label></div>
<canvas id="cv" width="940" height="560"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const W=D.wankel,R=W.R,E=W.E,cv=$('cv'),CR=W.defaults.cr;let phi=Q.get('phi')?+Q.get('phi')*PI/180:0.4,run=Q.get('play')!=='0',last=null;
const rpmOf=()=>60*Math.pow(150,+$('rpm').value/100),slowOf=()=>Math.pow(10,+$('slow').value/100*2.7);
['rpm','slow','ratio','gr','vl'].forEach(id=>$(id).oninput=()=>{upd();draw();});
if(Q.get('rpm')){$('rpm').value=100*Math.log(+Q.get('rpm')/60)/Math.log(150);}if(Q.get('slow')){$('slow').value=100*Math.log10(+Q.get('slow'))/2.7;}if(Q.get('ratio'))$('ratio').value=Math.round(+Q.get('ratio')*1000);
$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};$('st').onclick=()=>{phi+=10*PI/180;draw();};$('rz').onclick=()=>{phi=.4;draw();};$('r13').onclick=()=>{$('ratio').value=333;upd();draw();};
if(!run)$('pl').textContent='play';
function upd(){$('rpmv').textContent=rpmOf().toFixed(0)+' rpm';$('slowv').textContent='1/'+slowOf().toFixed(slowOf()<10?1:0)+' real time';$('rv').textContent=(+$('ratio').value/1000).toFixed(3)+(Math.abs(+$('ratio').value/1000-1/3)<5e-4?'  (1/3)':'');}
const cols=()=>[css('--nil'),css('--inv'),css('--ok')];
function draw(){const g=K.fit(cv,940,560),S=250,cx=330,cy=290,X=p=>cx+S*p[0],Y=p=>cy-S*p[1],rs=+$('ratio').value/1000,exact=Math.abs(rs-1/3)<5e-4,ratio=exact?1/3:rs,C=ratio;g.clearRect(0,0,940,560);
 const ap=k=>K.apex(phi,R,E,k,C),A=[ap(0),ap(1),ap(2)],cen=[E*Math.cos(phi),E*Math.sin(phi)];
 // housing: the path of apex 0 over 6π
 g.strokeStyle=css('--fg');g.lineWidth=2.4;g.beginPath();for(let i=0;i<=720;i++){const p=K.apex(6*PI*i/720,R,E,0,1/3);i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p));}g.stroke();g.lineWidth=1;
 // chambers (only when the ratio is the true one: otherwise the apexes leave the housing)
 const V=[];if(exact){const c=cols(),m=K.model(CR,1.3,3.5,R,E);for(let k=0;k<3;k++){const pts=K.arcPoints(phi,R,E,k,120);g.fillStyle=c[k];g.globalAlpha=.22;g.beginPath();pts.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.closePath();g.fill();g.globalAlpha=1;
   const cc=K.cycle(R,E);V.push(1/(CR-1)+(K.area(phi,R,E,k)-cc.amin)/(cc.amax-cc.amin));if($('vl').checked){const mid=pts[60];g.fillStyle=css('--fg');g.font='12px system-ui';g.textAlign='center';g.fillText('V = '+V[k].toFixed(2),X(mid)*0.62+cx*0.38,Y(mid)*0.62+cy*0.38);}}}
 // rotor
 g.strokeStyle=css('--inv');g.lineWidth=2.6;g.beginPath();A.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.closePath();g.stroke();g.lineWidth=1;
 A.forEach((p,i)=>{g.fillStyle=cols()[i];g.beginPath();g.arc(X(p),Y(p),6,0,7);g.fill();});
 // gears: fixed pinion 2E about O; ring 3E about the rotor centre; contact point P = −2E·u
 if($('gr').checked){g.strokeStyle=css('--mut');g.setLineDash([4,3]);g.beginPath();g.arc(cx,cy,S*2*E,0,7);g.stroke();g.beginPath();g.arc(X(cen),Y(cen),S*3*E,0,7);g.stroke();g.setLineDash([]);}
 const P=[-2*E*Math.cos(phi),-2*E*Math.sin(phi)];g.fillStyle=css('--bad');g.beginPath();g.arc(X(P),Y(P),6,0,7);g.fill();
 g.fillStyle=css('--fg');g.beginPath();g.arc(cx,cy,4,0,7);g.fill();g.strokeStyle=css('--fg');g.beginPath();g.arc(cx,cy,S*E,0,7);g.stroke();g.beginPath();g.arc(X(cen),Y(cen),4,0,7);g.fill();
 g.font='12px system-ui';g.textAlign='left';g.fillStyle=css('--mut');g.fillText('black: housing (fixed) · orange: rotor · dashed: pinion 2E (fixed) and ring gear 3E (on the rotor)',10,18);g.fillText('red dot: the gear contact · small circle at the centre: the eccentric path of radius E',10,34);
 if(!exact){g.fillStyle=css('--bad');g.font='13px system-ui';g.fillText('ratio ≠ 1/3: the apexes no longer follow the housing (no chambers are drawn)',10,56);}
 // right panel: the scope of the angle bookkeeping
 const th=C*phi*180/PI,ph=(phi*180/PI)%360,sp=K.contactSpeed(ratio),cc=K.cycle(R,E);
 const rpm=rpmOf(),slow=slowOf();
 $('info').textContent='shaft angle '+ph.toFixed(1)+'°   rotor angle '+(th%360).toFixed(1)+'°   ratio '+ratio.toFixed(3)+'   shaft turns per rotor turn '+(1/ratio).toFixed(3)+'\n'+(exact?'chamber volumes (swept units, compression ratio '+CR+' assumed): '+V.map(v=>v.toFixed(3)).join(', ')+'   sum of the three areas is constant\n':'')+'speed of the gear contact point per radian of shaft: '+sp.toExponential(2)+(sp<1e-6?'  (rolls without slipping)':'  (slips)')+'\nrunning at '+rpm.toFixed(0)+' rpm real, shown 1/'+slow.toFixed(slow<10?1:0)+' as fast: '+(rpm/60/slow).toFixed(2)+' shaft revolutions per second on screen';}
function tick(ts){if(run){if(last!==null){const dt=Math.min(.1,(ts-last)/1000);phi+=2*PI*rpmOf()/60/slowOf()*dt;}last=ts;draw();}else last=null;requestAnimationFrame(tick);}
upd();draw();requestAnimationFrame(tick);
""")

# ------------------------------------------------------------------ 2 the oscilloscope
page("canvas2d_wankel_scope.html", "A Wankel on the oscilloscope: one pulse per revolution",
     "Chamber volume from the geometry (computed); pressure from an ideal-cycle model with assumed inputs (not a measurement).",
     """<div class="card"><div class="row"><button id="pl">run</button><label>shaft speed <input type="range" id="rpm" min="0" max="100" value="48" style="width:260px"></label><span id="rpmv" class="mono"></span>
<label>playback speed <input type="range" id="sp" min="0" max="100" value="70"></label><span id="spv" class="mono"></span><label>timebase <select id="tb"><option value="0">1 revolution across</option><option value="1" selected>3 revolutions (one rotor turn)</option><option value="2">6 revolutions</option></select></label></div>
<div class="row"><label>sensor position <input type="range" id="ps" min="-180" max="180" value="90"></label><span id="psv" class="mono"></span><label>compression ratio <input type="range" id="cr" min="60" max="130" value="90"></label><span id="crv" class="mono"></span>
<label>exponent n <input type="range" id="nn" min="110" max="145" value="130"></label><span id="nv" class="mono"></span><label>pressure rise <input type="range" id="ri" min="10" max="60" value="35"></label><span id="riv" class="mono"></span></div>
<div class="row"><label><input type="checkbox" id="c1" checked> CH1 sensor pressure (model)</label><label><input type="checkbox" id="c2" checked> CH2 volume of the chamber under the sensor</label><label><input type="checkbox" id="c3"> the three chamber volumes</label></div>
<canvas id="c" width="940" height="360"></canvas><canvas id="d" width="940" height="270"></canvas>
<div class="info mono pre" id="info"></div></div>""",
     r"""
const W=D.wankel,R=W.R,E=W.E,c=$('c'),d=$('d');let t0=0,run=Q.get('play')!=='0',last=null;
const rpmOf=()=>60*Math.pow(150,+$('rpm').value/100),spOf=()=>Math.pow(10,-3+(+$('sp').value)/100*3);
['rpm','sp','tb','ps','cr','nn','ri','c1','c2','c3'].forEach(id=>$(id).oninput=()=>draw());
if(Q.get('rpm')){$('rpm').value=100*Math.log(+Q.get('rpm')/60)/Math.log(150);}if(Q.get('ps'))$('ps').value=+Q.get('ps');if(Q.get('cr'))$('cr').value=+Q.get('cr')*10;
$('pl').textContent=run?'stop':'run';$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'stop':'run';last=null;};
const cyc=K.cycle(R,E);
function model(){return K.model(+$('cr').value/10,+$('nn').value/100,+$('ri').value/10,R,E);}
function draw(){const cr=+$('cr').value/10,n=+$('nn').value/100,ri=+$('ri').value/10,off=+$('ps').value*PI/180,rpm=rpmOf(),m=model(),tbv=[1,3,6][+$('tb').value];
 $('rpmv').textContent=rpm.toFixed(0)+' rpm  ('+(rpm/60).toFixed(1)+' Hz)';$('spv').textContent=spOf().toFixed(spOf()<.1?3:2)+'× real time';$('psv').textContent='window ends '+(+$('ps').value)+'° after firing TDC';$('crv').textContent='CR '+cr.toFixed(1);$('nv').textContent='n '+n.toFixed(2);$('riv').textContent='×'+ri.toFixed(1);
 const psi=m.u2+off,Tper=60/rpm,Tdiv=tbv*Tper/10,Tw=10*Tdiv;
 // screen
 const g=K.fit(c,940,360),L=50,T=14,Wd=860,H=320;g.clearRect(0,0,940,360);axes(g,L,T,Wd,H);g.strokeStyle=css('--line');for(let i=1;i<10;i++){g.beginPath();g.moveTo(L+Wd*i/10,T);g.lineTo(L+Wd*i/10,T+H);g.stroke();}for(let i=1;i<8;i++){g.beginPath();g.moveTo(L,T+H*i/8);g.lineTo(L+Wd,T+H*i/8);g.stroke();}
 const pmax=cr>0?Math.pow(cr,n)*ri*1.05:60,X=t=>L+Wd*t/Tw;
 const tr=(f,col,w,ymax)=>{g.strokeStyle=col;g.lineWidth=w;g.beginPath();for(let i=0;i<=900;i++){const tt=Tw*i/900,phi=2*PI*rpm/60*(tt+t0),v=f(phi);const y=T+H-H*Math.min(v/ymax,1.02);i?g.lineTo(X(tt),y):g.moveTo(X(tt),y);}g.stroke();g.lineWidth=1;};
 if($('c3').checked)for(let k=0;k<3;k++)tr(phi=>1/(cr-1)+(K.area(phi,R,E,k)-cyc.amin)/(cyc.amax-cyc.amin),css('--mut'),1,1.15);
 if($('c2').checked)tr(phi=>m.V(K.portPhase(phi,psi)),css('--nil'),2,1.15);
 if($('c1').checked)tr(phi=>m.P(K.portPhase(phi,psi)),css('--inv'),2.4,pmax);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let i=0;i<=10;i+=2)g.fillText((i*Tdiv*1000).toFixed(1)+' ms',L+Wd*i/10,T+H+14);
 g.textAlign='left';g.fillText('orange: pressure (units of the intake pressure, full scale '+pmax.toFixed(0)+') · blue: chamber volume (swept units, full scale 1.15) · '+(Tdiv*1000).toFixed(2)+' ms/div',L+6,T+14);
 // one chamber over its cycle
 const g2=K.fit(d,940,270),L2=50,T2=14,W2=860,H2=210;g2.clearRect(0,0,940,270);axes(g2,L2,T2,W2,H2);const U=6*PI,X2=u=>L2+W2*u/U;
 const names=['intake','compression','expansion','exhaust'],ub=[0,m.u1,m.u2,m.u3,U];
 g2.globalAlpha=.07;[css('--nil'),css('--ok'),css('--inv'),css('--mut')].forEach((cl,i)=>{g2.fillStyle=cl;g2.fillRect(X2(ub[i]),T2,X2(ub[i+1])-X2(ub[i]),H2);});g2.globalAlpha=1;
 g2.fillStyle=css('--fg');g2.font='12px system-ui';g2.textAlign='center';names.forEach((nm,i)=>g2.fillText(nm+' '+Math.round((ub[i+1]-ub[i])*180/PI)+'°',X2((ub[i]+ub[i+1])/2),T2+16));
 const line=(f,col,w,ymax)=>{g2.strokeStyle=col;g2.lineWidth=w;g2.beginPath();for(let i=0;i<=720;i++){const u=U*i/720,y=T2+H2-H2*Math.min(f(u)/ymax,1.02);i?g2.lineTo(X2(u),y):g2.moveTo(X2(u),y);}g2.stroke();g2.lineWidth=1;};
 line(u=>m.V(u),css('--nil'),2,1.15);line(u=>m.P(u),css('--inv'),2.4,pmax);
 // the window the sensor sees: phases (ψ − 2π, ψ] relative to the cycle start
 const pw=psi;let a=((pw-2*PI)%U+U)%U,b=a+2*PI;g2.strokeStyle=css('--bad');g2.lineWidth=3;[[a,Math.min(b,U)],[0,Math.max(0,b-U)]].forEach(([x0,x1])=>{if(x1>x0){g2.beginPath();g2.moveTo(X2(x0),T2+H2+6);g2.lineTo(X2(x1),T2+H2+6);g2.stroke();}});g2.lineWidth=1;
 g2.fillStyle=css('--mut');g2.textAlign='center';for(let k=0;k<=6;k++)g2.fillText((k*180)+'°',X2(k*PI),T2+H2+20);g2.textAlign='left';g2.fillText('one chamber over its whole cycle (shaft angle from the start of intake) · red bar: the 360° window that the sensor sees',L2+6,T2+H2+36);
 const fire=Math.pow(cr,n)*ri;
 $('info').textContent='MODEL: pressure is an ideal cycle with assumed inputs; the volume is the computed geometry (flat-flank rotor, K = 7).\nshaft '+rpm.toFixed(0)+' rpm → one revolution = '+(Tper*1000).toFixed(2)+' ms; the sensor sees one pulse per revolution = '+(rpm/60).toFixed(1)+' pulses per second; a chamber\'s four strokes take 3 revolutions = '+(3*Tper*1000).toFixed(1)+' ms (one rotor turn)\npeak model pressure '+fire.toFixed(1)+' × intake (end of compression '+Math.pow(cr,n).toFixed(1)+' × intake, then ×'+ri.toFixed(1)+' at TDC); firing every 360° of shaft angle across the three chambers';}
function tick(ts){if(run){if(last!==null){const dt=Math.min(.1,(ts-last)/1000);t0+=dt*spOf();}last=ts;draw();}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
""")

# ------------------------------------------------------------------ 3 the two angles on a gauge
page("canvas2d_two_angles_gauge.html", "Two angles on a gauge: design against measured",
     "The engine's comparison as an inspection: a deviation of 3.8364° against a tolerance of 0.027°.",
     """<div class="card"><div class="row"><label>d* <input type="range" id="d" min="24550" max="24700" value="24600" style="width:320px"></label><span id="dv" class="mono"></span>
<label>tolerance <input type="range" id="tol" min="0" max="100" value="0" style="width:260px"></label><span id="tv" class="mono"></span><button id="b1">tolerance = input rounding</button></div>
<div class="pair"><canvas id="c1" width="460" height="400"></canvas><canvas id="c2" width="460" height="400"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const A=D.angles,c1=$('c1'),c2=$('c2');let tolAuto=true;
$('d').oninput=draw;$('tol').oninput=()=>{tolAuto=false;draw();};$('b1').onclick=()=>{tolAuto=true;draw();};
function draw(){const d=+$('d').value/1e5,th=K.thetaCrank(d),meas=K.tangentDeg(1),unc=(K.thetaCrank(d+5e-4)-K.thetaCrank(d-5e-4))/2,tol=tolAuto?unc:Math.pow(10,-2+(+$('tol').value)/100*3),dev=meas-th;
 $('dv').textContent='d* = '+d.toFixed(5);$('tv').textContent='tolerance ±'+tol.toFixed(3)+'°'+(tolAuto?' (the input rounding)':'');if(tolAuto)$('tol').value=Math.round(100*(Math.log10(Math.max(unc,.01))+2)/3);
 // left: the curve with its tangent at x = 1 and the matching radius
 const g=K.fit(c1,460,400),L=40,T=20,Wd=400,H=340,x1=3,y1=1.05,X=x=>L+Wd*x/x1,Y=y=>T+H-H*y/y1;g.clearRect(0,0,460,400);axes(g,L,T,Wd,H);
 g.strokeStyle=css('--nil');g.lineWidth=2.4;g.beginPath();for(let i=0;i<=200;i++){const x=x1*i/200,y=2/PI*Math.atan(x);i?g.lineTo(X(x),Y(y)):g.moveTo(X(x),Y(y));}g.stroke();g.lineWidth=1;
 const sl=1/PI,y0=2/PI*Math.atan(1);g.strokeStyle=css('--inv');g.lineWidth=2;g.beginPath();g.moveTo(X(.2),Y(y0+sl*(.2-1)));g.lineTo(X(2.0),Y(y0+sl*(2-1)));g.stroke();g.lineWidth=1;
 const xm=K.matchX(d),xu=Math.abs(K.matchX(d-5e-4)-K.matchX(d+5e-4))/2;g.fillStyle=css('--ok');g.globalAlpha=.18;g.fillRect(X(xm-xu),T,X(xm+xu)-X(xm-xu),H);g.globalAlpha=1;g.strokeStyle=css('--ok');g.beginPath();g.moveTo(X(xm),T);g.lineTo(X(xm),T+H);g.stroke();
 g.strokeStyle=css('--mut');g.setLineDash([3,3]);g.beginPath();g.moveTo(X(Math.cbrt(2)),T);g.lineTo(X(Math.cbrt(2)),T+H);g.stroke();g.setLineDash([]);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='left';g.fillText('y = (2/π) arctan x · orange: tangent at x = 1 ('+meas.toFixed(4)+'°)',L+4,T+14);g.fillText('green: x where the tangent equals θ_crank (band: its movement under the rounding of d*) · dashed: cbrt 2',L+4,T+28);
 // right: the gauge
 const g2=K.fit(c2,460,400),cx=230,cy=300,Rg=170,span=6,ang=v=>PI*(1-(v+span)/(2*span));g2.clearRect(0,0,460,400);
 g2.strokeStyle=css('--line');g2.lineWidth=2;g2.beginPath();g2.arc(cx,cy,Rg,PI,2*PI);g2.stroke();g2.lineWidth=1;
 for(let v=-span;v<=span;v+=1){const a=ang(v);g2.strokeStyle=css('--mut');g2.beginPath();g2.moveTo(cx+(Rg-10)*Math.cos(a),cy-(Rg-10)*Math.sin(a));g2.lineTo(cx+Rg*Math.cos(a),cy-Rg*Math.sin(a));g2.stroke();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';g2.fillText(v+'°',cx+(Rg-24)*Math.cos(a),cy-(Rg-24)*Math.sin(a)+4);}
 const a0=ang(-tol),a1=ang(tol);g2.strokeStyle=css('--ok');g2.lineWidth=14;g2.beginPath();g2.arc(cx,cy,Rg-42,-a0,-a1,false);g2.stroke();g2.lineWidth=1;
 const an=ang(Math.max(-span,Math.min(span,dev)));g2.strokeStyle=Math.abs(dev)<=tol?css('--ok'):css('--bad');g2.lineWidth=3;g2.beginPath();g2.moveTo(cx,cy);g2.lineTo(cx+(Rg-20)*Math.cos(an),cy-(Rg-20)*Math.sin(an));g2.stroke();g2.lineWidth=1;g2.fillStyle=css('--fg');g2.beginPath();g2.arc(cx,cy,6,0,7);g2.fill();
 g2.font='14px system-ui';g2.textAlign='center';g2.fillStyle=Math.abs(dev)<=tol?css('--ok'):css('--bad');g2.fillText(Math.abs(dev)<=tol?'ACCEPT':'REJECT',cx,cy+34);g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('deviation = measured − design (degrees); green arc: tolerance band',cx,cy+54);
 $('info').textContent='design θ_crank = arctan d* = '+th.toFixed(4)+'°   measured (galaxy tangent at r_t) = '+meas.toFixed(4)+'°   deviation = '+dev.toFixed(4)+'°\ntolerance ±'+tol.toFixed(4)+'°  (half a unit of the last typed digit of d* moves θ_crank by '+unc.toFixed(4)+'°)   deviation / tolerance = '+(Math.abs(dev)/tol).toFixed(1)+'\nmatching radius x = '+xm.toFixed(5)+' ± '+xu.toFixed(4)+' under that rounding; cbrt 2 = '+Math.cbrt(2).toFixed(5)+' is '+Math.abs(Math.cbrt(2)-xm).toExponential(1)+' away (inside the band: '+(Math.abs(Math.cbrt(2)-xm)<xu)+')';}
draw();
""")

# ------------------------------------------------------------------ 4 SPARC and the assumed M/L
page("canvas2d_sparc_ml.html", "The SPARC fraction follows the assumed mass-to-light ratio",
     "The cited mean 0.249 reproduces; it equals 0.246 at M/L = 0.4905 and moves one for one with the assumption.",
     """<div class="card"><div class="row"><label>disk M/L <input type="range" id="yd" min="10" max="150" value="50" style="width:260px"></label><span id="ydv" class="mono"></span>
<label>bulge M/L <input type="range" id="yb" min="10" max="150" value="50" style="width:200px"></label><span id="ybv" class="mono"></span><label><input type="checkbox" id="tie" checked> bulge = disk</label>
<label>subsample <select id="sub"><option value="1:8">Q = 1, ≥ 8 points (the cited 97)</option><option value="1:4">Q = 1, ≥ 4 points</option><option value="2:4">Q = 2</option><option value="3:4">Q = 3</option><option value="a:4">all 175</option></select></label></div>
<canvas id="c1" width="940" height="330"></canvas><canvas id="c2" width="940" height="300"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const S=D.sparc,c1=$('c1'),c2=$('c2');
if(!S){document.querySelector('.card').innerHTML='<p class="bad">The SPARC rows were not baked into this page (the public SPARC tables were not on the machine when it was built).</p>';}
else{
['yd','yb','tie','sub'].forEach(id=>$(id).oninput=draw);if(Q.get('ml')){$('yd').value=Math.round(+Q.get('ml')*100);}if(Q.get('sub'))$('sub').value=Q.get('sub');
function get(){const yd=+$('yd').value/100,yb=$('tie').checked?yd:+$('yb').value/100,[q,nm]=$('sub').value.split(':');return {yd,yb,q:q==='a'?null:+q,nm:+nm};}
function draw(){const o=get();if($('tie').checked)$('yb').value=$('yd').value;$('ydv').textContent='disk '+o.yd.toFixed(2);$('ybv').textContent='bulge '+o.yb.toFixed(2);
 const f=K.fractions(S.rows,o.q,o.nm,o.yd,o.yb),st=K.stats(f);
 const g=K.fit(c1,940,330),L=50,T=16,Wd=860,H=270,nb=40,x1=1.0,X=x=>L+Wd*Math.min(x,x1)/x1;g.clearRect(0,0,940,330);axes(g,L,T,Wd,H);
 const h=new Array(nb).fill(0);f.forEach(v=>{h[Math.min(nb-1,Math.floor(v/x1*nb))]++;});const hm=Math.max(...h,1);
 h.forEach((c,i)=>{g.fillStyle=css('--nil');g.globalAlpha=.7;g.fillRect(X(i/nb*x1)+1,T+H-H*c/hm,Wd/nb-2,H*c/hm);g.globalAlpha=1;});
 g.fillStyle=css('--ok');g.globalAlpha=.15;g.fillRect(X(st.ci[0]),T,X(st.ci[1])-X(st.ci[0]),H);g.globalAlpha=1;
 g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();g.moveTo(X(st.mean),T);g.lineTo(X(st.mean),T+H);g.stroke();g.lineWidth=1;g.strokeStyle=css('--bad');g.setLineDash([5,4]);g.beginPath();g.moveTo(X(S.d_star),T);g.lineTo(X(S.d_star),T+H);g.stroke();g.setLineDash([]);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let x=0;x<=1;x+=.1)g.fillText(x.toFixed(1),X(x),T+H+14);g.textAlign='left';g.fillText('histogram of v_bar²/v² over the outer three points; orange: the mean; green band: its 95% interval; red dashed: 0.246',L+6,T+14);
 // sweep
 const g2=K.fit(c2,940,300),L2=50,T2=14,W2=860,H2=240,xm=1.5,ym=.7,X2=x=>L2+W2*x/xm,Y2=y=>T2+H2-H2*y/ym;g2.clearRect(0,0,940,300);axes(g2,L2,T2,W2,H2);
 g2.strokeStyle=css('--bad');g2.setLineDash([5,4]);g2.beginPath();g2.moveTo(L2,Y2(S.d_star));g2.lineTo(L2+W2,Y2(S.d_star));g2.stroke();g2.setLineDash([]);
 g2.strokeStyle=css('--inv');g2.lineWidth=2.4;g2.beginPath();for(let i=0;i<=75;i++){const y=.2*(1+i/75*6),m=K.stats(K.fractions(S.rows,o.q,o.nm,y,y)).mean;i?g2.lineTo(X2(y),Y2(m)):g2.moveTo(X2(y),Y2(m));}g2.stroke();g2.lineWidth=1;
 g2.fillStyle=css('--ok');g2.beginPath();g2.arc(X2(o.yd),Y2(st.mean),6,0,7);g2.fill();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';for(let x=0;x<=1.5001;x+=.25)g2.fillText(x.toFixed(2),X2(x),T2+H2+14);g2.textAlign='left';g2.fillText('mean fraction against the assumed M/L (disk = bulge); red dashed: 0.246; the curve crosses it at M/L = '+S.ml_at_d_star.toFixed(4),L2+6,T2+14);
 const cons=[['1/4',.25],['1/φ³',Math.pow((1+Math.sqrt(5))/2,-3)],['d*',S.d_star]].filter(c=>c[1]>=st.ci[0]&&c[1]<=st.ci[1]).map(c=>c[0]);
 $('info').textContent='N = '+st.n+'   mean = '+st.mean.toFixed(5)+'   sd = '+st.sd.toFixed(4)+'   median = '+st.median.toFixed(4)+'   95% interval of the mean = ['+st.ci[0].toFixed(4)+', '+st.ci[1].toFixed(4)+']\nconstants inside the interval: '+(cons.join(', ')||'none')+'   (a failure to reject 0.246 is not specific to 0.246)\nthe mean moves '+S.slope.toFixed(3)+' per unit M/L; it equals 0.246 at M/L = '+S.ml_at_d_star.toFixed(4)+'; Lelli\'s recommended 0.5 (disk) and 0.7 (bulge) would give '+K.stats(K.fractions(S.rows,o.q,o.nm,.5,.7)).mean.toFixed(4);}
draw();}
""")

# ------------------------------------------------------------------ 5 helix and lead
page("canvas2d_helix_lead.html", "A helical gear measured: lead, helix angle, deviation",
     "tan β = π d / L; a probe traces the helix and the deviation from the design is read against a tolerance.",
     """<div class="card"><div class="row"><button id="pl">play</button><label>probe speed <input type="range" id="sp" min="0" max="100" value="40"></label><span id="spv" class="mono"></span><label>pitch diameter d <input type="range" id="dd" min="40" max="200" value="100"></label><span id="ddv" class="mono"></span><label>lead L <input type="range" id="ll" min="200" max="3000" value="1000" style="width:220px"></label><span id="llv" class="mono"></span></div>
<div class="row"><label>lead error <input type="range" id="le" min="-100" max="100" value="12"></label><span id="lev" class="mono"></span><label>runout <input type="range" id="ro" min="0" max="100" value="20"></label><span id="rov" class="mono"></span><label>tolerance ±<input type="range" id="tl" min="1" max="100" value="30"></label><span id="tlv" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="420"></canvas><canvas id="c2" width="460" height="420"></canvas></div><div class="info mono pre" id="info"></div></div>""",
     r"""
const c1=$('c1'),c2=$('c2');let pos=Q.get('play')==='0'?1:0,run=Q.get('play')!=='0',last=null;
['sp','dd','ll','le','ro','tl'].forEach(id=>$(id).oninput=draw);if(Q.get('le'))$('le').value=+Q.get('le')*10;
$('pl').textContent=run?'pause':'play';$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};
const spOf=()=>Math.pow(10,-1.5+(+$('sp').value)/100*2);
function draw(){const d=+$('dd').value,L=+$('ll').value,le=+$('le').value/10,ro=+$('ro').value/100,tl=+$('tl').value/100,beta=K.helixDeg(d,L),Lm=L*(1+le/100),betam=K.helixDeg(d,Lm);
 $('spv').textContent=spOf().toFixed(2)+'×';$('ddv').textContent='d = '+d;$('llv').textContent='L = '+L;$('lev').textContent=(le>=0?'+':'')+le.toFixed(1)+' % of L';$('rov').textContent='runout '+ro.toFixed(2);$('tlv').textContent=tl.toFixed(2)+'° of helix angle';
 // left: the unrolled cylinder
 const g=K.fit(c1,460,420),Lx=40,T=30,Wd=380,H=340,sc=Math.min(Wd/(PI*d),H/(Lm*1.0)*1.0);g.clearRect(0,0,460,420);axes(g,Lx,T,Wd,H);
 const circ=PI*d,sx=Wd/circ,sy=H/Math.max(L,Lm,circ*0.4)*0.8;
 g.strokeStyle=css('--mut');for(let i=1;i<8;i++){g.beginPath();g.moveTo(Lx,T+H*i/8);g.lineTo(Lx+Wd,T+H*i/8);g.stroke();}
 const pt=(x,y)=>[Lx+x*sx,T+H-y*sy];
 g.strokeStyle=css('--nil');g.lineWidth=2.6;g.beginPath();[[0,0],[circ,0],[circ,L],[0,0]].forEach((p,i)=>{const q=pt(...p);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();g.lineWidth=1;
 g.strokeStyle=css('--inv');g.lineWidth=2.2;g.setLineDash([6,4]);g.beginPath();const a=pt(0,0),b=pt(circ,Lm);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.lineWidth=1;
 g.fillStyle=css('--fg');g.font='12px system-ui';g.textAlign='left';g.fillText('unrolled cylinder: base π d = '+circ.toFixed(1)+', height = lead L = '+L+'; helix angle β = '+beta.toFixed(3)+'°',Lx+4,T-8);g.fillStyle=css('--inv');g.fillText('measured helix (lead '+Lm.toFixed(0)+'): β = '+betam.toFixed(3)+'°',Lx+4,T+H+16);
 const pp=pt(circ*pos,L*pos*(1+le/100));g.fillStyle=css('--bad');g.beginPath();g.arc(pp[0],pp[1],6,0,7);g.fill();
 // right: the deviation trace along the face width
 const g2=K.fit(c2,460,420),L2=50,T2=30,W2=390,H2=340,ym=.6;g2.clearRect(0,0,460,420);axes(g2,L2,T2,W2,H2);const Y=v=>T2+H2/2-H2/2*v/ym;
 g2.fillStyle=css('--ok');g2.globalAlpha=.14;g2.fillRect(L2,Y(tl),W2,Y(-tl)-Y(tl));g2.globalAlpha=1;g2.strokeStyle=css('--line');g2.beginPath();g2.moveTo(L2,Y(0));g2.lineTo(L2+W2,Y(0));g2.stroke();
 const dev=x=>(betam-beta)*x+ro*0.06*Math.sin(2*PI*5*x);g2.strokeStyle=css('--inv');g2.lineWidth=2.2;g2.beginPath();const n=Math.round(200*pos);for(let i=0;i<=n;i++){const x=i/200;i?g2.lineTo(L2+W2*x,Y(dev(x))):g2.moveTo(L2+W2*x,Y(dev(x)));}g2.stroke();g2.lineWidth=1;
 let mxv=0;for(let i=0;i<=200;i++)mxv=Math.max(mxv,Math.abs(dev(i/200)));
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='left';g2.fillText('deviation of the measured helix from the design (degrees) along the face width; green band: tolerance',L2+4,T2-8);g2.textAlign='right';g2.fillText('+'+ym+'°',L2-4,Y(ym)+4);g2.fillText('−'+ym+'°',L2-4,Y(-ym)+4);
 const verdict=mxv<=tl;g2.fillStyle=verdict?css('--ok'):css('--bad');g2.font='14px system-ui';g2.textAlign='center';g2.fillText(verdict?'ACCEPT':'REJECT',L2+W2/2,T2+H2-10);
 $('info').textContent='design helix angle β = arctan(π d / L) = '+beta.toFixed(4)+'°   measured β = '+betam.toFixed(4)+'°   mean slope error '+(betam-beta).toFixed(4)+'°   largest deviation along the face '+mxv.toFixed(4)+'°   tolerance ±'+tl.toFixed(2)+'°\n'+(verdict?'inside the tolerance: accepted':'outside the tolerance: rejected')+'   (only the ratio π d / L matters: d = 50, L = 500 is the same angle as d = 100, L = 1000)';}
function tick(ts){if(run){if(last!==null){const dt=Math.min(.1,(ts-last)/1000);pos+=dt*spOf()*.25;if(pos>1)pos=0;}last=ts;draw();}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
""")

cards = [("canvas2d_wankel_rotor.html", "A Wankel rotor: gear ratio, chambers, four strokes", "The rotor turns once for three shaft turns because the ring gear is 3E and the pinion 2E; the three chambers tile the housing. With a speed control and a wrong-ratio slider."),
         ("canvas2d_wankel_scope.html", "A Wankel on the oscilloscope: one pulse per revolution", "The waveform a fixed sensor sees: chamber volume from the geometry, pressure from a labelled ideal-cycle model. A four-stroke cycle at a two-stroke firing rate. Speed and timebase controls."),
         ("canvas2d_two_angles_gauge.html", "Two angles on a gauge: design against measured", "The engine's comparison as an inspection: 3.8364° against a tolerance of 0.027°."),
         ("canvas2d_sparc_ml.html", "The SPARC fraction follows the assumed mass-to-light ratio", "The cited 0.249 reproduces and equals 0.246 at M/L = 0.4905."),
         ("canvas2d_helix_lead.html", "A helical gear measured: lead, helix angle, deviation", "tan β = π d / L; a probe traces the helix and the deviation is read against a tolerance. With a probe-speed control.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Oblique gear gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="og.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>The oblique gear · a Wankel gear, a helix, and one angle against another</h1><div class="sub">ValaQuenta engine <code>oblique_gear</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>The engine compares two angles: arctan d* (13.820°) and the tangent of the galaxy rotation curve at its transition radius (17.657°); they are 3.836° apart, a data point. The mechanical pages are the real-world example: a Wankel gear (a fixed ratio confirmed by moving the mechanism), the waveform a fixed sensor would see (the geometry computed, the pressure a labelled model, never a measurement) and a helical gear measured against its design. The SPARC page re-measures the premise the engine used to cite and shows that it follows the assumed stellar mass-to-light ratio. No Clay problem is decided here.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote", len(cards), "pages and index.html")
