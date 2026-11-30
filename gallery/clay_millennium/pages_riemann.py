"""The Riemann box of the clay_millennium gallery: the statement and five Canvas 2D pages. Each page: dict(fname, title, sub, body, script, about)."""
from textwrap import dedent

PROBLEM = dict(
    key="riemann", title="1 · The Riemann Hypothesis",
    statement=("The Riemann zeta function ζ(s) = Σ n^(−s) (Re s > 1) continues analytically to the whole complex plane except s = 1. Its non-trivial zeros lie in the critical strip 0 < Re s < 1. "
               "<b>The Riemann Hypothesis: every non-trivial zero has real part ½.</b> (Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/millennium/riemann-hypothesis/", "Clay Mathematics Institute, Riemann Hypothesis"),
    engine="riemann_hypothesis, rh_pi_factor_symmetry, rh_zero_phase, rh_gram_points, rh_flow_sign, rh_hadamard_heartbeat, rh_cayley_equator, rh_ledger",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the Riemann functions (rh_*), the retracted earlier functions kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests: computed results and the specimen tests that pin the retractions"),
    ("https://github.com/michaelrendier/RiemannHypothesisProof/blob/main/paper/PAPER.md", "RiemannHypothesisProof/paper/PAPER.md", "the paper whose computed results the Riemann functions reproduce (sections 3, 6, 7, 11)"),
    ("https://github.com/michaelrendier/RiemannHypothesisProof/blob/main/rhp/ledger.py", "RiemannHypothesisProof/rhp/ledger.py", "the executable ledger of 14 identities, run by rh_ledger"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-012: the retired \"two proofs\" and why they fail"),
]
REFS = [
    ("Clay Mathematics Institute, the Riemann Hypothesis (problem statement).", "https://www.claymath.org/millennium/riemann-hypothesis/"),
    ("matharium, \"Millennium Problems\" slide series (the epicycle picture of the Riemann zeta spiral, slide 1 of 7; a social-media post used as the model for the first page; the pages here are rebuilt from computed data).", None),
    ("B. Riemann (1859), Über die Anzahl der Primzahlen unter einer gegebenen Grösse (cited from the RHP paper's reference list; not re-read for this page).", None),
    ("E. C. Titchmarsh, The Theory of the Riemann Zeta-Function, 2nd ed. (cited from the RHP paper; the Hardy Z function, Gram points, the explicit formula).", None),
    ("H. M. Edwards, Riemann's Zeta Function (cited from the RHP paper; the explicit formula).", None),
    ("H. L. Montgomery (1973), The pair correlation of zeros of the zeta function; A. M. Odlyzko (1987), On the distribution of spacings between zeros of the zeta function (both cited from the RHP paper; the GUE spacing page).", None),
    ("M. V. Berry and J. P. Keating (1999), H = xp and the Riemann zeros (cited from the RHP paper; the open step 4).", None),
]


def card(looking, read, shows, not_shows, numbers):
    return ('<div class="card"><b>About this visual</b>'
            f'<p><b>What you are looking at.</b> {looking}</p><p><b>How to read it.</b> {read}</p>'
            f'<p><b>What it shows.</b> {shows}</p><p><b>What it does not show.</b> {not_shows}</p><p><b>Numbers to check.</b> {numbers}</p></div>')


PAGES = []

