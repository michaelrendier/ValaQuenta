"""The Navier-Stokes box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
D = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["navierstokes"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="navierstokes", title="3 · Navier–Stokes existence and smoothness",
    statement=("For smooth, divergence-free initial velocity on R³ with suitable decay, does the Navier–Stokes system u<sub>t</sub> + (u·∇)u + ∇p = νΔu, ∇·u = 0 have a smooth solution for all time? "
               "<b>Either prove it, or show that a singularity can form in finite time.</b> (Fefferman; Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/millennium/navier-stokes-equation/", "Clay Mathematics Institute, Navier–Stokes"),
    engine="navier_stokes_existence, ns_taylor_green_2d, ns_burgers, ns_tg3d, ns_vorticity_2d, ns_scaling",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the ns_* functions; the retired derivation kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests, including the specimen on the retired eddy period"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/navierstokes/PAPER.md", "ValaQuenta/paper/clay/navierstokes/PAPER.md", "the Navier–Stokes paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-014: the retired \"Yang–Mills minus i\" derivation"),
]
REFS = [
    ("Clay Mathematics Institute, Navier–Stokes (problem statement).", "https://www.claymath.org/millennium/navier-stokes-equation/"),
    ("matharium, \"Millennium Problems\" slide series (slide 3 of 7: a vortex field with contour lines; a social-media post used as the model for the first page; the pages here are computed).", None),
    ("J. Leray (1934), Sur le mouvement d'un liquide visqueux emplissant l'espace, Acta Math. 63 (weak solutions; cited, not re-read).", None),
    ("L. Caffarelli, R. Kohn, L. Nirenberg (1982), Partial regularity of suitable weak solutions of the Navier–Stokes equations, Comm. Pure Appl. Math. 35 (cited, not re-read).", None),
    ("T. Tao (2016), Finite time blowup for an averaged three-dimensional Navier–Stokes equation, J. Amer. Math. Soc. 29 (cited, not re-read).", None),
    ("J. T. Beale, T. Kato, A. Majda (1984), Remarks on the breakdown of smooth solutions for the 3-D Euler equations, Comm. Math. Phys. 94 (the vorticity criterion; cited, not re-read).", None),
    ("E. Hopf (1950), The partial differential equation u_t + u u_x = μ u_xx; J. D. Cole (1951), On a quasi-linear parabolic equation occurring in aerodynamics (the transformation used for the exact Burgers solution; cited, not re-read).", None),
]
PAGES = []
f = lambda x, n=4: f"{x:.{n}f}"
TG = D["tg3d"]

# ------------------------------------------------------------- 1 vorticity
PAGES.append(dict(
    fname="canvas2d_ns_vortex.html", title="Decaying turbulence: the vorticity field, as a map and as a landscape",
    sub="Two-dimensional Navier–Stokes from random vorticity: vortices of both signs merge and fade, and the enstrophy only falls.",
    about=card("The vorticity ω = ∂ᵥu − ∂ᵤv of a 2D incompressible flow in a periodic box, from a pseudo-spectral simulation (64 × 64, ν = 0.002) started from random vorticity in a band of wavenumbers 3 to 6. Teal: negative (clockwise) vorticity; red: positive. Thin lines: contours of ω. Switch to the landscape view to read the vorticity as a height: vortices are hills (red) and pits (teal).",
               "Step through the eight snapshots or press play. Watch the vortices of the same sign attract and merge into larger ones while the field fades: the small scales are removed by viscosity. The small plot below shows the enstrophy ½⟨ω²⟩ and the energy over time.",
               "That in two dimensions the enstrophy cannot grow (it falls by 2ν⟨|∇ω|²⟩), which is why smooth solutions of the 2D equations exist for all time (Ladyzhenskaya), and that the dynamics is vortices merging.",
               "Anything about three dimensions: there vortex stretching can raise the enstrophy, and that is where regularity is open. These are 2D runs at modest resolution.",
               f"N = {D['vort2d']['N']}, ν = {D['vort2d']['nu']}; enstrophy at the first and last snapshot times: {f(D['vort2d']['Z'][0], 4)}, {f(D['vort2d']['Z'][-1], 4)} (non-increasing, checked on load); energy {f(D['vort2d']['E'][0], 4)} to {f(D['vort2d']['E'][-1], 4)}; the mean vorticity of each snapshot is zero."),
    body="""<div class="card"><div class="row"><button id="pl">play</button><label>snapshot <input type="range" id="fr" min="0" max="7" value="0" style="width:260px"></label><span id="frv" class="mono"></span><label>view <select id="vw"><option value="map">map with contours</option><option value="land">landscape</option></select></label><label><input type="checkbox" id="ct" checked> contours</label></div>
