"""The P versus NP box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
D = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["pnp"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="pnp", title="4 · P versus NP",
    statement=("A decision problem is in <b>P</b> if some algorithm solves it in time polynomial in the input size, and in <b>NP</b> if a proposed solution (a certificate) can be checked in polynomial time. "
               "<b>Is P = NP?</b> Equivalently: can finding always be made as cheap as checking? (Cook; Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/millennium/p-vs-np/", "Clay Mathematics Institute, P versus NP"),
    engine="p_vs_np, sat_random_3sat, sat_verify, sat_dpll, sat_count_models, sat_phase_transition, sat_walksat, sat_landscape",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the SAT functions; the retired Red/Blue definition kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests: DPLL against enumeration, the cost of verification, the landscape"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/pnp/PAPER.md", "ValaQuenta/paper/clay/pnp/PAPER.md", "the P versus NP paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-015: the retired Red/Blue definition of P and NP"),
]
REFS = [
    ("Clay Mathematics Institute, P versus NP (problem statement).", "https://www.claymath.org/millennium/p-vs-np/"),
    ("matharium, \"Millennium Problems\" slide series (slide 2 of 7: a radial binary decision tree with one highlighted path; a social-media post used as the model for the first page; the pages here are computed).", None),
    ("D. Mitchell, B. Selman, H. Levesque (1992), Hard and Easy Distributions of SAT Problems, AAAI-92, pp. 459–465 (random formulas are hard in a narrow region of clause density; found by search and its abstract read, not the paper itself).", "https://mlanthology.org/aaai/1992/mitchell1992aaai-hard"),
    ("The cavity-method value of the random 3-SAT threshold, about 4.267, and the rigorous lower bound 3.52 (Hajiaghayi and Sorkin) are known to this gallery only through search summaries and the abstract of another paper; the original sources were not read and no number on these pages depends on them.", None),
    ("S. Cook (1971), The complexity of theorem-proving procedures; L. Levin (1973); R. Karp (1972), Reducibility among combinatorial problems (cited, not re-read).", None),
    ("T. Baker, J. Gill, R. Solovay (1975); A. Razborov, S. Rudich (1994), Natural proofs; S. Aaronson, A. Wigderson (2009), Algebrization (the three barriers; cited, not re-read).", None),
    ("M. Davis, H. Putnam (1960); M. Davis, G. Logemann, D. Loveland (1962), the DPLL procedure; B. Selman, H. Kautz, B. Cohen (1994), WalkSAT (cited, not re-read).", None),
]
PAGES = []
f = lambda x, n=3: f"{x:.{n}f}"
PH = D["phase"]
SC = D["scaling"]

# ------------------------------------------------------------- 1 tree
PAGES.append(dict(
    fname="canvas2d_pnp_tree.html", title="The search tree: finding a certificate by branching",
    sub="A DPLL solver on a random 3-SAT instance, drawn as a radial binary tree with the path to the satisfying assignment highlighted.",
    about=card("Each node is one call of a deterministic DPLL solver (unit propagation, then branch on the smallest unassigned variable of the first unsatisfied clause, False before True). Blue edges set a variable to False, orange to True. Red dots are conflicts (a clause with every literal false); the gold dot is the satisfying leaf and the gold path leads to it. The instance is generated from a seed by the same generator as the Python engine.",
               "Change the number of variables, the clause density and the seed. A tree that is a single gold path was solved without backtracking; many red branches mean the solver explored and abandoned parts of the space. With no gold dot the formula is unsatisfiable and the whole tree is the proof. Checking the final assignment costs at most 3m literal evaluations, shown below the tree.",
               "That searching for a certificate means exploring a tree whose size depends on the instance, while checking a given certificate is a single linear pass: the asymmetry the P versus NP question is about, on a tiny case you can see.",
               "That finding is hard in general: these are small random instances solved by a simple algorithm. Tree size on random 3-SAT instances at 12 variables says nothing about worst cases or about what polynomial-time algorithms exist.",
               f"The page opens on 20 variables, 85 clauses, seed 63 (satisfiable, 60 nodes in the Python engine). Instance (12 variables, 50 clauses, seed 1): satisfiable, {D['tree']['nodes']} nodes ({D['tree']['kinds']['branch']} branching, {D['tree']['kinds']['conflict']} conflicts, {D['tree']['kinds']['sat']} satisfying); the JavaScript solver reproduces its node count, assignment and tree composition on load, and six 20-variable instances."),
    body="""<div class="card"><div class="row"><label>variables n <input type="range" id="nn" min="6" max="24" value="20"></label><span id="nnv" class="mono"></span><label>density m/n <input type="range" id="al" min="200" max="700" value="425"></label><span id="alv" class="mono"></span><label>seed <input type="number" id="sd" min="1" max="999" value="63" style="width:5em"></label><button id="rn">next seed</button><label><input type="checkbox" id="lb" checked> show labels of the path</label></div>
