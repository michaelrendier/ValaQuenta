"""The Birch and Swinnerton-Dyer box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
D = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["bsd"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="bsd", title="6 · The Birch and Swinnerton-Dyer conjecture",
    statement=("Let E be an elliptic curve y² = x³ + ax + b over ℚ. Its rational points form a finitely generated group E(ℚ) of some <b>rank r</b>. Its <b>L-function</b> L(E, s) = ∏ₚ (local factor) is built from the numbers Nₚ of points of E modulo each prime p. "
               "<b>The Birch and Swinnerton-Dyer conjecture: L(E, s) vanishes at s = 1 to order exactly r</b>, and the leading coefficient is L<sup>(r)</sup>(1)/r! = Ω · Reg · ∏ cₚ · |Ш| / |E(ℚ)<sub>tors</sub>|². "
               "(Birch, Swinnerton-Dyer, 1965; Wiles, Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/", "Clay Mathematics Institute, Birch and Swinnerton-Dyer conjecture"),
    engine="birch_swinnerton_dyer, ec_ap, ec_an, ec_completed_l, ec_root_number, ec_analytic_rank, ec_regulator, ec_real_period, ec_bsd, ec_np_growth",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the elliptic-curve functions; the retired Blue-Euler-product derivation kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests: classical a_p, root numbers, ranks 0 to 3, the BSD quotient, a specimen"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/bsd/PAPER.md", "ValaQuenta/paper/clay/bsd/PAPER.md", "the BSD paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-017: the retired derivation from a Blue Euler product"),
]
REFS = [
    ("Clay Mathematics Institute, Birch and Swinnerton-Dyer conjecture (statement by A. Wiles).", "https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/"),
    ("matharium, \"Millennium Problems\" slide series (slide 6 of 7: an elliptic curve with rational points and a chord; a social-media post used as the model for the first page; the pages here are computed).", None),
    ("LMFDB, the L-functions and Modular Forms Database: elliptic curves 37.a1, 389.a1 and the neighbouring pages (the Weierstrass equations, ranks and generators of the four curves were found by search and the listing read; the regulators and periods here are computed, not copied).", "https://www.lmfdb.org/EllipticCurve/Q/389/a"),
    ("OEIS A052432, the smallest conductor of an elliptic curve of rank n: 11, 37, 389, 5077, 234446 (found by search).", "https://oeis.org/A052432"),
    ("B. J. Birch, H. P. F. Swinnerton-Dyer (1965), Notes on elliptic curves II, J. reine angew. Math. 218 (the experiment on the growth of ∏ Nₚ/p; cited, not re-read).", None),
    ("A. Wiles (2001), Clay Mathematics Institute problem statement; R. Taylor, A. Wiles (1995); C. Breuil, B. Conrad, F. Diamond, R. Taylor (2001), modularity of elliptic curves over ℚ (cited, not re-read).", None),
    ("B. Gross, D. Zagier (1986), Heegner points and derivatives of L-series; V. Kolyvagin (1990), Euler systems (the rank 0 and 1 cases; cited, not re-read).", None),
    ("J. E. Cremona (1997), Algorithms for Modular Elliptic Curves (the labels 11a3, 37a1, 389a1, 5077a1; cited, not re-read).", None),
]
PAGES = []
f = lambda x, n=3: f"{x:.{n}f}"
C = D
L11, L37, L389, L5077 = C["11a3"], C["37a1"], C["389a1"], C["5077a1"]

# ------------------------------------------------------------- 1 chord
PAGES.append(dict(
    fname="canvas2d_bsd_chord.html", title="The curve, its rational points and the chord",
    sub="An elliptic curve with the rational points found by search; the line through two of them meets the curve in a third, and the sum is that point reflected. The coordinates are exact fractions.",
    about=card("The real points of the chosen curve y² + a₃y = x³ + a₂x² + a₄x + a₆, drawn after completing the square (the vertical axis is y′ = y + a₃/2, so the curve is symmetric about the horizontal axis). Gold dots are rational points found by a search for x = a/b² of small height. Choose two points P and Q: the page draws the line through them (the tangent if P = Q), its third intersection R, and P + Q = the reflection of R.",
               "Read the two panels under the picture: the exact coordinates of P + Q as fractions, and the table of the multiples kP of the chosen first point with the number of digits of their coordinates. The digits grow like k²: the height of kP is k² times the height of P (the canonical height), which is the quantity the regulator of BSD is built from.",
               "That the sum of two rational points is again a rational point (the fractions are exact, in BigInt rational arithmetic, equal to the Python engine's), and that the coordinates grow fast: the table lists the number of digits of x(kP), which grows like k² (the canonical height of kP is k² times that of P).",
               "A proof that the group has the rank you see. The points are the ones a search found below a height bound; a curve of rank 0 can still have rational points (torsion: 11a3 has five), and a point of infinite order cannot be told from a torsion point by looking.",
               f"37a1: P = (0, 0), 2P = (1, 0), 3P = (−1, 0), 4P = (2, −3), 5P = (1/4, −5/8): rank 1, torsion 1. 11a3 has the five torsion points ∞, (0,0), (0,−1), (1,0), (1,−1). 389a1: P = (0,0), Q = (1,0) span a rank-2 lattice of regulator {f(L389['regulator'],5)}."),
    body="""<div class="card"><div class="row"><label>curve <select id="cu"><option value="11a3">11a3 (rank 0)</option><option value="37a1" selected>37a1 (rank 1)</option><option value="389a1">389a1 (rank 2)</option><option value="5077a1">5077a1 (rank 3)</option></select></label>