<canvas id="cv" width="940" height="560"></canvas><canvas id="c2" width="940" height="170"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const V=D.navierstokes.vort2d,keys=Object.keys(V.snapshots).sort((a,b)=>a-b),cv=$('cv'),c2=$('c2');let run=false,last=null,yaw=-.7,pitch=.9,drag=null,acc=0;
if(Q.get('fr'))$('fr').value=+Q.get('fr');if(Q.get('view'))$('vw').value=Q.get('view');['fr','vw','ct'].forEach(id=>$(id).oninput=draw);$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(.15,Math.min(1.5,drag[3]+(e.clientY-drag[1])*.008));draw();};cv.onpointerup=()=>drag=null;
const col=(w,m)=>{const a=Math.max(-1,Math.min(1,w/m));return a>=0?'rgb('+Math.round(40+215*a)+','+Math.round(30+60*(1-a))+','+Math.round(40+30*(1-a))+')':'rgb('+Math.round(40*(1+a))+','+Math.round(60-a*150)+','+Math.round(70-a*130)+')';};
function draw(){const fi=+$('fr').value,f=V.snapshots[keys[fi]],N=f.length,tt=+keys[fi];$('frv').textContent='t = '+tt;const g=K.fit(cv,940,560);g.clearRect(0,0,940,560);let m=0;f.forEach(r=>r.forEach(v=>m=Math.max(m,Math.abs(v))));const mode=$('vw').value;
 if(mode==='map'){const S=520/N,ox=210,oy=20;for(let i=0;i<N;i++)for(let j=0;j<N;j++){g.fillStyle=col(f[i][j],m);g.fillRect(ox+i*S,oy+(N-1-j)*S,S+.6,S+.6);}
  if($('ct').checked){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=.8;for(let l=-.8;l<=.81;l+=.2){if(Math.abs(l)<1e-9)continue;K.contour(f,l*m).forEach(s=>{g.beginPath();g.moveTo(ox+s[0]*S+S/2,oy+(N-1-s[1])*S+S/2);g.lineTo(ox+s[2]*S+S/2,oy+(N-1-s[3])*S+S/2);g.stroke();});}g.strokeStyle='rgba(255,255,255,.9)';g.lineWidth=1.2;K.contour(f,0).forEach(s=>{g.beginPath();g.moveTo(ox+s[0]*S+S/2,oy+(N-1-s[1])*S+S/2);g.lineTo(ox+s[2]*S+S/2,oy+(N-1-s[3])*S+S/2);g.stroke();});g.lineWidth=1;}}
 else{const S=250,cx=470,cy=300,cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),proj=(i,j,z)=>{const x=(i/N-.5)*2,y=(j/N-.5)*2,u=x*cyw-y*sy,v=x*sy+y*cyw;return[cx+S*u,cy+S*(v*sp-z*cp*.9)*.95,v];};const cells=[];for(let i=0;i<N-1;i++)for(let j=0;j<N-1;j++)cells.push([i,j,proj(i+.5,j+.5,0)[2]]);cells.sort((a,b)=>b[2]-a[2]);
  cells.forEach(([i,j])=>{const q=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]].map(([a,b])=>proj(a,b,f[a][b]/m*.32)),w=(f[i][j]+f[i+1][j]+f[i+1][j+1]+f[i][j+1])/4;g.fillStyle=col(w,m);g.strokeStyle='rgba(0,0,0,.15)';g.beginPath();q.forEach((p,k)=>k?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fill();g.stroke();});}
 g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('vorticity ω, 64 × 64 pseudo-spectral, ν = '+V.nu+' · teal: ω < 0 · red: ω > 0'+(mode==='land'?' · drag to rotate':''),10,16);
 const g2=K.fit(c2,940,170),L=50,T=14,W=870,H=120,Tm=V.t[V.t.length-1],X=t=>L+W*t/Tm,Zm=Math.max(...V.Z);g2.clearRect(0,0,940,170);g2.strokeStyle=css('--line');g2.strokeRect(L,T,W,H);
 g2.strokeStyle=css('--inv');g2.lineWidth=2;g2.beginPath();V.t.forEach((t,i)=>{const y=T+H-H*V.Z[i]/Zm;i?g2.lineTo(X(t),y):g2.moveTo(X(t),y);});g2.stroke();g2.strokeStyle=css('--nil');g2.beginPath();V.t.forEach((t,i)=>{const y=T+H-H*V.E[i]/Math.max(...V.E);i?g2.lineTo(X(t),y):g2.moveTo(X(t),y);});g2.stroke();g2.lineWidth=1;
 g2.strokeStyle=css('--fg');g2.beginPath();g2.moveTo(X(tt),T);g2.lineTo(X(tt),T+H);g2.stroke();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('orange: enstrophy ½⟨ω²⟩ · blue: energy, each divided by its first value · vertical line: this snapshot · t from 0 to '+Tm,L+4,T+12);
 const iz=V.t.findIndex(t=>t>=tt);$('info').textContent='snapshot '+(fi+1)+' of '+keys.length+'   t = '+tt+'   largest |ω| = '+m.toFixed(3)+'   enstrophy '+V.Z[Math.max(0,iz)].toFixed(5)+'   energy '+V.E[Math.max(0,iz)].toFixed(5);}