<canvas id="cv" width="940" height="640"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');['nn','al','sd','lb'].forEach(id=>$(id).oninput=draw);$('rn').onclick=()=>{$('sd').value=+$('sd').value+1;draw();};if(Q.get('seed'))$('sd').value=Q.get('seed');if(Q.get('n'))$('nn').value=Q.get('n');if(Q.get('a'))$('al').value=Math.round(+Q.get('a')*100);
function draw(){const n=+$('nn').value,al=+$('al').value/100,m=Math.round(al*n),sd=+$('sd').value;$('nnv').textContent='n = '+n;$('alv').textContent='m = '+m+' (m/n = '+(m/n).toFixed(2)+')';const cl=K.random3sat(n,m,sd),d=K.dpll(cl,n,true,6000),g=K.fit(cv,940,640);g.clearRect(0,0,940,640);
 const T=d.tree,by={};T.forEach(t=>by[t.id]=t);const kids={};T.forEach(t=>{(kids[t.parent]=kids[t.parent]||[]).push(t.id);});
 if(d.satisfiable===null){g.fillStyle=css('--bad');g.font='14px system-ui';g.fillText('more than 6000 nodes: not drawn',20,40);$('info').textContent='search stopped at 6000 nodes';return;}
 const leaves={};const lc=id=>{const ch=kids[id]||[];leaves[id]=ch.length?ch.reduce((s,c)=>s+lc(c),0):1;return leaves[id];};const root=T.find(t=>t.parent===0).id;lc(root);const pos={},depth={};
 const place=(id,a0,a1,dp)=>{depth[id]=dp;const am=(a0+a1)/2;pos[id]=[am,dp];let a=a0;(kids[id]||[]).forEach(c=>{const w=(a1-a0)*leaves[c]/leaves[id];place(c,a,a+w,dp+1);a+=w;});};place(root,-PI/2,3*PI/2,0);
 const maxd=Math.max(...Object.values(depth)),cx=470,cy=320,R=290,XY=id=>{const [a,dp]=pos[id],r=maxd?R*dp/maxd:0;return[cx+r*Math.cos(a),cy+r*Math.sin(a)];};
 let satId=null;T.forEach(t=>{if(t.kind==='sat')satId=t.id;});const onpath=new Set();let k=satId;while(k){onpath.add(k);k=by[k]?by[k].parent:0;}
 g.lineWidth=1;T.forEach(t=>{if(!t.parent)return;const a=XY(t.parent),b=XY(t.id);g.strokeStyle=onpath.has(t.id)?'#f5c542':(t.value?css('--inv'):css('--nil'));g.globalAlpha=onpath.has(t.id)?1:.55;g.lineWidth=onpath.has(t.id)?3.2:1;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});g.globalAlpha=1;g.lineWidth=1;
 T.forEach(t=>{const p=XY(t.id);if(t.kind==='conflict'){g.fillStyle=css('--bad');g.beginPath();g.arc(p[0],p[1],3,0,7);g.fill();}else if(t.kind==='sat'){g.fillStyle='#f5c542';g.strokeStyle='#000';g.beginPath();g.arc(p[0],p[1],7,0,7);g.fill();g.stroke();}else{g.fillStyle=css('--fg');g.beginPath();g.arc(p[0],p[1],2.4,0,7);g.fill();}});
 if($('lb').checked)T.forEach(t=>{if(onpath.has(t.id)&&t.var){const p=XY(t.id);g.fillStyle=css('--fg');g.font='10px system-ui';g.fillText('x'+t.var+(t.value?'=1':'=0'),p[0]+5,p[1]-4);}});
 g.fillStyle=css('--fg');g.beginPath();g.arc(cx,cy,5,0,7);g.fill();g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('DPLL search tree (root at the centre, depth outward) · blue: variable set False · orange: set True · red: conflict · gold: satisfying leaf and its path',10,18);
 const kinds=k=>T.filter(t=>t.kind===k).length,v=d.satisfiable?K.verify(cl,d.assignment):null;$('info').textContent='n = '+n+'  m = '+m+'  seed '+sd+'   '+(d.satisfiable?'SATISFIABLE':'UNSATISFIABLE')+'   nodes '+d.nodes+' (branching '+kinds('branch')+', conflicts '+kinds('conflict')+', satisfying '+kinds('sat')+')   depth '+maxd+'\n'+(v?'checking the certificate: '+v.ops+' literal evaluations (bound 3m = '+v.bound+'): '+(v.satisfies?'valid':'INVALID'):'unsatisfiable: no certificate; the tree is the exhaustive refutation');}
