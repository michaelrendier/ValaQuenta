"""The Hodge box of the clay_millennium gallery: the statement and five Canvas 2D pages. Numbers in the About panels are read from clay_data.js at build time."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = open(os.path.join(HERE, "clay_data.js"), encoding="utf-8").read()
D = json.loads(_raw[_raw.index("window.CLAYDATA = ") + len("window.CLAYDATA = "):_raw.rindex(";")])["hodge"]
from pages_riemann import card  # noqa: E402

PROBLEM = dict(
    key="hodge", title="5 · The Hodge conjecture",
    statement=("On a non-singular complex projective algebraic variety X, the cohomology H<sup>2k</sup>(X, ℚ) splits by type, H<sup>k,k</sup> being the part of type (k, k). A <b>Hodge class</b> is a rational class of type (k, k). "
               "The class of any algebraic subvariety of codimension k is a Hodge class. <b>The Hodge conjecture: every Hodge class is a rational linear combination of classes of algebraic subvarieties.</b> "
               "(Hodge, 1950; Deligne, Clay Mathematics Institute, one of the seven Millennium Prize Problems.)"),
    stmt_url=("https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf", "Clay Mathematics Institute, Hodge conjecture (P. Deligne's statement)"),
    engine="hodge_conjecture, hodge_hypersurface, hodge_fermat_classes, hodge_exe, hodge_cm_depth",
)
SOURCES = [
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py", "ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py", "the Hodge functions; the retired \"one cycle per prime\" derivation kept and labelled"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py", "ValaQuenta/tests/test_clay_millennium.py", "the tests: Euler characteristic against Chern classes, Fermat ranks, E × E"),
    ("https://github.com/michaelrendier/ValaQuenta/blob/main/paper/clay/hodge/PAPER.md", "ValaQuenta/paper/clay/hodge/PAPER.md", "the Hodge paper and its code flow chart"),
    ("https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md", "ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md", "ACA-016: the retired derivation from one algebraic cycle per prime"),
]
REFS = [
    ("Clay Mathematics Institute, Hodge conjecture (statement by P. Deligne).", "https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf"),
    ("matharium, \"Millennium Problems\" slide series (slide 5 of 7: a torus with algebraic cycles drawn on it; a social-media post used as the model for the first page; the pages here are computed).", None),
    ("Hodge conjecture, Wikipedia (history: Lefschetz 1924, Atiyah–Hirzebruch, Grothendieck, Zucker; found by search, summary read).", "https://en.wikipedia.org/wiki/Hodge_conjecture"),
    ("Known cases of the Hodge conjecture, arXiv:2105.04695 (found by search, listing read; not re-read in full).", "https://arxiv.org/pdf/2105.04695"),
    ("P. Griffiths (1969), On the periods of certain rational integrals I, II, Ann. Math. 90 (the Jacobian-ring description of the primitive cohomology of a hypersurface; cited, not re-read).", None),
    ("T. Shioda (1979), The Hodge conjecture for Fermat varieties, Math. Ann. 245; Shioda and Katsura (1979), On Fermat varieties (the Galois-orbit criterion used here; cited by name, not re-read).", None),
    ("S. Lefschetz (1924), L'analysis situs et la géométrie algébrique; M. Atiyah, F. Hirzebruch (1962), Analytic cycles on complex manifolds, Topology 1; A. Grothendieck (1969), Hodge's general conjecture is false for trivial reasons, Topology 8 (cited, not re-read).", None),
]
PAGES = []
H = D["hypersurfaces"]
F2 = D["fermat2"]
EX = {e["name"]: e for e in D["exe"]}

# ------------------------------------------------------------- 1 torus
PAGES.append(dict(
    fname="canvas2d_hodge_torus.html", title="The torus and its curves: Hodge classes of E × E",
    sub="A complex torus E = ℂ/(ℤ + τℤ) with closed curves drawn on it, and the rank of the Hodge classes of the surface E × E, found by searching for an integer quadratic that τ satisfies.",
    about=card("A complex torus E = ℂ/(ℤ + τℤ), an elliptic curve, drawn as a ring in perspective (left) and as its flat parallelogram with period 1 and period τ (right). The gold curve winds a times round the long way and b times round the short way. "
               "Pick the period ratio τ with the sliders or from the list of named values.",
               "The panel under the picture is the computation: the surface E × E has second cohomology of rank 6, and a class is a Hodge class when it has type (1,1). Two classes are always there (the two fibres) and one more is always there (the graph of the identity); "
               "a fourth appears exactly when some nonzero integer triple (c₀, c₁, c₂) has c₀ + c₁τ + c₂τ² = 0, that is when τ is a quadratic irrational and E has complex multiplication. The page searches the triples with every |cᵢ| ≤ 60.",
               "That the number of independent Hodge classes (the Picard number of E × E) is 3 for a generic τ and 4 for a CM torus, and which quadratic τ satisfies. By the Lefschetz (1,1) theorem every one of these classes is algebraic, so on this surface the conjecture holds: the gold curves are the algebraic curves.",
               "That the conjecture is true in general. This is a surface (dimension 2), where Lefschetz (1924) already settled it; the open cases are codimension k with 2 ≤ k ≤ dim X − 2, which needs dimension 4 or more. The ring is drawn for orientation; a complex torus is a real torus with a complex structure, and the picture does not carry τ.",
               f"τ = i: relation {EX['i']['relation']}, discriminant {EX['i']['discriminant']}, Picard number {EX['i']['picard']}. τ = e^(2πi/3): {EX['e^(2 pi i/3)']['relation']}, discriminant {EX['e^(2 pi i/3)']['discriminant']}. τ = πi/3: no relation up to 60, Picard number {EX['pi i / 3']['picard']}."),
    body="""<div class="card"><div class="row"><label>Re τ <input type="range" id="tr" min="-50" max="50" value="0"></label><span id="trv" class="mono"></span><label>Im τ <input type="range" id="ti" min="40" max="200" value="100"></label><span id="tiv" class="mono"></span>