<label>P <select id="pp"></select></label><label>Q <select id="qq"></select></label><label>zoom <input type="range" id="zm" min="20" max="140" value="60"></label></div>
<canvas id="cv" width="940" height="480"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),B=D.bsd;let cur=null;
function setup(){const l=$('cu').value;cur=B[l];const sel=['pp','qq'];sel.forEach((id,k)=>{const el=$(id);el.innerHTML='';cur.points.forEach((p,i)=>{const o=document.createElement('option');o.value=i;o.textContent='('+p[0]+', '+p[1]+')';el.appendChild(o);});el.value=k===0?0:Math.min(1,cur.points.length-1);});draw();}
$('cu').onchange=setup;['pp','qq','zm'].forEach(id=>$(id).oninput=draw);
function curveY(A,x){const [a1,a2,a3,a4,a6]=A;const A2=a2+a1*a1/4,A4=a4+a1*a3/2,A6=a6+a3*a3/4;return [Math.sqrt(Math.max(0,x*x*x+A2*x*x+A4*x+A6)),x*x*x+A2*x*x+A4*x+A6];}
function draw(){const g=K.fit(cv,940,480),A=cur.ainv,sc=+$('zm').value,cx=300,cy=240,X=x=>cx+sc*x,Y=y=>cy-sc*y*0.8,shift=A[2]/2;g.clearRect(0,0,940,480);
 g.strokeStyle=css('--line');g.lineWidth=1;g.beginPath();g.moveTo(0,Y(0));g.lineTo(940,Y(0));g.moveTo(X(0),0);g.lineTo(X(0),480);g.stroke();
 g.strokeStyle=css('--acc');g.lineWidth=2;for(const sg of [1,-1]){g.beginPath();let on=false;for(let px=0;px<=940;px+=1){const x=(px-cx)/sc,[yy,v]=curveY(A,x);if(v<0){on=false;continue;}const py=Y(sg*yy);if(!on){g.moveTo(px,py);on=true;}else g.lineTo(px,py);}g.stroke();}
 const P=cur.points[+$('pp').value].map(K.rq),Qp=cur.points[+$('qq').value].map(K.rq),S=K.ecAdd(A,P,Qp),pl=(pt,c,r)=>{if(!pt)return;const x=K.rFloat(pt[0]),y=K.rFloat(pt[1])+shift;g.fillStyle=c;g.beginPath();g.arc(X(x),Y(y),r,0,7);g.fill();};
 // all found points
 cur.points.forEach(p=>{const q=p.map(K.rq);pl(q,'#f5c542',3.2);pl(K.ecNeg(A,q),'#f5c542',3.2);});
 const xp=K.rFloat(P[0]),yp=K.rFloat(P[1])+shift,xq=K.rFloat(Qp[0]),yq=K.rFloat(Qp[1])+shift;let m;const same=(P[0].n===Qp[0].n&&P[0].d===Qp[0].d);
 if(S===null&&same&&K.rStr(P[1])!==K.rStr(Qp[1])){g.strokeStyle='#c2600f';g.lineWidth=1.6;g.beginPath();g.moveTo(X(xp),0);g.lineTo(X(xp),480);g.stroke();}
 else{const x2=same?xp:xq,y2=same?yp:yq;const f1=(x,yy)=>3*x*x+2*(A[1]+A[0]*A[0]/4)*x+(A[3]+A[0]*A[2]/2);m=same?f1(xp)/(2*yp):(yq-yp)/(xq-xp);g.strokeStyle='#c2600f';g.lineWidth=1.6;g.beginPath();g.moveTo(0,Y(yp+m*((0-cx)/sc-xp)));g.lineTo(940,Y(yp+m*((940-cx)/sc-xp)));g.stroke();
  const Rn=S?K.ecNeg(A,S):null;if(Rn){pl(Rn,'#b42318',5);}}
 pl(P,'#2b6cb0',6);pl(Qp,'#237a3b',6);if(S)pl(S,'#8a2be2',6);
 g.fillStyle=css('--fg');g.font='12px system-ui';g.fillText('blue P · green Q · red R (third intersection) · violet P + Q = −R · gold: every point found',12,18);
 const rows=[];let T=P,dig=x=>Math.max(x.n<0n?(-x.n).toString().length:x.n.toString().length,x.d.toString().length);for(let k=1;k<=8;k++){rows.push('k='+k+'  digits of x(kP): '+(T?dig(T[0]):0)+'   '+(T?(K.rStr(T[0]).length<44?'x = '+K.rStr(T[0]):'x = '+K.rStr(T[0]).slice(0,40)+'…'):'∞ (torsion)'));T=K.ecAdd(A,T,P);if(!T)break;}
 $('info').textContent='P + Q = '+(S?'('+K.rStr(S[0])+', '+K.rStr(S[1])+')':'∞ (the point at infinity)')+'\nrank found by the L-function: '+cur.rank+'   torsion order '+cur.tors+'   (exact rational arithmetic, BigInt)\nmultiples of P:\n'+rows.join('\n');}