draw();
"""))

# ------------------------------------------------------------- 2 threshold
PAGES.append(dict(
    fname="canvas2d_pnp_threshold.html", title="Easy, hard, easy: the phase transition of random 3-SAT",
    sub="As the clause density m/n rises, random formulas change from nearly always satisfiable to nearly never, and the search is hardest in between.",
    about=card("Left: the fraction of satisfiable random 3-SAT formulas against the density α = m/n, for 20, 30 and 40 variables (100 instances per point, DPLL decides each). Right: the median number of search nodes against α on a logarithmic scale. Below: draw your own instance (n, α, seed) and a strip of 30 instances at that density, solved live in the browser by the same solver.",
               "The satisfiable fraction falls from 1 to 0 as α grows, and the curves for larger n are steeper; the median effort peaks where the fraction crosses one half. Drag α in the live panel through that region and watch the bars of the strip grow and fall.",
               "The easy–hard–easy pattern of random SAT (Mitchell, Selman, Levesque 1992): instances far from the transition are easy for a simple search, instances near it are hardest. The measured density at which the satisfiable fraction falls to one half is "
               + ", ".join(f"{f(PH[n]['half'], 2)} for n = {n}" for n in PH) + " (finite-size values; the transition is at about 4.27 in the limit, a literature value known here only through search summaries).",
               "That 3-SAT needs exponential time: the instances are random and small, and a transition in a random ensemble is not a statement about the worst case. The peak sharpens and moves slowly with n and 40 variables is far from the limit.",
               "Peak median effort (nodes) near the transition: " + ", ".join(f"n = {n}: {max(r['median_nodes'] for r in PH[n]['rows'])}" for n in PH) + "; at density 2: satisfiable fraction " + ", ".join(f"{PH[n]['rows'][0]['p_sat']:.2f}" for n in PH) + "; at density 7: " + ", ".join(f"{PH[n]['rows'][-1]['p_sat']:.2f}" for n in PH) + " (checked on load; the browser reproduces the Python instances and node counts)."),
    body="""<div class="card"><div class="pair"><canvas id="c1" width="460" height="330"></canvas><canvas id="c2" width="460" height="330"></canvas></div>
