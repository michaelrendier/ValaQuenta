#!/usr/bin/env python3
"""build_pages.py -- writes the four canvas2d_*.html pages and index.html of the tier8_sedenion gallery from one shared chrome.
Page logic is in the JS strings below; the maths is in t8.js, checked against t8_data.js (baked by build_data.py from the Python engine).
Run:  python3 build_pages.py"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier"
SOURCES = [
    (f"{GH}/ValaQuenta/blob/main/engines/sedenion_algebra/tier8_sedenion/maths.py", "ValaQuenta/engines/sedenion_algebra/tier8_sedenion/maths.py", "the engine and claim_census, gnarl_exact, zeta_mean_square, desitter_omega_lambda, acoustic_scale"),
    (f"{GH}/ValaQuenta/blob/main/wiki/tier8_sedenion.md", "ValaQuenta/wiki/tier8_sedenion.md", "the record page with the claim table C1 to C10"),
    (f"{GH}/ValaQuenta/blob/main/tests/test_tier8_sedenion.py", "ValaQuenta/tests/test_tier8_sedenion.py", "the tests (16), which pin the failures as measured"),
    (f"{GH}/ValaQuenta/blob/main/notebooks/engines/30_tier8_sedenion.ipynb", "ValaQuenta/notebooks/engines/30_tier8_sedenion.ipynb", "the executed notebook"),
    (f"{GH}/Ainulindale/blob/main/wiki/135_engine_findings_ledger.md", "Ainulindale/wiki/135_engine_findings_ledger.md", "the findings ledger, rows X-74 to X-77"),
    (f"{GH}/Ainulindale/blob/main/AgeThird/D-CS_Paper.md", "Ainulindale/AgeThird/D-CS_Paper.md", "the claude.ai-era paper whose claims these pages measure (kept as written, with a banner)"),
]
REFS = [
    ("Planck Collaboration, \"Planck 2018 results. VI. Cosmological parameters\", A&A 641, A6 (2020), arXiv:1807.06209: Ω_m = 0.3111 ± 0.0056, Ω_Λ = 0.6889 ± 0.0056, 100θ* = 1.0411 ± 0.0003.", "https://arxiv.org/abs/1807.06209"),
    ("A. E. Ingham, \"Mean-value theorems in the theory of the Riemann zeta-function\", Proc. London Math. Soc. 27 (1926): ∫₀ᵀ |ζ(½+it)|² dt = T ln(T/2π) + (2γ − 1)T + E(T).", "https://en.wikipedia.org/wiki/Riemann_zeta_function#Mean_values"),
    ("R. P. C. de Marrais, \"The 42 Assessors and the Box-Kites They Fly\", arXiv:math/0011260 (2000): the zero-divisor pairs of the sedenions, (e₁+e₁₀)(e₄−e₁₅) = 0 among them.", "https://arxiv.org/abs/math/0011260"),
    ("Wikipedia, \"Sedenion\": the sedenions are not normed, zero divisors exist.", "https://en.wikipedia.org/wiki/Sedenion"),
    ("Wikipedia, \"Jacobi eigenvalue algorithm\": the method used for the singular values in this page.", "https://en.wikipedia.org/wiki/Jacobi_eigenvalue_algorithm"),
    ("J. H. Conway, N. J. A. Sloane, Sphere Packings, Lattices and Groups (Springer): the Leech lattice, 196,560 minimal vectors, the Golay code.", "https://link.springer.com/book/10.1007/978-1-4757-6568-7"),
    ("MDN Web Docs, Canvas API.", "https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API"),
]
CT = ('<div class="ct"><b>Michael Rendier</b> <a href="mailto:the.wandering.god@gmail.com">✉ the.wandering.god@gmail.com</a> · '
      '<a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a> · <a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener">ORCID 0009-0007-7239-6760</a></div>')


def about_card(looking, read, shows, not_shows, numbers):
    """The information panel every visual carries."""
    return ('<div class="card"><b>About this visual</b>'
            f'<p><b>What you are looking at.</b> {looking}</p><p><b>How to read it.</b> {read}</p>'
            f'<p><b>What it shows.</b> {shows}</p><p><b>What it does not show.</b> {not_shows}</p><p><b>Numbers to check.</b> {numbers}</p></div>')


ABOUT = {
 "canvas2d_census.html": about_card(
    "The headline claims of the D-CS sedenion paper (claude.ai era, June 2026), one per row, each with the outcome of re-measuring it on 2026-11-28: HOLDS, FAILS, DEFINITIONAL (true by construction, not evidence), OPEN, or UNRUNNABLE.",
    "Click a row for what was measured and what it was measured against. Filter by outcome. The numbers are computed by the Python engine (claim_census) and baked into this page; the page re-derives several of them in the browser.",
    "That 7 of the 14 claims fail (σ self-organising to ½, the gnarl mean equal to A_PI, the mean of |ζ|² equal to A_PI, Ω_Λ → A_PI, the unit-circle Hermite zeros, the CMB peaks at n(n+1), the named zero-divisor pair), one is open (A_PI² = Ω_m at 1.9σ), and the arithmetic and lattice facts hold.",
    "Why the claims were written, or any claim about what A_PI means: a failed measurement does not say the constant is uninteresting, only that these statements about it are not what the code computes.",
    "C3c: (A_PI² − 0.3111)/0.0056 = 1.884. C5: A_PI − 0.246 ln 10 = 0.000707358. C6: 1104 × 4095 = 23 × 196,560 (BigInt)."),
 "canvas2d_gnarl.html": about_card(
    "The gain spectrum of a unit sedenion (or octonion) a: how much the map b ↦ ab stretches unit vectors b. The 8 or 16 bars are the singular values of the left-multiplication matrix L_a, largest first. Below, histograms of the largest and smallest gain over random unit elements, with the A_PI line.",
    "Pick the algebra and press new random element, or the zero-divisor preset. The first bar is max ‖ab‖, the last is min ‖ab‖ over unit b. The histograms use 300 elements drawn in the browser.",
    "That octonions are normed (every bar is exactly 1) and sedenions are not: the largest gain is always above 1 (mean about 1.32) and the smallest below 1 (mean about 0.47), reaching 0 on a zero divisor such as (e₁+e₁₀)/√2, whose largest gain is √2. So the 'gnarl' as first defined (max gain below 1) is empty, and neither mean is A_PI = 0.5671.",
    "Which sedenions are physically meaningful, or any fractal structure: this is linear algebra on a 16 × 16 matrix.",
    "The zero-divisor preset: largest singular value √2, four singular values 0. A random sedenion: first bar typically 1.1 to 1.4, last bar typically 0.2 to 0.8 (4000-element run: largest gain mean 1.3225, smallest gain mean 0.4763). Octonion: every bar 1."),
 "canvas2d_partners.html": about_card(
    "A grid of the 16 basis directions e₀…e₁₅. Choose a = (eᵢ ± eⱼ)/√2 and the cells light up for every pair (eₖ ± eₗ)/√2 that a annihilates, computed by multiplying in the browser.",
    "Pick i, j and the sign. Green marked pairs are zero-divisor partners (ab = 0). The pair the engine first named for (e₁+e₁₀), (e₄+e₇), is drawn in red with its product's norm, which is 1.",
    "That (e₁+e₁₀) has exactly four partners, (e₄−e₁₅), (e₅+e₁₄), (e₆−e₁₃), (e₇+e₁₂), and that the engine's first named pair is not one of them (‖ab‖ = 1, printed by the code beside the claim ab = 0). Finding X-75.",
    "The full zero-divisor structure (the 84 pairs, the box-kites): that is the box_kite engine. Only two-term a and b are scanned here.",
    "(e₁+e₁₀)(e₄−e₁₅) = 0. (e₁+e₁₀)(e₄+e₇) = e₅ + e₆ + e₁₃ − e₁₄, of norm 2 before the two factors 1/√2 are applied: norm 1 for the unit vectors."),
 "canvas2d_zeta.html": about_card(
    "Two measured curves against the constant A_PI = 0.5671 that the paper claimed. Left: the mean of |ζ(½+it)|² over [0, T] against T. Right: the dark-energy fraction Ω_Λ(a) of flat ΛCDM against the scale factor a.",
    "Left: dots are baked from mpmath's ζ (a complex zeta function is not reimplemented in this page), the curve is ln(T/2π) + 2γ − 1 (Ingham 1926), the dashed line is A_PI. Right: the curve is computed in the browser from Planck 2018's Ω_Λ = 0.6889 and Ω_m = 0.3111.",
    "That the mean square of ζ on the critical line has no limit (it grows like ln T) and that the de Sitter attractor is Ω_Λ → 1, so neither 'appearance of A_PI' is a result. A_PI² = 0.3217 against Ω_m = 0.3111 ± 0.0056 is 1.9σ above: a coincidence at the 3 % level with no mechanism, shown as such.",
    "That A_PI = W(1) is unimportant: W(1) = Ω is exactly the fixed point of x ↦ e⁻ˣ, the one 'family member' that is a computation.",
    "T = 50: 2.318 measured, 2.229 from ln(T/2π) + 2γ − 1; T = 200: 3.684 measured, 3.615 from the law. Ω_Λ(a = 1) = 0.6889, Ω_Λ(a = 10) = 0.9995. A_PI² = 0.32165, 1.88σ above 0.3111."),
}


def page(fname, title, sub, kind, body, script):
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
    shell = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>@TITLE@</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="t8.css">
<!-- SPDX-License-Identifier: GPL-3.0-only. @KIND@: raw Canvas 2D, no libraries, no network. Code: t8.js. Data: t8_data.js, baked by build_data.py from the Python engine (tier8_sedenion 0.2). Generated by build_pages.py. -->
</head><body>@CT@
<header><h1>@TITLE@</h1><div class="sub">@SUB@ A picture shows a structure; it is not evidence.</div><p><a href="index.html">← Tier 8 sedenion gallery</a></p></header>
<main>@BODY@
@ABOUT@<div class="card"><span id="selfcheck" class="sub">running self-check…</span></div></main>
<footer><p><b>Code and data.</b> The Cayley–Dickson product, the left-multiplication matrices, their singular values (Jacobi rotations), the zero-divisor partners, the de Sitter curve and the logarithmic law are computed in the browser by <code>t8.js</code> and compared with <code>t8_data.js</code>, which <code>build_data.py</code> bakes from the Python engine. The ζ values are baked from mpmath. No library, no network request.</p>
<p><b>GitHub sources.</b></p><ul>@SRC@</ul><p><b>Literature and documentation.</b></p><ul>@REFS@</ul></footer>
<script src="t8_data.js"></script><script src="t8.js"></script><script>
const K=window.T8, D=K.data, $=id=>document.getElementById(id), css=n=>K.css(n);
@SCRIPT@
K.selfCheck();
</script></body></html>"""
    out = (shell.replace("@TITLE@", html.escape(title)).replace("@KIND@", kind).replace("@CT@", CT).replace("@SUB@", sub).replace("@BODY@", body)
           .replace("@ABOUT@", ABOUT[fname]).replace("@SRC@", src).replace("@REFS@", refs).replace("@SCRIPT@", script))
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(out)


