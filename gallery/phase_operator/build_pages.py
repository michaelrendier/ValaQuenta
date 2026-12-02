"""gallery/phase_operator/build_pages.py -- the Phase Operator gallery: six pages from the phase_operator engine (0.1). Run: python3 gallery/phase_operator/build_pages.py
Every page recomputes its numbers in the browser (complex log-Gamma, singular values by Jacobi iteration, the Cayley-Dickson table) and V.check()s them against po_data.js, baked from the Python engine by build_data.py."""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from build_visual_pages import emit

GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
SOURCES = [(GH + "engines/operators/phase_operator/maths.py", "phase_operator/maths.py", "offset_gate, ball_phase_table, step_ratios, triangle_phase, arena_lineage, phase_scaling, critical_line_offset, tower_gate"),
           (GH + "tests/test_phase_operator.py", "tests/test_phase_operator.py", "the 21 tests, with the specimen tests that perturb the inputs"),
           (GH + "wiki/phase_operator.md", "wiki/phase_operator.md", "the API page with the computed values"),
           (GH + "engines/foundations/add_scale_sign/maths.py", "add_scale_sign/maths.py", "ASS: the tier-0 maps the lineage page uses"),
           (GH + "engines/sedenion_algebra/box_kite/maths.py", "box_kite/maths.py", "the Cayley-Dickson product and the zero-divisor diagonals the tower page uses"),
           ("https://github.com/michaelrendier/GenerationalLineage/blob/main/engine/toolsets/circle.py", "GenerationalLineage/engine/toolsets/circle.py", "the unit-circle arenas (C = pi, A = pi, d = pi at the ADD, SCALE, SIGN slots)")]
REFS = [("Wikipedia, \"Riemann-Siegel theta function\" and \"Z function\" (Hardy): zeta(1/2 + it) = e^(-i theta(t)) Z(t), Z real; cited, not re-read.", "https://en.wikipedia.org/wiki/Riemann%E2%80%93Siegel_theta_function"),
        ("Wikipedia, \"Volume of an n-ball\": V_n = pi^(n/2) / Gamma(n/2 + 1); cited, not re-read.", "https://en.wikipedia.org/wiki/Volume_of_an_n-ball"),
        ("Wikipedia, \"Gauss-Bonnet theorem\" and \"Spherical trigonometry\" (L'Huilier): the angle excess of a spherical triangle is its area; cited, not re-read.", "https://en.wikipedia.org/wiki/Gauss%E2%80%93Bonnet_theorem"),
        ("Wikipedia, \"Lanczos approximation\": the complex log-Gamma the pages compute; cited, not re-read.", "https://en.wikipedia.org/wiki/Lanczos_approximation"),
        ("Wikipedia, \"Cayley-Dickson construction\": the sedenions and their zero divisors; cited, not re-read.", "https://en.wikipedia.org/wiki/Cayley%E2%80%93Dickson_construction"),
        ("MDN Web Docs, Canvas API.", "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API")]
def A(*kv): return list(kv)

PRE = r"""
const TWO_PI=2*PI, LN_PI=Math.log(PI);
const cmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], cdiv=(a,b)=>{const d=b[0]*b[0]+b[1]*b[1];return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d];};
const clog=z=>[Math.log(Math.hypot(z[0],z[1])),Math.atan2(z[1],z[0])], cexp=z=>{const e=Math.exp(z[0]);return [e*Math.cos(z[1]),e*Math.sin(z[1])];};
const wrap=x=>((x+PI)%TWO_PI+TWO_PI)%TWO_PI-PI;
// complex ln Gamma (Lanczos, g = 7) for Re z >= 1/2; the imaginary part is correct modulo 2 pi
const LG=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
function lgamma(z0){const z=[z0[0]-1,z0[1]];let x=[LG[0],0];for(let i=1;i<9;i++){const q=cdiv([LG[i],0],[z[0]+i,z[1]]);x=[x[0]+q[0],x[1]+q[1]];}
 const t=[z[0]+7.5,z[1]],lt=clog(t),lx=clog(x),m=cmul([z[0]+0.5,z[1]],lt);return [0.5*Math.log(TWO_PI)+m[0]-t[0]+lx[0],m[1]-t[1]+lx[1]];}
// ln V_s = (s/2) ln pi - ln Gamma(s/2 + 1)
function lnV(s){const g=lgamma([s[0]/2+1,s[1]/2]);return [(s[0]/2)*LN_PI-g[0],(s[1]/2)*LN_PI-g[1]];}
const Vn=n=>Math.exp(lnV([n,0])[0]);
// theta(t) = Im ln Gamma(1/4 + it/2) - (t/2) ln pi, with ln Gamma(z) = ln Gamma(z+1) - ln z (mod 2 pi i)
function theta(t){const g=lgamma([1.25,t/2]),l=clog([0.25,t/2]);return (g[1]-l[1])-(t/2)*LN_PI;}
// the Cayley-Dickson product from the baked table: L(x)[k][j] = sum_i x_i * sign(i,j) [index(i,j) = k]
function Lmat(x){const L=[...Array(16)].map(()=>new Array(16).fill(0));for(let i=0;i<16;i++){if(!x[i])continue;for(let j=0;j<16;j++){const e=D.table[i][j];L[e[1]][j]+=x[i]*e[0];}}return L;}
function matmulT(A,B){const n=A.length,C=[...Array(n)].map(()=>new Array(n).fill(0));for(let i=0;i<n;i++)for(let j=0;j<n;j++){let s=0;for(let k=0;k<n;k++)s+=A[k][i]*B[k][j];C[i][j]=s;}return C;}   // A^T B
function jacobi(A0){const n=A0.length,A=A0.map(r=>r.slice());for(let sw=0;sw<80;sw++){let off=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)off+=A[i][j]*A[i][j];if(off<1e-26)break;
 for(let p=0;p<n-1;p++)for(let q=p+1;q<n;q++){if(Math.abs(A[p][q])<1e-300)continue;const th=(A[q][q]-A[p][p])/(2*A[p][q]),t=(th>=0?1:-1)/(Math.abs(th)+Math.sqrt(th*th+1)),c=1/Math.sqrt(t*t+1),s=t*c;
  for(let k=0;k<n;k++){const a=A[k][p],b=A[k][q];A[k][p]=c*a-s*b;A[k][q]=s*a+c*b;}for(let k=0;k<n;k++){const a=A[p][k],b=A[q][k];A[p][k]=c*a-s*b;A[q][k]=s*a+c*b;}}}
 return A.map((r,i)=>A[i][i]);}
function svals(M){return jacobi(matmulT(M,M)).map(v=>Math.sqrt(Math.max(0,v))).sort((a,b)=>b-a);}
function gateMat(u,phi){const L=Lmat(u),c=Math.cos(phi),s=Math.sin(phi);return L.map((r,i)=>r.map((v,j)=>s*v+(i===j?c:0)));}
const circ=(g,x,y,r,c,w)=>{g.strokeStyle=c;g.lineWidth=w||1;g.beginPath();g.arc(x,y,r,0,7);g.stroke();g.lineWidth=1;};
"""
pages = []
def P(fname, title, sub, body, about, script): pages.append(dict(fname=fname, title=title, sub=sub, body=body, about=about, script=PRE + script))

