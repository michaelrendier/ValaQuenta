"""The Yang-Mills box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
DATA = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["yangmills"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="yangmills", title="2 · Yang–Mills existence and the mass gap",
    statement=("For any compact simple gauge group G, a non-trivial quantum Yang–Mills theory exists on R⁴ and has a <b>mass gap Δ > 0</b>: the lowest excitation above the vacuum has positive energy. "
               "(Jaffe and Witten; Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/millennium/yang-mills-the-maths-gap/", "Clay Mathematics Institute, Yang–Mills and the mass gap"),
    engine="yang_mills_mass_gap, ym_instanton, ym_running_coupling, ym_u1_2d, ym_su2_lattice, ym_strong_coupling",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the ym_* functions; the retired derivation kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests, including the specimen that reproduces a Monte Carlo bug"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/yangmills/PAPER.md", "ValaQuenta/paper/clay/yangmills/PAPER.md", "the Yang–Mills paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-013: the retired mass-gap derivation"),
]
REFS = [
    ("Clay Mathematics Institute, Yang–Mills and the mass gap (problem statement).", "https://www.claymath.org/millennium/yang-mills-the-maths-gap/"),
    ("matharium, \"Millennium Problems\" slide series (slide 4 of 7: two charges joined by a flux tube, with closed loops; a social-media post used as the model for the potential page; the pages here are computed).", None),
    ("A. A. Belavin, A. M. Polyakov, A. S. Schwartz, Yu. S. Tyupkin (1975), Pseudoparticle solutions of the Yang–Mills equations, Phys. Lett. B 59, 85 (the instanton; cited, not re-read for this page).", None),
    ("K. G. Wilson (1974), Confinement of quarks, Phys. Rev. D 10, 2445 (lattice gauge theory, the area law; cited, not re-read).", None),
    ("M. Creutz (1980), Monte Carlo study of quantized SU(2) gauge theory, Phys. Rev. D 21, 2308 (cited, not re-read).", None),
    ("D. J. Gross and F. Wilczek (1973); H. D. Politzer (1973), asymptotic freedom (cited, not re-read).", None),
]
PAGES = []
D = DATA
r2 = lambda x, n=4: f"{x:.{n}f}"
PI = math.pi

# ------------------------------------------------------------- 1 instanton landscape
PAGES.append(dict(
    fname="canvas2d_ym_instanton.html", title="The instanton landscape: where the action sits",
    sub="The action density of the BPST instanton over a plane of R⁴: one localised hill whose total action is 8π² for every size.",
    about=card("A terrain whose height is the action density ¼ F^a_{μν}F^a_{μν} = 48 ρ⁴/(r² + ρ²)⁴ of the SU(2) BPST instanton, on the plane x₃ = x₄ = 0 of R⁴ (r² = x₁² + x₂²). Below it, the radial profile and the running action S(R) = ∫ density · 2π² r³ dr up to radius R.",
               "Drag to rotate and wheel to zoom; change the size ρ. The hill is highest at the centre (48/ρ⁴) and falls like r⁻⁸. The orange curve below is the action collected inside radius R: it climbs to 8π² and stops, whatever ρ is.",
               "That the instanton is a localised lump of action (a finite-action solution of the Euclidean field equations), that its action is 8π² in units g = 1 independent of its size (shrinking it raises the peak and narrows the hill with the integral fixed), and that the field is self-dual, which is why the action equals the topological charge times 8π² (Q = 1).",
               "A mass gap or any quantum statement: this is a classical solution. The hill is one slice of a four-dimensional lump.",
               f"Total action {r2(D['instanton']['action'], 6)} = 8π² = {r2(8 * PI * PI, 6)}; charge {D['instanton']['charge']:.1f}; the density at the centre is 48/ρ⁴ (48 at ρ = 1). Recomputed on load (Simpson integral) and compared with the engine; the field strength from the potential equals the closed form to 6e-11 in Python."),
    body="""<div class="card"><div class="row"><label>size ρ <input type="range" id="rho" min="5" max="25" value="10" style="width:260px"></label><span id="rhov" class="mono"></span><button id="vi">isometric</button><button id="vt">top</button><button id="vs">side</button></div>