# ------------------------------------------------------------------ 1 the claim census
page("canvas2d_census.html", "The D-CS claims, measured",
     "Every headline claim of the sedenion paper with the outcome of re-measuring it.", "canvas2d_census",
     """<div class="card"><div class="row"><label>show <select id="f"><option value="">all</option><option>FAILS</option><option>HOLDS</option><option>OPEN</option><option>DEFINITIONAL</option><option>UNRUNNABLE</option></select></label><span id="cnt" class="sub"></span></div>
<div style="overflow-x:auto"><table id="tb"></table></div></div><div class="card info"><span id="info" class="mono pre">Click a row.</span></div>""",
     r"""
let sel=null;const cls=o=>o.startsWith('FAILS')?'o-FAILS':o.startsWith('HOLDS')?'o-HOLDS':o.startsWith('DEF')?'o-DEF':'o-UN';
const short=o=>o.startsWith('OPEN')?'OPEN':o;
function draw(){const f=$('f').value,rows=D.census.filter(r=>!f||short(r.outcome)===f);$('cnt').textContent=rows.length+' of '+D.census.length+' claims: '+['FAILS','HOLDS','OPEN','DEFINITIONAL','UNRUNNABLE'].map(k=>D.census.filter(r=>short(r.outcome)===k).length+' '+k.toLowerCase()).join(', ');
 $('tb').innerHTML='<tr><th>id</th><th>claim</th><th>outcome</th></tr>'+rows.map(r=>'<tr class="crow'+(sel===r.id?' sel':'')+'" data-id="'+r.id+'"><td class="mono">'+r.id+'</td><td>'+r.claim.replace(/</g,'&lt;')+'</td><td class="'+cls(r.outcome)+'">'+short(r.outcome)+'</td></tr>').join('');
 $('tb').querySelectorAll('tr.crow').forEach(tr=>tr.onclick=()=>{sel=tr.dataset.id;show();draw();});}
function show(){const r=D.census.find(x=>x.id===sel);if(!r)return;$('info').textContent=r.id+'  '+r.outcome+'\nclaim:     '+r.claim+'\nmeasured:  '+JSON.stringify(r.measured).slice(0,600)+'\nagainst:   '+r.reference;}
$('f').onchange=draw;draw();
""")