<label>named τ <select id="nm"><option value="">(sliders)</option><option>i</option><option>e^(2 pi i/3)</option><option>i sqrt 2</option><option>(1 + i sqrt 7)/2</option><option>0.3 + 1.1 i</option><option>pi i / 3</option><option>e^(2i)</option></select></label></div>
<div class="row"><label>a (long way) <input type="range" id="ca" min="-4" max="4" value="1"></label><span id="cav" class="mono"></span><label>b (short way) <input type="range" id="cb" min="-4" max="4" value="2"></label><span id="cbv" class="mono"></span><label>turn <input type="range" id="rt" min="0" max="628" value="40"></label></div>
<canvas id="cv" width="940" height="430"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),NM={};D.hodge.exe.forEach(e=>NM[e.name]=e);
['tr','ti','ca','cb','rt'].forEach(id=>$(id).oninput=()=>{$('nm').value='';draw();});$('nm').onchange=()=>{const e=NM[$('nm').value];if(e){$('tr').value=Math.round(e.re*100);$('ti').value=Math.round(Math.min(2,Math.max(.4,e.im))*100);}draw(e);};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}
function draw(sel){const g=K.fit(cv,940,430);g.clearRect(0,0,940,430);let tre=+$('tr').value/100,tim=+$('ti').value/100;if(sel&&sel.re!==undefined){tre=sel.re;tim=sel.im;}const a=+$('ca').value,b=+$('cb').value,rt=+$('rt').value/100;
 $('trv').textContent=tre.toFixed(2);$('tiv').textContent=tim.toFixed(2);$('cav').textContent=a;$('cbv').textContent=b;
 const R=120,r=48,cx=250,cy=215,P=(u,v)=>{const x=(R+r*Math.cos(v))*Math.cos(u),y=(R+r*Math.cos(v))*Math.sin(u),z=r*Math.sin(v);const c=Math.cos(rt),s=Math.sin(rt),x1=x*c-y*s,y1=x*s+y*c,tl=.95,y2=y1*Math.cos(tl)-z*Math.sin(tl),z2=y1*Math.sin(tl)+z*Math.cos(tl);return[cx+x1,cy+y2*.9,z2];};
 g.lineWidth=.6;g.strokeStyle=css('--line');for(let i=0;i<48;i++){g.beginPath();for(let j=0;j<=48;j++){const p=P(2*PI*i/48,2*PI*j/48);j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 for(let j=0;j<24;j++){g.beginPath();for(let i=0;i<=96;i++){const p=P(2*PI*i/96,2*PI*j/24);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
 const gg=gcd(a,b)||1;g.strokeStyle='#f5c542';g.lineWidth=2.6;g.beginPath();const N=600;for(let i=0;i<=N;i++){const t=2*PI*i/N,p=P(a*t,b*t);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();
 g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('E = ℂ/(ℤ + τℤ) as a ring; gold: the closed curve '+a+'·(long way) + '+b+'·(short way)',20,418);
 const sc=Math.min(140,260/((Math.abs(b)+1)*tim),300/(Math.abs(a)+Math.abs(tre*b)+1.5)),ox=520,oy=330,Z=(x,y)=>[ox+sc*(x+tre*y),oy-sc*tim*y];g.lineWidth=1.2;g.strokeStyle=css('--acc');g.beginPath();[[0,0],[1,0],[1,1],[0,1],[0,0]].forEach((q,i)=>{const p=Z(q[0],q[1]);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);});g.stroke();
 g.strokeStyle='#f5c542';g.lineWidth=2.4;
 if(a||b){g.beginPath();const p0=Z(0,0),p1=Z(a,b);g.moveTo(p0[0],p0[1]);g.lineTo(p1[0],p1[1]);g.stroke();}
 g.fillStyle=css('--fg');for(let i=Math.min(0,a);i<=Math.max(1,a);i++)for(let j=Math.min(0,b);j<=Math.max(1,b);j++){const p=Z(i,j);if(p[0]<440||p[0]>930||p[1]<30||p[1]>400)continue;g.beginPath();g.arc(p[0],p[1],2.5,0,7);g.fill();}
 g.fillStyle=css('--mut');g.fillText('0',ox-12,oy+14);const pt=Z(1,0);g.fillText('1',pt[0]-4,pt[1]+14);const pt2=Z(0,1);g.fillText('τ',pt2[0]-14,pt2[1]-4);g.fillText('the lattice ℤ + τℤ; gold: the segment from 0 to '+a+' + '+b+'τ, which closes up on the torus ('+(gg>1?gg+' times round':'once')+')',420,418);
 const r2=K.exeCM(tre,tim,60);const rel=r2.cm?r2.rel:null;
 $('info').textContent='τ = '+tre.toFixed(4)+' + '+tim.toFixed(4)+' i\nHodge classes of E × E:  Picard number '+r2.picard+(r2.cm?'  (E has complex multiplication)':'  (no relation found with |c| ≤ 60)')+'\n'+(rel?'relation  '+rel[0]+' + '+rel[1]+'·τ + '+rel[2]+'·τ² = 0,  discriminant '+r2.disc+'  (an imaginary quadratic field)':'the symmetric classes (M₁₁, M₁₂+M₂₁, M₂₂) must be an integer relation among 1, τ, τ²; none exists in this range')+'\nclasses: 2 fibres + the graph of the identity'+(r2.cm?' + the graph of multiplication by the CM number':'')+'  (all algebraic, by Lefschetz (1,1))';}
draw();
"""))

# ------------------------------------------------------------- 2 diamond
PAGES.append(dict(
    fname="canvas2d_hodge_diamond.html", title="The Hodge diamond of a hypersurface",
    sub="The Hodge numbers h^{p,q} of a smooth hypersurface of degree d in projective space, laid out as a diamond, with two independent checks.",
    about=card("The numbers h^{p,q} of a smooth hypersurface of dimension n and degree d, one number per (p, q), laid out as the Hodge diamond: row p + q is the degree of the cohomology, the middle row is H^n, and the cell (p, q) sits at horizontal position p − q. Gold cells are of type (k, k): the Hodge classes live there.",
               "Choose n and d. The off-diagonal entries of the middle row are the primitive part, computed by Griffiths' residues from the Jacobian ring (next page); the diagonal 1s are the powers of the hyperplane class. The two lines under the diamond are checks that do not share the computation: the Euler characteristic from the numbers and from Chern classes, and the two symmetries.",
               "That the numbers are symmetric under complex conjugation (h^{p,q} = h^{q,p}, left to right) and under Serre duality (h^{p,q} = h^{n−p,n−q}, top to bottom), and that the alternating sum equals the topological Euler characteristic computed from the Chern classes of the hypersurface, for every cell of the chosen size.",
               "A Hodge class or an algebraic cycle: the diamond counts dimensions of complex vector spaces. h^{k,k} is the dimension of the type-(k,k) part of the complex cohomology, an upper bound for the number of rational Hodge classes; the next pages show it can be strictly larger.",
               f"K3 (n = 2, d = 4): h^{{1,1}} = {H['2,4']['hodge']['1,1']}, h^{{2,0}} = {H['2,4']['hodge']['2,0']}, Euler characteristic {H['2,4']['euler_from_hodge_numbers']} = {H['2,4']['euler_from_chern_classes']}. Quintic threefold (3, 5): h^{{1,2}} = {H['3,5']['hodge']['1,2']}, Euler characteristic {H['3,5']['euler_from_chern_classes']}. Cubic fourfold (4, 3): h^{{2,2}} = {H['4,3']['hodge']['2,2']}."),
    body="""<div class="card"><div class="row"><label>dimension n <input type="range" id="nn" min="1" max="5" value="2"></label><span id="nnv" class="mono"></span><label>degree d <input type="range" id="dd" min="2" max="8" value="4"></label><span id="ddv" class="mono"></span></div>
<canvas id="cv" width="940" height="470"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');['nn','dd'].forEach(id=>$(id).oninput=draw);if(Q.get('n'))$('nn').value=Q.get('n');if(Q.get('d'))$('dd').value=Q.get('d');
function draw(){const n=+$('nn').value,d=+$('dd').value;$('nnv').textContent='n = '+n;$('ddv').textContent='d = '+d;const g=K.fit(cv,940,470);g.clearRect(0,0,940,470);const r=K.hodgeHyper(n,d),cx=470,top=30,dy=Math.min(60,380/(2*n+1)),dx=Math.min(78,420/(n+1));
 g.font='13px ui-monospace,monospace';g.textAlign='center';for(let p=0;p<=n;p++)for(let q=0;q<=n;q++){const v=r.h[p+','+q]||0;const X=cx+(p-q)*dx,Y=top+(p+q)*dy;if(!v){g.fillStyle=css('--line');g.fillText('·',X,Y+4);continue;}
  const kk=p===q;g.fillStyle=kk?'#f5c542':css('--card');g.strokeStyle=kk?'#8a6d00':css('--acc');g.lineWidth=1.2;const w=Math.min(dx*.9,52),h=dy*.7;g.beginPath();g.roundRect?g.roundRect(X-w/2,Y-h/2,w,h,6):g.rect(X-w/2,Y-h/2,w,h);g.fill();g.stroke();g.fillStyle=kk?'#000':css('--fg');g.fillText(v,X,Y+4);}
 g.textAlign='left';g.fillStyle=css('--mut');g.font='11px system-ui';g.fillText('row p + q = degree of the cohomology; gold: type (k, k)',16,18);
 for(let s=0;s<=2*n;s++){g.fillText('H^'+s,16,top+s*dy+4);}
 $('info').textContent='hypersurface of degree '+d+' in P^'+(n+1)+' (dimension '+n+')\nEuler characteristic from the Hodge numbers: '+r.chi+'    from Chern classes: ((1−d)^(n+2) − 1)/d + n + 2 = '+r.chern+'    '+(r.agree?'agree':'DISAGREE')+'\nsymmetries h^{p,q} = h^{q,p} = h^{n−p,n−q}: '+(r.sym?'hold':'FAIL')+'\nmiddle row (primitive part plus hyperplane power): '+Object.entries(r.h).filter(([k,v])=>v&&(+k.split(',')[0])+(+k.split(',')[1])===n).map(([k,v])=>'h^{'+k+'} = '+v).join(', ');}
draw();
"""))

# ------------------------------------------------------------- 3 jacobian
PAGES.append(dict(
    fname="canvas2d_hodge_jacobian.html", title="The Jacobian ring: where the Hodge numbers come from",
    sub="Griffiths' residues: the graded pieces of the Jacobian ring of the Fermat polynomial, with the grades that give each Hodge number.",
    about=card("The Jacobian ring of the Fermat polynomial x₀ᵈ + … + xₙ₊₁ᵈ is the polynomial ring modulo the partial derivatives xᵢ^(d−1). Its graded dimensions (counted here as exponent vectors with every exponent at most d − 2 and a given sum) are the bars. The coloured bars are the grades t = (q + 1)d − (n + 2): the dimension of that grade is the primitive Hodge number h^{n−q,q}.",
               "Move n and d. Each coloured bar is labelled with the Hodge number it gives. The bars are symmetric about the middle (the ring is a Poincaré duality algebra, socle in degree (n+2)(d−2)), which is the Serre duality seen in the diamond.",
               "How the Hodge numbers are computed: by counting monomials. For the K3 (n = 2, d = 4) the grade t = 2d − 4 = 4 has dimension 19, so h^{1,1}_prim = 19 and h^{1,1} = 20 with the hyperplane class; the grades t = 0 and t = 8 give h^{2,0} = h^{0,2} = 1.",
               "That a monomial is a cycle. The residue map identifies the grade with a piece of cohomology; it says nothing about which classes are algebraic.",
               f"K3 (2, 4): grades 0, 4, 8 have dimensions 1, 19, 1 (h^{{2,0}} = 1, h^{{1,1}}_prim = 19, h^{{0,2}} = 1). Quintic threefold (3, 5): h^{{1,2}}_prim = 101 at grade t = 2·5 − 5 = 5."),
    body="""<div class="card"><div class="row"><label>dimension n <input type="range" id="nn" min="1" max="5" value="2"></label><span id="nnv" class="mono"></span><label>degree d <input type="range" id="dd" min="3" max="8" value="4"></label><span id="ddv" class="mono"></span></div>
<canvas id="cv" width="940" height="400"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');['nn','dd'].forEach(id=>$(id).oninput=draw);
function draw(){const n=+$('nn').value,d=+$('dd').value;$('nnv').textContent='n = '+n;$('ddv').textContent='d = '+d;const R=K.jac(n,d),g=K.fit(cv,940,400),L=60,T=24,W=860,H=320,mx=Math.max(...R),bw=W/R.length;g.clearRect(0,0,940,400);
 const hl={};for(let q=0;q<=n;q++){const t=(q+1)*d-(n+2);if(t>=0&&t<R.length)hl[t]=(hl[t]?hl[t]+', ':'')+'h^{'+(n-q)+','+q+'}';}
 R.forEach((v,t)=>{const h=H*v/mx,x=L+t*bw;g.fillStyle=hl[t]?'#f5c542':css('--nil');g.globalAlpha=hl[t]?1:.55;g.fillRect(x+1,T+H-h,Math.max(bw-2,1),h);g.globalAlpha=1;if(hl[t]){g.fillStyle=css('--fg');g.font='11px system-ui';g.textAlign='center';g.fillText(hl[t],x+bw/2,T+H-h-14);g.fillText(v,x+bw/2,T+H-h-3);}});
 g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.fillStyle=css('--mut');g.font='11px system-ui';g.textAlign='center';for(let t=0;t<R.length;t+=Math.max(1,Math.floor(R.length/16)))g.fillText(t,L+t*bw+bw/2,T+H+14);g.textAlign='left';g.fillText('grade t of the Jacobian ring (bar height = dimension, max '+mx+'); gold: the grades of the Hodge numbers',L,T+H+32);
 $('info').textContent='ring of x₀^'+d+' + … + x_'+(n+1)+'^'+d+' in '+(n+2)+' variables, relations x_i^'+(d-1)+', top grade (n+2)(d−2) = '+((n+2)*(d-2))+', total dimension (d−1)^(n+2) = '+R.reduce((s,x)=>s+x,0)+'\nprimitive Hodge numbers: '+Object.entries(hl).map(([t,l])=>l+' = R_'+t+' = '+R[t]).join('   ');}
draw();
"""))

# ------------------------------------------------------------- 4 fermat
PAGES.append(dict(
    fname="canvas2d_hodge_fermat.html", title="Algebraic-class lattice of Fermat varieties",
    sub="How many of the (1,1) dimensions of a Fermat surface are rational Hodge classes: counted by orbits of characters under the Galois group.",
    about=card("For each degree d the Fermat surface x₀ᵈ + x₁ᵈ + x₂ᵈ + x₃ᵈ = 0 has a (1,1) part of dimension h^{1,1}. The bar splits it into the rational Hodge classes (green: the rank of the group of Hodge classes) and the dimensions of type (1,1) that no rational class occupies (red).",
               "The primitive cohomology is a sum of one-dimensional pieces, one for each character a = (a₀, …, a₃), 0 < aᵢ < d, Σaᵢ ≡ 0 mod d; a piece has type (1,1) when Σaᵢ = 2d. The Galois group (ℤ/d)* permutes the characters; an orbit gives rational classes only if every member has type (1,1). Choose surfaces or fourfolds; the table under the bars lists every count.",
               "That the rank of the Hodge classes equals h^{1,1} for d = 3, 4 and 6 and falls short for d = 5, 7, 8, 9, …: " + ", ".join(f"d = {d}: {F2[str(d)]['hodge_rank_total']} of {F2[str(d)]['h_kk']}" for d in (5, 7, 8, 10, 12)) + ". The remaining dimensions are of type (1,1) but not rational: they are not Hodge classes.",
               "That the conjecture fails or holds. A dimension of type (1,1) that is not rational is not a counterexample; the conjecture concerns only rational classes. And on a surface the Lefschetz (1,1) theorem makes every Hodge class algebraic.",
               f"d = 3: rank {F2['3']['hodge_rank_total']} (the 27 lines). d = 4 (K3): {F2['4']['hodge_rank_total']} = h^{{1,1}}. d = 5: {F2['5']['hodge_rank_total']} of {F2['5']['h_kk']}, transcendental dimensions {F2['5']['transcendental_kk']}. Fourfolds: cubic rank {D['fermat4']['3']['hodge_rank_total']} = h^{{2,2}}; quintic {D['fermat4']['5']['hodge_rank_total']} of {D['fermat4']['5']['hodge_rank_total'] + D['fermat4']['5']['transcendental_kk']}."),
    body="""<div class="card"><div class="row"><label>variety <select id="vr"><option value="2" selected>surfaces (n = 2), d = 3 … 12</option><option value="4">fourfolds (n = 4), d = 3 … 5</option></select></label><span class="sw" style="background:#237a3b"></span>rational Hodge classes<span class="sw" style="background:#b42318"></span>type (k,k), no rational class</div>
<canvas id="cv" width="940" height="400"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv');$('vr').onchange=draw;
function draw(){const four=$('vr').value==='4',S=four?D.hodge.fermat4:D.hodge.fermat2,ds=Object.keys(S).map(Number),g=K.fit(cv,940,400),L=70,T=20,W=850,H=320,mx=Math.max(...ds.map(d=>S[d].h_kk)),bw=W/ds.length;g.clearRect(0,0,940,400);
 ds.forEach((d,i)=>{const s=S[d],x=L+i*bw,hr=H*s.hodge_rank_total/mx,ht=H*s.transcendental_kk/mx;g.fillStyle='#237a3b';g.fillRect(x+6,T+H-hr,bw-12,hr);g.fillStyle='#b42318';g.fillRect(x+6,T+H-hr-ht,bw-12,ht);g.fillStyle=css('--fg');g.font='11px system-ui';g.textAlign='center';g.fillText('d = '+d,x+bw/2,T+H+14);g.fillText(s.hodge_rank_total+' / '+(s.hodge_rank_total+s.transcendental_kk),x+bw/2,T+H-hr-ht-5);});
 g.strokeStyle=css('--line');g.strokeRect(L,T,W,H);g.textAlign='right';for(let k=0;k<=4;k++)g.fillText(Math.round(mx*k/4),L-6,T+H-H*k/4+3);
 const rows=ds.map(d=>{const s=S[d];return 'd='+String(d).padEnd(3)+'chars '+String(s.characters).padEnd(6)+'type(k,k) '+String(s.type_kk).padEnd(6)+'rational '+String(s.rational_hodge_primitive).padEnd(6)+'rank '+String(s.hodge_rank_total).padEnd(6)+'h^{k,k} '+String(s.h_kk).padEnd(6)+'not rational '+s.transcendental_kk;});$('info').textContent='characters = triples (a₀..a₃ for surfaces) with Σaᵢ ≡ 0 mod d; rational = Hodge classes in the primitive part; rank adds the hyperplane class\n'+rows.join('\n');}
draw();
"""))

# ------------------------------------------------------------- 5 landscape
PAGES.append(dict(
    fname="canvas2d_hodge_landscape.html", title="The Hodge landscape of E × E",
    sub="Over the upper half-plane of period ratios τ: the height is how close τ comes to an integer quadratic. Deep valleys are the points where E has complex multiplication and a Hodge class appears.",
    about=card("For each τ in the strip the height is log₁₀ of the smallest |c₀ + c₁τ + c₂τ²| over nonzero integer triples with every |cᵢ| ≤ 12. Top: a colour map (dark = deep). Bottom: the same numbers as a ridge-line landscape, rows from the back of the strip to the front, with the height drawn as −log₁₀ so that a CM point rises as a peak.",
               "Click anywhere in either picture to read τ, its height and the search result for the relation. The grid has 241 × 101 points, so the exact valleys appear only where a grid point lands on a CM point: τ = i (the centre, Re 0, Im 1) and −¼ + ¾i (relation 8τ² + 4τ + 5 = 0) are two such points; most CM points fall between grid points and show as a dip whose depth is how near the grid point is. Change the ranges to zoom on one.",
               "Where the rank of the Hodge classes of E × E jumps from 3 to 4: the set of CM points is countable and dense in the upper half-plane, so the landscape has a valley arbitrarily close to every point, and the picture at a finite bound shows only the shallowest ones. This is the Noether–Lefschetz locus of the family of tori seen from the base.",
               "That the Hodge classes of E × E are all algebraic (they are, by Lefschetz) or anything about the conjecture in higher codimension; the landscape is a picture of where the rank of a family of Hodge structures jumps.",
               f"Heights at points computed by the Python engine, bound 12: τ = i {D['depth'][0]['depth']:.1f}, e^(2πi/3) {D['depth'][1]['depth']:.1f}, i√2 {D['depth'][2]['depth']:.1f}, (1 + i√7)/2 {D['depth'][3]['depth']:.1f}; shallow points: 0.37 + 0.91i {D['depth'][4]['depth']:.2f}, 0.3 + 1.1i {D['depth'][5]['depth']:.2f} (a CM point whose smallest relation (13, −6, 10) lies outside the box), 0.2 + 0.75i {D['depth'][7]['depth']:.2f}."),
    body="""<div class="card"><div class="row"><label>Re τ from <input type="number" id="x0" value="-0.5" step="0.1" style="width:5em"> to <input type="number" id="x1" value="0.5" step="0.1" style="width:5em"></label><label>Im τ from <input type="number" id="y0" value="0.5" step="0.1" style="width:5em"> to <input type="number" id="y1" value="1.5" step="0.1" style="width:5em"></label><button id="go">compute</button><span id="st" class="mono"></span></div>
<canvas id="cv" width="940" height="300"></canvas><canvas id="cl" width="940" height="360"></canvas><div class="info mono pre" id="info"></div></div>""",
    script=r"""
const cv=$('cv'),cl=$('cl');let G=null;const NX=241,NY=101;
function colour(v){if(v<-6)return '#2a0a4a';const t=Math.max(0,Math.min(1,(v+3)/3));return 'hsl('+(285-250*t)+',75%,'+(28+30*t)+'%)';}
function compute(){const x0=+$('x0').value,x1=+$('x1').value,y0=+$('y0').value,y1=+$('y1').value;$('st').textContent='computing…';setTimeout(()=>{const t0=performance.now();const A=[];for(let j=0;j<NY;j++){const row=[];for(let i=0;i<NX;i++){row.push(K.cmDepth(x0+(x1-x0)*i/(NX-1),y0+(y1-y0)*j/(NY-1),12));}A.push(row);}G={A,x0,x1,y0,y1};render();$('st').textContent=((performance.now()-t0)/1000).toFixed(1)+' s, '+(NX*NY)+' grid points';},20);}
function render(){const {A,x0,x1,y0,y1}=G,g=K.fit(cv,940,300);g.clearRect(0,0,940,300);const cw=940/NX,ch=300/NY;for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){g.fillStyle=colour(A[j][i]);g.fillRect(i*cw-cw/2,300-(j+.5)*ch-ch/2,cw+.6,ch+.6);}
 const h=K.fit(cl,940,360);h.clearRect(0,0,940,360);const sc=16,top=96,rows=NY;for(let j=rows-1;j>=0;j-=1){const base=top+(rows-1-j)*(250/rows);h.beginPath();for(let i=0;i<NX;i++){const v=Math.max(-6,A[j][i]),y=base+(v+0.8)*sc;i?h.lineTo(i*940/(NX-1),y):h.moveTo(0,y);}h.lineTo(940,360);h.lineTo(0,360);h.closePath();h.fillStyle=css('--card');h.fill();h.strokeStyle=css('--acc');h.lineWidth=.8;h.beginPath();for(let i=0;i<NX;i++){const v=Math.max(-6,A[j][i]),y=base+(v+0.8)*sc;i?h.lineTo(i*940/(NX-1),y):h.moveTo(0,y);}h.stroke();}
 h.fillStyle=css('--mut');h.font='11px system-ui';h.fillText('ridge lines: back row = largest Im τ … front row = smallest; height drawn as −log₁₀ (cut at 6), so a CM point is a peak',8,14);g.fillStyle='#fff';g.font='11px system-ui';g.fillText('Re τ '+x0+' … '+x1+' (left to right), Im τ '+y0+' (bottom) … '+y1+' (top); colour: log₁₀ of the smallest |c₀ + c₁τ + c₂τ²|, bright = about 0, dark violet = below −6 (exact)',8,14);}
function pick(e){if(!G)return;const r=cv.getBoundingClientRect(),i=Math.round((e.clientX-r.left)/r.width*(NX-1)),j=Math.round((1-(e.clientY-r.top)/r.height)*(NY-1));if(i<0||i>=NX||j<0||j>=NY)return;const tre=G.x0+(G.x1-G.x0)*i/(NX-1),tim=G.y0+(G.y1-G.y0)*j/(NY-1),b=K.cmBest(tre,tim,12),ex=b.val<1e-9;$('info').textContent='τ = '+tre.toFixed(4)+' + '+tim.toFixed(4)+' i   height '+G.A[j][i].toFixed(2)+'\nsmallest |c₀ + c₁τ + c₂τ²| = '+b.val.toExponential(2)+' at (c₀, c₁, c₂) = ('+b.rel.join(', ')+')\n'+(ex?'zero: τ is a root of '+b.rel[2]+'τ² + '+b.rel[1]+'τ + '+b.rel[0]+' (discriminant '+(b.rel[1]*b.rel[1]-4*b.rel[0]*b.rel[2])+'): E has complex multiplication, the Hodge classes of E × E have rank 4':'not zero at this bound: no Hodge class beyond the generic three is detected here');}
cv.onclick=pick;$('go').onclick=compute;compute();
"""))