<canvas id="cv" width="940" height="520"></canvas><canvas id="c2" width="940" height="260"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),c2=$('c2');let yaw=-.6,pitch=.95,zoom=1,drag=null;const V=Q.get('view');if(V==='top'){yaw=0;pitch=1.5707;}if(V==='side'){yaw=0;pitch=.05;}
if(Q.get('rho'))$('rho').value=+Q.get('rho')*10;$('rho').oninput=draw;$('vi').onclick=()=>{yaw=-.6;pitch=.95;draw();};$('vt').onclick=()=>{yaw=0;pitch=1.5707;draw();};$('vs').onclick=()=>{yaw=0;pitch=.05;draw();};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(.02,Math.min(1.5707,drag[3]+(e.clientY-drag[1])*.008));draw();};cv.onpointerup=()=>drag=null;cv.onwheel=e=>{e.preventDefault();zoom=Math.max(.5,Math.min(3,zoom*(e.deltaY<0?1.1:1/1.1)));draw();};
function draw(){const rho=+$('rho').value/10;$('rhov').textContent='ρ = '+rho.toFixed(1);const g=K.fit(cv,940,520),S=250*zoom,cx=470,cy=290,N=61,Ext=3*Math.max(rho,1),cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);g.clearRect(0,0,940,520);
 const H=r=>K.instDensity(r,rho),top=48/Math.pow(rho,4);const proj=(x,y,z)=>{const u=(x*cyw-y*sy)/Ext,v=(x*sy+y*cyw)/Ext;return[cx+S*.9*u,cy+S*.9*(v*sp-z*cp*.9)*.8,v];};
 const cells=[];for(let i=0;i<N-1;i++)for(let j=0;j<N-1;j++){const x=-Ext+2*Ext*(i+.5)/(N-1),y=-Ext+2*Ext*(j+.5)/(N-1);cells.push([i,j,proj(x,y,0)[2]]);}cells.sort((a,b)=>b[2]-a[2]);
 const zs=h=>h/top*Ext*.55;cells.forEach(([i,j])=>{const X=[-Ext+2*Ext*i/(N-1),-Ext+2*Ext*(i+1)/(N-1)],Y=[-Ext+2*Ext*j/(N-1),-Ext+2*Ext*(j+1)/(N-1)],pts=[[0,0],[1,0],[1,1],[0,1]].map(([a,b])=>{const x=X[a],y=Y[b],h=H(x*x+y*y);return proj(x,y,zs(h));}),hm=H(((X[0]+X[1])/2)**2+((Y[0]+Y[1])/2)**2)/top;
  g.fillStyle='hsl('+(220-190*Math.pow(hm,.35))+',70%,'+(32+34*Math.pow(hm,.35))+'%)';g.strokeStyle='rgba(0,0,0,.15)';g.beginPath();pts.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();g.stroke();});
 const gx=90,gy=470,L=40;g.font='12px system-ui';[['x₁ →',[1,0,0],[6,14]],['x₂ →',[0,1,0],[6,-4]],['density ↑',[0,0,1],[-30,-8]]].forEach(([nm,d,off])=>{const u=(d[0]*cyw-d[1]*sy),v=(d[0]*sy+d[1]*cyw);g.strokeStyle=css('--fg');g.beginPath();g.moveTo(gx,gy);g.lineTo(gx+L*u,gy+L*(v*sp-d[2]*cp)*.9);g.stroke();g.fillStyle=css('--fg');g.fillText(nm,gx+L*u+off[0],gy+L*(v*sp-d[2]*cp)*.9+off[1]);});
 g.fillStyle=css('--mut');g.fillText('height = action density ¼F² = 48ρ⁴/(r²+ρ²)⁴ on the plane x₃ = x₄ = 0 · peak 48/ρ⁴ = '+top.toFixed(2),10,18);
 // radial profile + running action
 const g2=K.fit(c2,940,260),L2=50,T2=16,W2=870,H2=200,Rm=6*Math.max(rho,1),X2=r=>L2+W2*r/Rm;g2.clearRect(0,0,940,260);g2.strokeStyle=css('--line');g2.strokeRect(L2,T2,W2,H2);
 g2.strokeStyle=css('--nil');g2.lineWidth=2;g2.beginPath();for(let i=0;i<=300;i++){const r=Rm*i/300,y=T2+H2-H2*H(r*r)/top;i?g2.lineTo(X2(r),y):g2.moveTo(X2(r),y);}g2.stroke();
 const tot=8*PI*PI;g2.strokeStyle=css('--inv');g2.beginPath();for(let i=0;i<=300;i++){const r=Rm*i/300,y=T2+H2-H2*K.instAction(rho,r)/tot;i?g2.lineTo(X2(r),y):g2.moveTo(X2(r),y);}g2.stroke();g2.lineWidth=1;
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('blue: density / peak · orange: action inside radius R / 8π² · r from 0 to '+Rm.toFixed(0),L2+4,T2+12);
 const S0=K.instAction(rho);$('info').textContent='ρ = '+rho.toFixed(2)+'   peak density 48/ρ⁴ = '+top.toFixed(3)+'   total action = '+S0.toFixed(6)+'   8π² = '+tot.toFixed(6)+'   radius holding half the action: '+(()=>{let lo=0,hi=Rm;for(let i=0;i<40;i++){const m=(lo+hi)/2;if(K.instAction(rho,m)<tot/2)lo=m;else hi=m;}return ((lo+hi)/2).toFixed(3);})();}