<div class="row"><label>n <input type="range" id="nn" min="10" max="60" value="30"></label><span id="nnv" class="mono"></span><label>density α <input type="range" id="al" min="20" max="70" value="43"></label><span id="alv" class="mono"></span><label>seed <input type="number" id="sd" min="1" max="999" value="1" style="width:5em"></label></div>
<canvas id="c3" width="940" height="200"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const c1=$('c1'),c2=$('c2'),c3=$('c3'),P=D.pnp.phase,cols={'20':css('--nil'),'30':css('--ok'),'40':css('--inv')};['nn','al','sd'].forEach(id=>$(id).oninput=live);if(Q.get('a'))$('al').value=Math.round(+Q.get('a')*10);
function draw(){const g=K.fit(c1,460,330),L=44,T=14,W=400,H=270,X=a=>L+W*(a-2)/5,Y=p=>T+H-H*p;g.clearRect(0,0,460,330);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 Object.keys(P).forEach(n=>{g.strokeStyle=cols[n];g.lineWidth=2;g.beginPath();P[n].rows.forEach((r,i)=>{i?g.lineTo(X(r.alpha),Y(r.p_sat)):g.moveTo(X(r.alpha),Y(r.p_sat));});g.stroke();P[n].rows.forEach(r=>{g.fillStyle=cols[n];g.beginPath();g.arc(X(r.alpha),Y(r.p_sat),2.6,0,7);g.fill();});});g.lineWidth=1;
 g.strokeStyle=css('--bad');g.setLineDash([4,3]);g.beginPath();g.moveTo(X(4.27),T);g.lineTo(X(4.27),T+H);g.stroke();g.setLineDash([]);g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let a=2;a<=7;a++)g.fillText(a,X(a),T+H+14);g.textAlign='left';g.fillText('fraction satisfiable against α = m/n · n = 20 blue, 30 green, 40 orange · red dashed: 4.27 (literature value)',L+2,T+10);
 const g2=K.fit(c2,460,330),mx=Math.max(...Object.values(P).flatMap(v=>v.rows.map(r=>r.median_nodes))),Y2=v=>T+H-H*Math.log10(Math.max(v,1))/Math.log10(mx*1.2);g2.clearRect(0,0,460,330);g2.strokeStyle=css('--line');g2.strokeRect(L,T,W,H);
 Object.keys(P).forEach(n=>{g2.strokeStyle=cols[n];g2.lineWidth=2;g2.beginPath();P[n].rows.forEach((r,i)=>{i?g2.lineTo(X(r.alpha),Y2(r.median_nodes)):g2.moveTo(X(r.alpha),Y2(r.median_nodes));});g2.stroke();});g2.lineWidth=1;g2.setLineDash([4,3]);g2.strokeStyle=css('--bad');g2.beginPath();g2.moveTo(X(4.27),T);g2.lineTo(X(4.27),T+H);g2.stroke();g2.setLineDash([]);
 g2.fillStyle=css('--mut');g2.font='11px system-ui';g2.textAlign='center';for(let a=2;a<=7;a++)g2.fillText(a,X(a),T+H+14);g2.textAlign='left';g2.fillText('median DPLL nodes against α (log scale)',L+2,T+10);live();}
function live(){const n=+$('nn').value,al=+$('al').value/10,m=Math.round(al*n),sd=+$('sd').value;$('nnv').textContent='n = '+n;$('alv').textContent='α = '+al.toFixed(1)+' (m = '+m+')';const g=K.fit(c3,940,200),r=K.dpll(K.random3sat(n,m,sd),n,false,400000);const res=[];let sats=0;for(let k=0;k<30;k++){const q=K.dpll(K.random3sat(n,m,1000+k),n,false,400000);res.push(q.nodes);if(q.satisfiable)sats++;}
 const mx=Math.max(...res,1),L=40,W=880,H=150;g.clearRect(0,0,940,200);g.strokeStyle=css('--line');g.strokeRect(L,16,W,H);res.forEach((v,i)=>{g.fillStyle=css('--inv');g.fillRect(L+W*i/30+3,16+H-H*Math.log10(Math.max(v,1))/Math.log10(mx*1.2||10),W/30-6,H*Math.log10(Math.max(v,1))/Math.log10(mx*1.2||10));});
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('30 instances at this density (seeds 1000..1029): DPLL nodes, log scale · '+sats+' of 30 satisfiable',L+4,28);const s=[...res].sort((a,b)=>a-b);
 $('info').textContent='your instance (n = '+n+', m = '+m+', seed '+sd+'): '+(r.satisfiable===null?'gave up':r.satisfiable?'SATISFIABLE':'UNSATISFIABLE')+' after '+r.nodes+' nodes\nstrip of 30: median '+s[15]+' nodes, largest '+s[29]+', '+sats+' of 30 satisfiable';}