# ---------------------------------------------------------------- 1 epicycles
PAGES.append(dict(
    fname="canvas2d_rh_epicycles.html", title="The zeta spiral as epicycles",
    sub="ζ(½ + it) traced as t grows, with the chain of rotating vectors that builds it at each moment (the approximate functional equation).",
    about=card("The curve is ζ(½ + it) for t from 0.5 to the current t, computed in the browser. At the current t the page draws the vectors that add up to it: the forward wheels n^(−½) e^(−it ln n), n ≤ N, then the mirror wheels χ(s) n^(−½) e^(+it ln n), with N = ⌊√(t/2π)⌋ and χ(½ + it) = e^(−2iθ(t)). The tip of the chain is the approximate functional equation's value of ζ; the exact value (Euler–Maclaurin) is the white dot.",
               "Press play, drag t, or zoom. Each grey circle is one wheel; its radius is n^(−½). The number of wheels grows by one each time t passes 2πN². When the white dot passes through the origin, t is a zero. Add the wheels one by one to see how the tip is assembled.",
               "That the winding curve is a sum of prime-indexed rotations (a forward half and a mirror half of equal modulus on the critical line), that the curve passes through the origin at every zero and loops between them, and that the wheel chain (the leading terms only, with no Riemann–Siegel correction) approximates the exact value to the order of 0.2 to 0.5 at these heights.",
               "That the zeros lie on the line: the page draws the line σ = ½ only. It does not locate a zero beyond what the exact computation gives, and the chain is an approximation with a stated error, not an identity.",
               "ζ(½ + 14.1347i) ≈ 0 (the first zero); N = 1 for 2π ≤ t < 25.13, 2 below 56.55, 3 below 100.53 (t = 2πN²); the wheel-chain error against the exact value is 0.31 at t = 14.13, 0.39 at 30, 0.35 at 50, 0.21 at 80, 0.45 at 100 (shown live on the page)."),
    body="""<div class="card"><div class="row"><button id="pl">play</button><label>t <input type="range" id="tt" min="5" max="1000" value="141" style="width:300px"></label><span id="ttv" class="mono"></span>
<label>speed <input type="range" id="sp" min="0" max="100" value="40"></label><label>zoom <input type="range" id="zm" min="20" max="200" value="80"></label><label><input type="checkbox" id="ci" checked> circles</label><label><input type="checkbox" id="ex" checked> exact point</label></div>
<canvas id="cv" width="940" height="560"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),PATH=[];for(let u=.5;u<=100.001;u+=.05){const z=K.zeta(.5,u);PATH.push([u,z[0],z[1]]);}
let t=Q.get('t')?+Q.get('t'):14.13,run=Q.get('play')!=='0'&&!Q.get('t'),last=null;$('tt').value=Math.round(t*10);if(Q.get('zoom'))$('zm').value=+Q.get('zoom')*20;
['tt','zm','ci','ex'].forEach(id=>$(id).oninput=()=>{if(id==='tt')t=+$('tt').value/10;draw();});
$('pl').textContent=run?'pause':'play';$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};
const spOf=()=>Math.pow(10,-1+(+$('sp').value)/100*1.7);
function draw(){const g=K.fit(cv,940,560),cx=470,cy=290,S=+$('zm').value*1.0;g.clearRect(0,0,940,560);$('tt').value=Math.round(t*10);$('ttv').textContent='t = '+t.toFixed(2);
 const X=z=>cx+S*z[0],Y=z=>cy-S*z[1];g.strokeStyle=css('--line');g.beginPath();g.moveTo(0,cy);g.lineTo(940,cy);g.moveTo(cx,0);g.lineTo(cx,560);g.stroke();
 g.strokeStyle=css('--nil');g.lineWidth=1.6;g.beginPath();let first=true;for(const p of PATH){if(p[0]>t)break;const x=cx+S*p[1],y=cy-S*p[2];first?g.moveTo(x,y):g.lineTo(x,y);first=false;}g.stroke();g.lineWidth=1;
 const N=Math.max(1,Math.floor(Math.sqrt(t/(2*PI)))),th=K.theta(Math.max(t,10)),chi=[Math.cos(-2*th),Math.sin(-2*th)];let p=[0,0];const chain=[];
 for(let n=1;n<=N;n++){const a=-t*Math.log(n),m=Math.pow(n,-.5);chain.push([m*Math.cos(a),m*Math.sin(a),n,'A']);}
 for(let n=1;n<=N;n++){const a=t*Math.log(n),m=Math.pow(n,-.5),v=K.cmul(chi,[m*Math.cos(a),m*Math.sin(a)]);chain.push([v[0],v[1],n,'B']);}
 chain.forEach((v,i)=>{const q=[p[0]+v[0],p[1]+v[1]];if($('ci').checked){g.strokeStyle=css('--mut');g.globalAlpha=.55;g.beginPath();g.arc(X(p),Y(p),S*Math.hypot(v[0],v[1]),0,7);g.stroke();g.globalAlpha=1;}
   g.strokeStyle=v[3]==='A'?css('--inv'):css('--ok');g.lineWidth=2.4;g.beginPath();g.moveTo(X(p),Y(p));g.lineTo(X(q),Y(q));g.stroke();g.lineWidth=1;p=q;});
 g.fillStyle=css('--inv');g.beginPath();g.arc(X(p),Y(p),5,0,7);g.fill();const z=K.zeta(.5,t);if($('ex').checked){g.fillStyle=css('--fg');g.beginPath();g.arc(X(z),Y(z),4,0,7);g.fill();}
 g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('blue: the curve ζ(½+it), t from 0.5 · orange: forward wheels n^(−½)e^(−it ln n) · green: mirror wheels χ(s)n^(−½)e^(+it ln n) · white: exact ζ',10,18);
 const err=Math.hypot(p[0]-z[0],p[1]-z[1]),nz=D.riemann.zeros.reduce((b,x)=>Math.abs(x-t)<Math.abs(b-t)?x:b,0);
 $('info').textContent='t = '+t.toFixed(3)+'   wheels per half N = ⌊√(t/2π)⌋ = '+N+'   θ(t) = '+th.toFixed(4)+'\nexact ζ(½+it) = '+z[0].toFixed(5)+(z[1]<0?' − ':' + ')+Math.abs(z[1]).toFixed(5)+'i   |ζ| = '+Math.hypot(z[0],z[1]).toFixed(5)+'\nwheel-chain tip = '+p[0].toFixed(5)+(p[1]<0?' − ':' + ')+Math.abs(p[1]).toFixed(5)+'i   error against the exact value = '+err.toExponential(2)+'\nnearest zero: γ = '+nz.toFixed(4)+' (distance '+Math.abs(nz-t).toFixed(3)+')';}
function tick(ts){if(run){if(last!==null){const dt=Math.min(.1,(ts-last)/1000);t+=dt*spOf()*4;if(t>100)t=.5;}last=ts;draw();}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ---------------------------------------------------------------- 2 landscape
PAGES.append(dict(
    fname="canvas2d_rh_landscape.html", title="The zeta landscape: log |ζ(σ + it)|",
    sub="A rotatable terrain over the critical strip: the zeros are pits, and every pit sits on the line σ = ½.",
    about=card("A terrain whose height is log₁₀ |ζ(σ + it)| over the strip 0 ≤ σ ≤ 1 and 0.5 ≤ t ≤ 60, drawn as a wire mesh (41 × 120 grid computed by mpmath). Gold: the critical line σ = ½. White dots at the floor: the zeros. The height is clipped to [−1.2, 1.0] so the pits read.",
               "Drag to rotate, wheel to zoom. The gizmo (bottom left) shows the three axes: σ, t, and log |ζ|. Use the buttons for the top view (σ across, t up: the zeros fall on one vertical line), the side view along t, and the isometric view. The ridge near σ = 1 at small t is the pole of ζ at s = 1.",
               "That every zero below t = 60 lies on σ = ½ (13 pits on the gold line), that the terrain is symmetric under σ → 1 − σ only after the factor π^(−s/2)Γ(s/2) is included (the page draws |ζ| itself, which is not symmetric: at t = 30, |ζ(0.3 + 30i)| = 0.774 and |ζ(0.7 + 30i)| = 0.566, so the left side is higher), and how the landscape rises away from the critical line.",
               "Anything about zeros above t = 60, or about all zeros: the picture is a finite computation. It does not show the hypothesis, only the region it is about.",
               "13 zeros below t = 60 (14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738, 52.9703, 56.4462, 59.3470); grid values equal log₁₀ |ζ| to 1e-4 (checked on load)."),
    body="""<div class="card"><div class="row"><button id="vi">isometric</button><button id="vt">top</button><button id="vs">side</button><label><input type="checkbox" id="zr" checked> zeros</label><label><input type="checkbox" id="cl" checked> critical line</label></div>
<canvas id="cv" width="940" height="600"></canvas><div class="info mono pre" id="info">drag to rotate · wheel to zoom</div></div>""",
    script=r"""
const cv=$('cv'),R=D.riemann,NS=R.sigmas.length,NT=R.ts.length,HMIN=-1.2,HMAX=1.0;let yaw=-.6,pitch=.9,zoom=1,drag=null;
const V=Q.get('view');if(V==='top'){yaw=0;pitch=1.5707;}if(V==='side'){yaw=1.5707;pitch=.05;}
$('vi').onclick=()=>{yaw=-.6;pitch=.9;draw();};$('vt').onclick=()=>{yaw=0;pitch=1.5707;draw();};$('vs').onclick=()=>{yaw=1.5707;pitch=.05;draw();};$('zr').oninput=draw;$('cl').oninput=draw;
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(.02,Math.min(1.5707,drag[3]+(e.clientY-drag[1])*.008));draw();};cv.onpointerup=()=>drag=null;
cv.onwheel=e=>{e.preventDefault();zoom=Math.max(.5,Math.min(3,zoom*(e.deltaY<0?1.1:1/1.1)));draw();};
const clamp=v=>Math.max(HMIN,Math.min(HMAX,v));
function draw(){const g=K.fit(cv,940,600),S=320*zoom,cx=470,cy=310,cy_=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);g.clearRect(0,0,940,600);
 // world: x = sigma-1/2, y = (t/60-1/2)*1.7 (depth), z = height*0.55
 const proj=(s,t,h)=>{const x=s-.5,y=(t/60-.5)*1.7,z=(h-.1)*.55,u=x*cy_-y*sy,v=x*sy+y*cy_;return[cx+S*u,cy+S*(v*sp-z*cp)*.95,v];};
 const col=(h,sh)=>{const f=(h-HMIN)/(HMAX-HMIN);return 'hsl('+(215-175*f)+',70%,'+Math.max(22,Math.min(70,34+26*f+sh))+'%)';};
 const cells=[];for(let i=0;i+1<NS;i++)for(let j=0;j+1<NT;j++){const m=proj((R.sigmas[i]+R.sigmas[i+1])/2,(R.ts[j]+R.ts[j+1])/2,0);cells.push([i,j,m[2]]);}
 cells.sort((a,b)=>b[2]-a[2]);
 cells.forEach(([i,j])=>{const h=[clamp(R.grid[i][j]),clamp(R.grid[i+1][j]),clamp(R.grid[i+1][j+1]),clamp(R.grid[i][j+1])],pp=[proj(R.sigmas[i],R.ts[j],h[0]),proj(R.sigmas[i+1],R.ts[j],h[1]),proj(R.sigmas[i+1],R.ts[j+1],h[2]),proj(R.sigmas[i],R.ts[j+1],h[3])];
  const a=(h[0]+h[1]+h[2]+h[3])/4,sh=((h[1]+h[2]-h[0]-h[3])*cy_*0+(h[2]+h[3]-h[0]-h[1]))*9;g.fillStyle=col(a,sh);g.strokeStyle='rgba(0,0,0,.14)';g.beginPath();pp.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();g.stroke();});
 if($('cl').checked){g.strokeStyle='#ffd54a';g.lineWidth=2.8;g.beginPath();const i=Math.round(.5/.025);for(let j=0;j<NT;j++){const q=proj(R.sigmas[i],R.ts[j],clamp(R.grid[i][j]));j?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);}g.stroke();g.lineWidth=1;}
 if($('zr').checked)R.zeros.filter(z=>z<=60).forEach(z=>{const a=proj(.5,z,HMIN);g.fillStyle='#fff';g.strokeStyle='#000';g.beginPath();g.arc(a[0],a[1],4,0,7);g.fill();g.stroke();});
 // gizmo (axes of the picture, labelled for this chart)
 const gx=90,gy=548,L=44;g.font='12px system-ui';[['σ →',[1,0,0],[4,14]],['t →',[0,1,0],[6,-4]],['log|ζ| ↑',[0,0,1],[-4,-8]]].forEach(([nm,d,off])=>{const x=d[0],y=d[1]*.6,z=d[2],u=x*cy_-y*sy,v=x*sy+y*cy_,X=gx+L*u,Y=gy+L*(v*sp-z*cp)*.95;g.strokeStyle=css('--fg');g.beginPath();g.moveTo(gx,gy);g.lineTo(X,Y);g.stroke();g.fillStyle=css('--fg');g.fillText(nm,X+off[0],Y+off[1]);});
 g.fillStyle=css('--mut');g.fillText('height = log₁₀|ζ(σ+it)| clipped to ['+HMIN+', '+HMAX+'] · gold: σ = ½ · white dots: the 13 zeros below t = 60 · σ from 0 to 1 across, t from 0.5 to 60',10,18);
 $('info').textContent='yaw '+(yaw*180/PI).toFixed(0)+'°  pitch '+(pitch*180/PI).toFixed(0)+'°  zoom '+zoom.toFixed(2)+'   grid '+NS+' × '+NT+'   (drag to rotate · wheel to zoom)';}