setup();
"""))

# ------------------------------------------------------------- 2 Lfunction
PAGES.append(dict(
    fname="canvas2d_bsd_lfunction.html", title="The L-function near s = 1: the order of vanishing is the rank",
    sub="L(E, s) for the four curves of rank 0, 1, 2, 3, computed in the browser from their traces, with the leading coefficient L⁽ʳ⁾(1)/r! overlaid.",
    about=card("The graph of L(E, s) for s between 0.2 and 1.8 for four elliptic curves, computed from the numbers aₚ (the point counts) through the functional equation Λ(s) = w Λ(2 − s) in the form L(s) = [I(s) + w I(2 − s)] (2π)ˢ / (N^(s/2) Γ(s)), where I(s) = ∫₁^∞ θ(y) yˢ⁻¹ dy and θ(y) = Σ aₙ e^(−2πny/√N). The root number w is found by the page, not given to it: the sign for which the answer does not change when the cut-off 1 is moved to 1.25.",
               "Switch between the full range and a zoom on s = 1, and switch on the dashed curve c (s − 1)ʳ with c the leading coefficient found in Python. The rank-0 curve is nonzero at s = 1, the rank-1 curve crosses zero with a slope, the rank-2 curve touches zero and turns back (a double zero), the rank-3 curve crosses with a cubic flattening.",
               f"That the order of vanishing at s = 1 is 0, 1, 2, 3 for these four curves (the page finds: L(1) = {f(L11['leading'],6)} for 11a3, L′(1) = {f(L37['leading'],6)} for 37a1, L″(1)/2 = {f(L389['leading'],6)} for 389a1, L‴(1)/6 = {f(L5077['leading'],6)} for 5077a1), and that for rank 2 the sign of the curve is the same on both sides of s = 1 (even order) while for ranks 1 and 3 it changes (odd order), as the root numbers {L37['w']}, {L5077['w']} say.",
               "Any statement about the rank of the group of rational points. This is the analytic side only; the number of points of infinite order is found on the chord page and in the BSD page. The series has about 600 terms, enough here (the last term is about 1e-18).",
               f"Root numbers: 11a3 {L11['w']:+d}, 37a1 {L37['w']:+d}, 389a1 {L389['w']:+d}, 5077a1 {L5077['w']:+d}. L(1.3): see the Python values baked in the self-check (all four equal to 1e-6)."),
    body="""<div class="card"><div class="row"><label><input type="checkbox" id="c0" checked> 11a3 rank 0</label><label><input type="checkbox" id="c1" checked> 37a1 rank 1</label><label><input type="checkbox" id="c2" checked> 389a1 rank 2</label><label><input type="checkbox" id="c3" checked> 5077a1 rank 3</label>