# ---------------------------------------------------------------------------------------------------------- 1 offset and gate
P("canvas2d_po_offset_gate.html", "Offset and gate: one angle, two depictions",
  "The offset is a real number; the gate is its point on the unit circle. The gate keeps the offset modulo 2 pi and loses the winding.",
  """<div class="card"><div class="row"><label>offset <input type="range" id="ph" min="-2500" max="2500" value="500"></label><span id="pv"></span>
<label>path step <input type="range" id="st" min="10" max="350" value="50"></label><span id="sv"></span></div><div class="row"><canvas id="c1"></canvas><canvas id="c2"></canvas></div><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "left: the unit circle (the gates) with the gate of the offset you choose, and the number of full turns the gate has forgotten; right: a path of 400 samples with a fixed step, drawn as its true offset (grey) and the offset recovered from the gates alone (orange)."),
    ("How to read it", "drag the offset: the gate goes round and the winding counter steps. Drag the path step: while each step is below pi (3.14) the orange line lies on the grey one; above pi they separate (aliasing) because a gate cannot tell a step of s from a step of s - 2 pi."),
    ("What it shows", "the gate is the offset modulo 2 pi; the integer winding is exactly what it loses; a sampled path is recovered from its gates only while each step is below pi."),
    ("What it does not show", "anything about which offset a physical object has: the offset is a coordinate; the page gives no reason to prefer one winding."),
    ("Numbers to check", "offsets 0.7, 5, -3.9, 12.5, 20 give windings 0, 1, -1, 2, 3; the unwrap error is about 1e-13 at step 0.5 and 3.0 and 2507 at step 3.3 (all recomputed on load and compared with the engine).")),
  r"""
function og(phi){const n=Math.round(phi/TWO_PI);return {n,pr:phi-TWO_PI*n};}
D.offsets.forEach(o=>{const r=og(o.offset);V.check('winding '+o.offset,r.n===o.winding,r.n);V.check('principal offset '+o.offset,V.close(r.pr,o.principal_offset,1e-12),r.pr);});
function unwrapErr(step,n){n=n||400;const phi=[...Array(n)].map((_,k)=>k*step),ang=phi.map(p=>Math.atan2(Math.sin(p),Math.cos(p))),un=[ang[0]];for(let k=1;k<n;k++){const kk=Math.round((un[k-1]-ang[k])/TWO_PI);un.push(ang[k]+TWO_PI*kk);}
 let e=0;for(let k=0;k<n;k++)e=Math.max(e,Math.abs((un[k]-un[0])-(phi[k]-phi[0])));return {e,phi,un};}
Object.keys(D.unwrap).forEach(s=>{const e=unwrapErr(+s).e,b=D.unwrap[s];V.check('unwrap error, step '+s,b>1?V.close(e,b,1e-6):e<1e-8,e);});
const c1=$('c1'),c2=$('c2');
function draw(){const phi=+$('ph').value/100,st=+$('st').value/100,r=og(phi);$('pv').textContent=' = '+phi.toFixed(2);$('sv').textContent=' = '+st.toFixed(2)+(st>PI?'  (above pi: aliased)':'');
 let g=V.fit(c1,420,420);g.clearRect(0,0,420,420);const cx=210,cy=210,R=160;circ(g,cx,cy,R,css('--fg'),2);V.line(g,cx-R-10,cy,cx+R+10,cy,css('--line'));V.line(g,cx,cy-R-10,cx,cy+R+10,css('--line'));
 g.strokeStyle=css('--mut');g.beginPath();g.arc(cx,cy,R*0.18,0,-r.pr,r.pr>0);g.stroke();const gx=cx+R*Math.cos(phi),gy=cy-R*Math.sin(phi);V.line(g,cx,cy,gx,gy,'#d9622b',2.5);V.dot(g,gx,gy,8,'#d9622b');
 V.txt(g,'gate e^(i phi) = ('+Math.cos(phi).toFixed(4)+', '+Math.sin(phi).toFixed(4)+')',12,22,{f:'13px system-ui'});V.txt(g,'winding '+r.n+' full turn'+(Math.abs(r.n)===1?'':'s')+' forgotten',12,42,{f:'13px system-ui',c:css('--mut')});
 g=V.fit(c2,420,420);g.clearRect(0,0,420,420);const u=unwrapErr(st),m=Math.max(1,...u.phi);const X=k=>30+k*(380/400),Y=v=>210-(v/m)*170;V.line(g,30,210,410,210,css('--line'));
 g.strokeStyle=css('--mut');g.lineWidth=3;g.beginPath();u.phi.forEach((p,k)=>k?g.lineTo(X(k),Y(p)):g.moveTo(X(k),Y(p)));g.stroke();g.lineWidth=1.5;g.strokeStyle='#d9622b';g.beginPath();u.un.forEach((p,k)=>k?g.lineTo(X(k),Y(p-u.un[0])):g.moveTo(X(k),Y(p-u.un[0])));g.stroke();g.lineWidth=1;
 V.txt(g,'grey: true offset; orange: recovered from the gates',12,22,{f:'12px system-ui'});$('info').innerHTML='<b>max recovery error '+u.e.toExponential(2)+'</b>'+(st>PI?' : above pi the gates alias.':' : below pi the gates recover the path.');}
$('ph').oninput=draw;$('st').oninput=draw;draw();
""")

# ---------------------------------------------------------------------------------------------------------- 2 the n-ball as offset
P("canvas2d_po_ball_phases.html", "The unit n-ball volume read as an offset",
  "Reading A: the volume V_n is the offset; its gate sits on the unit circle. The disk lands on -1; the 3-ball on a cube root of unity.",
  """<div class="card"><div class="row"><canvas id="c1"></canvas><canvas id="c2"></canvas></div><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "left: the volume V_n of the unit ball in n dimensions (curve) with the point (n = 0), line (1), disk (2), 3-ball, 4-ball, 5-ball (the peak), 6-, 8-, 16- and 24-ball marked; right: the gate exp(i V_n) of each, on the unit circle."),
    ("How to read it", "hover a marked point for its n, V_n and gate. The gold marker on the circle at -1 is the disk (V_2 = pi); the two blue markers at 120 and 240 degrees are the 3-ball (V_3 = 4 pi/3 = 240 degrees)."),
    ("What it shows", "the disk's gate is -1 (the SIGN gate); the 3-ball's gate is a primitive cube root of unity; V_2/V_1 = V_4/V_2 = pi/2 exactly while V_8/V_4 = pi^2/12; and V_n / V_(n-2) = 2 pi / n."),
    ("What it does not show", "that a volume is an angle: reading V_n as an offset in radians is a reading taken from the repository's records (ASSIGNED), not a theorem. The same number in turns would give a different gate."),
    ("Numbers to check", "V_2 = 3.14159, V_3 = 4.18879, V_4 = 4.93480, V_5 = 5.26379 (the maximum), V_8 = 4.05871, V_16 = 0.23533, V_24 = 0.0019296; phi_ZD = V_24 - V_16 = -0.233401 (the page recomputes V_n with its own Gamma and compares with the engine).")),
  r"""
D.ball.forEach(b=>V.check('V_'+b.n,V.close(Vn(b.n),b.V,1e-10),Vn(b.n)));
V.check('V_2/V_1 = pi/2',V.close(Vn(2)/Vn(1),PI/2,1e-12));V.check('V_4/V_2 = pi/2',V.close(Vn(4)/Vn(2),PI/2,1e-12));V.check('V_8/V_4 = pi^2/12',V.close(Vn(8)/Vn(4),PI*PI/12,1e-12));
let lw=0;for(let n=2;n<=24;n++)lw=Math.max(lw,Math.abs(Vn(n)/Vn(n-2)-TWO_PI/n));V.check('V_n / V_(n-2) = 2 pi / n, n = 2..24',lw<1e-10,lw);
V.check('phi_ZD = V_24 - V_16',V.close(Vn(24)-Vn(16),D.ratios.phi_ZD,1e-9));
const g3=[Math.cos(Vn(3)),Math.sin(Vn(3))],cube=cmul(cmul(g3,g3),g3);V.check('3-ball gate cubed = 1',Math.hypot(cube[0]-1,cube[1])<1e-12);V.check('disk gate = -1',Math.hypot(Math.cos(Vn(2))+1,Math.sin(Vn(2)))<1e-12);
const names={0:'point',1:'line',2:'disk',3:'3-ball',4:'4-ball',5:'5-ball (peak)',6:'6-ball',8:'8-ball',16:'16-ball',24:'24-ball'},c1=$('c1'),c2=$('c2'),pts=[];
let g=V.fit(c1,460,380);const L=50,T=20,W=390,H=310;g.clearRect(0,0,460,380);V.line(g,L,T+H,L+W,T+H,css('--line'));V.line(g,L,T,L,T+H,css('--line'));
const X=n=>L+n/24*W,Y=v=>T+H-v/5.5*H;g.strokeStyle=css('--mut');g.lineWidth=2;g.beginPath();for(let k=0;k<=240;k++){const n=k/10;k?g.lineTo(X(n),Y(Vn(n))):g.moveTo(X(n),Y(Vn(n)));}g.stroke();g.lineWidth=1;
D.ball.forEach((b,i)=>{const x=X(b.n),y=Y(Vn(b.n)),c=b.n===2?'#c9a227':b.n===3?'#3b6fd8':V.PAL[i%8];V.dot(g,x,y,6,c);pts.push([x,y,b]);V.txt(g,String(b.n),x-4,T+H+16,{f:'11px system-ui'});});
V.txt(g,'V_n against n (volume of the unit n-ball)',L,14,{f:'12px system-ui'});V.txt(g,'n',L+W+6,T+H+4,{c:css('--mut')});
g=V.fit(c2,380,380);g.clearRect(0,0,380,380);const cx=190,cy=190,R=150;circ(g,cx,cy,R,css('--fg'),2);V.line(g,cx-R-8,cy,cx+R+8,cy,css('--line'));V.line(g,cx,cy-R-8,cx,cy+R+8,css('--line'));
D.ball.forEach((b,i)=>{const v=Vn(b.n),x=cx+R*Math.cos(v),y=cy-R*Math.sin(v),c=b.n===2?'#c9a227':b.n===3?'#3b6fd8':V.PAL[i%8];V.dot(g,x,y,6,c);V.txt(g,String(b.n),x+8*Math.cos(v)-4,y-8*Math.sin(v)+4,{f:'11px system-ui'});});
V.txt(g,'gates exp(i V_n): disk at -1, 3-ball at 240 deg',12,18,{f:'12px system-ui'});
V.tip(c1,(x,y)=>{for(const [px,py,b] of pts)if(Math.hypot(x-px,y-py)<9)return '<b>n = '+b.n+' ('+names[b.n]+')</b><br>V_n = '+Vn(b.n).toFixed(6)+'<br>gate = ('+Math.cos(Vn(b.n)).toFixed(4)+', '+Math.sin(Vn(b.n)).toFixed(4)+')';return null;});
$('info').innerHTML='<b>V_2/V_1 = V_4/V_2 = pi/2 = '+(Vn(2)/Vn(1)).toFixed(6)+'</b>, then V_8/V_4 = pi^2/12 = '+(Vn(8)/Vn(4)).toFixed(6)+'. Reading A is ASSIGNED: the volume is used as an angle in radians.';
""")

