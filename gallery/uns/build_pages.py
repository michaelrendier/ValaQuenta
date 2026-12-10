"""gallery/uns/build_pages.py -- the UNS gallery: one orientable page from the uns engine (0.1). Run: python3 gallery/uns/build_pages.py
The page recomputes every number in the browser (the ten functions, the native coordinates, the base and unit) and V.check()s them against uns_data.js, baked from the Python engine by build_data.py."""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from build_visual_pages import emit

GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
SOURCES = [(GH + "engines/foundations/uns/maths.py", "uns/maths.py", "Arena, to_native, from_native, from_complex, to_hyperspherical, place_flat_curves, crossings, base_invariance"),
           (GH + "tests/test_uns.py", "tests/test_uns.py", "the 20 tests: round trips, poles and the centre, known crossings found by scanning, the specimen test that perturbs a function"),
           (GH + "wiki/uns.md", "wiki/uns.md", "the API page with the computed values"),
           ("https://github.com/michaelrendier/Ainulindale/blob/main/wiki/154_the_uns_arena.md", "Ainulindale wiki 154", "the narrative: what the arena is, what it does not claim"),
           ("https://github.com/michaelrendier/RiemannHypothesisProof/blob/main/rhp/uns.py", "RiemannHypothesisProof/rhp/uns.py", "the earlier chart of the zeta pathway (log-polar, with the sphere chart)")]
REFS = [("Wikipedia, \"Spherical coordinate system\": radius, polar angle, azimuth; cited, not re-read.", "https://en.wikipedia.org/wiki/Spherical_coordinate_system"),
        ("Wikipedia, \"n-sphere\", section \"Spherical coordinates\": the n-dimensional form; cited, not re-read.", "https://en.wikipedia.org/wiki/N-sphere"),
        ("Wikipedia, \"Orthographic projection\": the view used here (isometric is yaw 45 degrees, elevation 35.264 degrees); cited, not re-read.", "https://en.wikipedia.org/wiki/Orthographic_projection"),
        ("MDN Web Docs, Canvas API.", "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API")]

PRE = r"""
const FUN=[["e^x",x=>x<50?Math.exp(x):NaN,"#D55E00"],["ln x",x=>x>0?Math.log(x):NaN,"#009E73"],["x^2",x=>x*x,"#0072B2"],["sqrt x",x=>x>=0?Math.sqrt(x):NaN,"#8B5CF6"],
 ["x + 1",x=>x+1,"#CC79A7"],["sin x",Math.sin,"#E69F00"],["cos x",Math.cos,"#56B4E9"],["1/x",x=>x!==0?1/x:NaN,"#7A7F8A"],["0",x=>0,"#6a9a1f"],["1",x=>1,"#d6336c"]];
const WIN=D.window, RHO_MIN=1e-3, RHO_MAX=13;
function segments(f,n){const segs=[];let cur=[];const [x0,x1,y0,y1]=WIN;for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n,v=f(x),ok=v===v&&v>=y0&&v<=y1;
 if(ok&&cur.length&&Math.abs(v-cur[cur.length-1][1])>40){segs.push(cur);cur=[];}
 if(ok)cur.push([x,v]);else if(cur.length){segs.push(cur);cur=[];}}
 if(cur.length)segs.push(cur);return segs.filter(s=>s.length>1);}
// native coordinates of the flat point z = x + i y: the equatorial plane
function native(x,y,b,unit){const rho=Math.hypot(x,y);return {rho,u:Math.log(rho/unit)/Math.log(b),theta:PI/2,phi:Math.atan2(y,x)};}
// display radius: 'decades' = affine in the depth over a fixed rho range (so it does not depend on the base); 'linear' = rho/RHO_MAX
function dispR(rho,b,unit,mode){if(mode==='linear')return Math.min(1,rho/RHO_MAX);if(rho<=0)return 0;
 const u=Math.log(rho/unit)/Math.log(b),u0=Math.log(RHO_MIN/unit)/Math.log(b),u1=Math.log(RHO_MAX/unit)/Math.log(b);return Math.max(0,Math.min(1,(u-u0)/(u1-u0)));}
function place(x,y,b,unit,mode){const n=native(x,y,b,unit),R=dispR(n.rho,b,unit,mode);return [R*Math.sin(n.theta)*Math.cos(n.phi),R*Math.sin(n.theta)*Math.sin(n.phi),R*Math.cos(n.theta)];}
"""
pages = []
def P(fname, title, sub, body, about, script): pages.append(dict(fname=fname, title=title, sub=sub, body=body, about=about, script=PRE + script))