draw();
"""))

# ------------------------------------------------------------- 2 area law
PAGES.append(dict(
    fname="canvas2d_ym_area_law.html", title="The area law: Wilson loops fall with area",
    sub="ln⟨W(R,T)⟩ against the area RT: a straight line through the origin whose slope is the string tension.",
    about=card("Each point is a rectangular Wilson loop of R × T plaquettes on a lattice: the average trace of the product of gauge links round the loop. Orange line: 2D U(1) exactly, ln W = −σ·area with σ = −ln(I₁/I₀) (β = 1.5). Points: the Monte Carlo loops, 2D U(1); 2D SU(2) at β = 1 (exact slope −ln(I₂/I₁)); and 4D SU(2) at β = 1, 1.5, 2 on a 6⁴ lattice. Dashed: the leading strong-coupling slope −ln(β/4).",
               "Choose the data set. If the points follow a line through the origin, the loop decays with area (confinement: the energy of a pair of static charges grows with their separation). A perimeter law would instead fall with R + T and curve against area. Bars are block errors; points with a large relative error are not drawn.",
               "That Wilson loops obey an area law in the strong-coupling regime in 2D (exactly) and 4D (measured), and that the Monte Carlo reproduces the exact 2D slope. The slope is the string tension in lattice units.",
               "That the area law persists in the continuum limit: that needs larger lattices, weaker coupling and a continuum extrapolation, which are not built. A small 6⁴ lattice at strong coupling is the regime where an area law is expected.",
               f"2D U(1), β = 1.5: σ = {r2(D['u1']['string_tension'], 4)}; 2D SU(2), β = 1: plaquette {r2(D['su2_2d']['plaquette'][0])} ± {r2(D['su2_2d']['plaquette'][1])}; 4D SU(2) plaquettes at β = 1, 1.5, 2: " + ", ".join(r2(D['su2_4d'][b]['plaquette'][0]) for b in ('1.0', '1.5', '2.0')) + "; strong-coupling slopes −ln(β/4): " + ", ".join(r2(-math.log(float(b) / 4)) for b in ('1.0', '1.5', '2.0')) + " (checked against I₁/I₀ on load)."),
    body="""<div class="card"><div class="row"><label>data <select id="ds"><option value="u1">2D U(1), β = 1.5</option><option value="s2">2D SU(2), β = 1</option><option value="a1">4D SU(2), β = 1.0 (6⁴)</option><option value="a15" selected>4D SU(2), β = 1.5 (6⁴)</option><option value="a2">4D SU(2), β = 2.0 (6⁴)</option></select></label><label><input type="checkbox" id="ex" checked> exact / leading line</label></div>