# ---------------------------------------------------------------------------------------------------------- 3 triangles
P("canvas2d_po_triangles.html", "A triangle's offset is its angle sum",
  "Reading B: pi for a flat triangle, pi plus the area on the unit sphere. The gate of the flat triangle is -1.",
  """<div class="card"><div class="row"><label>blend: engine triangle to octant <input type="range" id="bl" min="0" max="100" value="0"></label><span id="bv"></span><label>view <input type="range" id="vw" min="0" max="628" value="60"></label></div><div class="row"><canvas id="c1"></canvas><canvas id="c2"></canvas></div><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "left: a spherical triangle on the unit sphere (orthographic view; rotate with the view slider) whose vertices blend from the engine's seeded triangle to the octant (three right angles); right: a flat triangle (the engine's seeded points)."),
    ("How to read it", "move the blend slider to 100: the three angles become 90, 90, 90 degrees, the angle sum 3 pi/2 and the excess pi/2 = 4 pi/8, the area of one octant. The readout gives the sum, pi plus the area, and the gate exp(i sum)."),
    ("What it shows", "the flat triangle's angle sum is pi (gate -1); on the unit sphere the angle sum is pi plus the area (L'Huilier), so the triangle's offset exceeds pi by its area; the octant's gate is -i."),
    ("What it does not show", "the hyperbolic case: an ideal hyperbolic triangle has angle sum 0 (deficit pi, gate 1), which is cited from Lambert and not computed here."),
    ("Numbers to check", "flat: angle sum = pi; octant: 3 pi/2 = 4.712389, excess 1.570796; the engine's seeded spherical triangle: angle sum 3.285494 = pi + area (the page recomputes both and compares).")),
  r"""
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],unit=v=>{const n=Math.sqrt(dot(v,v));return v.map(x=>x/n);},sub=(a,b)=>a.map((x,i)=>x-b[i]);
function angAt(p,q,r){const t1=sub(q,p.map(x=>x*dot(p,q))),t2=sub(r,p.map(x=>x*dot(p,r)));return Math.acos(Math.max(-1,Math.min(1,dot(t1,t2)/Math.sqrt(dot(t1,t1)*dot(t2,t2)))));}
function tri(vs){const [A,B,C]=vs,sum=angAt(A,B,C)+angAt(B,C,A)+angAt(C,A,B),a=Math.acos(dot(B,C)),b=Math.acos(dot(C,A)),c=Math.acos(dot(A,B)),s=(a+b+c)/2,
 area=4*Math.atan(Math.sqrt(Math.max(0,Math.tan(s/2)*Math.tan((s-a)/2)*Math.tan((s-b)/2)*Math.tan((s-c)/2))));return {sum,area};}