draw();
"""))

# ------------------------------------------------------------- 3 scaling
slope_pts = [(r["n"], math.log(r["median_ops"])) for r in SC if r["n"] >= 40]
mx = sum(x for x, _ in slope_pts) / len(slope_pts); my = sum(y for _, y in slope_pts) / len(slope_pts)
slope = sum((x - mx) * (y - my) for x, y in slope_pts) / sum((x - mx) ** 2 for x, _ in slope_pts)
ratio = [r["median_ops"] / (3 * r["m"]) for r in SC]
PAGES.append(dict(
    fname="canvas2d_pnp_scaling.html", title="Checking is linear; finding grows",
    sub="At the hardest density (m/n = 4.26), the work of checking a certificate against the work of finding one, in the same unit, as the instance grows.",
    about=card("At clause density 4.26, for n from 10 to 100 variables (40 random instances each), the work of the DPLL solver counted in literal evaluations (the unit in which checking is counted), against the work of checking a solution (at most 3m literal evaluations, a straight line) and against trying every assignment (2ⁿ assignments, each checked at up to 3m evaluations). The vertical axis can be logarithmic or linear; the node counts of the search are in the table.",
               "On the logarithmic axis a straight rising line is exponential growth. The verification line is nearly flat in comparison; the solver's median work starts well above it and rises faster; trying every assignment rises far above everything. Switch to the linear axis to see how little room the verification line takes. The table gives, for each n, the median nodes, the median literal evaluations, the largest value, and the satisfiable fraction.",
               "That for this solver on random instances the work of finding exceeds the work of checking by a factor of " + f(min(ratio), 1) + " at n = " + str(SC[ratio.index(min(ratio))]['n']) + " and " + f(ratio[-1], 1) + " at n = 100 (median, same unit), and that the median work grows by a factor of about " + f(math.exp(slope * 10), 2) + " per ten added variables over n ≥ 40 (ln slope " + f(slope, 3) + " per variable): a measured trend over a small range that does not establish an exponential law.",
               "That no polynomial-time algorithm exists. This is one solver (no clause learning) on one random ensemble; the trend over n = 40 to 100 can be fitted by an exponential or by a high power, and a better algorithm moves it. It is not evidence about the worst case or about P versus NP.",
               "At n = 10, 60, 100: median literal evaluations " + ", ".join(str(next(r['median_ops'] for r in SC if r['n'] == n)) for n in (10, 60, 100)) + "; verification bound 3m = " + ", ".join(str(3 * next(r['m'] for r in SC if r['n'] == n)) for n in (10, 60, 100)) + "; median nodes " + ", ".join(str(next(r['median'] for r in SC if r['n'] == n)) for n in (10, 60, 100)) + " (m = round(4.26 n); the JavaScript counts nodes and literal evaluations equal Python's on six instances, checked on load)."),
    body="""<div class="card"><div class="row"><label>vertical axis <select id="ax"><option value="log" selected>logarithmic</option><option value="lin">linear</option></select></label><label><input type="checkbox" id="mn" checked> mean</label><label><input type="checkbox" id="mx"> largest</label><label><input type="checkbox" id="bf" checked> every assignment</label></div>
<canvas id="cv" width="940" height="430"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),S=D.pnp.scaling;['ax','mn','mx','bf'].forEach(id=>$(id).oninput=draw);
function draw(){const g=K.fit(cv,940,430),L=70,T=16,W=850,H=350,lg=$('ax').value==='log',ymaxlog=13,X=n=>L+W*(n-10)/90,mxv=Math.max(...S.map(r=>r.max_ops),...S.map(r=>3*r.m)),Y=v=>lg?T+H-H*Math.log10(Math.max(v,1))/ymaxlog:T+H-H*v/mxv;g.clearRect(0,0,940,430);g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);
 const line=(f,c,w,dash)=>{g.strokeStyle=c;g.lineWidth=w;g.setLineDash(dash||[]);g.beginPath();let first=true;S.forEach(r=>{const y=f(r);if(!isFinite(y))return;first?g.moveTo(X(r.n),Y(y)):g.lineTo(X(r.n),Y(y));first=false;});g.stroke();g.setLineDash([]);g.lineWidth=1;};
 if($('bf').checked&&lg)line(r=>Math.pow(2,r.n)*3*r.m,css('--mut'),1.4,[6,4]);if($('mx').checked)line(r=>r.max_ops,css('--bad'),1.4,[2,3]);if($('mn').checked)line(r=>r.mean_ops,css('--ok'),2);line(r=>r.median_ops,css('--inv'),2.8);line(r=>3*r.m,css('--nil'),2.8);
 g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let n=10;n<=100;n+=10)g.fillText(n,X(n),T+H+14);g.textAlign='right';if(lg)for(let e=0;e<=ymaxlog;e+=2)g.fillText('1e'+e,L-6,Y(Math.pow(10,e))+3);else for(let k=0;k<=5;k++)g.fillText(Math.round(mxv*k/5),L-6,T+H-H*k/5+3);g.textAlign='left';
 g.fillText('variables n · orange: median literal evaluations of the search · green: mean · red dotted: largest · blue: checking, 3m · grey dashed: every assignment (log axis only)',L+4,T+12);
 const pts=S.filter(r=>r.n>=40),mx0=pts.reduce((a,r)=>a+r.n,0)/pts.length,my0=pts.reduce((a,r)=>a+Math.log(r.median_ops),0)/pts.length,sl=pts.reduce((a,r)=>a+(r.n-mx0)*(Math.log(r.median_ops)-my0),0)/pts.reduce((a,r)=>a+(r.n-mx0)**2,0);
 $('info').textContent='n   m    check 3m  nodes(med)  search evals(med)  search/check  largest evals  satisfiable\n'+S.map(r=>String(r.n).padEnd(4)+String(r.m).padEnd(5)+String(3*r.m).padEnd(10)+String(r.median).padEnd(12)+String(r.median_ops).padEnd(19)+(r.median_ops/(3*r.m)).toFixed(1).padEnd(14)+String(r.max_ops).padEnd(15)+(r.p_sat*100).toFixed(0)+'%').join('\n')+'\nslope of ln(median evaluations) against n for n ≥ 40: '+sl.toFixed(3)+' per variable (factor '+Math.exp(sl*10).toFixed(2)+' per ten variables)';}