draw();
"""))

# ---------------------------------------------------------------- 3 staircase
PAGES.append(dict(
    fname="canvas2d_rh_staircase.html", title="The prime staircase built from the zeros",
    sub="ψ(x) − x, scaled by √x, rebuilt one zero at a time by the explicit formula.",
    about=card("The black staircase is the exact (ψ(x) − x)/√x, with ψ(x) = Σ ln p over prime powers p^k ≤ x. The orange curve is the explicit formula with the first N zeros: ψ_N(x) = x − Σ_{n≤N} 2√x(½ cos(γₙ ln x) + γₙ sin(γₙ ln x))/(¼ + γₙ²) − ln 2π − ½ ln(1 − x⁻²). Each pair of zeros ±γₙ is one cosine.",
               "Drag N from 0 to 300. At N = 0 only the smooth part is drawn; each added zero adds one oscillation. Press play to add zeros automatically. The error panel shows ψ_N − ψ: the jumps of ψ at prime powers are rebuilt slowly and overshoot (a Gibbs effect), which is why the error stays large near them.",
               "That the primes are the sum of one wave per zero of ζ, with amplitude 1/|ρ| and phase γ ln x, and that every zero on the line gives a tone of envelope √x. The rms error of the unscaled ψ_N − ψ falls as zeros are added (0.62 at 10 zeros to 0.37 at 60 over 5.5 ≤ x ≤ 31.6, measured by the inductive_onset_residual engine); the panel below shows the error divided by √x.",
               "That zeros off the line would show up here: an off-line pair would add a growing or decaying tone (a dilation e^(δu), the divergence detector of RiemannHypothesisProof), which this page does not search for.",
               "ψ(10.5) = 7.8320 exact; ψ_N(10.5) with the smooth part only (N = 0) = 8.6667, with 20 zeros = 7.5841, with 100 zeros = 7.8352 (compared with the Python engine on load)."),
    body="""<div class="card"><div class="row"><button id="pl">play</button><label>zeros N <input type="range" id="nn" min="0" max="300" value="20" style="width:340px"></label><span id="nnv" class="mono"></span><label>x up to <input type="range" id="xm" min="12" max="100" value="40"></label><span id="xmv" class="mono"></span></div>