<label>view <select id="vw"><option value="full">s = 0.2 … 1.8</option><option value="zoom" selected>zoom: s = 0.7 … 1.3</option></select></label><label><input type="checkbox" id="lead" checked> leading term c (s − 1)ʳ (dashed)</label></div>
<canvas id="cv" width="940" height="460"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),B=D.bsd,labs=['11a3','37a1','389a1','5077a1'],col=['#2b6cb0','#c2600f','#237a3b','#8a2be2'];const GR={};
function grid(l){if(!GR[l])GR[l]=K.thetaGrid(B[l].an,B[l].N,1);return GR[l];}
['c0','c1','c2','c3','vw','lead'].forEach(id=>$(id).oninput=draw);
function draw(){const g=K.fit(cv,940,460),full=$('vw').value==='full',s0=full?0.2:0.7,s1=full?1.8:1.3,L=60,T=16,W=860,H=400;g.clearRect(0,0,940,460);const data=[];let lo=1e9,hi=-1e9;
 labs.forEach((l,i)=>{if(!$('c'+i).checked)return;const pts=[];for(let k=0;k<=160;k++){const s=s0+(s1-s0)*k/160;if(Math.abs(s-1)<1e-9)continue;pts.push([s,K.Lfun(grid(l),B[l].N,B[l].w,s)]);}
  // the value at s = 1 itself from the neighbours is avoided: draw the leading term when asked
  data.push({l,i,pts});pts.forEach(p=>{lo=Math.min(lo,p[1]);hi=Math.max(hi,p[1]);});});
 if(!data.length)return;const yl=Math.min(lo,0)-.05*(hi-Math.min(lo,0)||1),yh=Math.max(hi,0.0001)+.05*(hi||1);const X=s=>L+W*(s-s0)/(s1-s0),Y=v=>T+H-H*(v-yl)/(yh-yl);
 g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.moveTo(X(1),T);g.lineTo(X(1),T+H);g.stroke();
 data.forEach(d=>{g.strokeStyle=col[d.i];g.lineWidth=2.4;g.beginPath();d.pts.forEach((p,k)=>{k?g.lineTo(X(p[0]),Y(p[1])):g.moveTo(X(p[0]),Y(p[1]));});g.stroke();
  if($('lead').checked){const b=B[d.l];g.setLineDash([5,4]);g.lineWidth=1.3;g.beginPath();for(let k=0;k<=80;k++){const s=s0+(s1-s0)*k/80,v=b.leading*Math.pow(s-1,b.rank);k?g.lineTo(X(s),Y(v)):g.moveTo(X(s),Y(v));}g.stroke();g.setLineDash([]);}});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let k=0;k<=6;k++){const s=s0+(s1-s0)*k/6;g.fillText(s.toFixed(2),X(s),T+H+14);}g.textAlign='right';for(let k=0;k<=4;k++){const v=yl+(yh-yl)*k/4;g.fillText(v.toFixed(2),L-6,Y(v)+3);}g.textAlign='left';g.fillText('s (the vertical line is s = 1; solid: L(E, s) from the traces; dashed: leading coefficient × (s − 1)^r)',L+4,T+12);
 $('info').textContent=data.map(d=>d.l.padEnd(8)+'rank '+B[d.l].rank+'  root number '+(B[d.l].w>0?'+1':'−1')+'  leading coefficient L^('+B[d.l].rank+')(1)/'+B[d.l].rank+'! = '+B[d.l].leading.toFixed(8)).join('\n');}