# ------------------------------------------------------------------ 2 gnarl gains
page("canvas2d_gnarl.html", "The gain spectrum of a unit sedenion",
     "How much b ↦ ab stretches unit vectors: octonions are normed, sedenions are not.", "canvas2d_gnarl",
     """<div class="card"><div class="row"><label>algebra <select id="al"><option value="16">sedenion (16)</option><option value="8">octonion (8)</option></select></label><button id="nw">new random element</button><button id="zd">zero-divisor preset (e₁+e₁₀)/√2</button></div>
<canvas id="cv" width="940" height="230"></canvas><div class="info mono pre" id="info"></div>
<canvas id="cv2" width="940" height="230"></canvas><div class="sub" id="hs"></div></div>""",
     r"""
const cv=$('cv'),c2=$('cv2'),rnd=K.rng(20260601);let a=null,n=16;
function randUnit(n){const v=Array.from({length:n},()=>K.gauss(rnd)),s=K.norm(v);return v.map(x=>x/s);}
function draw(){const g=K.fit(cv,940,230),sv=K.singularValues(a),fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),inv=css('--inv'),bad=css('--bad'),line=css('--line'),m=a.length,L=50,W=860,H=170,top=20,ymax=1.6;g.clearRect(0,0,940,230);
 g.strokeStyle=line;g.beginPath();[0,.5,1,1.5].forEach(v=>{const y=top+H-v/ymax*H;g.moveTo(L,y);g.lineTo(L+W,y);g.fillStyle=mut;g.font='11px system-ui';g.textAlign='right';g.fillText(v,L-6,y+4);});g.stroke();
 const bw=W/m;sv.forEach((v,i)=>{g.fillStyle=i===0?inv:i===m-1?acc:mut;g.globalAlpha=.85;const h=v/ymax*H;g.fillRect(L+i*bw+3,top+H-h,bw-6,h);g.globalAlpha=1;});
 g.strokeStyle=bad;g.setLineDash([5,4]);const y1=top+H-1/ymax*H;g.beginPath();g.moveTo(L,y1);g.lineTo(L+W,y1);g.stroke();g.setLineDash([]);g.fillStyle=bad;g.textAlign='left';g.fillText('gain 1 (a normed algebra: every bar)',L+6,y1-4);
 const yA=top+H-D.A_PI/ymax*H;g.strokeStyle=fg;g.setLineDash([2,3]);g.beginPath();g.moveTo(L,yA);g.lineTo(L+W,yA);g.stroke();g.setLineDash([]);g.fillStyle=fg;g.fillText('A_PI = 0.5671',L+W-90,yA-4);
 $('info').textContent='largest gain max‖ab‖ = '+sv[0].toFixed(6)+'   smallest gain min‖ab‖ = '+sv[m-1].toFixed(6)+'   (|a| = '+K.norm(a).toFixed(6)+')\nbars: the '+m+' singular values of L_a, largest first (orange: largest, blue: smallest)';}
function hist(){const g=K.fit(c2,940,230),mx=[],mn=[],m=+$('al').value,r=K.rng(5);for(let i=0;i<300;i++){const v=Array.from({length:m},()=>K.gauss(r)),s=K.norm(v),sv=K.singularValues(v.map(x=>x/s));mx.push(sv[0]);mn.push(sv[m-1]);}
 const fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),inv=css('--inv'),line=css('--line'),L=50,W=860,H=170,top=14,lo=0,hi=1.6,B=48;g.clearRect(0,0,940,230);
 const cnt=arr=>{const c=new Array(B).fill(0);arr.forEach(v=>c[Math.min(B-1,Math.max(0,Math.floor((v-lo)/(hi-lo)*B)))]++);return c;},cM=cnt(mx),cm=cnt(mn),top1=Math.max(...cM,...cm);
 [[cM,inv],[cm,acc]].forEach(([c,col])=>{g.fillStyle=col;g.globalAlpha=.6;c.forEach((v,i)=>{const h=v/top1*H;g.fillRect(L+i*W/B,top+H-h,W/B-1,h);});g.globalAlpha=1;});
 g.strokeStyle=fg;g.setLineDash([3,3]);const xa=L+D.A_PI/hi*W;g.beginPath();g.moveTo(xa,top);g.lineTo(xa,top+H);g.stroke();g.setLineDash([]);g.fillStyle=fg;g.font='11px system-ui';g.textAlign='left';g.fillText('A_PI',xa+4,top+10);
 g.strokeStyle=line;g.beginPath();g.moveTo(L,top+H);g.lineTo(L+W,top+H);g.stroke();g.fillStyle=mut;g.textAlign='center';[0,.4,.8,1.2,1.6].forEach(v=>g.fillText(v,L+v/hi*W,top+H+14));
 const mean=x=>x.reduce((s,v)=>s+v,0)/x.length;$('hs').textContent='300 random unit elements: largest gain mean '+mean(mx).toFixed(4)+' (min '+Math.min(...mx).toFixed(4)+'), smallest gain mean '+mean(mn).toFixed(4)+' (min '+Math.min(...mn).toFixed(4)+'); orange = largest, blue = smallest';}
function setRand(){n=+$('al').value;a=randUnit(n);draw();hist();}
$('al').onchange=setRand;$('nw').onclick=()=>{a=randUnit(+$('al').value);draw();};$('zd').onclick=()=>{$('al').value=16;a=K.unit(0).map((_,i)=>(i===1||i===10)?1/Math.SQRT2:0);draw();hist();};
setRand();
""")