P("canvas2d_uns_arena.html", "The arena: a distance and two angles, with flat curves placed on its equator",
  "The ten curves of the graph (eight functions and y = 0, y = 1), each point z = x + i y placed at depth u = log(|z|) and azimuth arg z on the equatorial plane. Drag to rotate.",
  """<div class="card"><div class="row"><label>view <button id="viso">isometric</button> <button id="vtop">top (down the pole)</button> <button id="vfront">front (x, z)</button> <button id="vside">side (y, z)</button></label>
<label>radius <select id="rmode"><option value="decades">decades (depth)</option><option value="linear">linear</option></select></label>
<label>base <select id="base"><option value="10">10</option><option value="e">e</option><option value="2">2</option><option value="pi">pi</option><option value="phi">phi</option></select></label>
<label>unit <select id="unit"><option value="1">1</option><option value="pi">pi</option></select></label></div>
<div class="row"><label><input type="checkbox" id="tsh" checked> shells</label><label><input type="checkbox" id="tsp" checked> spokes</label><label><input type="checkbox" id="tsph"> sphere circles</label>
<label><input type="checkbox" id="tax" checked> axes</label><label><input type="checkbox" id="tcr" checked> crossings</label><label><input type="checkbox" id="thalf" checked> Re z = 1/2</label></div>
<div class="row" id="legend"></div><canvas id="cv"></canvas><div class="sub" id="info">hover a curve or a crossing</div></div>""",
  [("What you are looking at", "the arena seen from outside: a distance (the depth u, drawn as shells at whole steps of the chosen base) and two angles (polar from the +z axis, azimuth round it). Each curve of the graph is flat, so it lies in the equatorial plane (theta = pi/2): z is empty on purpose. Open circles are the crossings; the dashed line is Re z = 1/2."),
        ("How to read it", "drag to rotate (left-right turns about z, up-down tilts), wheel to zoom, double-click to reset to the isometric view; the buttons give the isometric, top, front and side views. The corner gizmo shows the three axes for the current view. Switch the radius to linear to see the same curves without the logarithm, and change the base and the unit: the curves do not move, only the shells and the depth read-out do."),
        ("What it shows", "that the arena can hold the whole graph at once, with the origin as the single point where depth has no value; that crossings of the flat graph stay crossings; and that the base and the unit are conventions of the radial coordinate (the angles and the placement are identical for every base)."),
        ("What it does not show", "any lift of a flat curve into a third axis, any classification of an equation, or any claim about d*, ln 10 or the four faces. The picture is a coordinate view, not evidence."),
        ("Numbers to check", "51 crossings (the page recomputes the equality f_a(x) = f_b(x) at each); e^x meets 1/x at x = 0.567143 (W(1)) and ln x meets 1/x at x = 1.763223 (1/W(1)); sin x meets cos x at pi/4 and 5 pi/4; the shells are 10^-3 .. 10^1 in decades.")],
  r"""
const cv=$('cv'),g=cv.getContext('2d');
const S={yaw:-PI/4,el:Math.atan(1/Math.SQRT2),zoom:1,base:10,unit:1,mode:'decades',vis:{}};
const ISO={yaw:-PI/4,el:Math.atan(1/Math.SQRT2)};
const BASES={10:10,e:Math.E,2:2,pi:PI,phi:(1+Math.sqrt(5))/2}, UNITS={1:1,pi:PI};
const baseLabel={10:'10',e:'e',2:'2',pi:'pi',phi:'phi'};
// the curves, sampled once
const SEG=FUN.map(([n,f,c])=>({n,c,segs:segments(f,2400)}));
FUN.forEach(([n,f,c],i)=>{S.vis[n]=true;const l=document.createElement('label');l.innerHTML='<input type="checkbox" checked> <span class="sw" style="background:'+c+'"></span>y = '+n;l.querySelector('input').onchange=e=>{S.vis[n]=e.target.checked;draw();};$('legend').appendChild(l);});
// crossings of the engine (baked); each is checked below
const CR=D.crossings;
let W=900,H=620;
function fit(){const w=Math.min(1060,document.querySelector('main').clientWidth-34);W=w;H=Math.round(w*0.7);V.fit(cv,W,H);draw();}
function proj(p){const c=Math.cos(S.yaw),s=Math.sin(S.yaw),x1=p[0]*c-p[1]*s,y1=p[0]*s+p[1]*c,ce=Math.cos(S.el),se=Math.sin(S.el);
 const k=Math.min(W*0.46,H*0.5)*S.zoom;return [W/2+k*x1,H/2-k*(p[2]*ce+y1*se),y1*ce-p[2]*se];}
function poly(pts,col,w,dash,alpha){if(pts.length<2)return;g.save();g.strokeStyle=col;g.lineWidth=w||1;g.globalAlpha=alpha==null?1:alpha;if(dash)g.setLineDash(dash);g.beginPath();
 pts.forEach((p,i)=>{const q=proj(p);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();g.restore();}
function ring(R,plane,col,w,dash,alpha){const pts=[];for(let i=0;i<=180;i++){const a=2*PI*i/180,c=R*Math.cos(a),s=R*Math.sin(a);pts.push(plane==='xy'?[c,s,0]:plane==='xz'?[c,0,s]:[0,c,s]);}poly(pts,col,w,dash,alpha);}
function label(t,p,o){const q=proj(p);V.txt(g,t,q[0],q[1],o);}
let hits=[];
function draw(){g.clearRect(0,0,W,H);const b=S.base,unit=S.unit,mode=S.mode,line=css('--line'),mut=css('--mut'),fg=css('--fg');hits=[];
 // shells at whole depths of the chosen base
 const u0=Math.ceil(Math.log(RHO_MIN/unit)/Math.log(b)),u1=Math.floor(Math.log(RHO_MAX/unit)/Math.log(b));
 if($('tsh').checked)for(let k=u0;k<=u1;k++){const rho=unit*Math.pow(b,k),R=dispR(rho,b,unit,mode);if(R<=0)continue;ring(R,'xy',line,1.2,null,0.9);
   if($('tsph').checked){ring(R,'xz',line,1,[3,4],0.7);ring(R,'yz',line,1,[3,4],0.7);}
   label(baseLabel[Object.keys(BASES).find(k2=>BASES[k2]===b)]+'^'+k,[R,0,0],{c:mut,f:'11px system-ui',a:'left',dx:4});}
 ring(1.0,'xy',mut,1.5,null,0.9);
 if($('tsp').checked)for(let i=0;i<12;i++){const a=i*PI/6;poly([[0,0,0],[Math.cos(a),Math.sin(a),0]],line,1,null,0.8);}
 if($('tax').checked){[[[1.12,0,0],'x (Re z)'],[[0,1.12,0],'y (Im z)'],[[0,0,1.12],'z (pole)']].forEach(([e,t])=>{poly([[0,0,0],e],fg,1.6);label(t,e,{c:fg,f:'12px system-ui',dx:5});});}
 if($('thalf').checked){const pts=[];for(let i=0;i<=400;i++){const y=WIN[2]+(WIN[3]-WIN[2])*i/400;pts.push(place(0.5,y,b,unit,mode));}poly(pts,css('--bad'),1.6,[6,5],0.9);label('Re z = 1/2',pts[Math.round(pts.length*0.9)],{c:css('--bad'),f:'12px system-ui',dx:6});}
 // the curves
 SEG.forEach(cv_=>{if(!S.vis[cv_.n])return;cv_.segs.forEach(s=>{const pts=s.map(p=>place(p[0],p[1],b,unit,mode));poly(pts,cv_.c,2.4);
   for(let k=0;k<pts.length;k+=6){const q=proj(pts[k]);hits.push({q,n:cv_.n,x:s[k][0],y:s[k][1]});}});});
 if($('tcr').checked)CR.forEach(c=>{const p=place(c.x,c.y,b,unit,mode),q=proj(p);g.save();g.fillStyle=css('--card');g.strokeStyle=fg;g.lineWidth=2;g.beginPath();g.arc(q[0],q[1],5,0,7);g.fill();g.stroke();g.restore();hits.push({q,n:c.a+' x '+c.b,x:c.x,y:c.y,cross:true});});
 // corner gizmo: the three axes of the current view
 const gx=70,gy=H-70,L=42;[[[1,0,0],'x',css('--c2')],[[0,1,0],'y',css('--c3')],[[0,0,1],'z',css('--c1')]].forEach(([e,t,col])=>{const c=Math.cos(S.yaw),s=Math.sin(S.yaw),x1=e[0]*c-e[1]*s,y1=e[0]*s+e[1]*c,ce=Math.cos(S.el),se=Math.sin(S.el);
   const sx=x1,sy=e[2]*ce+y1*se;g.save();g.strokeStyle=col;g.lineWidth=2.5;g.beginPath();g.moveTo(gx,gy);g.lineTo(gx+L*sx,gy-L*sy);g.stroke();g.restore();V.txt(g,t,gx+(L+9)*sx,gy-(L+9)*sy+4,{c:col,f:'bold 13px system-ui'});});
 V.txt(g,'yaw '+(S.yaw*180/PI).toFixed(0)+'  elevation '+(S.el*180/PI).toFixed(0)+'  base '+Object.keys(BASES).find(k2=>BASES[k2]===b)+', unit '+Object.keys(UNITS).find(k2=>UNITS[k2]===unit)+', radius '+mode,10,16,{c:mut,f:'12px system-ui',a:'left'});}
// interaction
let drag=null;
cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,yaw:S.yaw,el:S.el};cv.setPointerCapture(e.pointerId);});
cv.addEventListener('pointermove',e=>{const r=cv.getBoundingClientRect();
 if(drag){S.yaw=drag.yaw+(e.clientX-drag.x)*0.008;S.el=Math.max(-PI/2,Math.min(PI/2,drag.el+(e.clientY-drag.y)*0.008));draw();return;}
 const mx=(e.clientX-r.left)*W/r.width,my=(e.clientY-r.top)*H/r.height;let best=null,bd=14;hits.forEach(h=>{const d=Math.hypot(h.q[0]-mx,h.q[1]-my)-(h.cross?3:0);if(d<bd){bd=d;best=h;}});
 if(best){const n=native(best.x,best.y,S.base,S.unit);$('info').textContent=(best.cross?'crossing ':'y = ')+best.n+'   x = '+best.x.toFixed(6)+'  y = '+best.y.toFixed(6)+'   depth u = '+(isFinite(n.u)?n.u.toFixed(5):'-inf (the centre)')+'  rho = '+n.rho.toFixed(6)+'  theta = '+n.theta.toFixed(5)+'  phi = '+n.phi.toFixed(5);}});
cv.addEventListener('pointerup',()=>drag=null);cv.addEventListener('pointercancel',()=>drag=null);
cv.addEventListener('wheel',e=>{e.preventDefault();S.zoom=Math.max(0.3,Math.min(6,S.zoom*Math.exp(-e.deltaY*0.001)));draw();},{passive:false});
cv.addEventListener('dblclick',()=>{S.yaw=ISO.yaw;S.el=ISO.el;S.zoom=1;draw();});
$('viso').onclick=()=>{S.yaw=ISO.yaw;S.el=ISO.el;draw();};$('vtop').onclick=()=>{S.yaw=0;S.el=PI/2;draw();};$('vfront').onclick=()=>{S.yaw=0;S.el=0;draw();};$('vside').onclick=()=>{S.yaw=-PI/2;S.el=0;draw();};
['tsh','tsp','tsph','tax','tcr','thalf'].forEach(id=>$(id).onchange=draw);
$('rmode').onchange=e=>{S.mode=e.target.value;draw();};$('base').onchange=e=>{S.base=BASES[e.target.value];draw();};$('unit').onchange=e=>{S.unit=UNITS[e.target.value];draw();};
window.addEventListener('resize',fit);
const q=new URLSearchParams(location.search);if(q.get('yaw'))S.yaw=+q.get('yaw')*PI/180;if(q.get('el'))S.el=+q.get('el')*PI/180;if(q.get('zoom'))S.zoom=+q.get('zoom');
if(q.get('mode')){S.mode=q.get('mode');$('rmode').value=S.mode;}if(q.get('base')&&BASES[q.get('base')]){S.base=BASES[q.get('base')];$('base').value=q.get('base');}
fit();
// ---- self-check against the engine ----
V.check('ten curves',SEG.length===10&&D.samples.length===10,SEG.length);
D.samples.forEach(sm=>{const f=FUN.find(a=>a[0]===sm.name)[1];let ey=0,eu=0,et=0;sm.pts.forEach(p=>{ey=Math.max(ey,Math.abs(f(p.x)-p.y)/Math.max(1,Math.abs(p.y)));const n=native(p.x,p.y,10,1);
   if(p.u!==null)eu=Math.max(eu,Math.abs(n.u-p.u));et=Math.max(et,Math.abs(n.theta-p.theta));});
 V.check('y = '+sm.name+': function values',ey<1e-12,ey);V.check('y = '+sm.name+': depth u',eu<1e-11,eu);V.check('y = '+sm.name+': polar angle pi/2',et===0,et);
 V.check('y = '+sm.name+': segments',SEG.find(a=>a.n===sm.name).segs.length===sm.segments,SEG.find(a=>a.n===sm.name).segs.length+' / '+sm.segments);});
V.check('crossings: '+D.n_crossings,CR.length===D.n_crossings,CR.length);
CR.forEach(c=>{const fa=FUN.find(a=>a[0]===c.a)[1],fb=FUN.find(a=>a[0]===c.b)[1];V.check('crossing '+c.a+' x '+c.b+' at x = '+c.x.toFixed(6),Math.abs(fa(c.x)-fb(c.x))<1e-6,Math.abs(fa(c.x)-fb(c.x)));});
// the base and the unit move only the depth: the display position is the same for every base and unit (decades mode)
let dpos=0;[[2,1],[Math.E,PI],[PI,1],[(1+Math.sqrt(5))/2,PI]].forEach(([b,u])=>{CR.concat(D.samples.flatMap(s=>s.pts.map(p=>({x:p.x,y:p.y})))).forEach(c=>{const a=place(c.x,c.y,10,1,'decades'),bb=place(c.x,c.y,b,u,'decades');
 dpos=Math.max(dpos,Math.hypot(a[0]-bb[0],a[1]-bb[1],a[2]-bb[2]));});});
V.check('display position does not depend on the base or the unit (decades)',dpos<1e-12,dpos);
D.shells10.forEach(s=>V.check('shell u = '+s.u,V.close(Math.pow(10,s.u),s.rho,1e-12),s.rho));
D.shells2.forEach(s=>V.check('shell base 2, unit pi, u = '+s.u,V.close(PI*Math.pow(2,s.u),s.rho,1e-12),s.rho));
V.check('engine round trip (Cartesian, native, Cartesian) below 1e-13',D.roundtrip.cartesian_relative<1e-13,D.roundtrip.cartesian_relative);
V.check('engine: angles and placement identical for every base (largest difference 0)',D.invariance.theta===0&&D.invariance.phi===0&&D.invariance.xy===0,JSON.stringify(D.invariance));
V.check('projection: top view has no depth change in z',(()=>{const s0=S.yaw,e0=S.el;S.yaw=0;S.el=PI/2;const a=proj([0.3,0.4,0])[0],b=proj([0.3,0.4,0.9])[0];S.yaw=s0;S.el=e0;return Math.abs(a-b)<1e-12;})());
""")

emit(HERE, "uns", "Universal Native Space: the arena",
     "The arena as a coordinate system: a distance and two angles, with the ten curves of the graph placed on its equatorial plane.",
     "uns_data.js", "UNSDATA", pages, SOURCES, REFS)