draw();
"""))

# ------------------------------------------------------------- 3 growth
PAGES.append(dict(
    fname="canvas2d_bsd_growth.html", title="The 1965 experiment: the product of Nₚ/p grows like (log x)ʳ",
    sub="The running product of the point counts Nₚ/p over primes up to x, against log log x, for curves of rank 0, 1, 2, 3.",
    about=card("For each prime p of good reduction the curve has Nₚ points modulo p; Nₚ/p is close to 1. The running product ∏ₚ≤ₓ Nₚ/p is plotted (as its logarithm, vertical) against log log x (horizontal), for primes up to 30,000: this is the experiment of Birch and Swinnerton-Dyer. They saw that the product grows like C (log x)ʳ with r the rank, so its logarithm is a straight line of slope r in this plot.",
               "Look at the slopes of the four curves; the fitted slope (primes from 200) is printed. Switch the horizontal axis to log x to see how slowly a power of log x grows. The Hasse page shows the distribution of the individual counts.",
               f"That the growth of the product reflects the rank: the fitted slopes are {f(L11['growth']['slope'],2)} for rank 0, {f(L37['growth']['slope'],2)} for rank 1, {f(L389['growth']['slope'],2)} for rank 2, and {f(L5077['growth']['slope'],2)} for rank 3.",
               "That the slope equals the rank. For rank 3 the fit gives about 3.4, not 3, at this range: the convergence is slow and the constant C depends on the curve; the fit is over primes from 200 to 30,000 and is not the limit. A slope near r is the kind of evidence Birch and Swinnerton-Dyer had in 1965; it is not a proof and not a derivation of the rank.",
               f"Good primes: 3,245 primes up to 30,000 minus the one prime of bad reduction (the conductor) = {L11['growth']['primes']} for each curve. Slopes: {f(L11['growth']['slope'],4)}, {f(L37['growth']['slope'],4)}, {f(L389['growth']['slope'],4)}, {f(L5077['growth']['slope'],4)}."),
    body="""<div class="card"><div class="row"><label>horizontal axis <select id="ax"><option value="ll" selected>log log x</option><option value="l">log x</option></select></label><label><input type="checkbox" id="fit" checked> straight-line fit (primes from 200)</label></div>
<canvas id="cv" width="940" height="460"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),B=D.bsd,labs=['11a3','37a1','389a1','5077a1'],col=['#2b6cb0','#c2600f','#237a3b','#8a2be2'];['ax','fit'].forEach(id=>$(id).oninput=draw);
function draw(){const g=K.fit(cv,940,460),L=60,T=16,W=860,H=400,ll=$('ax').value==='ll',fx=p=>ll?Math.log(Math.log(p)):Math.log(p);g.clearRect(0,0,940,460);let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;labs.forEach(l=>B[l].growth.series.forEach(([p,v])=>{x0=Math.min(x0,fx(p));x1=Math.max(x1,fx(p));y0=Math.min(y0,v);y1=Math.max(y1,v);}));y0=Math.min(y0,0)-.1;y1+=.2;
 const X=x=>L+W*(x-x0)/(x1-x0),Y=v=>T+H-H*(v-y0)/(y1-y0);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.stroke();
 labs.forEach((l,i)=>{g.strokeStyle=col[i];g.lineWidth=2.4;g.beginPath();B[l].growth.series.forEach(([p,v],k)=>{k?g.lineTo(X(fx(p)),Y(v)):g.moveTo(X(fx(p)),Y(v));});g.stroke();
  if($('fit').checked&&ll){const sl=B[l].growth.slope,sr=B[l].growth.series.filter(q=>q[0]>=200),m0=sr.reduce((a,q)=>a+Math.log(Math.log(q[0])),0)/sr.length,my=sr.reduce((a,q)=>a+q[1],0)/sr.length,ic=my-sl*m0;g.setLineDash([5,4]);g.lineWidth=1.2;g.beginPath();[Math.log(Math.log(200)),x1].forEach((x,k)=>{const y=sl*x+ic;k?g.lineTo(X(x),Y(y)):g.moveTo(X(x),Y(y));});g.stroke();g.setLineDash([]);}});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let k=0;k<=6;k++){const x=x0+(x1-x0)*k/6;g.fillText((ll?'log log x = ':'log x = ')+x.toFixed(2),X(x),T+H+14);}g.textAlign='right';for(let k=0;k<=5;k++){const v=y0+(y1-y0)*k/5;g.fillText(v.toFixed(2),L-6,Y(v)+3);}g.textAlign='left';g.fillText('vertical: log of the product of Nₚ/p over good primes up to x · lines: 11a3 (rank 0) blue, 37a1 (1) orange, 389a1 (2) green, 5077a1 (3) violet',L+4,T+12);
 $('info').textContent=labs.map(l=>l.padEnd(8)+'rank '+B[l].rank+'   fitted slope '+B[l].growth.slope.toFixed(3)+'   (good primes: '+B[l].growth.primes+')').join('\n');}