# ------------------------------------------------------------------ 3 zero-divisor partners
page("canvas2d_partners.html", "The partners of a zero divisor",
     "Which unit pairs a annihilates, computed by multiplying in the browser.", "canvas2d_partners",
     """<div class="card"><div class="row"><label>i <select id="i"></select></label><label>j <select id="j"></select></label><label>sign <select id="s"><option value="1">+</option><option value="-1">−</option></select></label><span class="sub">a = (eᵢ ± eⱼ)/√2</span></div>
<canvas id="cv" width="560" height="560"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv');let h='';for(let k=1;k<16;k++)h+='<option value="'+k+'">e'+k+'</option>';$('i').innerHTML=h;$('j').innerHTML=h;$('i').value=1;$('j').value=10;
function draw(){const i=+$('i').value,j=+$('j').value,s=+$('s').value,g=K.fit(cv,560,560),fg=css('--fg'),mut=css('--mut'),acc=css('--acc'),ok=css('--ok'),bad=css('--bad'),line=css('--line'),M=44,C=(560-M)/16;g.clearRect(0,0,560,560);
 g.font='11px system-ui';g.textAlign='center';for(let k=0;k<16;k++){g.fillStyle=mut;g.fillText('e'+k,M+k*C+C/2,14);g.textAlign='right';g.fillText('e'+k,M-4,M+k*C+C/2+4);g.textAlign='center';}
 for(let k=0;k<16;k++)for(let l=0;l<16;l++){g.strokeStyle=line;g.strokeRect(M+l*C,M+k*C,C,C);}
 if(i===j){$('info').textContent='choose two different directions';return;}
 const ps=K.partners(i,j,s);ps.forEach(([k,l,gs])=>{[[k,l],[l,k]].forEach(([r,c])=>{g.fillStyle=gs>0?ok:acc;g.globalAlpha=.7;g.fillRect(M+c*C+2,M+r*C+2,C-4,C-4);g.globalAlpha=1;});});
 const claimed=(i===1&&j===10&&s===1);if(claimed){[[4,7],[7,4]].forEach(([r,c])=>{g.strokeStyle=bad;g.lineWidth=3;g.strokeRect(M+c*C+2,M+r*C+2,C-4,C-4);g.lineWidth=1;});}
 const nm=(k,l,gs)=>'(e'+k+(gs>0?'+':'−')+'e'+l+')/√2';
 $('info').textContent='a = (e'+i+(s>0?'+':'−')+'e'+j+')/√2   partners found by multiplying: '+ps.length+'\n'+(ps.map(p=>'a·'+nm(...p)+' = 0').join('\n')||'none among two-term b')+(claimed?'\nthe pair the engine first named: a·(e4+e7)/√2 has norm '+K.productNorm(1,10,1,4,7,1).toFixed(6)+' (red outline): not a partner (X-75)':'')+'\ngreen cell: partner with a plus sign, blue: with a minus sign; each pair is drawn at (k,l) and (l,k)';}
['i','j','s'].forEach(id=>$(id).onchange=draw);draw();
""")