<canvas id="cv" width="940" height="460"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),Y=D.yangmills;if(Q.get('ds'))$('ds').value=Q.get('ds');$('ds').onchange=draw;$('ex').oninput=draw;
function get(){const k=$('ds').value;if(k==='u1')return{pts:Object.entries(Y.u1.loops).map(([n,v])=>{const[R,T]=n.split(',').map(Number);return{R,T,w:v.measured,e:v.error};}),slope:Y.u1.string_tension,lab:'exact σ = −ln(I₁/I₀)',lead:null,beta:1.5};
 if(k==='s2')return{pts:Object.entries(Y.su2_2d.loops).map(([n,v])=>{const[R,T]=n.split(',').map(Number);return{R,T,w:v[0],e:v[1]};}),slope:-Math.log(K.su2Plaq2d(1)),lab:'exact σ = −ln(I₂/I₁)',lead:null,beta:1};
 const b={a1:'1.0',a15:'1.5',a2:'2.0'}[k];return{pts:Object.entries(Y.su2_4d[b].loops).map(([n,v])=>{const[R,T]=n.split(',').map(Number);return{R,T,w:v[0],e:v[1]};}),slope:null,lab:'',lead:-Math.log(+b/4),beta:+b};}
function draw(){const d=get(),g=K.fit(cv,940,460),L=60,T=16,W=860,H=390,Am=9.5,ymin=-9,X=a=>L+W*a/Am,Yp=y=>T+H*(-y)/(-ymin);g.clearRect(0,0,940,460);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let a=0;a<=9;a++)g.fillText(a,X(a),T+H+14);g.textAlign='right';for(let y=0;y>=ymin;y-=1)g.fillText(y,L-6,Yp(y)+3);g.textAlign='left';g.fillText('area R·T (plaquettes)  ·  vertical: ln W',L+4,T+H-6);
 if($('ex').checked){if(d.slope!==null){g.strokeStyle=css('--inv');g.lineWidth=2.2;g.beginPath();g.moveTo(X(0),Yp(0));g.lineTo(X(Am),Yp(-d.slope*Am));g.stroke();g.lineWidth=1;}
  if(d.lead!==null){g.strokeStyle=css('--bad');g.setLineDash([6,4]);g.beginPath();g.moveTo(X(0),Yp(0));g.lineTo(X(Am),Yp(-d.lead*Am));g.stroke();g.setLineDash([]);}}
 let kept=0;d.pts.forEach(p=>{if(!(p.w>0)||p.e>p.w*.5)return;kept++;const y=Math.log(p.w),ylo=Math.log(Math.max(p.w-p.e,1e-9)),yhi=Math.log(p.w+p.e);g.strokeStyle=css('--nil');g.beginPath();g.moveTo(X(p.R*p.T),Yp(ylo));g.lineTo(X(p.R*p.T),Yp(yhi));g.stroke();g.fillStyle=css('--nil');g.beginPath();g.arc(X(p.R*p.T),Yp(y),4.5,0,7);g.fill();g.fillStyle=css('--mut');g.fillText(p.R+'×'+p.T,X(p.R*p.T)+6,Yp(y)-5);});
 const pl=d.pts.find(p=>p.R===1&&p.T===1),sl=pl?-Math.log(pl.w):NaN;const ext=d.slope!==null?d.lab+' = '+d.slope.toFixed(4):'leading strong coupling −ln(β/4) = '+d.lead.toFixed(4);
 $('info').textContent='β = '+d.beta+'   loops drawn '+kept+' of '+d.pts.length+'   plaquette (1×1) gives −ln W = '+sl.toFixed(4)+'\n'+ext+(d.slope!==null?'   (the orange line)':'   (the dashed line; higher orders not included)');}