draw();
"""))

# ------------------------------------------------------------- 4 two sides
PAGES.append(dict(
    fname="canvas2d_bsd_sides.html", title="Both sides of the BSD formula",
    sub="For each curve the analytic side L⁽ʳ⁾(1)/r! and the arithmetic side Ω · Reg · ∏cₚ / |tors|², each computed separately, and their quotient: the predicted order of Ш.",
    about=card("Left bar: the leading Taylor coefficient of the L-function at s = 1 (analytic side, from the traces aₚ). Right bar: Ω · Reg · ∏cₚ / |tors|² (arithmetic side): the real period Ω by integration, the regulator Reg from canonical heights of the rational points found, the Tamagawa product ∏cₚ and the torsion order. The numbers are in the table; the bars are drawn on a logarithmic axis.",
               "The quotient of the left bar by the right is |Ш|, the order of the Tate–Shafarevich group that BSD predicts. Try the second block: for 37a1 pick which rational point is taken as the generator. The conjecture's quotient depends on the true generator: a point that is k times the generator makes the regulator k² times larger and the quotient 1/k².",
               f"That for four curves of rank 0, 1, 2, 3 the two sides agree: the quotients are {L11['quotient']:.9f}, {L37['quotient']:.9f}, {L389['quotient']:.7f}, {L5077['quotient']:.6f}, i.e. Ш of order 1, with the analytic rank found from the L-series equal to the number of independent points found.",
               "A proof of the conjecture for any curve. The points were found by search, so Reg is the regulator of the points found, an upper bound for the true regulator: a missed generator of index k would show as a quotient of 1/k² times the true |Ш|, so a quotient of 1 means these points do generate if Ш is trivial, and it does not separate the two. The quotient equals |Ш| only if BSD is true for the curve. The agreement is to 1e-6, limited by the accuracy of the height (nine doublings).",
               f"Real periods: {f(L11['omega'],6)}, {f(L37['omega'],6)}, {f(L389['omega'],6)}, {f(L5077['omega'],6)}. Regulators: 1 (rank 0), {f(L37['regulator'],7)}, {f(L389['regulator'],6)}, {f(L5077['regulator'],6)}. Torsion orders {L11['tors']}, {L37['tors']}, {L389['tors']}, {L5077['tors']}; Tamagawa product 1 for each (the conductor is prime and the reduction there is multiplicative)."),
    body="""<div class="card"><canvas id="cv" width="940" height="330"></canvas><div class="info mono pre" id="tb"></div></div>
<div class="card"><div class="row"><b>37a1: which point is the generator?</b><label>take the point <select id="pt"></select></label></div><div class="info mono pre" id="gi"></div></div>""",
    script=r"""
const cv=$('cv'),B=D.bsd,labs=['11a3','37a1','389a1','5077a1'];
(function(){const g=K.fit(cv,940,330),L=70,T=16,W=860,H=270,vals=[];labs.forEach(l=>{const b=B[l],prodc=Object.values(b.tamagawa).reduce((a,c)=>a*c,1),rhs=b.omega*b.regulator*prodc/(b.tors*b.tors);vals.push([b.leading,rhs]);});
 const lo=Math.log10(Math.min(...vals.flat()))-.3,hi=Math.log10(Math.max(...vals.flat()))+.3,Y=v=>T+H-H*(Math.log10(v)-lo)/(hi-lo);g.clearRect(0,0,940,330);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);const bw=W/labs.length;
 labs.forEach((l,i)=>{const x=L+i*bw;[0,1].forEach(k=>{g.fillStyle=k?'#237a3b':'#2b6cb0';const v=vals[i][k],y=Y(v);g.fillRect(x+bw*.18+k*bw*.32,y,bw*.28,T+H-y);g.fillStyle=css('--fg');g.font='11px system-ui';g.textAlign='center';g.fillText(v.toPrecision(6),x+bw*.32+k*bw*.32,y-4);});g.fillStyle=css('--fg');g.fillText(l+' (rank '+B[l].rank+')   quotient '+B[l].quotient.toFixed(7),x+bw/2,T+H+16);});
 g.textAlign='right';g.fillStyle=css('--mut');for(let e=Math.ceil(lo);e<=hi;e++)g.fillText('1e'+e,L-6,Y(Math.pow(10,e))+3);g.textAlign='left';g.fillText('blue: L^(r)(1)/r! (analytic)   green: Ω · Reg · ∏c / |tors|² (arithmetic)   logarithmic axis',L+6,T+12);
 $('tb').textContent='curve    N      rank  L^(r)(1)/r!  Ω          Reg         ∏c  |tors|  quotient (= |Ш|)\n'+labs.map(l=>{const b=B[l],pc=Object.values(b.tamagawa).reduce((a,c)=>a*c,1);return l.padEnd(9)+String(b.N).padEnd(7)+String(b.rank).padEnd(6)+b.leading.toFixed(7).padEnd(13)+b.omega.toFixed(7).padEnd(11)+b.regulator.toFixed(7).padEnd(12)+String(pc).padEnd(4)+String(b.tors).padEnd(8)+b.quotient.toFixed(8);}).join('\n');})();