const T0=D.tri.verts.map(unit),OCT=[[1,0,0],[0,1,0],[0,0,1]];
const r0=tri(T0);V.check('seeded spherical triangle: angle sum',V.close(r0.sum,D.tri.sphere_sum,1e-9),r0.sum);V.check('seeded spherical triangle: area = sum - pi',V.close(r0.area,D.tri.sphere_area,1e-9),r0.area);
const ro=tri(OCT);V.check('octant angle sum = 3 pi/2',V.close(ro.sum,D.tri.octant_sum,1e-12)&&V.close(ro.sum,1.5*PI,1e-12),ro.sum);V.check('octant area = 4 pi/8',V.close(ro.area,PI/2,1e-12),ro.area);
const P0=D.tri.euclid_pts,ea=(a,b,c)=>Math.abs(Math.atan2((c[1]-a[1])*(b[0]-a[0])-(c[0]-a[0])*(b[1]-a[1]),(c[0]-a[0])*(b[0]-a[0])+(c[1]-a[1])*(b[1]-a[1])));
const es=ea(P0[0],P0[1],P0[2])+ea(P0[1],P0[2],P0[0])+ea(P0[2],P0[0],P0[1]);V.check('flat triangle: angle sum = pi',Math.abs(es-PI)<1e-12&&V.close(es,D.tri.euclid_sum,1e-12),es);
const c1=$('c1'),c2=$('c2');
function draw(){const t=+$('bl').value/100,vw=+$('vw').value/100;$('bv').textContent=' = '+t.toFixed(2);const vs=T0.map((v,i)=>unit(v.map((x,k)=>(1-t)*x+t*OCT[i][k]))),r=tri(vs);
 let g=V.fit(c1,420,420);g.clearRect(0,0,420,420);const cx=210,cy=210,R=170,cv=Math.cos(vw),sv=Math.sin(vw),pr=p=>{const x=p[0]*cv-p[1]*sv,y=p[0]*sv+p[1]*cv,z=p[2];return [cx+R*x,cy-R*(z*0.8+y*0.35),y];};
 circ(g,cx,cy,R,css('--fg'),2);for(let k=0;k<3;k++){const m=[];for(let q=0;q<=64;q++){const a=q/64*TWO_PI;m.push(k===0?[Math.cos(a),Math.sin(a),0]:k===1?[Math.cos(a),0,Math.sin(a)]:[0,Math.cos(a),Math.sin(a)]);}
  g.strokeStyle=css('--line');g.beginPath();m.forEach((p,i)=>{const q=pr(p);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();}
 g.fillStyle='rgba(217,98,43,0.25)';g.strokeStyle='#d9622b';g.lineWidth=2.5;g.beginPath();for(let e=0;e<3;e++){const a=vs[e],b=vs[(e+1)%3];for(let q=0;q<=40;q++){const f=q/40,p=unit(a.map((x,k)=>(1-f)*x+f*b[k])),s=pr(p);(e===0&&q===0)?g.moveTo(s[0],s[1]):g.lineTo(s[0],s[1]);}}g.closePath();g.fill();g.stroke();g.lineWidth=1;
 vs.forEach((v,i)=>{const s=pr(v);V.dot(g,s[0],s[1],6,V.PAL[i]);V.txt(g,'ABC'[i],s[0]+8,s[1]-8,{f:'bold 13px system-ui'});});
 V.txt(g,'unit sphere: angle sum '+r.sum.toFixed(5)+' = pi + area '+(Math.PI+r.area).toFixed(5),10,20,{f:'12px system-ui'});
 g=V.fit(c2,420,420);g.clearRect(0,0,420,420);const X=p=>40+p[0]*340,Y=p=>380-p[1]*340;g.fillStyle='rgba(59,111,216,0.2)';g.strokeStyle='#3b6fd8';g.lineWidth=2.5;g.beginPath();P0.forEach((p,i)=>i?g.lineTo(X(p),Y(p)):g.moveTo(X(p),Y(p)));g.closePath();g.fill();g.stroke();g.lineWidth=1;
 P0.forEach((p,i)=>{V.dot(g,X(p),Y(p),6,V.PAL[i]);V.txt(g,'ABC'[i],X(p)+8,Y(p)-8,{f:'bold 13px system-ui'});});V.txt(g,'flat triangle: angle sum '+es.toFixed(6)+' = pi',10,20,{f:'12px system-ui'});
 $('info').innerHTML='<b>spherical: sum '+r.sum.toFixed(5)+', excess '+(r.sum-PI).toFixed(5)+' = area '+r.area.toFixed(5)+', gate exp(i sum) = ('+Math.cos(r.sum).toFixed(4)+', '+Math.sin(r.sum).toFixed(4)+')</b> . flat: gate = ('+Math.cos(es).toFixed(4)+', '+Math.sin(es).toFixed(4)+') = -1.';}
$('bl').oninput=draw;$('vw').oninput=draw;draw();
""")

# ---------------------------------------------------------------------------------------------------------- 4 lineage
P("canvas2d_po_lineage.html", "Lineage: the gate and the arena change are tier-0 maps",
  "In log-polar coordinates (u = ln r, theta) the gate adds to theta, the arena change adds to u, and the circle inversion reflects u. The gate is the arena change turned by a quarter turn.",
  """<div class="card"><div class="row"><label>offset phi <input type="range" id="ph" min="-314" max="314" value="70"></label><span id="pv"></span><label>arena factor lambda <input type="range" id="la" min="-100" max="100" value="30"></label><span id="lv"></span>
<label><input type="checkbox" id="iv"> circle inversion about R = 1/sqrt 2</label></div><div class="row"><canvas id="c1"></canvas><canvas id="c2"></canvas></div><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "left: a polar grid in the plane and its image under the gate (rotation by phi), the arena change (scaling by lambda) and, if ticked, the circle inversion z -> R^2 / conj(z); right: the same grid in log-polar coordinates (u = ln r across, theta up), where every one of these is a translation or a reflection."),
    ("How to read it", "drag phi: the image rotates; in the right panel it slides up. Drag lambda: it scales; in the right panel it slides across. Tick the inversion: in the right panel the picture mirrors across the vertical line u = ln R and does not change in theta."),
    ("What it shows", "gate = ADD on theta, arena change = ADD on u, inversion = SIGN o ADD on u (all tier 0); gate and arena commute; the inversion leaves the gate alone and inverts the arena change (lambda -> 1/lambda); in the log plane w = ln z the quarter turn J (w -> i w) turns the arena change into the gate: J A_lambda J^-1 = G_(ln lambda), J squared = -1."),
    ("What it does not show", "that the tier assignment is the only reading: it is the reading under test (labelled THEORETICAL:CALCULATED). The holomorphic inversion z -> R^2/z (with a flip of theta) is a different map and flips the gate."),
    ("Numbers to check", "twelve seeded points are mapped by the page and compared with the engine to 1e-12 for the gate, the arena change, the circle inversion and the holomorphic inversion; the relations I G I = G, I A I = A^-1 and G A = A G hold to 1e-12.")),
  r"""
const R=D.lineage.R,gt=(z,p)=>cmul([Math.cos(p),Math.sin(p)],z),ar=(z,s)=>[s*z[0],s*z[1]],iv=z=>{const d=z[0]*z[0]+z[1]*z[1];return [R*R*z[0]/d,R*R*z[1]/d];},ih=z=>{const d=z[0]*z[0]+z[1]*z[1];return [R*R*z[0]/d,-R*R*z[1]/d];};
let e1=0,e2=0,e3=0,e4=0,e5=0,e6=0,e7=0;const lp=(z,p,s,inv)=>{let u=Math.log(Math.hypot(z[0],z[1])),th=Math.atan2(z[1],z[0]);if(inv)u=2*Math.log(R)-u;u+=Math.log(s);th+=p;return cexp([u,th]);};
D.lineage.pts.forEach(o=>{const z=o.z,n=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);e1=Math.max(e1,n(gt(z,D.lineage.phi),o.gate));e2=Math.max(e2,n(ar(z,D.lineage.lam),o.arena));e3=Math.max(e3,n(iv(z),o.inv));e4=Math.max(e4,n(ih(z),o.invh));
 e5=Math.max(e5,n(lp(z,D.lineage.phi,1,false),o.gate)+n(lp(z,0,D.lineage.lam,false),o.arena)+n(lp(z,0,1,true),o.inv));e6=Math.max(e6,n(iv(gt(iv(z),D.lineage.phi)),gt(z,D.lineage.phi))+n(iv(ar(iv(z),D.lineage.lam)),ar(z,1/D.lineage.lam)));e7=Math.max(e7,n(gt(ar(z,D.lineage.lam),D.lineage.phi),ar(gt(z,D.lineage.phi),D.lineage.lam)));});
V.check('gate against the engine',e1<1e-12,e1);V.check('arena change against the engine',e2<1e-12,e2);V.check('circle inversion against the engine',e3<1e-12,e3);V.check('holomorphic inversion against the engine',e4<1e-12,e4);
V.check('log-polar maps equal the plane maps',e5<1e-12,e5);V.check('I G I = G and I A I = A^-1',e6<1e-12,e6);V.check('G A = A G',e7<1e-12,e7);
let eJ=0;for(let k=0;k<200;k++){const w=[Math.sin(k*1.3),Math.cos(k*0.7)],lam=2.5,Jm=x=>cmul([0,1],x),Ji=x=>cmul([0,-1],x),a=Jm([Ji(w)[0]+Math.log(lam),Ji(w)[1]]),b=[w[0],w[1]+Math.log(lam)];eJ=Math.max(eJ,Math.hypot(a[0]-b[0],a[1]-b[1]),Math.hypot(Jm(Jm(w))[0]+w[0],Jm(Jm(w))[1]+w[1]));}V.check('J A J^-1 = G_(ln lambda) and J^2 = -1',eJ<1e-12,eJ);
const grid=[];for(let i=1;i<=6;i++)for(let k=0;k<24;k++)grid.push([0.35*i*Math.cos(k/24*TWO_PI+0.1),0.35*i*Math.sin(k/24*TWO_PI+0.1)]);
const c1=$('c1'),c2=$('c2');
function draw(){const p=+$('ph').value/100,s=Math.exp(+$('la').value/100*1.2),inv=$('iv').checked;$('pv').textContent=' = '+p.toFixed(2);$('lv').textContent=' = '+s.toFixed(3);
 let g=V.fit(c1,430,430);g.clearRect(0,0,430,430);const cx=215,cy=215,S=80;V.line(g,0,cy,430,cy,css('--line'));V.line(g,cx,0,cx,430,css('--line'));circ(g,cx,cy,S*R,css('--mut'),1.5);
 grid.forEach((z,i)=>{V.dot(g,cx+S*z[0],cy-S*z[1],2.5,css('--line'));let w=gt(ar(z,s),p);if(inv)w=iv(w);V.dot(g,cx+S*w[0],cy-S*w[1],3,V.PAL[(i/24|0)%8]);});V.txt(g,'plane: grey = grid, colour = image; grey circle: |z| = R',10,18,{f:'12px system-ui'});
 g=V.fit(c2,430,430);g.clearRect(0,0,430,430);const U=u=>215+u*55,T=th=>215-th*55;V.line(g,0,215,430,215,css('--line'));V.line(g,215,0,215,430,css('--line'));V.line(g,U(Math.log(R)),0,U(Math.log(R)),430,css('--mut'),1,[4,4]);
 grid.forEach((z,i)=>{const u=Math.log(Math.hypot(z[0],z[1])),th=Math.atan2(z[1],z[0]);V.dot(g,U(u),T(th),2.5,css('--line'));let u2=u,t2=th;if(inv)u2=2*Math.log(R)-u2;u2+=Math.log(s);t2+=p;t2=wrap(t2);V.dot(g,U(u2),T(t2),3,V.PAL[(i/24|0)%8]);});
 V.txt(g,'log-polar (u across, theta up): gate slides up, arena slides across, inversion mirrors u about the dashed line u = ln R',10,18,{f:'11px system-ui'});
 $('info').innerHTML='<b>gate = ADD('+p.toFixed(2)+') on theta; arena = ADD(ln '+s.toFixed(3)+' = '+Math.log(s).toFixed(3)+') on u'+(inv?'; inversion = SIGN o ADD on u':'')+'</b> . All three are tier-0 maps; in the log plane J turns the arena change into the gate.';}
$('ph').oninput=draw;$('la').oninput=draw;$('iv').onchange=draw;draw();
""")