# ------------------------------------------------------------------ 4 zeta and de Sitter
page("canvas2d_zeta.html", "Two appearances of A_PI, measured",
     "The mean square of ζ on the critical line and the de Sitter dark-energy fraction, against the constant they were claimed to equal.", "canvas2d_zeta",
     """<div class="card"><div class="row"><label>Ω_m <input type="number" id="om" step="0.001" value="0.3111" style="width:6em"></label><span class="sub">Ω_Λ = 1 − Ω_m (flat); Planck 2018: 0.3111 ± 0.0056</span></div>
<canvas id="cv" width="460" height="330"></canvas> <canvas id="cv2" width="460" height="330"></canvas><div class="info mono pre" id="info"></div></div>""",
     r"""
const cv=$('cv'),c2=$('cv2');
function axes(g,L,T,W,H,xl,yl,xmax,ymax,xt,yt){const mut=css('--mut'),line=css('--line');g.strokeStyle=line;g.strokeRect(L,T,W,H);g.fillStyle=mut;g.font='11px system-ui';g.textAlign='center';xt.forEach(v=>g.fillText(v,L+v/xmax*W,T+H+14));g.textAlign='right';yt.forEach(v=>{const y=T+H-v/ymax*H;g.fillText(v,L-5,y+4);g.beginPath();g.moveTo(L,y);g.lineTo(L+W,y);g.stroke();});g.textAlign='left';g.fillText(xl,L+W-60,T+H+28);g.fillText(yl,L,T-6);}
function draw(){const fg=css('--fg'),acc=css('--acc'),inv=css('--inv'),bad=css('--bad'),mut=css('--mut'),ok=css('--ok');
 let g=K.fit(cv,460,330),L=44,T=24,W=400,H=260,xmax=200,ymax=5;g.clearRect(0,0,460,330);axes(g,L,T,W,H,'T','(1/T)∫|ζ(½+it)|² dt',xmax,ymax,[0,50,100,150,200],[0,1,2,3,4,5]);
 g.strokeStyle=inv;g.lineWidth=2;g.beginPath();for(let t=5;t<=200;t+=1){const x=L+t/xmax*W,y=T+H-K.lnLaw(t)/ymax*H;t===5?g.moveTo(x,y):g.lineTo(x,y);}g.stroke();g.lineWidth=1;
 g.fillStyle=acc;D.zeta.forEach(([t,m])=>{g.beginPath();g.arc(L+t/xmax*W,T+H-m/ymax*H,3,0,7);g.fill();});
 g.strokeStyle=bad;g.setLineDash([5,4]);const yA=T+H-D.A_PI/ymax*H;g.beginPath();g.moveTo(L,yA);g.lineTo(L+W,yA);g.stroke();g.setLineDash([]);g.fillStyle=bad;g.fillText('A_PI',L+6,yA-5);g.fillStyle=inv;g.fillText('ln(T/2π) + 2γ − 1',L+W-125,T+H-K.lnLaw(200)/ymax*H+16);g.fillStyle=acc;g.fillText('mpmath, baked',L+60,T+H-1.6/ymax*H);
 const om=+$('om').value||.3111,ol=1-om;g=K.fit(c2,460,330);g.clearRect(0,0,460,330);const amax=10;axes(g,L,T,W,H,'a','Ω_Λ(a)',amax,1.2,[0,2,4,6,8,10],[0,.2,.4,.6,.8,1,1.2]);
 g.strokeStyle=inv;g.lineWidth=2;g.beginPath();for(let a=.2;a<=amax;a+=.02){const x=L+a/amax*W,y=T+H-K.omegaLambda(a,ol,om)/1.2*H;a<=.2?g.moveTo(x,y):g.lineTo(x,y);}g.stroke();g.lineWidth=1;
 g.strokeStyle=bad;g.setLineDash([5,4]);const y2=T+H-D.A_PI/1.2*H;g.beginPath();g.moveTo(L,y2);g.lineTo(L+W,y2);g.stroke();g.setLineDash([]);g.fillStyle=bad;g.fillText('A_PI',L+6,y2-5);g.fillStyle=ok;g.fillText('→ 1',L+W-30,T+H-1/1.2*H-6);
 const sg=(D.A_PI*D.A_PI-om)/D.planck.err;
 $('info').textContent='zeta mean square at T = 50: '+D.zeta.find(z=>z[0]===50)[1].toFixed(4)+', at T = 200: '+D.zeta.find(z=>z[0]===200)[1].toFixed(4)+' (law '+K.lnLaw(200).toFixed(4)+'); A_PI = '+D.A_PI.toFixed(4)+': no limit, it keeps growing\nΩ_Λ today '+ol.toFixed(4)+', at a = 10: '+K.omegaLambda(10,ol,om).toFixed(5)+', at a = 100: '+K.omegaLambda(100,ol,om).toFixed(7)+' → 1\nA_PI² = '+(D.A_PI*D.A_PI).toFixed(5)+' against Ω_m = '+om+': '+sg.toFixed(2)+' σ (σ = 0.0056); with no mechanism this is a coincidence, not a result';}
$('om').oninput=draw;draw();
""")