draw();
"""))

# ------------------------------------------------------------- 3 potential
PAGES.append(dict(
    fname="canvas2d_ym_potential.html", title="Two charges and the energy between them",
    sub="V(R) = −ln[W(R,2)/W(R,1)] from the loops: it grows linearly with the separation (confinement) instead of falling like a Coulomb field.",
    about=card("The static potential between a heavy charge and anticharge a distance R apart, read from Wilson loops: V(R) = −ln[W(R, T+1)/W(R, T)] (here T = 1). The left panel draws the pair; slide R to move the charges. The line between them is a schematic of the field (spread out for a Coulomb field, squeezed into a tube when the energy grows linearly); the energy readout and the plot are the data. Right: V(R) from the 2D U(1) loops (exact and Monte Carlo) and from the 4D SU(2) loops at three couplings.",
               "Move the separation R. For a Coulomb field the energy falls as charges separate; for a confining string it grows by σ per unit length, so the plot is a straight line through the origin with slope σ. The 2D U(1) points sit on the exact line σR. The 4D points rise with R as well, within errors.",
               "That the energy between static charges grows linearly with the separation in the area-law regime (V = σR), with σ = −ln(β/4) at leading strong coupling, and that the 2D result is exact.",
               "The flux-tube profile: the drawing between the charges is a schematic, not a measured field distribution (a measurement needs correlators of the plaquette with the loop, not built here). The 4D data are from a 6⁴ lattice with R ≤ 3 and carry large errors; no continuum value of σ is claimed.",
               f"2D U(1), β = 1.5: V(R) = σR with σ = {r2(D['u1']['string_tension'], 4)} (the Monte Carlo gives {', '.join(r2(-math.log(D['u1']['loops'][f'{R},2']['measured'] / D['u1']['loops'][f'{R},1']['measured']), 3) for R in (1, 2, 3))} for R = 1, 2, 3, against {r2(D['u1']['string_tension'], 3)}, {r2(2 * D['u1']['string_tension'], 3)}, {r2(3 * D['u1']['string_tension'], 3)}); 4D SU(2) β = 1.5: V(1) = {r2(-math.log(D['su2_4d']['1.5']['loops']['1,2'][0] / D['su2_4d']['1.5']['loops']['1,1'][0]), 3)}."),
    body="""<div class="card"><div class="row"><label>separation R <input type="range" id="rr" min="10" max="40" value="20" style="width:300px"></label><span id="rv" class="mono"></span><label>field <select id="md"><option value="coul">spread (Coulomb)</option><option value="tube" selected>squeezed tube (confining)</option></select></label><button id="pl">animate</button></div>