function tick(ts){if(run){if(last!==null){acc+=ts-last;if(acc>900){acc=0;const fr=$('fr');fr.value=(+fr.value+1)%keys.length;draw();}}last=ts;}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ------------------------------------------------------------- 2 Burgers
PAGES.append(dict(
    fname="canvas2d_ns_burgers.html", title="A shock forms, and viscosity smooths it",
    sub="The one-dimensional model of nonlinear steepening: without viscosity the profile overturns at t = 1; with any viscosity it stays smooth.",
    about=card("Burgers' equation u<sub>t</sub> + u u<sub>x</sub> = ν u<sub>xx</sub> from u(x, 0) = −sin x, solved exactly by the Hopf–Cole integral (computed in the browser; a Bessel-series route cross-checks it where the series is accurate). Black: the viscous solution. Grey dashed: the inviscid solution by characteristics x = x₀ + u₀(x₀) t, which overturns (becomes many-valued) after t = 1. Lower left: the characteristics in the (x, t) plane, crossing at t = 1 near x = 0. Lower right: the largest slope of the viscous solution against time for three viscosities.",
               "Drag t and ν. Before t = 1 the viscous and inviscid curves are close. Near t = 1 the inviscid curve gets a vertical tangent (the shock); the viscous one steepens to a large but finite slope and then relaxes. Lower the viscosity: the maximum slope grows and the shock gets thinner, but it never becomes infinite.",
               "The mechanism that nonlinearity steepens a wave into a singularity, and the competing mechanism that viscosity bounds it. In Burgers' equation viscosity wins for every ν > 0 (the solution is smooth for all time): this is the picture of what a finite-time singularity would mean, with the question of whether three-dimensional Navier–Stokes can do the same left open.",
               "That Navier–Stokes behaves like Burgers: the Burgers nonlinearity has no vortex stretching and no pressure, and it has a maximum principle that Navier–Stokes lacks.",
               f"Inviscid shock time t* = 1/max(−u₀′) = 1. Largest slope of the exact viscous solution (0 ≤ t ≤ 3): ν = 0.1: {f(D['burgers_slopes']['0.1']['max'], 3)} at t = {f(D['burgers_slopes']['0.1']['tmax'], 3)}; ν = 0.05: {f(D['burgers_slopes']['0.05']['max'], 3)} at t = {f(D['burgers_slopes']['0.05']['tmax'], 3)}; ν = 0.02: {f(D['burgers_slopes']['0.02']['max'], 3)} at t = {f(D['burgers_slopes']['0.02']['tmax'], 3)}. The Python spectral solver agrees with the exact solution to 2e-7 at ν = 0.05; the browser's Hopf–Cole integral equals Python's at 56 baked values (checked on load). The Bessel series itself loses about 2a/ln 10 digits near the shock (a = 1/(2ν)): it agrees with the integral to 1e-10 at ν = 0.1, 4e-9 at ν = 0.05 and is useless at ν = 0.02, which is why the integral is the exact route."),
    body="""<div class="card"><div class="row"><button id="pl">play</button><label>t <input type="range" id="tt" min="0" max="300" value="100" style="width:280px"></label><span id="ttv" class="mono"></span><label>ν <select id="nu"><option value="0.1">0.1</option><option value="0.05" selected>0.05</option><option value="0.02">0.02</option></select></label></div>
<canvas id="cv" width="940" height="330"></canvas><div class="pair"><canvas id="c2" width="460" height="300"></canvas><canvas id="c3" width="460" height="300"></canvas></div><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),c2=$('c2'),c3=$('c3'),B=D.navierstokes.burgers_slopes;let run=false,last=null;if(Q.get('t'))$('tt').value=+Q.get('t')*100;if(Q.get('nu'))$('nu').value=Q.get('nu');['tt','nu'].forEach(id=>$(id).oninput=draw);$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};
function draw(){const t=+$('tt').value/100,nu=+$('nu').value;$('ttv').textContent='t = '+t.toFixed(2);const g=K.fit(cv,940,330),L=50,T=14,W=870,H=270,X=x=>L+W*x/(2*PI),Y=u=>T+H/2-H/2*u/1.3;g.clearRect(0,0,940,330);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.stroke();
 g.strokeStyle=css('--mut');g.setLineDash([5,4]);for(let i=0;i<=700;i++){const x0=2*PI*i/700,u0=-Math.sin(x0),x=((x0+u0*t)%(2*PI)+2*PI)%(2*PI);if(i)g.lineTo(X(x),Y(u0));else g.moveTo(X(x),Y(u0));}g.stroke();g.setLineDash([]);
 g.fillStyle=css('--mut');for(let i=0;i<=700;i++){const x0=2*PI*i/700,u0=-Math.sin(x0),x=((x0+u0*t)%(2*PI)+2*PI)%(2*PI);g.fillRect(X(x),Y(u0),1.4,1.4);}
 g.strokeStyle=css('--fg');g.lineWidth=2.4;g.beginPath();for(let i=0;i<=600;i++){const x=2*PI*i/600,u=K.burgers(x,t,nu);i?g.lineTo(X(x),Y(u)):g.moveTo(X(x),Y(u));}g.stroke();g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let k=0;k<=6;k++)g.fillText(k+'',X(k),T+H+14);g.textAlign='left';g.fillText('u(x, t) · black: viscous (exact) · grey: inviscid by characteristics (overturns after t = 1) · u(x,0) = −sin x',L+4,T+12);
 const g2=K.fit(c2,460,300),L2=40,T2=16,W2=400,H2=240,tm=2.5,X2=x=>L2+W2*(x+PI)/(2*PI),Y2=tt=>T2+H2-H2*tt/tm;g2.clearRect(0,0,460,300);g2.strokeStyle=css('--line');g2.strokeRect(L2,T2,W2,H2);g2.strokeStyle=css('--nil');for(let i=0;i<=40;i++){const x0=-PI+2*PI*i/40,u0=-Math.sin(x0);g2.beginPath();g2.moveTo(X2(x0),Y2(0));g2.lineTo(X2(x0+u0*tm),Y2(tm));g2.stroke();}
 g2.strokeStyle=css('--bad');g2.beginPath();g2.moveTo(L2,Y2(1));g2.lineTo(L2+W2,Y2(1));g2.stroke();g2.strokeStyle=css('--fg');g2.beginPath();g2.moveTo(L2,Y2(t));g2.lineTo(L2+W2,Y2(t));g2.stroke();g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.fillText('characteristics x = x₀ − t sin x₀ (x from −π to π, t up to 2.5) · red: t* = 1',L2+2,T2+12);
 const g3=K.fit(c3,460,300),L3=40,T3=16,W3=400,H3=240,sm=Math.max(...Object.values(B).map(b=>b.max))*1.05,X3=tt=>L3+W3*tt/3,Y3=s=>T3+H3-H3*s/sm;g3.clearRect(0,0,460,300);g3.strokeStyle=css('--line');g3.strokeRect(L3,T3,W3,H3);
 [['0.1',css('--nil')],['0.05',css('--ok')],['0.02',css('--inv')]].forEach(([k,c])=>{g3.strokeStyle=c;g3.lineWidth=k===$('nu').value?3:1.4;g3.beginPath();B[k].times.forEach((tt,i)=>{const y=Y3(B[k].slopes[i]);i?g3.lineTo(X3(tt),y):g3.moveTo(X3(tt),y);});g3.stroke();});g3.lineWidth=1;
 g3.strokeStyle=css('--bad');g3.setLineDash([4,3]);g3.beginPath();g3.moveTo(X3(1),T3);g3.lineTo(X3(1),T3+H3);g3.stroke();g3.setLineDash([]);g3.strokeStyle=css('--fg');g3.beginPath();g3.moveTo(X3(t),T3);g3.lineTo(X3(t),T3+H3);g3.stroke();
 g3.fillStyle=css('--mut');g3.fillText('max |u_x| of the viscous solution against t · ν = 0.1 blue, 0.05 green, 0.02 orange',L3+2,T3+12);
 const b=B[$('nu').value];$('info').textContent='ν = '+nu+'   t = '+t.toFixed(2)+'   largest slope now ≈ '+(()=>{let m=0;for(let i=0;i<1200;i++){const x=-.6+1.2*i/1200,h=1e-4;m=Math.max(m,Math.abs((K.burgers(x+h,t,nu)-K.burgers(x-h,t,nu))/(2*h)));}return m.toFixed(3);})()+'   maximum over 0 ≤ t ≤ 3: '+b.max.toFixed(3)+' at t = '+b.tmax.toFixed(3)+'   inviscid shock time t* = 1';}
function tick(ts){if(run){if(last!==null){const dt=Math.min(.1,(ts-last)/1000),v=(+$('tt').value+dt*40);$('tt').value=v>300?0:v;draw();}last=ts;}else last=null;requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ------------------------------------------------------------- 3 energy budget
PAGES.append(dict(
    fname="canvas2d_ns_energy.html", title="Where the energy goes: the Taylor–Green vortex in three dimensions",
    sub="The kinetic energy falls only through viscosity, dE/dt = −2νZ; the nonlinear term moves energy between scales and creates none.",
    about=card("A pseudo-spectral simulation (Fourier modes, 2/3 dealiasing, RK4) of the Taylor–Green vortex u₀ = (sin x cos y cos z, −cos x sin y cos z, 0) in the periodic box (2π)³, at three viscosities (32³ grid; 48³ for ν = 0.005). Top: the energy E(t), the enstrophy Z(t), and the two sides of the identity dE/dt = −2νZ. Bottom: the energy spectrum E(k) (the energy in each shell of wavenumber) at the chosen time.",
               "Choose ν and drag the time. The curves of −dE/dt (from the simulated E) and 2νZ (from the simulated vorticity) lie on top of each other: that is the energy budget of the flow. The spectrum starts as a single spike in shell 2 (the initial wavevectors have |k| = √3) and spreads to larger k as the nonlinear term cascades energy to small scales, until viscosity removes it.",
               "That the energy of a Navier–Stokes flow can leave only through viscosity (the nonlinear term conserves it exactly: measured 6e-18 here), that the energy transfers to small scales, and that the identity holds numerically to 2e-4 in the baked run.",
               "A turbulent inertial range: at 32³ and these viscosities there is no scale separation and no −5/3 range, and the spectrum at the cut-off is at most " + f"{max(v['resolution'] for v in TG.values()):.0e}" + " of its peak at t = 10 (the runs are resolved, not turbulent). It does not decide regularity: viscosity at 0.005 does not make this a test of blow-up.",
               "E(0) = 1/8 for every run; at t = 10: " + ", ".join(f"ν = {nu}: E = {f(v['E'][-1], 4)}, Z = {f(v['Z'][-1], 4)}" for nu, v in TG.items()) + "; the energy identity holds to " + ", ".join(f"{v['identity']:.1e}" for v in TG.values()) + " (checked on load, 2e-2 tolerance)."),
    body="""<div class="card"><div class="row"><label>ν <select id="nu"><option value="0.02">0.02 (32³)</option><option value="0.01" selected>0.01 (32³)</option><option value="0.005">0.005 (48³)</option></select></label><label>spectrum time <input type="range" id="tt" min="0" max="100" value="30" style="width:260px"></label><span id="ttv" class="mono"></span><label><input type="checkbox" id="lg" checked> log-log spectrum</label></div>
<canvas id="cv" width="940" height="320"></canvas><canvas id="c2" width="940" height="260"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),c2=$('c2'),TGD=D.navierstokes.tg3d;if(Q.get('nu'))$('nu').value=Q.get('nu');['nu','tt','lg'].forEach(id=>$(id).oninput=draw);
function draw(){const nu=$('nu').value,T=TGD[nu],tm=T.t[T.t.length-1],g=K.fit(cv,940,320),L=50,Tp=14,W=870,H=270,X=t=>L+W*t/tm,Ym=Math.max(...T.E),dE=T.E.map((e,i)=>{const a=Math.max(0,i-1),b=Math.min(T.E.length-1,i+1);return (T.E[b]-T.E[a])/(T.t[b]-T.t[a]);}),Dm=Math.max(...dE.map(Math.abs),...T.Z.map(z=>2*+nu*z));g.clearRect(0,0,940,320);g.strokeStyle=css('--line');g.strokeRect(L,Tp,W,H);
 const line=(arr,sc,c,w,dash)=>{g.strokeStyle=c;g.lineWidth=w;g.setLineDash(dash||[]);g.beginPath();arr.forEach((v,i)=>{const y=Tp+H-H*v/sc;i?g.lineTo(X(T.t[i]),y):g.moveTo(X(T.t[i]),y);});g.stroke();g.setLineDash([]);g.lineWidth=1;};
 line(T.E,Ym,css('--nil'),2.2);line(dE.map(v=>-v),Dm*1.05,css('--inv'),3.2);line(T.Z.map(z=>2*+nu*z),Dm*1.05,css('--fg'),1.4,[5,3]);
 const ts=+$('tt').value/100*tm;$('ttv').textContent='t = '+ts.toFixed(2);g.strokeStyle=css('--ok');g.beginPath();g.moveTo(X(ts),Tp);g.lineTo(X(ts),Tp+H);g.stroke();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let t=0;t<=tm;t+=2)g.fillText(t,X(t),Tp+H+14);g.textAlign='left';g.fillText('blue: E(t)/E(0)·(1/8) scale · orange: −dE/dt (from E) · black dashed: 2νZ (from the vorticity) — the same curve · green: spectrum time',L+4,Tp+12);
 let i=0;for(let k=0;k<T.spectra.length;k++)if(Math.abs(T.spectra[k][0]-ts)<Math.abs(T.spectra[i][0]-ts))i=k;const sp=T.spectra[i][1],g2=K.fit(c2,940,260),L2=60,T2=14,W2=860,H2=200,n=sp.length;g2.clearRect(0,0,940,260);g2.strokeStyle=css('--line');g2.strokeRect(L2,T2,W2,H2);
 const lg=$('lg').checked,kx=k=>lg?L2+W2*Math.log(k)/Math.log(n):L2+W2*(k-1)/(n-1),smax=Math.max(...sp),ymin=Math.log10(smax)-6,ky=v=>lg?T2+H2-H2*(Math.max(Math.log10(Math.max(v,1e-30)),ymin)-ymin)/(Math.log10(smax)-ymin):T2+H2-H2*v/smax;
 g2.strokeStyle=css('--inv');g2.lineWidth=2;g2.beginPath();sp.forEach((v,j)=>{const x=kx(j+1),y=ky(v);j?g2.lineTo(x,y):g2.moveTo(x,y);});g2.stroke();g2.fillStyle=css('--inv');sp.forEach((v,j)=>{g2.beginPath();g2.arc(kx(j+1),ky(v),3,0,7);g2.fill();});g2.lineWidth=1;
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';[1,2,4,8,16,Math.min(23,n)].filter(k=>k<=n).forEach(k=>g2.fillText(k,kx(k),T2+H2+14));g2.textAlign='left';g2.fillText('energy spectrum E(k) (energy in the shell |k| = k) at t = '+T.spectra[i][0].toFixed(1)+(lg?' · both axes logarithmic':'')+' · wavenumber k from 1 to '+n,L2+4,T2+12);
 const k=T.t.findIndex(t=>t>=ts);$('info').textContent='ν = '+nu+'   grid '+T.N+'³   t = '+T.t[Math.max(0,k)].toFixed(2)+'   E = '+T.E[Math.max(0,k)].toFixed(5)+'   Z = '+T.Z[Math.max(0,k)].toFixed(5)+'   −dE/dt = '+(-dE[Math.max(0,k)]).toFixed(5)+'   2νZ = '+(2*+nu*T.Z[Math.max(0,k)]).toFixed(5)+'\nenergy identity residual (Python, relative) '+T.identity.toExponential(1)+'   spectrum at the cut-off over its peak '+T.resolution.toExponential(1);}
draw();
"""))

# ------------------------------------------------------------- 4 BKM
PAGES.append(dict(
    fname="canvas2d_ns_bkm.html", title="The vorticity criterion: how large does the vorticity get?",
    sub="A smooth solution can be continued past time T as long as the integral of the largest vorticity up to T is finite (Beale–Kato–Majda).",
    about=card("From the same three Taylor–Green runs: the largest vorticity magnitude max|ω|(t) over the box, and its running time integral ∫₀ᵗ max|ω| dt′. The Beale–Kato–Majda theorem says a smooth solution of the Euler equations breaks down at a time T* only if ∫₀^{T*} ‖ω‖_∞ dt diverges (the same quantity is the standard regularity diagnostic for Navier–Stokes).",
               "Choose the curves to show and the scale. For each viscosity max|ω| rises to a peak as vortex lines are stretched and then falls as viscosity wins; the integral keeps growing but stays finite. The peak is much higher at lower viscosity.",
               "What a blow-up would look like in this variable: max|ω| increasing without bound so that its integral diverges at a finite time. In these runs the maximum rises and falls and the integral is finite to t = 10. The peak values grow as the viscosity falls: " + "; ".join(f"ν = {nu}: {f(max(v['wmax']), 2)} at t = {f(v['t'][v['wmax'].index(max(v['wmax']))], 1)}" for nu, v in TG.items()) + ".",
               "That regularity holds for all time or for other data: this is one flow, three viscosities, 32³ to 48³ grids and a window of t ≤ 10. Whether the peak keeps growing without bound as ν → 0 is the question; three viscosities at these resolutions cannot answer it, and a lower ν needs a finer grid (the spectrum at the cut-off is at most " + f"{max(v['resolution'] for v in TG.values()):.0e}" + " of its peak here).",
               ", ".join(f"ν = {nu}: max|ω| = {f(max(v['wmax']), 3)} at t = {f(v['t'][v['wmax'].index(max(v['wmax']))], 2)}, ∫₀¹⁰ max|ω| dt ≈ {f(sum((v['wmax'][i] + v['wmax'][i + 1]) / 2 * (v['t'][i + 1] - v['t'][i]) for i in range(len(v['t']) - 1)), 3)}" for nu, v in TG.items()) + " (recomputed on the page from the baked series)."),
    body="""<div class="card"><div class="row"><label><input type="checkbox" id="a1" checked> ν = 0.02</label><label><input type="checkbox" id="a2" checked> ν = 0.01</label><label><input type="checkbox" id="a3" checked> ν = 0.005</label><label>show <select id="md"><option value="w">max |ω|</option><option value="i">∫ max |ω| dt</option></select></label></div>
<canvas id="cv" width="940" height="430"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),TGD=D.navierstokes.tg3d;['a1','a2','a3','md'].forEach(id=>$(id).oninput=draw);if(Q.get('md'))$('md').value=Q.get('md');
const cum=v=>{let s=0;return v.wmax.map((w,i)=>{if(i)s+=(w+v.wmax[i-1])/2*(v.t[i]-v.t[i-1]);return s;});};
function draw(){const g=K.fit(cv,940,430),L=60,T=16,W=860,H=350,mode=$('md').value,nus=['0.02','0.01','0.005'],cols=[css('--nil'),css('--ok'),css('--inv')],on=[$('a1').checked,$('a2').checked,$('a3').checked];g.clearRect(0,0,940,430);
 const series=nus.map(n=>mode==='w'?TGD[n].wmax:cum(TGD[n])),ym=Math.max(...series.flat())*1.08,tm=10,X=t=>L+W*t/tm,Y=v=>T+H-H*v/ym;g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 nus.forEach((n,k)=>{if(!on[k])return;g.strokeStyle=cols[k];g.lineWidth=2.4;g.beginPath();series[k].forEach((v,i)=>{i?g.lineTo(X(TGD[n].t[i]),Y(v)):g.moveTo(X(TGD[n].t[i]),Y(v));});g.stroke();g.lineWidth=1;});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let t=0;t<=10;t+=2)g.fillText(t,X(t),T+H+14);g.textAlign='right';for(let v=0;v<=ym;v+=mode==='w'?1:5)g.fillText(v,L-6,Y(v)+3);g.textAlign='left';
 g.fillText((mode==='w'?'max |ω|(t)':'∫₀ᵗ max |ω| dt′')+' · ν = 0.02 blue, 0.01 green, 0.005 orange (Taylor–Green, periodic box)',L+4,T+12);
 $('info').textContent=nus.map((n,k)=>'ν = '+n+' ('+TGD[n].N+'³): max |ω| = '+Math.max(...TGD[n].wmax).toFixed(3)+' at t = '+TGD[n].t[TGD[n].wmax.indexOf(Math.max(...TGD[n].wmax))].toFixed(2)+'   ∫ over 0..10 = '+cum(TGD[n]).slice(-1)[0].toFixed(3)).join('\n');}