const H37=B['37a1'].heights;H37.forEach((h,i)=>{const o=document.createElement('option');o.value=i;o.textContent='('+h.pt[0]+', '+h.pt[1]+')';$('pt').appendChild(o);});
function gi(){const h=H37[+$('pt').value],b=B['37a1'],k2=h.h/H37[0].h,q=b.leading*b.tors*b.tors/(b.omega*h.h);$('gi').textContent='canonical height of this point: '+h.h.toFixed(8)+'  = '+k2.toFixed(3)+' × the height of (0, 0)  → the point is '+Math.round(Math.sqrt(k2))+' × a generator\nregulator taken: '+h.h.toFixed(8)+'   quotient L′(1) |tors|² / (Ω Reg ∏c) = '+q.toFixed(6)+'  = 1/'+Math.round(Math.sqrt(k2))+'² = '+(1/k2).toFixed(6)+'\nthe quotient 1 is obtained only with the true generator: the number is computed, not inserted.';}
$('pt').oninput=gi;gi();
"""))

# ------------------------------------------------------------- 5 hasse landscape
PAGES.append(dict(
    fname="canvas2d_bsd_hasse.html", title="The Hasse landscape and Sato–Tate",
    sub="Over every curve y² = x³ + ax + b modulo a prime p: the trace aₚ as a height field over (a, b), and the distribution of aₚ/(2√p) for one curve over many primes.",
    about=card("Top: a colour map over (a, b) in 𝔽ₚ² of the trace aₚ = p + 1 − Nₚ of y² = x³ + ax + b modulo p (grey where 4a³ + 27b² ≡ 0, the singular curves). Middle: the same numbers as ridge lines, one line for each a, across b. Bottom: for the curve you choose, the histogram of aₚ/(2√p) over all good primes up to 30,000, against the Sato–Tate semicircle.",
               "Choose p from the slider (primes up to 199). Every value lies between −2√p and 2√p (Hasse's bound), and the ridge lines show the full range of values the curves of that prime take. Click the map to read a, b and the trace.",
               "Hasse's bound |aₚ| ≤ 2√p (the colour scale is symmetric about 0 and the extremes reach nearly ±2√p), and the Sato–Tate distribution: the normalised traces of a curve without complex multiplication are distributed over [−1, 1] with density (2/π)√(1 − t²), which the histogram of the chosen curve follows (the bars against the curve).",
               "Anything about rank or L-values. The local counts are the ingredients of L(E, s) but the landscape of one prime says nothing of the global group. The histogram is of 3,244 primes, so each bin (about 160 primes) has a sampling noise of about 8 % of its height.",
               f"Primes counted: {L37['growth']['primes']} per curve; bins of width 0.1 on [−1, 1]; 37a1 counts in the first five bins: {L37['growth']['sato_tate'][:5]}."),
    body="""<div class="card"><div class="row"><label>prime p <input type="range" id="pr" min="0" max="40" value="14"></label><span id="prv" class="mono"></span><label>curve for the histogram <select id="cu"><option value="11a3">11a3</option><option value="37a1" selected>37a1</option><option value="389a1">389a1</option><option value="5077a1">5077a1</option></select></label></div>