<div class="pair"><canvas id="c1" width="460" height="400"></canvas><canvas id="c2" width="460" height="400"></canvas></div><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const c1=$('c1'),c2=$('c2'),Y=D.yangmills;let run=false,last=null,ph=0;if(Q.get('R'))$('rr').value=+Q.get('R')*10;['rr','md'].forEach(id=>$(id).oninput=draw);$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'stop':'animate';last=null;};
const Vu=R=>-Math.log(Y.u1.loops[R+',2'].measured/Y.u1.loops[R+',1'].measured),Vs=(b,R)=>-Math.log(Y.su2_4d[b].loops[R+',2'][0]/Y.su2_4d[b].loops[R+',1'][0]);
function draw(){const R=+$('rr').value/10;$('rv').textContent='R = '+R.toFixed(1);const g=K.fit(c1,460,400),cx=230,cy=210,S=70;g.clearRect(0,0,460,400);const xa=cx-S*R/2,xb=cx+S*R/2;
 const sig=Y.u1.string_tension,Vr=sig*R;
 if($('md').value==='coul'){g.strokeStyle=css('--nil');g.globalAlpha=.8;for(let k=0;k<16;k++){const a=2*PI*(k+.5)/16;let x=xa,y=cy;g.beginPath();g.moveTo(x,y);for(let s=0;s<260;s++){const ex=(x-xa)/(Math.hypot(x-xa,y-cy)**2+1e-3)-(x-xb)/(Math.hypot(x-xb,y-cy)**2+1e-3),ey=(y-cy)/(Math.hypot(x-xa,y-cy)**2+1e-3)-(y-cy)/(Math.hypot(x-xb,y-cy)**2+1e-3);const n=Math.hypot(ex,ey)||1;if(s===0){x=xa+9*Math.cos(a);y=cy+9*Math.sin(a);g.moveTo(x,y);continue;}x+=2.4*ex/n;y+=2.4*ey/n;g.lineTo(x,y);if(Math.hypot(x-xb,y-cy)<8)break;}g.stroke();}g.globalAlpha=1;}
 else{for(let k=-5;k<=5;k++){g.strokeStyle=css('--inv');g.lineWidth=1.4;g.beginPath();g.moveTo(xa+8,cy+k*3);g.lineTo(xb-8,cy+k*3);g.stroke();}g.lineWidth=1;}
 g.fillStyle=css('--bad');g.beginPath();g.arc(xa,cy,9,0,7);g.fill();g.fillStyle=css('--nil');g.beginPath();g.arc(xb,cy,9,0,7);g.fill();g.fillStyle=css('--fg');g.font='13px system-ui';g.textAlign='center';g.fillText('+',xa,cy+4);g.fillText('−',xb,cy+4);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('schematic field between the charges (not measured) · separation R',cx,24);
 g.fillStyle=css('--ok');g.fillRect(40,360,Math.min(380,380*Vr/(sig*4)),14);g.strokeStyle=css('--line');g.strokeRect(40,360,380,14);g.fillStyle=css('--fg');g.textAlign='left';g.fillText('energy V(R) = σR = '+Vr.toFixed(3)+' (2D U(1) exact; scale 0 to '+(sig*4).toFixed(2)+')',40,352);
 const g2=K.fit(c2,460,400),L=50,T=20,W=390,H=330,Rm=4,Vm=5.8,X=r=>L+W*r/Rm,Yv=v=>T+H-H*v/Vm;g2.clearRect(0,0,460,400);g2.strokeStyle=css('--line');g2.strokeRect(L,T,W,H);
 g2.strokeStyle=css('--inv');g2.lineWidth=2;g2.beginPath();g2.moveTo(X(0),Yv(0));g2.lineTo(X(Rm),Yv(sig*Rm));g2.stroke();g2.lineWidth=1;g2.fillStyle=css('--inv');[1,2,3].forEach(r=>{g2.beginPath();g2.arc(X(r),Yv(Vu(r)),4.5,0,7);g2.fill();});
 [['1.0',css('--nil')],['1.5',css('--ok')],['2.0',css('--bad')]].forEach(([b,c])=>{g2.strokeStyle=c;g2.fillStyle=c;g2.setLineDash([3,3]);g2.beginPath();g2.moveTo(X(0),Yv(0));g2.lineTo(X(Rm),Yv(-Math.log(+b/4)*Rm));g2.stroke();g2.setLineDash([]);[1,2].forEach(r=>{g2.beginPath();g2.rect(X(r)-4,Yv(Vs(b,r))-4,8,8);g2.fill();});});
 g2.strokeStyle=css('--fg');g2.beginPath();g2.moveTo(X(R),T);g2.lineTo(X(R),T+H);g2.stroke();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';for(let r=0;r<=4;r++)g2.fillText(r,X(r),T+H+14);g2.textAlign='left';
 g2.fillText('V(R): orange 2D U(1) (line exact, dots MC) · squares 4D SU(2)',L+4,T+12);g2.fillText('β = 1 (blue), 1.5 (green), 2 (red); dashed −ln(β/4)·R',L+4,T+25);
 $('info').textContent='R = '+R.toFixed(2)+'   V = σR = '+Vr.toFixed(4)+' (exact 2D U(1), σ = '+sig.toFixed(4)+')   Monte Carlo V(1), V(2), V(3) = '+[1,2,3].map(r=>Vu(r).toFixed(3)).join(', ')+'\n4D SU(2) 6⁴: V(1), V(2) = β=1: '+[1,2].map(r=>Vs('1.0',r).toFixed(2)).join(', ')+' · β=1.5: '+[1,2].map(r=>Vs('1.5',r).toFixed(2)).join(', ')+' · β=2: '+[1,2].map(r=>Vs('2.0',r).toFixed(2)).join(', ');}