# ---------------------------------------------------------------------------------------------------------- 5 phase scaling
P("canvas2d_po_phase_scaling.html", "The scalar phase scaling function",
  "V(lambda r) = lambda^s V(r): at complex dimension s = sigma + i t the scaling has modulus lambda^sigma and phase t ln(lambda). On the critical line the volume's offset is -theta(t) - arctan(2t).",
  """<div class="card"><div class="row"><label>sigma <input type="range" id="sg" min="0" max="200" value="50"></label><span id="sv"></span><label>t <input type="range" id="tt" min="0" max="600" value="141"></label><span id="tv"></span></div><div class="row"><canvas id="c1"></canvas><canvas id="c2"></canvas></div><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "left: the factor lambda^s as lambda runs from 1 to 4, drawn in the complex plane: a spiral whose size grows as lambda^sigma and whose angle advances by t ln(lambda); right: on the critical line (sigma = 1/2) the phase of the n-ball volume V_(1/2+it) (blue) and the curve -theta(t) - arctan(2t) (orange), which lie on each other, up to t = 60."),
    ("How to read it", "drag sigma: the spiral's growth changes; drag t: it winds faster. The marker sits at lambda = 2.5: its modulus is lambda^sigma and its angle t ln(2.5). On the right, the black dots are the offset at the first five zeta zeros."),
    ("What it shows", "the arena change at an imaginary dimension is a phase gate: the scalar phase scaling function is t ln(lambda); the phase of the normalising constant V_s on the critical line is -theta(t) - arctan(2t), and the arctan tends to pi/2 from below."),
    ("What it does not show", "that the pi/2 here is the 'H/4 = pi/2' step of the repository's Phase 8 page: the arithmetic is shown, the identification is not. Nor does it say anything about the zeros beyond where the curve is evaluated."),
    ("Numbers to check", "at s = 1/2 + 14.1347i and lambda = 2.5: modulus 1.581139 (= lambda^(1/2)), phase 0.385147 = t ln(lambda) (mod 2 pi); the offset of V_s at the first zero is 0.193233. The page computes complex Gamma itself (Lanczos) and compares seven dimensions with the engine's 30-digit values.")),
  r"""
D.complex.forEach(o=>{const l=lnV([o.sigma,o.t]);V.check('ln|V_s|  s = '+o.sigma+' + '+o.t+'i',V.close(l[0],o.lnabs,1e-9),l[0]);V.check('arg V_s  s = '+o.sigma+' + '+o.t+'i',Math.abs(wrap(l[1]-o.arg))<1e-8,wrap(l[1]-o.arg));
 if(o.sigma===0.5)V.check('-theta(t) - arctan(2t) = arg V_s, t = '+o.t,Math.abs(wrap(-theta(o.t)-Math.atan(2*o.t)-l[1]))<1e-8,wrap(-theta(o.t)-Math.atan(2*o.t)-l[1]));V.check('theta(t) against the engine, t = '+o.t,Math.abs(wrap(theta(o.t)-o.theta))<1e-8,wrap(theta(o.t)-o.theta));});
const sc=D.scaling,lamS=sc.lam,rS=Math.pow(lamS,sc.sigma),phS=sc.t*Math.log(lamS);V.check('scaling modulus lambda^sigma',V.close(rS,sc.modulus,1e-9),rS);V.check('scaling phase t ln lambda (mod 2 pi)',Math.abs(wrap(phS-sc.phase))<1e-8,wrap(phS-sc.phase));
const lam0=2.5,s0=[0.5,14.134725141734693],V1=lnV(s0),V2=(()=>{const a=lnV(s0);return [a[0]+s0[0]*Math.log(3*lam0)-s0[0]*Math.log(3),a[1]+s0[1]*Math.log(3*lam0)-s0[1]*Math.log(3)];})();
V.check('V(lambda r)/V(r) = lambda^s at the first zero',Math.abs(wrap(V2[1]-V1[1]-s0[1]*Math.log(lam0)))<1e-12&&V.close(Math.exp(V2[0]-V1[0]),Math.pow(lam0,s0[0]),1e-12));
const zeros=[14.134725141734693,21.022039638771555,25.010857580145688,30.42487612585951,32.93506158773919],c1=$('c1'),c2=$('c2');
function draw(){const sg=+$('sg').value/100,t=+$('tt').value/10;$('sv').textContent=' = '+sg.toFixed(2);$('tv').textContent=' = '+t.toFixed(1);
 let g=V.fit(c1,430,430);g.clearRect(0,0,430,430);const cx=215,cy=215,S=40;V.line(g,0,cy,430,cy,css('--line'));V.line(g,cx,0,cx,430,css('--line'));g.strokeStyle='#3b6fd8';g.lineWidth=2;g.beginPath();
 for(let k=0;k<=300;k++){const l=1+3*k/300,r=Math.pow(l,sg),a=t*Math.log(l),x=cx+S*r*Math.cos(a)*0.5,y=cy-S*r*Math.sin(a)*0.5;k?g.lineTo(x,y):g.moveTo(x,y);}g.stroke();g.lineWidth=1;
 const r=Math.pow(lam0,sg),a=t*Math.log(lam0);V.dot(g,cx+S*r*Math.cos(a)*0.5,cy-S*r*Math.sin(a)*0.5,7,'#d9622b');V.txt(g,'lambda^s for lambda = 1..4; the dot: lambda = 2.5',10,18,{f:'12px system-ui'});
 g=V.fit(c2,430,430);g.clearRect(0,0,430,430);const L=40,Tp=30,W=380,H=340,X=tt=>L+tt/60*W,Y=v=>Tp+H/2-v/(2*PI)*H*0.9*0.5*2/2;V.line(g,L,Tp+H/2,L+W,Tp+H/2,css('--line'));
 const f1=[],f2=[];for(let k=0;k<=240;k++){const tt=k/4;const a=lnV([0.5,tt])[1];f1.push([X(tt),Y(wrap(a))]);f2.push([X(tt),Y(wrap(-theta(tt)-Math.atan(2*tt)))]);}
 g.fillStyle='#3b6fd8';f1.forEach(p=>g.fillRect(p[0]-1.5,p[1]-1.5,3,3));g.fillStyle='#d9622b';f2.forEach(p=>g.fillRect(p[0]-0.8,p[1]-0.8,1.6,1.6));zeros.forEach(z=>{const v=wrap(lnV([0.5,z])[1]);V.dot(g,X(z),Y(v),4,'#000');});
 V.line(g,X(t),Tp,X(t),Tp+H,css('--mut'),1,[3,3]);V.txt(g,'arg V_(1/2+it) (blue) and -theta(t) - arctan(2t) (orange), wrapped to (-pi, pi]; black: the first five zeta zeros',10,18,{f:'11px system-ui'});
 $('info').innerHTML='<b>at lambda = 2.5: modulus '+r.toFixed(4)+' = lambda^'+sg.toFixed(2)+', phase '+wrap(a).toFixed(4)+' = t ln(lambda) (mod 2 pi)</b> . critical line at t = '+t.toFixed(1)+': offset '+wrap(lnV([0.5,t])[1]).toFixed(4)+'.';}
$('sg').oninput=draw;$('tt').oninput=draw;draw();
""")

# ---------------------------------------------------------------------------------------------------------- 6 the tower
P("canvas2d_po_tower.html", "The gate in the sedenions: where it stops being an isometry",
  "G(phi) = left multiplication by cos(phi) + sin(phi) u. Orthogonal for an octonion unit; for a zero divisor four singular values collapse to |cos phi|.",
  """<div class="card"><div class="row"><label>direction u <select id="dir"><option value="e1">e1 (an octonion unit: control)</option><option value="random">random unit imaginary</option><option value="zero_divisor" selected>zero divisor (e1 + e10)/sqrt 2</option></select></label>
<label>phi <input type="range" id="ph" min="0" max="314" value="70"></label><span id="pv"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What you are looking at", "the sixteen singular values of the 16 x 16 matrix G(phi) (bars, largest first), the |cos phi| line, and the value the law predicts for each (white ticks): sqrt(1 + sin^2(phi) (s^2 - 1)), s a singular value of L_u. The matrix is built in the page from the Cayley-Dickson table baked from the engine."),
    ("How to read it", "choose the control e1: all sixteen bars are 1 (an isometry). Choose the zero divisor and drag phi: four bars fall to |cos phi|, the others spread above and below 1; at phi = pi/2 the matrix has rank 12; at phi = pi (the SIGN gate) every bar is 1 again."),
    ("What it shows", "G^T G = I + sin^2(phi) (L_u^T L_u - I): the orthogonality defect is the defect of L_u itself, scaled by sin^2(phi). It vanishes for composition units (R, C, H, O), grows for a zero divisor (s in {0, 1, sqrt 2}), and vanishes at phi = 0 and phi = pi for every direction."),
    ("What it does not show", "any physical process: this is the algebra. The Hilbert-Schmidt product tr(G(a)^T G(b))/16 = cos(a - b) holds in every direction (tr L_u^T L_u = 16), so the defect is invisible to it; that is stated, not drawn."),
    ("Numbers to check", "for the zero divisor at phi = 0.7: |cos phi| = 0.7648 (four singular values), maximum singular value 1.1895, rank at pi/2 = 12; for e1 the defect is 2e-17. The page diagonalises G^T G by Jacobi iteration and compares all sixteen singular values with the engine for three directions at five offsets.")),
  r"""
const dirs=Object.keys(D.tower);
dirs.forEach(k=>{const tw=D.tower[k];const su=svals(Lmat(tw.u));V.check('singular values of L_u, '+k,su.every((v,i)=>Math.abs(v-tw.sv_u[i])<1e-8),Math.max(...su.map((v,i)=>Math.abs(v-tw.sv_u[i]))));
 tw.rows.forEach(r=>{const G=gateMat(tw.u,r.phi),sv=svals(G),d=Math.max(...(()=>{const M=matmulT(G,G),o=[];for(let i=0;i<16;i++)for(let j=0;j<16;j++)o.push(Math.abs(M[i][j]-(i===j?1:0)));return o;})());
  V.check(k+', phi = '+r.phi.toFixed(3)+': sixteen singular values',sv.every((v,i)=>Math.abs(v-r.sv[i])<1e-8),Math.max(...sv.map((v,i)=>Math.abs(v-r.sv[i]))));V.check(k+', phi = '+r.phi.toFixed(3)+': orthogonality defect',Math.abs(d-r.defect)<1e-8,d);
  const law=su.map(s=>Math.sqrt(1+Math.sin(r.phi)**2*(s*s-1))).sort((a,b)=>b-a);V.check(k+', phi = '+r.phi.toFixed(3)+': the defect law',law.every((v,i)=>Math.abs(v-sv[i])<1e-8),Math.max(...law.map((v,i)=>Math.abs(v-sv[i]))));});});
const cv=$('cv');
function draw(){const k=$('dir').value,tw=D.tower[k],p=+$('ph').value/100,G=gateMat(tw.u,p),sv=svals(G),su=svals(Lmat(tw.u)),law=su.map(s=>Math.sqrt(1+Math.sin(p)**2*(s*s-1))).sort((a,b)=>b-a),M=matmulT(G,G);let d=0;for(let i=0;i<16;i++)for(let j=0;j<16;j++)d=Math.max(d,Math.abs(M[i][j]-(i===j?1:0)));
 $('pv').textContent=' = '+p.toFixed(2)+'  (cos = '+Math.cos(p).toFixed(4)+')';const g=V.fit(cv,800,360),L=50,T=30,W=720,H=290,Y=v=>T+H-v/1.6*H;g.clearRect(0,0,800,360);V.line(g,L,T+H,L+W,T+H,css('--line'));V.line(g,L,Y(1),L+W,Y(1),css('--mut'),1,[4,4]);V.line(g,L,Y(Math.abs(Math.cos(p))),L+W,Y(Math.abs(Math.cos(p))),'#d9622b',1.5,[6,3]);
 sv.forEach((v,i)=>{const x=L+8+i*44;g.fillStyle=V.PAL[i%8];g.fillRect(x,Y(v),30,T+H-Y(v));g.fillStyle=css('--fg');g.fillRect(x-3,Y(law[i])-1,36,2.5);});
 V.txt(g,'singular values of G(phi), largest first; dashed: 1 and |cos phi|; ticks: the law',10,18,{f:'12px system-ui'});
 const nc=sv.filter(v=>Math.abs(v-Math.abs(Math.cos(p)))<1e-6).length,rk=svals(gateMat(tw.u,PI/2)).filter(v=>v>1e-9).length;
 $('info').innerHTML='<b>orthogonality defect max|G^T G - I| = '+d.toExponential(2)+'</b> . singular values equal to |cos phi|: '+nc+' . rank at phi = pi/2: '+rk+' . range '+sv[15].toFixed(4)+' to '+sv[0].toFixed(4)+' . law error '+Math.max(...law.map((v,i)=>Math.abs(v-sv[i]))).toExponential(1)+'.';}
$('dir').onchange=draw;$('ph').oninput=draw;draw();
""")

emit(HERE, "phase_operator", "The Phase Operator gallery",
     "One object, two depictions: the offset and the gate of G(phi) = exp(phi J). Pictures of the computed facts: the circle and its winding, the unit n-ball volume as an offset, a triangle's angle sum, the tier-0 lineage of the gate and the arena change, the scalar phase scaling function, and the sedenion tower where the gate stops being an isometry.",
     "po_data.js", "PODATA", pages, SOURCES, REFS)