draw();
"""))

# ------------------------------------------------------------- 4 hypercube
PAGES.append(dict(
    fname="canvas2d_pnp_hypercube.html", title="The cube of assignments: each clause cuts away a corner",
    sub="The 16 truth assignments of 4 variables are the corners of a 4-cube; every clause removes the 2 corners where all three of its literals are false.",
    about=card("The 16 vertices are the assignments of four variables x₁…x₄ (bit i is the value of xᵢ), joined when they differ in one variable: the 4-cube (tesseract), drawn in a three-dimensional projection that you can rotate. Add the clauses of a seeded random 3-SAT formula one at a time with the slider. A vertex is coloured by how many clauses it violates (blue: none, red: many); gold vertices satisfy every clause so far.",
               "Move the slider from 0 to 20 clauses and watch the gold corners disappear (each 3-clause removes the two corners that falsify all its literals). Drag to rotate, or press animate to turn the cube through the fourth dimension. The list below the picture gives each clause as the cut it makes.",
               "That a satisfiability instance is a region of the Boolean hypercube defined by cutting away subcubes, that the number of satisfying assignments only falls as clauses are added (here from 16 to " + str(D['hypercube']['counts'][-1]) + "), and that the search for a certificate is a search for a surviving corner.",
               "Anything about large n: the hypercube has 2ⁿ vertices and this picture stops at n = 4 (the same construction at n = 50 has about 10¹⁵ corners, which is why the search tree of the first page is needed).",
               "Satisfying assignments after 0, 5, 10, 15, 20 clauses: " + ", ".join(str(D['hypercube']['counts'][k]) for k in (0, 5, 10, 15, 20)) + " (the JavaScript enumeration equals the Python enumeration at all 21 values, checked on load)."),
    body="""<div class="card"><div class="row"><label>clauses added <input type="range" id="kk" min="0" max="20" value="8" style="width:260px"></label><span id="kkv" class="mono"></span><button id="an">animate</button></div>
<canvas id="cv" width="940" height="520"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),HC=D.pnp.hypercube;let yaw=.7,pitch=.5,w4=.5,anim=false,drag=null,last=null;$('kk').oninput=draw;if(Q.get('k'))$('kk').value=+Q.get('k');$('an').onclick=()=>{anim=!anim;$('an').textContent=anim?'stop':'animate';last=null;};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(-1.5,Math.min(1.5,drag[3]+(e.clientY-drag[1])*.008));draw();};cv.onpointerup=()=>drag=null;
const proj=x=>{let v=[0,1,2,3].map(i=>((x>>i)&1)?1:-1);const c=Math.cos(w4),s=Math.sin(w4);let X=v[0]*c-v[3]*s,W=v[0]*s+v[3]*c,Y=v[1],Z=v[2];const k=1/(2.6-W*.6);X*=k;Y*=k;Z*=k;const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);const u=X*cy-Z*sy,v2=X*sy+Z*cy;return[470+170*u,270+170*(Y*cp-v2*sp),v2];};
function draw(){const k=+$('kk').value,cl=HC.clauses.slice(0,k);$('kkv').textContent=k+' clauses';const g=K.fit(cv,940,520);g.clearRect(0,0,940,520);const viol=x=>cl.filter(c=>!c.some(l=>((x>>(Math.abs(l)-1))&1)===(l>0?1:0))).length,P=[];for(let x=0;x<16;x++)P.push(proj(x));
 g.strokeStyle=css('--line');g.lineWidth=1.2;for(let x=0;x<16;x++)for(let b=0;b<4;b++){const y=x^(1<<b);if(y>x){g.beginPath();g.moveTo(P[x][0],P[x][1]);g.lineTo(P[y][0],P[y][1]);g.stroke();}}
 let sol=0;const order=[...Array(16).keys()].sort((a,b)=>P[b][2]-P[a][2]);order.forEach(x=>{const v=viol(x);if(v===0)sol++;const f=Math.min(1,v/6);g.fillStyle=v===0?'#f5c542':'hsl('+(220-220*f)+',70%,'+(55-12*f)+'%)';g.strokeStyle=v===0?'#000':'rgba(0,0,0,.3)';g.beginPath();g.arc(P[x][0],P[x][1],v===0?11:7,0,7);g.fill();g.stroke();g.fillStyle=css('--fg');g.font='10px system-ui';g.textAlign='center';g.fillText(x.toString(2).padStart(4,'0').split('').reverse().join(''),P[x][0],P[x][1]-14);});g.textAlign='left';
 g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('4-cube of assignments (labels: x₁x₂x₃x₄) · gold: satisfies all clauses so far · blue to red: number of violated clauses',10,18);
 $('info').textContent='clauses added: '+k+'   satisfying assignments: '+sol+' (enumeration: '+K.models(cl,4)+')\n'+cl.map((c,i)=>(i+1)+'. ('+c.map(l=>(l<0?'¬':'')+'x'+Math.abs(l)).join(' ∨ ')+')  removes the corners with '+c.map(l=>'x'+Math.abs(l)+'='+(l>0?0:1)).join(', ')).slice(Math.max(0,k-6)).join('\n');}