<canvas id="cv" width="940" height="300"></canvas><canvas id="rg" width="940" height="240"></canvas><canvas id="st" width="940" height="260"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),rg=$('rg'),st=$('st'),B=D.bsd,PR=K.primesUpto(199).filter(p=>p>=5);$('pr').max=PR.length-1;let GRID=null,pcur=0;
['pr','cu'].forEach(id=>$(id).oninput=()=>{id==='pr'?build():hist();});
function build(){const p=PR[+$('pr').value];pcur=p;$('prv').textContent='p = '+p;const A=[];let lo=1e9,hi=-1e9;for(let b=0;b<p;b++){const row=[];for(let a=0;a<p;a++){const sing=((4*a*a*a+27*b*b)%p+p)%p===0;const v=sing?null:p+1-K.ecCount([0,0,0,a,b],p);row.push(v);if(v!==null){lo=Math.min(lo,v);hi=Math.max(hi,v);}}A.push(row);}GRID={A,p,lo,hi};draw();hist();}
function colour(v,m){if(v===null)return '#888';const t=Math.max(-1,Math.min(1,v/m));return t<0?'hsl(215,75%,'+(92-50*(-t))+'%)':'hsl(20,85%,'+(92-50*t)+'%)';}
function draw(){const {A,p,lo,hi}=GRID,m=2*Math.sqrt(p),g=K.fit(cv,940,300),cw=940/p,ch=300/p;g.clearRect(0,0,940,300);for(let b=0;b<p;b++)for(let a=0;a<p;a++){g.fillStyle=colour(A[b][a],m);g.fillRect(a*cw,300-(b+1)*ch,cw+.6,ch+.6);}g.fillStyle=css('--fg');g.font='11px system-ui';g.fillText('a (left to right) and b (bottom to top) in 0 … '+(p-1)+'; colour: aₚ from −2√p = '+(-m).toFixed(2)+' (blue) to +'+m.toFixed(2)+' (orange); grey: singular',6,12);
 const r=K.fit(rg,940,240);r.clearRect(0,0,940,240);const sc=110/m;for(let b=p-1;b>=0;b--){const base=40+(p-1-b)*(190/p);r.beginPath();for(let a=0;a<p;a++){const v=A[b][a]===null?0:A[b][a],y=base-v*sc*.35;a?r.lineTo(a*940/(p-1),y):r.moveTo(0,y);}r.lineTo(940,240);r.lineTo(0,240);r.closePath();r.fillStyle=css('--card');r.fill();r.strokeStyle=css('--acc');r.lineWidth=.8;r.beginPath();for(let a=0;a<p;a++){const v=A[b][a]===null?0:A[b][a],y=base-v*sc*.35;a?r.lineTo(a*940/(p-1),y):r.moveTo(0,y);}r.stroke();}
 r.fillStyle=css('--mut');r.font='11px system-ui';r.fillText('ridge lines: one line per b (back = large b), height = aₚ along a; observed extremes '+lo+' and '+hi+'  (Hasse: ±'+m.toFixed(2)+')',6,12);
 $('info').textContent='p = '+p+'   curves y² = x³ + ax + b: '+(p*p)+'   observed range of aₚ: '+lo+' … '+hi+'   Hasse bound 2√p = '+m.toFixed(3)+(Math.max(Math.abs(lo),Math.abs(hi))<=m?'   all inside':'   OUTSIDE');}
function hist(){const l=$('cu').value,H=B[l].growth.sato_tate,tot=H.reduce((a,b)=>a+b,0),g=K.fit(st,940,260),Lm=60,T=16,W=860,Hh=200,bw=W/20,mx=Math.max(...H.map(h=>h/tot/0.1),2/PI*1.05);g.clearRect(0,0,940,260);g.strokeStyle=css('--line');g.strokeRect(Lm,T,W,Hh);
 H.forEach((h,i)=>{const d=h/tot/0.1,y=T+Hh-Hh*d/mx;g.fillStyle='#2b6cb0';g.globalAlpha=.7;g.fillRect(Lm+i*bw+2,y,bw-4,T+Hh-y);g.globalAlpha=1;});g.strokeStyle='#c2600f';g.lineWidth=2.4;g.beginPath();for(let k=0;k<=200;k++){const t=-1+2*k/200,d=2/PI*Math.sqrt(Math.max(0,1-t*t)),x=Lm+W*(t+1)/2,y=T+Hh-Hh*d/mx;k?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let k=0;k<=4;k++){const t=-1+k/2;g.fillText(t.toFixed(1),Lm+W*(t+1)/2,T+Hh+14);}g.textAlign='left';g.fillText('aₚ / (2√p) for '+l+' over '+tot+' primes (bars) against the Sato–Tate density (2/π)√(1 − t²) (orange)',Lm+4,T+12);}
cv.onclick=e=>{if(!GRID)return;const r=cv.getBoundingClientRect(),a=Math.floor((e.clientX-r.left)/r.width*GRID.p),b=GRID.p-1-Math.floor((e.clientY-r.top)/r.height*GRID.p);if(a<0||b<0||a>=GRID.p||b>=GRID.p)return;const v=GRID.A[b][a];$('info').textContent='y² = x³ + '+a+'x + '+b+'  mod '+GRID.p+':  '+(v===null?'singular':'N = '+(GRID.p+1-v)+', aₚ = '+v+'  (|aₚ| ≤ '+(2*Math.sqrt(GRID.p)).toFixed(3)+')');};
build();
"""))