# ------------------------------------------------------------------ index
cards = [("canvas2d_census.html", "The D-CS claims, measured", "Every headline claim with its outcome, the measured number and the reference."),
         ("canvas2d_gnarl.html", "The gain spectrum of a unit sedenion", "Octonions are normed, sedenions are not: the gnarl's definition is empty and its mean is not A_PI."),
         ("canvas2d_partners.html", "The partners of a zero divisor", "Which unit pairs annihilate (e₁+e₁₀), and why the engine's first named pair was wrong."),
         ("canvas2d_zeta.html", "Two appearances of A_PI, measured", "The mean square of ζ grows like ln T; Ω_Λ runs to 1; A_PI² is 1.9σ from Ω_m.")]
src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>: {html.escape(d)}</li>' for u, t, d in SOURCES)
refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in REFS)
lst = "".join(f'<div class="card"><a href="{f}"><b>{html.escape(t)}</b></a><div class="sub">{html.escape(d)}</div></div>' for f, t, d in cards)
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tier 8 sedenion gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><link rel="stylesheet" href="t8.css"><!-- SPDX-License-Identifier: GPL-3.0-only. Generated by build_pages.py. --></head><body>{CT}
<header><h1>Tier 8 · the sedenion engine paper, measured</h1><div class="sub">ValaQuenta engine <code>tier8_sedenion</code> 0.2. Raw Canvas 2D, no libraries, no network; every number is recomputed in the browser and compared with the Python engine. A picture shows a structure; it is not evidence.</div></header>
<main>{lst}<div class="card"><b>About this gallery</b><p>The D-CS paper was written in claude.ai sessions as a set of zero-free-parameter demonstrations. Clean House re-measured each headline claim: 7 of 14 fail, one is open, the arithmetic holds. These four pages show the record: the census, the gain spectrum behind the gnarl claim, the zero-divisor partners (and the pair that was wrong), and the two appearances of A_PI that do not survive. Failed claims are kept, with their measurements.</p></div></main>
<footer><p><b>GitHub sources.</b></p><ul>{src}</ul><p><b>Literature and documentation.</b></p><ul>{refs}</ul></footer></body></html>""")
print("wrote 4 pages and index.html")