draw();
"""))

# ------------------------------------------------------------- 5 scaling
PAGES.append(dict(
    fname="canvas2d_ns_scaling.html", title="The supercritical landscape: why the energy is not enough",
    sub="Zoom in on a flow by λ and watch which norms stay fixed: the energy gets weaker, and the Navier–Stokes problem lives in the gap.",
    about=card("If u(x, t) solves Navier–Stokes then so does u_λ(x, t) = λ u(λx, λ²t). Left: the L^p norm of the zoomed profile u_λ(x) = λ e^(−λ²|x|²) on R³ (integrated numerically in the browser) against λ on log–log axes; its slope is 1 − 3/p. Right: the exponent 1 − 3/p against 1/p. Energy (p = 2) has exponent −1/2, below the critical value 0 reached at p = 3.",
               "Drag λ to zoom the profile in (λ > 1) or out. The L³ norm does not change: it is critical, it is the same at every scale. The energy norm (p = 2) falls as you zoom in, and L⁶ grows. A quantity that is bounded for all time by the equations (the energy) is on the falling side: it does not stop the small scales from growing.",
               "Why a priori bounds do not settle regularity: the quantities Navier–Stokes controls for all time (the energy ½‖u‖₂² and the dissipation ∫‖∇u‖₂² dt) are supercritical, so they say less and less about smaller and smaller scales, while a bound on a critical or subcritical norm (L³, or higher) would give regularity. The gap between the controlled and the needed norm is the problem.",
               "A proof or a counterexample. The page does the scaling arithmetic and a numerical check of it; it does not say whether a finite-time singularity occurs.",
               "Exponents 1 − 3/p for p = 2, 3, 6, 12: " + ", ".join(f"{p}: {v}" for p, v in D["scaling"]["L_p_exponents"].items()) + "; critical L^" + str(D["scaling"]["critical_L_p"][0]) + "; H^s critical at s = " + D["scaling"]["critical_H_s"][0] + "; the numerical norms are checked against these on load (Simpson, 1e-4)."),
    body="""<div class="card"><div class="row"><label>zoom λ <input type="range" id="lm" min="-30" max="30" value="0" style="width:300px"></label><span id="lmv" class="mono"></span></div>
