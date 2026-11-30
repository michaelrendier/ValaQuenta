"""The Poincare box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
D = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["poincare"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="poincare", title="7 · The Poincaré conjecture (solved)",
    statement=("A closed (compact, boundary-free) 3-manifold is <b>simply connected</b> when every loop in it can be shrunk to a point, that is, when its fundamental group is trivial. The 3-sphere is simply connected. "
               "<b>The Poincaré conjecture: every closed simply-connected 3-manifold is homeomorphic to the 3-sphere.</b> (Poincaré, 1904; Milnor, Clay Mathematics Institute.) "
               "It is the one Millennium problem that has been solved: Perelman proved it in 2002–2003 with Hamilton's Ricci flow with surgery, and declined the prize in 2010. The engine does not recompute the proof; it computes the objects around it."),
    stmt_url=("https://www.claymath.org/millennium/poincare-conjecture/", "Clay Mathematics Institute, Poincaré conjecture"),
    engine="poincare_conjecture, pc_todd_coxeter, pc_smith_invariants, pc_abelianization, pc_round_sphere, pc_ricci_flow",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the Poincaré functions; the retired Σ_RB coupling-flow derivation kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests: group orders, homology, the Ricci flow"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/poincare/PAPER.md", "ValaQuenta/paper/clay/poincare/PAPER.md", "the Poincaré paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-018: the retired derivation from the coupling flow"),
]
REFS = [
    ("Clay Mathematics Institute, Poincaré conjecture (statement by J. Milnor).", "https://www.claymath.org/millennium/poincare-conjecture/"),
    ("matharium, \"Millennium Problems\" slide series (slide 7 of 7: a sphere with loops that shrink; a social-media post used as the model for the first page; the pages here are computed).", None),
    ("G. Perelman (2002, 2003), The entropy formula for the Ricci flow and its geometric applications; Ricci flow with surgery on three-manifolds; Finite extinction time for the solutions to the Ricci flow on certain three-manifolds (arXiv math.DG/0211159, 0303109, 0307245; cited, not re-read).", None),
    ("R. Hamilton (1982), Three-manifolds with positive Ricci curvature, J. Differential Geom. 17 (cited, not re-read).", None),
    ("S. Angenent, D. Knopf (2004), An example of neckpinching in Ricci flow on S^(n+1), Math. Res. Lett. 11 (the equations of the rotationally symmetric flow and the neckpinch; cited, not re-read).", None),
    ("J. Milnor (2003), Towards the Poincaré conjecture and the classification of 3-manifolds, Notices AMS 50 (cited, not re-read).", None),
    ("J. A. Todd, H. S. M. Coxeter (1936), A practical method for enumerating cosets of a finite abstract group, Proc. Edinburgh Math. Soc. 5 (cited, not re-read).", None),
    ("H. Poincaré (1904), Cinquième complément à l'analysis situs (the homology sphere and the question; cited, not re-read).", None),
]
PAGES = []
G = D["groups"]
NK = D["neck"]
SF = D["surfaces"]

# ------------------------------------------------------------- 1 loops
PAGES.append(dict(
    fname="canvas2d_poincare_loops.html", title="Loops on a sphere and on a torus",
    sub="A loop on the sphere shrinks to a point; a loop that winds round a torus cannot. The fundamental group and the homology of five surfaces, computed.",
    about=card("Left: a sphere with a loop at colatitude θ; the slider moves it towards the pole, shrinking its length 2π sin θ to zero. Right: a torus with a loop that winds a times the long way and b times the short way; the loop cannot be shrunk, and the shortest loop in its class on the flat torus has length √(a² + b²τ²) (here shown for the aspect τ chosen).",
               "Move the loop on the sphere and watch its length. On the torus change (a, b): the class is a nonzero element of ℤ², and no sliding makes it smaller than its shortest representative. The table lists, for five surfaces, the fundamental group from a presentation: its order when finite (found by Todd–Coxeter coset enumeration), and its abelianisation H₁ (Smith normal form, recomputed in your browser).",
               "That the sphere's group is trivial (every loop shrinks), the projective plane's has order 2, and the torus, the Klein bottle and the genus-2 surface have infinite groups (the enumeration does not close) with H₁ = ℤ², ℤ ⊕ ℤ/2, ℤ⁴. Simple connectivity is what the conjecture asks of a 3-manifold; for surfaces it already picks out the sphere.",
               "Anything about 3-manifolds: surfaces have dimension 2, where the classification is a century old. The drawing is a picture of loops; the computed statements are the group orders and abelianisations in the table.",
               f"sphere: order {SF[0]['order']}, H₁ trivial; projective plane: order {SF[1]['order']}, H₁ = {SF[1]['h1']}; torus: H₁ = {SF[2]['h1']}; Klein bottle: H₁ = {SF[3]['h1']}; genus 2: H₁ = {SF[4]['h1']} (0 means a copy of ℤ)."),
    body="""<div class="card"><div class="row"><label>loop on the sphere: colatitude <input type="range" id="th" min="2" max="88" value="60"></label><span id="thv" class="mono"></span><label>torus loop a <input type="range" id="ca" min="-3" max="3" value="1"></label><label>b <input type="range" id="cb" min="-3" max="3" value="1"></label><label>aspect τ <input type="range" id="ta" min="40" max="250" value="100"></label><label>turn <input type="range" id="rt" min="0" max="628" value="50"></label></div>