function tick(ts){if(anim){if(last!==null){w4+=(ts-last)/1500;}last=ts;draw();}requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
"""))

# ------------------------------------------------------------- 5 landscape
LD = D["landscape"]
PAGES.append(dict(
    fname="canvas2d_pnp_landscape.html", title="The energy landscape of a formula",
    sub="The number of unsatisfied clauses at each of the 1,024 assignments of 10 variables, as a terrain with a local-search walker.",
    about=card("Each of the 2¹⁰ = 1,024 assignments of ten variables is one cell of a 32 × 32 grid, ordered by Gray code so that neighbouring cells differ in one variable. Height: the number of clauses of a seeded random 3-SAT formula (42 clauses) that the assignment violates. Valleys are assignments that violate few clauses; the lowest valleys (height 0, gold) are the satisfying assignments. The orange trail is WalkSAT, a local search that repeatedly flips one variable of a random violated clause.",
               "Drag to rotate, wheel to zoom. Press play to run the search flip by flip, or step through it; the readout gives the number of unsatisfied clauses. Many separate valleys are local minima where a single flip cannot help: the walker needs the random-walk moves to climb out. Change the seed to see another formula's landscape.",
               "That a SAT instance defines an energy landscape on the hypercube whose global minima are exactly the certificates, that it has many local minima, and that a simple local search can find a global one in this small case. For the baked formula (seed " + str(LD['seed']) + ") there are " + str(LD['global_minima']) + " satisfying assignments and " + str(LD['local_minima']) + " assignments from which no single flip lowers the count.",
               "Hardness: ten variables is trivial. The grid arrangement shows only some of the single-flip neighbours as grid neighbours (each assignment has 10, a grid cell shows 4), so adjacency on the page understates the connectivity of the real hypercube.",
               f"Instance (10 variables, 42 clauses, seed {LD['seed']}): minimum {LD['minimum']}, global minima {LD['global_minima']}, local minima {LD['local_minima']}; the WalkSAT walk from seed 3 took {LD['walk']['flips']} flips and {'solved it' if LD['walk']['solved'] else 'did not solve it'} (the JavaScript landscape and walk equal the Python ones on load)."),
    body="""<div class="card"><div class="row"><button id="pl">play</button><button id="st">step</button><button id="rs">restart</button><label>speed <input type="range" id="sp" min="0" max="100" value="45"></label><label>seed <input type="number" id="sd" min="1" max="999" value="@SEED@" style="width:5em"></label><span id="kv" class="mono"></span></div>
<canvas id="cv" width="940" height="560"></canvas><div class="info mono pre" id="info"></div></div>""".replace("@SEED@", str(LD["seed"])),
    script=r"""
const cv=$('cv'),LD=D.pnp.landscape;let yaw=-.6,pitch=.95,zoom=1,drag=null,run=false,last=null,step=0,acc=0,cl,L,W,cell;
['sd'].forEach(id=>$(id).oninput=setup);$('pl').onclick=()=>{run=!run;$('pl').textContent=run?'pause':'play';last=null;};$('st').onclick=()=>{step=Math.min(step+1,W.path.length-1);draw();};$('rs').onclick=()=>{step=0;draw();};
cv.onpointerdown=e=>{drag=[e.clientX,e.clientY,yaw,pitch];cv.setPointerCapture(e.pointerId);};cv.onpointermove=e=>{if(!drag)return;yaw=drag[2]+(e.clientX-drag[0])*.008;pitch=Math.max(.15,Math.min(1.5,drag[3]+(e.clientY-drag[1])*.008));draw();};cv.onpointerup=()=>drag=null;cv.onwheel=e=>{e.preventDefault();zoom=Math.max(.5,Math.min(3,zoom*(e.deltaY<0?1.1:1/1.1)));draw();};
const gray=i=>i^(i>>1),ig=g=>{let i=0;for(;g;g>>=1)i^=g;return i;};
function setup(){cl=K.random3sat(10,42,+$('sd').value);L=K.landscape(cl,10);W=K.walksat(cl,10,3,400);step=0;draw();}
function draw(){const g=K.fit(cv,940,560);g.clearRect(0,0,940,560);const S=270*zoom,cx=470,cy=300,cyw=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch),hmax=Math.max(...L.h);
 const cellOf=x=>{const hi=x>>5,lo=x&31;return[ig(hi),ig(lo)];};const xOf=(r,c)=>(gray(r)<<5)|gray(c);
 const proj=(i,j,z)=>{const x=(i/32-.5)*2,y=(j/32-.5)*2,u=x*cyw-y*sy,v=x*sy+y*cyw;return[cx+S*.85*u,cy+S*.85*(v*sp-z*cp*.9)*.9,v];};
 const cells=[];for(let i=0;i<32;i++)for(let j=0;j<32;j++)cells.push([i,j,proj(i+.5,j+.5,0)[2]]);cells.sort((a,b)=>b[2]-a[2]);const H=(i,j)=>L.h[xOf(i%32,j%32)]/hmax*.5;
 cells.forEach(([i,j])=>{const q=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]].map(([a,b])=>proj(a,b,H(a,b))),hv=L.h[xOf(i,j)];g.fillStyle=hv===L.min?'#f5c542':'hsl('+(220-190*hv/hmax)+',65%,'+(60-22*hv/hmax)+'%)';g.strokeStyle='rgba(0,0,0,.18)';g.beginPath();q.forEach((p,k)=>k?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fill();g.stroke();});
 g.strokeStyle='#e8590c';g.lineWidth=2.4;g.beginPath();for(let k=0;k<=step;k++){const [r,c]=cellOf(W.path[k]),p=proj(r+.5,c+.5,H(r,c)+.02);k?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();g.lineWidth=1;
 {const [r,c]=cellOf(W.path[step]),p=proj(r+.5,c+.5,H(r,c)+.02);g.fillStyle='#fff';g.strokeStyle='#e8590c';g.lineWidth=2.5;g.beginPath();g.arc(p[0],p[1],6,0,7);g.fill();g.stroke();g.lineWidth=1;}
 g.fillStyle=css('--mut');g.font='12px system-ui';g.fillText('height = unsatisfied clauses at each of the 1,024 assignments (Gray-code grid) · gold: satisfying assignments · orange: WalkSAT · drag to rotate',10,18);
 $('kv').textContent='flip '+step+' of '+W.flips;$('info').textContent='seed '+$('sd').value+'   minimum '+L.min+'   global minima '+L.global+'   local minima '+L.local+'   highest '+hmax+'\ncurrent assignment '+W.path[step].toString(2).padStart(10,'0').split('').reverse().join('')+' (x₁…x₁₀)   unsatisfied clauses now '+W.unsat[step]+(step===W.flips?(W.solved?'   SOLVED':'   stopped without a solution'):'');}
function tick(ts){if(run){if(last!==null){acc+=ts-last;const iv=Math.pow(10,2.6-(+$('sp').value)/100*2);if(acc>iv){acc=0;if(step<W.path.length-1)step++;else{run=false;$('pl').textContent='play';}draw();}}last=ts;}else last=null;requestAnimationFrame(tick);}
setup();requestAnimationFrame(tick);
"""))