<div class="pair"><canvas id="c1" width="460" height="400"></canvas><canvas id="c2" width="460" height="400"></canvas></div><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const c1=$('c1'),c2=$('c2');$('lm').oninput=draw;if(Q.get('lam'))$('lm').value=Math.round(Math.log2(+Q.get('lam'))*10);
function draw(){const lam=Math.pow(2,+$('lm').value/10);$('lmv').textContent='λ = '+lam.toFixed(3);const ps=[[2,css('--nil')],[3,css('--ok')],[6,css('--inv')]];
 const g=K.fit(c1,460,400),L=50,T=20,W=390,H=330;g.clearRect(0,0,460,400);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);const lo=-1.4,hi=1.4,X=l=>L+W*(l-lo)/(hi-lo),Y=v=>T+H/2-H/2*v/1.0;
 g.strokeStyle=css('--line');g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+W,Y(0));g.stroke();ps.forEach(([p,c])=>{const n1=K.lpNorm(p,1);g.strokeStyle=c;g.lineWidth=2.4;g.beginPath();for(let i=0;i<=40;i++){const l=lo+(hi-lo)*i/40,v=Math.log2(K.lpNorm(p,Math.pow(2,l))/n1);i?g.lineTo(X(l),Y(v)):g.moveTo(X(l),Y(v));}g.stroke();g.fillStyle=c;const l0=Math.log2(lam);g.beginPath();g.arc(X(l0),Y(Math.log2(K.lpNorm(p,lam)/n1)),5,0,7);g.fill();});g.lineWidth=1;
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('log₂ of ‖u_λ‖_p / ‖u₁‖_p against log₂ λ · p = 2 blue, 3 green, 6 orange',L+4,T+12);
 const g2=K.fit(c2,460,400);g2.clearRect(0,0,460,400);g2.strokeStyle=css('--line');g2.strokeRect(L,T,W,H);const X2=q=>L+W*q/.55,Y2=e=>T+H/2-H/2*e/1.0;g2.fillStyle=css('--bad');g2.globalAlpha=.1;g2.fillRect(L,Y2(0),W,T+H-Y2(0));g2.globalAlpha=1;
 g2.strokeStyle=css('--fg');g2.lineWidth=2.4;g2.beginPath();g2.moveTo(X2(0),Y2(1));g2.lineTo(X2(.55),Y2(1-3*.55));g2.stroke();g2.lineWidth=1;g2.strokeStyle=css('--line');g2.beginPath();g2.moveTo(L,Y2(0));g2.lineTo(L+W,Y2(0));g2.stroke();
 [[2,css('--nil'),'energy (p = 2)'],[3,css('--ok'),'L³ (critical)'],[6,css('--inv'),'L⁶']].forEach(([p,c,nm])=>{g2.fillStyle=c;g2.beginPath();g2.arc(X2(1/p),Y2(1-3/p),6,0,7);g2.fill();g2.fillStyle=css('--fg');g2.font='11px system-ui';g2.textAlign=p===2?'right':'left';g2.fillText(nm+': '+(1-3/p).toFixed(3),X2(1/p)+(p===2?-8:8),Y2(1-3/p)-6);g2.textAlign='left';});
 g2.fillStyle=css('--mut');g2.fillText('exponent 1 − 3/p against 1/p · shaded: supercritical (exponent < 0)',L+4,T+12);
 $('info').textContent='λ = '+lam.toFixed(3)+'   ‖u_λ‖₂ / ‖u₁‖₂ = '+(K.lpNorm(2,lam)/K.lpNorm(2,1)).toFixed(4)+' (λ^(−1/2) = '+Math.pow(lam,-.5).toFixed(4)+')   ‖u_λ‖₃ / ‖u₁‖₃ = '+(K.lpNorm(3,lam)/K.lpNorm(3,1)).toFixed(4)+' (λ⁰ = 1)   ‖u_λ‖₆ / ‖u₁‖₆ = '+(K.lpNorm(6,lam)/K.lpNorm(6,1)).toFixed(4)+' (λ^(1/2) = '+Math.pow(lam,.5).toFixed(4)+')';}
draw();
"""))