<canvas id="cv" width="940" height="400"></canvas><div class="info mono pre" id="info"></div><div class="info mono pre" id="tb"></div></div>""",
    script=r"""
const cv=$('cv'),SU=D.poincare.surfaces;['th','ca','cb','ta','rt'].forEach(id=>$(id).oninput=draw);
function proj(x,y,z,cx,cy,rt,tl){const c=Math.cos(rt),s=Math.sin(rt),x1=x*c-y*s,y1=x*s+y*c,y2=y1*Math.cos(tl)-z*Math.sin(tl);return[cx+x1,cy+y2*.92];}
function draw(){const g=K.fit(cv,940,400);g.clearRect(0,0,940,400);const th=+$('th').value*PI/180,a=+$('ca').value,b=+$('cb').value,tau=+$('ta').value/100,rt=+$('rt').value/100;$('thv').textContent=(+$('th').value)+'°';
 const R=130,sx=220,sy=200;g.lineWidth=.6;g.strokeStyle=css('--line');for(let i=0;i<18;i++){const ph=2*PI*i/18;g.beginPath();for(let j=0;j<=60;j++){const t=PI*j/60;const p=proj(R*Math.sin(t)*Math.cos(ph),R*Math.sin(t)*Math.sin(ph),R*Math.cos(t),sx,sy,rt,.7);j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 for(let j=1;j<12;j++){const t=PI*j/12;g.beginPath();for(let i=0;i<=80;i++){const ph=2*PI*i/80,p=proj(R*Math.sin(t)*Math.cos(ph),R*Math.sin(t)*Math.sin(ph),R*Math.cos(t),sx,sy,rt,.7);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 g.strokeStyle='#f5c542';g.lineWidth=2.8;g.beginPath();for(let i=0;i<=100;i++){const ph=2*PI*i/100,p=proj(R*Math.sin(th)*Math.cos(ph),R*Math.sin(th)*Math.sin(ph),R*Math.cos(th),sx,sy,rt,.7);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();
 const pole=proj(0,0,R,sx,sy,rt,.7);g.fillStyle='#b42318';g.beginPath();g.arc(pole[0],pole[1],4,0,7);g.fill();
 const Rt=105,r=42,cx=680,cy=200,P=(u,v)=>proj((Rt+r*Math.cos(v))*Math.cos(u),(Rt+r*Math.cos(v))*Math.sin(u),r*Math.sin(v),cx,cy,rt,.95);g.strokeStyle=css('--line');g.lineWidth=.6;for(let i=0;i<40;i++){g.beginPath();for(let j=0;j<=40;j++){const p=P(2*PI*i/40,2*PI*j/40);j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 for(let j=0;j<20;j++){g.beginPath();for(let i=0;i<=80;i++){const p=P(2*PI*i/80,2*PI*j/20);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 g.strokeStyle='#f5c542';g.lineWidth=2.8;g.beginPath();for(let i=0;i<=600;i++){const t=2*PI*i/600,p=P(a*t,b*t);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('S²: the gold loop slides to the red pole',60,24);g.fillText('torus: the loop in class ('+a+', '+b+')',560,24);
 const Ls=2*PI*Math.sin(th),Lt=Math.sqrt(a*a+b*b*tau*tau);
 $('info').textContent='sphere: loop at colatitude '+(+$('th').value)+'°, length 2π sin θ = '+Ls.toFixed(4)+' (unit sphere) → 0 as θ → 0: the loop contracts, π₁(S²) is trivial\ntorus: class ('+a+', '+b+')'+((a||b)?': shortest loop in the class has length √(a² + b²τ²) = '+Lt.toFixed(4)+' (flat torus with sides 1 and τ = '+tau.toFixed(2)+'), never 0: the class is a nonzero element of π₁ = ℤ²':': the trivial class: it shrinks');
 $('tb').textContent='surface              presentation           order        H₁ (recomputed here)\n'+SU.map(s=>{const h=K.h1(s.ngens,s.relators);return s.name.padEnd(21)+s.relators.map(r=>r.map(x=>(x>0?'abcd'[x-1]:'ABCD'[-x-1])).join('')).join(', ').padEnd(23)+String(s.order===null?'infinite':s.order).padEnd(13)+(h.length?h.map(x=>x===0?'ℤ':'ℤ/'+x).join(' ⊕ '):'0');}).join('\n');}
draw();
"""))

# ------------------------------------------------------------- 2 neck
PAGES.append(dict(
    fname="canvas2d_poincare_neck.html", title="The Ricci flow of a neck: profile curves and the neckpinch",
    sub="Hamilton's Ricci flow on a rotationally symmetric metric: a bulb and a thin neck evolve, and the neck pinches in finite time. The rate is checked against the shrinking cylinder.",
    about=card("The metric g = ψ² dx² + φ² g(S²) is a surface of revolution (in the third dimension, a sphere S² of radius φ at each point x). The page shows the profile curve, the radius φ against the arclength s = ∫ψ dx, as the Ricci flow ∂g/∂t = −2 Ric evolves it: a bulb of radius 1.1 joined by a neck of radius 0.2 on a circle (the manifold S² × S¹). The flow is solved in your browser by finite differences and Runge–Kutta and agrees with the Python engine step for step.",
               "Move the time slider or press play. The neck thins faster than the bulb: where φ is smallest the cross-section S² shrinks, and the scalar curvature there grows without bound. The second panel plots φ² of the neck against time with the straight line of the exact shrinking cylinder, φ² = r² − 2t (slope −2), and the third the maximum scalar curvature.",
               f"That the neck pinches: φ falls from 0.2 to {NK['phi_min'][-1]:.3f} by t = {NK['t_final']:.4f} and the maximal scalar curvature rises from {NK['R_max'][0]:.1f} to {NK['R_max'][-1]:.0f}; that the late rate dφ²/dt tends to the cylinder value −2; and that Hamilton's identity dV/dt = −∫R dV holds to {NK['identity_error']:.1e} (relative, volume and curvature integral computed independently). This is the singularity that Perelman's surgery cuts out.",
               "The proof of the conjecture, which needs the Ricci flow with surgery on every closed 3-manifold and the entropy monotonicity: none of that is computed here. The flow runs on S² × S¹, not S³, because a first discretisation with ghost cells at the poles of S³ was unstable there (recorded in the engine); S² × S¹ is not simply connected and the neck pinch is the same local equation. The curve is stopped at φ = 0.03.",
               f"Final step: t = {NK['t_final']:.5f}, φ_min = {NK['phi_min'][-1]:.4f}, R_max = {NK['R_max'][-1]:.1f}; volume {NK['volume'][0]:.4f} → {NK['volume'][-1]:.4f}. The round 3-sphere of radius 1 has singular time 0.25, volume 2π²."),
    body="""<div class="card"><div class="row"><label>time <input type="range" id="tt" min="0" max="%d" value="0"></label><span id="ttv" class="mono"></span><button id="pl">play</button></div>
<canvas id="cv" width="940" height="260"></canvas><canvas id="c2" width="940" height="230"></canvas><div class="info mono pre" id="info"></div></div>""" % (len(NK["times"]) - 1),
    script=r"""
const cv=$('cv'),c2=$('c2'),N=D.poincare.neck;$('tt').max=N.times.length-1;let tmr=null;$('tt').oninput=draw;$('pl').onclick=()=>{if(tmr){clearInterval(tmr);tmr=null;$('pl').textContent='play';return;}$('pl').textContent='pause';if(+$('tt').value>=N.times.length-1)$('tt').value=0;tmr=setInterval(()=>{const v=+$('tt').value+1;if(v>=N.times.length){clearInterval(tmr);tmr=null;$('pl').textContent='play';return;}$('tt').value=v;draw();},120);};
function draw(){const k=+$('tt').value,[phi,psi]=N.snapshots[k],h=2*PI/N.N;$('ttv').textContent='t = '+N.times[k].toFixed(5);const g=K.fit(cv,940,260);g.clearRect(0,0,940,260);
 const s=[0];for(let i=1;i<phi.length;i++)s.push(s[i-1]+0.5*(psi[i]+psi[i-1])*h);const L=s[s.length-1]+psi[psi.length-1]*h,X=v=>40+860*v/(2*PI*1.0),cyy=130,sc=95;
 const smax=Math.max(...N.snapshots.map(q=>q[1].reduce((a,b)=>a+b,0)*h)),X2=v=>40+860*v/smax;
 g.fillStyle=css('--acc');g.globalAlpha=.18;g.beginPath();phi.forEach((p,i)=>{const x=X2(s[i]),y=cyy-sc*p;i?g.lineTo(x,y):g.moveTo(x,y);});for(let i=phi.length-1;i>=0;i--)g.lineTo(X2(s[i]),cyy+sc*phi[i]);g.closePath();g.fill();g.globalAlpha=1;
 g.strokeStyle=css('--acc');g.lineWidth=2.2;[1,-1].forEach(sg=>{g.beginPath();phi.forEach((p,i)=>{const x=X2(s[i]),y=cyy-sg*sc*p;i?g.lineTo(x,y):g.moveTo(x,y);});g.stroke();});
 g.strokeStyle=css('--line');g.lineWidth=.7;for(let i=0;i<phi.length;i+=6){const x=X2(s[i]),r=sc*phi[i];g.beginPath();g.ellipse(x,cyy,Math.max(1,r*0.14),r,0,0,2*PI);g.stroke();}
 const im=phi.indexOf(Math.min(...phi));g.fillStyle='#b42318';g.beginPath();g.arc(X2(s[im]),cyy-sc*phi[im],4,0,7);g.fill();g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('profile curve: radius φ of the S² against arclength s (the surface of revolution is the shaded band; red: the thinnest point of the neck); the circle S¹ closes up left to right',12,16);
 const h2=K.fit(c2,940,230);h2.clearRect(0,0,940,230);const L2=60,T=14,W=420,H=180;h2.strokeStyle=css('--line');h2.strokeRect(L2,T,W,H);const tm=N.times,pm=N.phi_min.map(v=>v*v),ty=Math.max(...tm),Xt=t=>L2+W*t/ty,Yp=v=>T+H-H*v/0.045;
 h2.strokeStyle='#c2600f';h2.lineWidth=2.4;h2.beginPath();tm.forEach((t,i)=>{i?h2.lineTo(Xt(t),Yp(pm[i])):h2.moveTo(Xt(t),Yp(pm[i]));});h2.stroke();h2.setLineDash([5,4]);h2.strokeStyle=css('--mut');h2.lineWidth=1.3;h2.beginPath();h2.moveTo(Xt(0),Yp(pm[0]));h2.lineTo(Xt(ty),Yp(pm[0]-2*ty));h2.stroke();h2.setLineDash([]);h2.fillStyle='#b42318';h2.beginPath();h2.arc(Xt(tm[k]),Yp(pm[k]),4,0,7);h2.fill();
 h2.fillStyle=css('--mut');h2.font='11px system-ui';h2.fillText('φ_min² against t (orange) and the cylinder line φ² = φ₀² − 2t (dashed)',L2+4,T+12);h2.fillText('0',L2-12,T+H);h2.fillText('0.045',L2-38,T+10);
 const R0=Math.min(...N.R_max),R1=Math.max(...N.R_max),L3=520,W3=380,Xr=t=>L3+W3*t/ty,Yr=v=>T+H-H*(Math.log10(v)-Math.log10(R0))/(Math.log10(R1)-Math.log10(R0));h2.strokeStyle=css('--line');h2.strokeRect(L3,T,W3,H);h2.strokeStyle='#8a2be2';h2.lineWidth=2.4;h2.beginPath();tm.forEach((t,i)=>{i?h2.lineTo(Xr(t),Yr(N.R_max[i])):h2.moveTo(Xr(t),Yr(N.R_max[i]));});h2.stroke();h2.fillStyle='#b42318';h2.beginPath();h2.arc(Xr(tm[k]),Yr(N.R_max[k]),4,0,7);h2.fill();h2.fillStyle=css('--mut');h2.fillText('maximum scalar curvature R (log scale): '+R0.toFixed(1)+' → '+R1.toFixed(0),L3+4,T+12);
 const kk=Math.max(1,k),sl=(pm[kk]-pm[kk-1])/(tm[kk]-tm[kk-1]);$('info').textContent='t = '+tm[k].toFixed(5)+'   φ_min = '+N.phi_min[k].toFixed(4)+'   φ_min² = '+pm[k].toFixed(5)+'   R_max = '+N.R_max[k].toFixed(2)+'   volume = '+N.volume[k].toFixed(4)+'\ndφ²/dt over the last frame = '+sl.toFixed(3)+'   (cylinder: −2)   round S³ of radius 1: φ shrinks to a point at T = 1/4 with V = 2π²';}
draw();
"""))

# ------------------------------------------------------------- 3 landscape
PAGES.append(dict(
    fname="canvas2d_poincare_landscape.html", title="The curvature landscape of the Ricci flow",
    sub="Scalar curvature R(x, t) over the circle direction and time: a ridge that grows at the neck until the singularity.",
    about=card("The scalar curvature of the evolving metric (recomputed in your browser from the saved profile at every frame): left to right along the circle, bottom to top in time (colour map), and the same numbers as a ridge-line landscape with one line per time. Hot colour, tall ridge: large curvature.",
               "Look for the ridge at the neck: the curvature there grows from the start and shoots up at the end, while the bulb stays almost flat. Click the map to read x, t and R.",
               f"That the singularity forms at the neck and nowhere else: the maximal curvature rises by a factor {NK['R_max'][-1]/NK['R_max'][0]:.1f} while the volume changes by {100*(NK['volume'][-1]/NK['volume'][0]-1):.1f} %.",
               "Anything about what happens after the pinch: the run stops at φ = 0.03; Perelman's surgery (cutting the neck and capping it) is not computed.",
               f"Frames: {len(NK['times'])}; R_max from {NK['R_max'][0]:.2f} to {NK['R_max'][-1]:.1f}; grid 128 points."),
    body="""<div class="card"><canvas id="cv" width="940" height="300"></canvas><canvas id="cl" width="940" height="330"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),cl=$('cl'),N=D.poincare.neck,NX=N.N,h=2*PI/NX;const RR=N.snapshots.map(([phi,psi])=>K.rfCurv(phi,psi,h,2)),NT=RR.length,lo=Math.log10(Math.min(...RR.flat())),hi=Math.log10(Math.max(...RR.flat()));
function col(v){const t=(Math.log10(Math.max(v,1e-9))-lo)/(hi-lo);return 'hsl('+(250-250*t)+',80%,'+(25+35*t)+'%)';}
(function(){const g=K.fit(cv,940,300);g.clearRect(0,0,940,300);const cw=940/NX,ch=300/NT;for(let k=0;k<NT;k++)for(let i=0;i<NX;i++){g.fillStyle=col(RR[k][i]);g.fillRect(i*cw,300-(k+1)*ch,cw+.6,ch+.6);}g.fillStyle='#fff';g.font='11px system-ui';g.fillText('x along the circle (left to right, 0 … 2π) · time upward (0 … '+N.t_final.toFixed(4)+') · colour: log R from '+Math.pow(10,lo).toFixed(1)+' (violet) to '+Math.pow(10,hi).toFixed(0)+' (red)',8,14);
 const h2=K.fit(cl,940,330);h2.clearRect(0,0,940,330);const sc=190/(hi-lo);for(let k=NT-1;k>=0;k--){const base=40+(NT-1-k)*(250/NT);h2.beginPath();for(let i=0;i<NX;i++){const y=base-(Math.log10(RR[k][i])-lo)*sc*.5;i?h2.lineTo(i*940/(NX-1),y):h2.moveTo(0,y);}h2.lineTo(940,330);h2.lineTo(0,330);h2.closePath();h2.fillStyle=css('--card');h2.fill();h2.strokeStyle=css('--acc');h2.lineWidth=.9;h2.beginPath();for(let i=0;i<NX;i++){const y=base-(Math.log10(RR[k][i])-lo)*sc*.5;i?h2.lineTo(i*940/(NX-1),y):h2.moveTo(0,y);}h2.stroke();}
 h2.fillStyle=css('--mut');h2.font='11px system-ui';h2.fillText('ridge lines: one line per time (back = the last frame, front = t = 0); height = log R',8,14);})();
cv.onclick=e=>{const r=cv.getBoundingClientRect(),i=Math.floor((e.clientX-r.left)/r.width*NX),k=NT-1-Math.floor((e.clientY-r.top)/r.height*NT);if(i<0||i>=NX||k<0||k>=NT)return;$('info').textContent='x = '+(i*h).toFixed(3)+'   t = '+N.times[k].toFixed(5)+'   R = '+RR[k][i].toFixed(3)+'   φ = '+N.snapshots[k][0][i].toFixed(4);};
"""))

# ------------------------------------------------------------- 4 cayley
PAGES.append(dict(
    fname="canvas2d_poincare_cayley.html", title="The Cayley graph of the fundamental group",
    sub="The fundamental group of a spherical 3-manifold S³/G drawn as its Cayley graph, with the coset table from Todd–Coxeter: 120 vertices for the Poincaré homology sphere.",
    about=card("Each vertex is an element of the group (a coset of the trivial subgroup); a blue arrow is multiplication by the first generator a and an orange arrow by the second generator b. Vertices are placed on rings by word length (the least number of generator steps from the identity, at the centre). Pick one of seven groups: the trivial group (the 3-sphere), two cyclic groups (lens spaces), and the binary groups of the quaternion Q8, tetrahedron, octahedron and icosahedron (the spherical space forms S³/G).",
               "Choose a group and read the vertex count, the number of vertices on each ring (the growth) and the check lines. Click a vertex to read a shortest word for it. The binary icosahedral group, of order 120, is the fundamental group of the Poincaré homology sphere: a closed 3-manifold with the homology of the 3-sphere (H₁ = 0) that is not simply connected.",
               f"The orders are those the Todd–Coxeter enumeration found ({', '.join(str(g['order']) for g in G)}), the table is a permutation representation on which every relator acts as the identity at every coset (recomputed in your browser), and for the icosahedral group the first generator a has order 6 and b has order 10 in this presentation (a³ = (ab)², b⁵ = (ab)²).",
               "That a manifold with this group exists as drawn: the groups are the standard fundamental groups of the spherical space forms, and the page computes only the group from its presentation. It also does not show Perelman's argument that a closed 3-manifold with trivial group is a sphere.",
               f"Orders: {', '.join(g['name'].split(' (')[0] + ' ' + str(g['order']) for g in G)}."),
    body="""<div class="card"><div class="row"><label>group <select id="gs"></select></label><label><input type="checkbox" id="ar" checked> arrows</label></div><canvas id="cv" width="940" height="560"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),GR=D.poincare.groups;GR.forEach((g,i)=>{const o=document.createElement('option');o.value=i;o.textContent=g.name;$('gs').appendChild(o);});$('gs').value=6;$('gs').oninput=draw;$('ar').oninput=draw;let POS=[],WORD=[],LEN=[];
function build(g){const T=g.table,n=T.length,dist=new Array(n).fill(-1),word=new Array(n).fill(''),par=new Array(n).fill(-1);dist[0]=0;const q=[0],letters='aAbB';for(let h=0;h<q.length;h++){const c=q[h];for(let col=0;col<2*g.ngens;col++){const y=T[c][col];if(dist[y]<0){dist[y]=dist[c]+1;word[y]=word[c]+letters[col];par[y]=c;q.push(y);}}}
 const maxd=Math.max(...dist),rings=[];for(let d=0;d<=maxd;d++)rings.push([]);dist.forEach((d,i)=>rings[d].push(i));const ang=new Array(n).fill(0),pos=new Array(n);ang[0]=0;pos[0]=[470,280];
 for(let d=1;d<=maxd;d++){rings[d].sort((a,b)=>ang[par[a]]-ang[par[b]]||a-b);rings[d].forEach((v,k)=>{ang[v]=2*PI*(k+(d%2?0:0.5))/rings[d].length;const r=Math.min(260,(d/maxd)*250+10*(d>0));pos[v]=[470+r*1.5*Math.cos(ang[v]),280+r*Math.sin(ang[v])];});}
 return {pos,word,dist,rings,maxd};}
function draw(){const g=GR[+$('gs').value];if(!g.table){return;}const B=build(g),T=g.table,c=K.fit(cv,940,560);c.clearRect(0,0,940,560);POS=B.pos;WORD=B.word;
 const show=$('ar').checked&&g.table.length<=130;if(show){[[0,'#2b6cb0'],[2,'#c2600f']].forEach(([col,cl])=>{if(col>=2*g.ngens)return;c.strokeStyle=cl;c.globalAlpha=.55;c.lineWidth=1;T.forEach((row,i)=>{const y=row[col],a=B.pos[i],b=B.pos[y];c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();});c.globalAlpha=1;});}
 T.forEach((row,i)=>{c.fillStyle=i===0?'#b42318':'hsl('+(45+25*B.dist[i])+',85%,'+(55-3*B.dist[i])+'%)';c.beginPath();c.arc(B.pos[i][0],B.pos[i][1],i===0?6:3.8,0,7);c.fill();});
 const ok=K.cosetCheck(g.ngens,g.relators,T);const counts=B.rings.map(r=>r.length);
 $('info').textContent=g.name+'\nelements: '+T.length+' (Todd–Coxeter order '+g.order+')   H₁: '+(g.h1.length?g.h1.map(x=>x===0?'ℤ':'ℤ/'+x).join(' ⊕ '):'trivial')+'\ncoset table: closed permutation table, every relator acts trivially at every coset: '+(ok?'yes (recomputed here)':'NO')+'\nvertices at word length 0, 1, 2, …: '+counts.join(', ')+'   (diameter '+B.maxd+')\nclick a vertex for a shortest word';}
cv.onclick=e=>{const g=GR[+$('gs').value];if(!g.table)return;const r=cv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*940,y=(e.clientY-r.top)/r.height*560;let best=0,bd=1e9;POS.forEach((p,i)=>{const d=(p[0]-x)**2+(p[1]-y)**2;if(d<bd){bd=d;best=i;}});const t=$('info').textContent.split('\n').slice(0,4).join('\n');$('info').textContent=t+'\nvertex '+best+': shortest word (a = first generator, b = second, capital = inverse): '+(WORD[best]||'(the identity)');};
draw();
"""))

# ------------------------------------------------------------- 5 homology
PAGES.append(dict(
    fname="canvas2d_poincare_homology.html", title="Homology does not decide: the Poincaré homology sphere",
    sub="Seven fundamental groups of closed 3-manifolds: order from Todd–Coxeter, H₁ from Smith normal form. One has the homology of the 3-sphere and is not the 3-sphere. A calculator for H₁ of your own presentation.",
    about=card("A table of the fundamental groups of the 3-sphere, two lens spaces and the four spherical space forms with binary groups. For each: a presentation (generators a, b; capital letters are inverses), the order of the group (the Todd–Coxeter coset count, baked from the Python engine and checked here as a closed permutation table), and H₁, the abelianisation, recomputed in your browser by Smith normal form of the relator exponent matrix.",
               "Find the last row: the binary icosahedral group has trivial H₁ (it is perfect) but has 120 elements, so the manifold has the homology of the 3-sphere and is not the 3-sphere. The conjecture asks for the fundamental group to be trivial, not just its abelianisation. Below the table: type relators of your own (letters a, b, c, d; capital for inverse; spaces between relators) and read H₁.",
               f"That Poincaré's 1904 question needed the fundamental group: the homology sphere has H₁ = 0 and π₁ of order {G[6]['order']}; the lens spaces L(5,1), L(12,1) have H₁ = ℤ/5, ℤ/12; Q8, 2T, 2O have H₁ = {G[3]['h1']}, {G[4]['h1']}, {G[5]['h1']}.",
               "The order of a group you type: the page recomputes H₁ only (Smith normal form); the order needs the enumeration, which is the Python engine's. A group with H₁ = 0 may be infinite or finite and the page does not tell which.",
               f"Orders {', '.join(str(g['order']) for g in G)}; H₁ factors {', '.join(str(g['h1']) for g in G)}."),
    body="""<div class="card"><div class="info mono pre" id="tb"></div></div><div class="card"><div class="row"><b>H₁ of your own presentation</b><label>generators <select id="ng"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label><label>relators <input id="rl" size="48" value="aaaaa bab BAB"></label></div><div class="info mono pre" id="out"></div></div>""",
    script=r"""
const GR=D.poincare.groups,L='abcd',Lc='ABCD';const wd=r=>r.map(x=>x>0?L[x-1]:Lc[-x-1]).join('');
$('tb').textContent='group                    relators                      order  H₁ (recomputed)  coset table\n'+GR.map(g=>{const h=K.h1(g.ngens,g.relators),ok=K.cosetCheck(g.ngens,g.relators,g.table);return g.name.split(' (')[0].padEnd(25)+g.relators.map(wd).join(', ').padEnd(30)+String(g.order).padEnd(7)+(h.length?h.map(x=>x===0?'ℤ':'ℤ/'+x).join(' ⊕ '):'0').padEnd(17)+(ok?'closed, relators trivial':'NOT closed');}).join('\n')+'\n\nlast row: H₁ = 0 and order 120: the homology of the 3-sphere, a group of 120 elements (the Poincaré homology sphere).';
function calc(){const ng=+$('ng').value,rs=$('rl').value.trim().split(/\s+/).filter(Boolean);let bad=null;const rels=rs.map(w=>[...w].map(ch=>{let i=L.indexOf(ch),s=1;if(i<0){i=Lc.indexOf(ch);s=-1;}if(i<0||i>=ng){bad=ch;return 0;}return s*(i+1);}));if(bad){$('out').textContent='unknown letter "'+bad+'" (use a … '+L[ng-1]+' and capitals for inverses)';return;}const h=K.h1(ng,rels);$('out').textContent='relators: '+rs.join(', ')+'\nH₁ = '+(h.length?h.map(x=>x===0?'ℤ':'ℤ/'+x).join(' ⊕ '):'0 (the abelianisation is trivial)')+'\n(0 in the invariant factors means a copy of ℤ; the order of the group needs a coset enumeration)';}
$('ng').oninput=calc;$('rl').oninput=calc;calc();
"""))