<canvas id="cv" width="940" height="330"></canvas><canvas id="c2" width="940" height="200"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),c2=$('c2');let run=false,last=null;if(Q.get('n'))$('nn').value=+Q.get('n');if(Q.get('x'))$('xm').value=+Q.get('x');
['nn','xm'].forEach(id=>$(id).oninput=draw);$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};
function draw(){const N=+$('nn').value,xm=+$('xm').value,x0=5;$('nnv').textContent='N = '+N;$('xmv').textContent='x ≤ '+xm;const g=K.fit(cv,940,330),L=50,T=16,W=870,H=280,ym=1.6,X=x=>L+W*(x-x0)/(xm-x0),Y=v=>T+H/2-H/2*v/ym;g.clearRect(0,0,940,330);
 g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.stroke();
 g.strokeStyle=css('--fg');g.lineWidth=1.8;g.beginPath();let first=true,prev=null;for(let i=0;i<=W*2;i++){const x=x0+(xm-x0)*i/(W*2),v=(K.psiExact(x)-x)/Math.sqrt(x);if(!first&&prev!==null)g.lineTo(X(x),Y(prev));g.lineTo(X(x),Y(v));prev=v;first=false;}g.stroke();g.lineWidth=1;
 g.strokeStyle=css('--inv');g.lineWidth=2;g.beginPath();for(let i=0;i<=W;i++){const x=x0+.0003+(xm-x0)*i/W,v=(K.psiN(x,N)-x)/Math.sqrt(x);i?g.lineTo(X(x),Y(v)):g.moveTo(X(x),Y(v));}g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let x=Math.ceil(x0/5)*5;x<=xm;x+=5)g.fillText(x,X(x),T+H+14);g.textAlign='left';g.fillText('(ψ(x) − x)/√x · black: exact, orange: explicit formula with N zeros',L+4,T+12);
 const g2=K.fit(c2,940,200),H2=150,Y2=v=>16+H2/2-H2/2*v/ym;g2.clearRect(0,0,940,200);g2.strokeStyle=css('--line');g2.strokeRect(L,16,W,H2);g2.strokeStyle=css('--bad');g2.beginPath();let se=0,cn=0;
 for(let i=0;i<=W;i++){const x=x0+.0003+(xm-x0)*i/W,e=(K.psiN(x,N)-K.psiExact(x))/Math.sqrt(x);se+=e*e;cn++;i?g2.lineTo(X(x),Y2(e)):g2.moveTo(X(x),Y2(e));}g2.stroke();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('error (ψ_N − ψ)/√x',L+4,28);
 $('info').textContent='N = '+N+' zeros (γ up to '+(N?D.riemann.zeros[Math.min(N,300)-1].toFixed(2):'—')+')   rms error of (ψ_N − ψ)/√x over the window: '+Math.sqrt(se/cn).toFixed(4)+'\nψ_N(10.5) = '+K.psiN(10.5,N).toFixed(4)+'   exact ψ(10.5) = '+K.psiExact(10.5).toFixed(4);}