function tick(ts){if(run){if(last!==null){ph+=(ts-last)/1000;const R=1+1.5*(.5-.5*Math.cos(ph));$('rr').value=Math.round(R*10);draw();}last=ts;}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ------------------------------------------------------------- 4 running coupling
PAGES.append(dict(
    fname="canvas2d_ym_running.html", title="The running coupling: a scale from a pure number",
    sub="g²(μ) falls as the scale rises (asymptotic freedom) and the single scale Λ it generates stays fixed.",
    about=card("The one-loop coupling of pure SU(N) Yang–Mills: g²(μ) = 1/(b₀ ln(μ²/Λ²)), b₀ = 11N/(48π²), drawn against ln μ. The reference g² at μ = 1 fixes Λ = μ exp(−1/(2 b₀ g²)); the vertical line marks Λ, where the one-loop coupling diverges. Below it, 1/g² against ln μ is a straight line of slope 2b₀.",
               "Choose SU(2) or SU(3) and the value of g² at μ = 1. A stronger coupling at μ = 1 moves Λ up; a weaker one moves it down. The curve always falls as μ rises, and the table gives Λ and the coupling at several scales.",
               "That the pure theory has no mass parameter, yet the running of a dimensionless coupling generates one: Λ, the only scale, is fixed by the value of the coupling at any one scale and does not change along the flow. This is why a mass gap is a statement about a scale produced by the dynamics.",
               "That the gap is of order Λ: the one-loop formula fails near Λ where the coupling is strong, and a gap is a statement about the full quantum theory, which this page does not construct.",
               "SU(2): b₀ = " + r2(D['running']['2']['b0'], 6) + ", Λ = " + r2(D['running']['2']['Lambda'], 6) + " for g²(1) = 1; SU(3): b₀ = " + r2(D['running']['3']['b0'], 6) + ", Λ = " + r2(D['running']['3']['Lambda'], 6) + " (checked against the engine on load; Λ is invariant to 2e-18 in Python)."),
    body="""<div class="card"><div class="row"><label>group <select id="nn"><option value="2">SU(2)</option><option value="3" selected>SU(3)</option></select></label><label>g² at μ = 1 <input type="range" id="gg" min="30" max="300" value="100" style="width:260px"></label><span id="ggv" class="mono"></span><label><input type="checkbox" id="inv"> 1/g² against ln μ</label></div>
<canvas id="cv" width="940" height="430"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');['nn','gg','inv'].forEach(id=>$(id).oninput=draw);if(Q.get('N'))$('nn').value=Q.get('N');
function draw(){const N=+$('nn').value,g2r=+$('gg').value/100,r=K.running(N,g2r,1);$('ggv').textContent='g²(1) = '+g2r.toFixed(2);const g=K.fit(cv,940,430),L=60,T=16,W=860,H=350,lm0=Math.log(r.Lam)+.05,lm1=Math.log(1e4),X=l=>L+W*(l-lm0)/(lm1-lm0),inv=$('inv').checked,top=inv?260:Math.min(4,3),Y=v=>T+H-H*v/top;g.clearRect(0,0,940,430);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();let f=true;for(let i=0;i<=400;i++){const l=lm0+(lm1-lm0)*i/400,mu=Math.exp(l),v=inv?1/r.g2(mu):r.g2(mu);if(v>top)continue;f?g.moveTo(X(l),Y(v)):g.lineTo(X(l),Y(v));f=false;}g.stroke();g.lineWidth=1;
 g.strokeStyle=css('--bad');g.setLineDash([5,4]);g.beginPath();g.moveTo(X(Math.log(r.Lam)),T);g.lineTo(X(Math.log(r.Lam)),T+H);g.stroke();g.setLineDash([]);g.fillStyle=css('--bad');g.font='12px system-ui';g.fillText('Λ = '+r.Lam.toExponential(3),X(Math.log(r.Lam))+6,T+H-8);
 g.fillStyle=css('--ok');g.beginPath();g.arc(X(0),Y(inv?1/g2r:g2r),5,0,7);g.fill();g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let l=Math.ceil(lm0);l<=lm1;l+=2)g.fillText('e^'+l,X(l),T+H+14);g.textAlign='right';for(let v=0;v<=top;v+=inv?50:1)g.fillText(v,L-6,Y(v)+3);g.textAlign='left';g.fillText((inv?'1/g²':'g²')+' against ln μ · green dot: the reference value at μ = 1',L+4,T+26);
 const rows=[1,10,100,1e4].map(m=>'μ = '+m+': g² = '+r.g2(m).toFixed(4)).join('   ');$('info').textContent='SU('+N+'): b₀ = 11N/(48π²) = '+r.b0.toFixed(6)+'   Λ = μ·exp(−1/(2 b₀ g²)) = '+r.Lam.toExponential(4)+'   slope of 1/g² against ln μ = 2b₀ = '+(2*r.b0).toFixed(5)+'\n'+rows;}
draw();
"""))

# ------------------------------------------------------------- 5 plaquette scan
PAGES.append(dict(
    fname="canvas2d_ym_plaquette.html", title="The plaquette against the coupling",
    sub="From strong coupling (small β, the plaquette is β/4) to weak coupling (β large): Monte Carlo against the exact and leading curves.",
    about=card("The average plaquette ⟨½ Tr U_P⟩ of SU(2) lattice gauge theory as a function of β (larger β is weaker coupling). Points: 4D Monte Carlo (4⁴ lattice, block errors). Orange curve: the exact 2D result I₂(β)/I₁(β). Dashed line: the leading strong-coupling term β/4. The 2D Monte Carlo point at β = 1 is marked.",
               "At small β the 4D points follow the straight line β/4; as β grows they bend away and approach 1 (links nearly aligned, weak coupling). The 2D exact curve has the same small-β slope (¼) and a different bend: dimension matters.",
               "That the lattice code reproduces the strong-coupling limit, that the exact 2D curve is reproduced by the 2D Monte Carlo, and where the 4D curve departs from the leading term.",
               "The location of the continuum limit or any phase structure: the lattice is small (4⁴) and the scan is eight points. No scaling of the string tension with β (the check that would show a continuum limit) is attempted.",
               "4D plaquettes at β = " + ", ".join(f"{b:g}: {r2(m, 4)}" for b, m, e in D['plaq_scan']) + f"; 2D SU(2) at β = 1: {r2(D['su2_2d']['plaquette'][0], 4)} ± {r2(D['su2_2d']['plaquette'][1], 4)} against I₂/I₁ = 0.2402 (checked on load)."),
    body="""<div class="card"><div class="row"><label><input type="checkbox" id="c2d" checked> exact 2D curve I₂/I₁</label><label><input type="checkbox" id="cl" checked> leading β/4</label><label><input type="checkbox" id="er" checked> error bars</label></div>
<canvas id="cv" width="940" height="430"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),Y=D.yangmills;['c2d','cl','er'].forEach(id=>$(id).oninput=draw);
function draw(){const g=K.fit(cv,940,430),L=60,T=16,W=860,H=350,bm=4.4,X=b=>L+W*b/bm,Yp=v=>T+H-H*v/1;g.clearRect(0,0,940,430);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 if($('c2d').checked){g.strokeStyle=css('--inv');g.lineWidth=2.2;g.beginPath();for(let i=0;i<=200;i++){const b=bm*i/200+1e-3,v=K.su2Plaq2d(b);i?g.lineTo(X(b),Yp(v)):g.moveTo(X(b),Yp(v));}g.stroke();g.lineWidth=1;}
 if($('cl').checked){g.strokeStyle=css('--bad');g.setLineDash([6,4]);g.beginPath();g.moveTo(X(0),Yp(0));g.lineTo(X(bm),Yp(bm/4));g.stroke();g.setLineDash([]);}
 g.fillStyle=css('--nil');Y.plaq_scan.forEach(([b,m,e])=>{if($('er').checked){g.strokeStyle=css('--nil');g.beginPath();g.moveTo(X(b),Yp(m-e));g.lineTo(X(b),Yp(m+e));g.stroke();}g.beginPath();g.arc(X(b),Yp(m),4.8,0,7);g.fill();});
 g.fillStyle=css('--ok');g.beginPath();g.arc(X(1),Yp(Y.su2_2d.plaquette[0]),5,0,7);g.fill();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let b=0;b<=4;b++)g.fillText(b,X(b),T+H+14);g.textAlign='right';for(let v=0;v<=1;v+=.2)g.fillText(v.toFixed(1),L-6,Yp(v)+3);g.textAlign='left';
 g.fillText('⟨½ Tr U_P⟩ against β · blue: 4D Monte Carlo (4⁴) · orange: exact 2D I₂/I₁ · red dashed: β/4 · green: 2D Monte Carlo at β = 1',L+4,T+12);
 $('info').textContent=Y.plaq_scan.map(([b,m,e])=>'β = '+b.toFixed(1)+': 4D '+m.toFixed(4)+' ± '+e.toFixed(4)+'   β/4 = '+(b/4).toFixed(4)+'   2D exact '+K.su2Plaq2d(b).toFixed(4)).join('\n');}
draw();
"""))