function tick(ts){if(run){if(last!==null&&ts-last>60){const n=+$('nn').value;$('nn').value=n>=300?0:n+(n<30?1:3);draw();last=ts;}if(last===null)last=ts;}requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ---------------------------------------------------------------- 4 Hardy Z
PAGES.append(dict(
    fname="canvas2d_rh_hardy_z.html", title="The Hardy trace: Z(t), its zeros and the Gram points",
    sub="On the critical line ζ(½ + it) = e^(−iθ(t)) Z(t) with Z real: every sign change of Z is a zero on the line.",
    about=card("Top: the real function Z(t) = e^(iθ(t)) ζ(½ + it) (mpmath), the signed radius of the zeta spiral, with the zeros γₙ marked on the axis and the Gram points gₙ (θ(gₙ) = nπ) as ticks, red where Gram's law (−1)ⁿ Z(gₙ) > 0 fails. Bottom: the zero count N(T) (steps) against θ(T)/π + 1, the smooth part of the Riemann–von Mangoldt formula N(T) = θ(T)/π + 1 + S(T).",
               "Drag the window start and the width. Count the sign changes of Z in the window and compare with N(T) below. A red Gram tick marks an interval between Gram points that does not hold exactly one zero (the first is at g₁₂₆ = 282.45, past this page's range of t ≤ 100, so none appears here).",
               "That sign changes of the real function Z are zeros on the line (a lower bound for the number of line zeros), that the zero count follows θ(T)/π + 1 with a bounded wobble S(T), and that θ(γₙ)/π − (n−1) fluctuates about −½ (mean −0.501 over 30 zeros).",
               "That there are no zeros off the line: Z only sees zeros on it. The count of all zeros in the strip is the argument-principle count N(T), which the page compares against the sign changes; that agreement below the heights computed is what the known verification amounts to, and no more.",
               "Z(30) = 0.5960; the first zeros 14.1347, 21.0220, 25.0109, 30.4249; N(100) = 29 zeros and θ(100)/π + 1 = 29.0024; the engine finds no Gram failure below 282.45 (137 Gram points up to 300, failures at n = 126 and 134)."),
    body="""<div class="card"><div class="row"><label>window start <input type="range" id="t0" min="0" max="80" value="0" style="width:260px"></label><label>width <input type="range" id="wd" min="15" max="100" value="50"></label><label><input type="checkbox" id="gr" checked> Gram points</label><label><input type="checkbox" id="live"> recompute Z in the browser</label></div>
<canvas id="cv" width="940" height="320"></canvas><canvas id="c2" width="940" height="220"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),c2=$('c2'),R=D.riemann;['t0','wd','gr','live'].forEach(id=>$(id).oninput=draw);if(Q.get('t0'))$('t0').value=+Q.get('t0');if(Q.get('wd'))$('wd').value=+Q.get('wd');
const grams=[];{for(let n=0;n<80;n++){let lo=10,hi=105;for(let i=0;i<60;i++){const m=(lo+hi)/2;if(K.theta(m)<n*PI)lo=m;else hi=m;}const g=(lo+hi)/2;if(n>=1&&g>10&&g<=100)grams.push([n,g]);}}
function draw(){const t0=+$('t0').value,wd=+$('wd').value,t1=Math.min(100,t0+wd),g=K.fit(cv,940,320),L=50,T=16,W=870,H=270,X=t=>L+W*(t-t0)/(t1-t0),ym=3.2,Y=v=>T+H/2-H/2*v/ym;g.clearRect(0,0,940,320);
 g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.stroke();g.strokeStyle=css('--nil');g.lineWidth=1.8;g.beginPath();let f=true;
 for(let i=0;i<=W;i++){const t=t0+(t1-t0)*i/W;let v;if($('live').checked&&t>10)v=K.hardyZ(t);else{const k=Math.max(0,Math.min(R.zval.length-1,Math.round(t*10)-1));v=R.zval[k];}f?g.moveTo(X(t),Y(v)):g.lineTo(X(t),Y(v));f=false;}g.stroke();g.lineWidth=1;
 let nz=0;R.zeros.forEach(z=>{if(z>=t0&&z<=t1){nz++;g.fillStyle=css('--fg');g.beginPath();g.arc(X(z),Y(0),3.6,0,7);g.fill();}});
 let nf=0;if($('gr').checked)grams.forEach(([n,gp])=>{if(gp<t0||gp>t1)return;const z=K.hardyZ(gp),bad=((n%2?-1:1)*z)<=0;if(bad)nf++;g.strokeStyle=bad?css('--bad'):css('--ok');g.beginPath();g.moveTo(X(gp),Y(0)-8);g.lineTo(X(gp),Y(0)+8);g.stroke();});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let t=Math.ceil(t0/10)*10;t<=t1;t+=10)g.fillText(t,X(t),T+H+14);g.textAlign='left';g.fillText('Z(t) · dots: zeros · ticks: Gram points (green: Gram’s law holds, red: fails)',L+4,T+12);
 const nlo=R.zeros.filter(z=>z<t0).length,nhi=Math.max(R.zeros.filter(z=>z<=t1).length,K.theta(t1)/PI+1)+1,g2=K.fit(c2,940,220),H2=170,Y2=n=>16+H2-H2*(n-nlo)/(nhi-nlo);g2.clearRect(0,0,940,220);g2.strokeStyle=css('--line');g2.strokeRect(L,16,W,H2);g2.strokeStyle=css('--inv');g2.lineWidth=2;g2.beginPath();let cnt=0;g2.moveTo(X(t0),Y2(R.zeros.filter(z=>z<t0).length));
 R.zeros.forEach(z=>{if(z>=t0&&z<=t1){g2.lineTo(X(z),Y2(cnt+R.zeros.filter(q=>q<t0).length));cnt++;g2.lineTo(X(z),Y2(cnt+R.zeros.filter(q=>q<t0).length));}});g2.lineTo(X(t1),Y2(cnt+R.zeros.filter(q=>q<t0).length));g2.stroke();
 g2.strokeStyle=css('--ok');g2.beginPath();for(let i=0;i<=W;i++){const t=Math.max(t0,10)+(t1-Math.max(t0,10))*i/W,v=K.theta(t)/PI+1;i?g2.lineTo(X(t),Y2(v)):g2.moveTo(X(Math.max(t0,10)),Y2(v));}g2.stroke();g2.lineWidth=1;
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('orange: zero count N(T) · green: θ(T)/π + 1',L+4,28);
 const nt=R.zeros.filter(z=>z<=t1).length;$('info').textContent='window t = '+t0+' … '+t1+'   zeros in the window '+nz+'   Gram failures in the window '+nf+'\nN('+t1+') = '+nt+'   θ('+t1+')/π + 1 = '+(K.theta(t1)/PI+1).toFixed(3)+'   S = N − θ/π − 1 = '+(nt-K.theta(t1)/PI-1).toFixed(3);}
draw();
"""))

# ---------------------------------------------------------------- 5 GUE
PAGES.append(dict(
    fname="canvas2d_rh_gue.html", title="Zero spacings against random matrices",
    sub="The normalised gaps between consecutive zeros repel like the eigenvalues of a random Hermitian matrix.",
    about=card("A histogram of the normalised spacings sₙ = (γₙ₊₁ − γₙ) ln(γₙ/2π)/2π of the first N zeros (mpmath), with the GUE Wigner surmise (32/π²) s² e^(−4s²/π) and the Poisson curve e^(−s) of independent points.",
               "Drag N from 20 to 300. Few spacings fall below 0.3 (repulsion): the histogram follows the GUE curve and rises from zero at s = 0 where Poisson starts at its maximum. The statistics line gives the mean, the variance and the fraction of small gaps.",
               "That the zeros are rigid like a random-matrix spectrum (variance 0.178 for the GUE surmise against 1 for Poisson; the first 300 zeros give 0.134) and not like independent points: the spacing statistics of Montgomery and Odlyzko that suggest the spectral reading of step 4.",
               "That an operator exists: the statistics are what such an operator would have to reproduce, and no self-adjoint operator with this spectrum is constructed (step 4 of the RHP paper is OPEN). The surmise is an approximation to the exact GUE spacing curve, and 300 zeros give a coarse histogram.",
               "First 299 spacings: mean 0.9953, variance 0.1338 (GUE surmise 0.1781, Poisson 1); fraction below 0.3: 0.0067 (GUE surmise 0.0273, Poisson 0.2592)."),
    body="""<div class="card"><div class="row"><label>zeros N <input type="range" id="nn" min="20" max="300" value="300" style="width:340px"></label><span id="nnv" class="mono"></span><label><input type="checkbox" id="gu" checked> GUE surmise</label><label><input type="checkbox" id="po" checked> Poisson</label></div>
<canvas id="cv" width="940" height="420"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');['nn','gu','po'].forEach(id=>$(id).oninput=draw);if(Q.get('n'))$('nn').value=+Q.get('n');
function draw(){const N=+$('nn').value,sp=K.spacings(N),nb=30,bw=.1,h=new Array(nb).fill(0);sp.forEach(s=>{const b=Math.floor(s/bw);if(b>=0&&b<nb)h[b]++;});$('nnv').textContent='N = '+N+' ('+sp.length+' spacings)';
 const g=K.fit(cv,940,420),L=50,T=16,W=870,H=350,ym=1.7,X=s=>L+W*s/(nb*bw),Y=v=>T+H-H*v/ym;g.clearRect(0,0,940,420);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 g.fillStyle=css('--nil');g.globalAlpha=.7;h.forEach((c,i)=>{const d=c/sp.length/bw;g.fillRect(X(i*bw)+1,Y(d),W/nb-2,T+H-Y(d));});g.globalAlpha=1;
 if($('gu').checked){g.strokeStyle=css('--inv');g.lineWidth=2.4;g.beginPath();for(let i=0;i<=300;i++){const s=i*(nb*bw)/300;i?g.lineTo(X(s),Y(K.gue(s))):g.moveTo(X(s),Y(K.gue(s)));}g.stroke();}
 if($('po').checked){g.strokeStyle=css('--bad');g.setLineDash([5,4]);g.beginPath();for(let i=0;i<=300;i++){const s=i*(nb*bw)/300;i?g.lineTo(X(s),Y(K.poisson(s))):g.moveTo(X(s),Y(K.poisson(s)));}g.stroke();g.setLineDash([]);}g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let s=0;s<=3;s+=.5)g.fillText(s.toFixed(1),X(s),T+H+14);g.textAlign='left';g.fillText('normalised spacing s · bars: the zeros · orange: GUE surmise · red dashed: Poisson',L+4,T+12);
 const m=sp.reduce((a,b)=>a+b,0)/sp.length,v=sp.reduce((a,b)=>a+(b-m)**2,0)/sp.length,sm=sp.filter(s=>s<.3).length/sp.length;
 let gv=0,gm=0;for(let i=0;i<6000;i++){const s=(i+.5)*5/6000;gm+=s*K.gue(s)*5/6000;}for(let i=0;i<6000;i++){const s=(i+.5)*5/6000;gv+=(s-gm)**2*K.gue(s)*5/6000;}
 $('info').textContent='mean '+m.toFixed(4)+'   variance '+v.toFixed(4)+'   (GUE surmise variance '+gv.toFixed(4)+', Poisson 1)\nfraction of spacings below 0.3: '+sm.toFixed(4)+'   (GUE surmise '+(()=>{let a=0;for(let i=0;i<3000;i++){a+=K.gue((i+.5)*.3/3000)*.3/3000;}return a.toFixed(4);})()+', Poisson '+(1-Math.exp(-.3)).toFixed(4)+')';}
draw();
"""))
