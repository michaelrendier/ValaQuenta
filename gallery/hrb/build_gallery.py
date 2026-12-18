"""
gallery/hrb/build_gallery.py -- writes the H_RB gallery pages (canvas2d_*.html, svg_*.html, index.html) from data/hrb_data.js.

    python3 ValaQuenta/gallery/hrb/build_gallery.py          (after experiments.py has written data/hrb_data.js)
    ValaQuenta/gallery/hrb/serve_gallery.sh [port=8790]

Every page: Cody's favicon, contact bar, light/dark tokens, the d* four-faces block, sources on GitHub, literature.
A picture shows a space or a machinery; it is not evidence. Status labels: CALCULATED = this repository's code produced it;
the two lifts of sigma_rb to the sedenion are definitions (OPEN). No bare sigma: sigma_riemann, sigma_rb, ... (wiki/DISAMBIGUATION_NOTES.md).

d* faces (all four are needed to chart ln(10) in Universal Native Space):
  d*         = 0.24600          the value the code runs with (Boundary, σ_ζ=½ plane)
  d*_taut    = 0.246307201473  A_π/ln10, the Flow (radial unit)
  d*_RG      = dimension 8; numeric OPEN, no closed form  the Stability (centre r=0)
  d*_ln(10)  = 0.5671432904   d*_taut·ln10 = A_π, the Translator (log bridge)
Full story of d*: Ainulindale/wiki/17_alpha_omega_d_star.md; ~/.clauderc_canonical_maths @RCCM_FOUR_DSTAR; FourthAgePapers/DStarRG
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"

CSS = """
:root{--bg:#f5f3ec;--fg:#16202c;--mut:#3a4656;--card:#fbfaf6;--line:#d6d1c3;--acc:#1f5fa8;--c1:#1f5fa8;--c2:#b5481a;--c3:#2a7d4f;--c4:#8a3fa0;--c5:#b08900;--c6:#157a85;--badge:#ffd34d;--badge-fg:#000}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#10151c;--fg:#e8edf3;--mut:#b9c3d0;--card:#18202a;--line:#33404f;--acc:#8ec0ff;--c1:#8ec0ff;--c2:#ff9f6b;--c3:#6fd39b;--c4:#d59bff;--c5:#ffd34d;--c6:#6fe0ea}}
:root[data-theme="dark"]{--bg:#10151c;--fg:#e8edf3;--mut:#b9c3d0;--card:#18202a;--line:#33404f;--acc:#8ec0ff;--c1:#8ec0ff;--c2:#ff9f6b;--c3:#6fd39b;--c4:#d59bff;--c5:#ffd34d;--c6:#6fe0ea}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,Segoe UI,sans-serif}
.ct-bar{background:#0d1020;color:#cfd6ee;font:13px system-ui;padding:6px 16px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}.ct-bar a,.ct-foot a{color:#9cc4ff}.ct-bar b{color:#e6e9f5}
.ct-orcid{display:inline-block;width:14px;height:14px;border-radius:50%;background:#a6ce39;color:#fff;font:700 9px/14px sans-serif;text-align:center;margin-right:4px;vertical-align:-2px}.ct-sep{opacity:.4}
header,main,footer{max-width:1200px;margin:0 auto;padding:0 16px}header{padding-top:18px}h1{margin:.1em 0 .2em;font-size:1.6rem}h2{font-size:1.15rem;margin:1.4em 0 .4em}
p.lead{margin:.2em 0 1em;color:var(--mut);max-width:80ch}.nav a{color:var(--acc);margin-right:14px}
.fig{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:0 0 20px;padding:12px;position:relative}.fig canvas{display:block;width:100%}
.imgno{position:absolute;top:8px;right:8px;background:var(--badge);color:var(--badge-fg);font-weight:700;border-radius:6px;padding:1px 8px;font-size:.85rem}
.cbar{color:var(--mut);font-size:.85rem;margin-top:4px}.note{color:var(--mut);font-size:.92rem;max-width:90ch}
table{border-collapse:collapse;width:100%;font-size:.9rem}th,td{border:1px solid var(--line);padding:4px 8px;text-align:left}th{background:var(--card)}
.tag{display:inline-block;border:1px solid var(--line);border-radius:6px;padding:0 6px;font-size:.78rem;color:var(--mut);margin-right:6px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px}.card a{color:var(--acc);font-weight:600;text-decoration:none}
pre.dstar{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:.78rem;color:var(--mut);overflow:auto}
.ct-foot{background:#0d1020;color:#cfd6ee;font:13px system-ui;padding:12px 16px;margin-top:30px}
button{background:var(--card);color:var(--fg);border:1px solid var(--line);border-radius:8px;padding:5px 12px;font:inherit;cursor:pointer}input[type=range]{width:min(520px,90%)}
@media(max-width:700px){h1{font-size:1.3rem}}
.ctl{display:inline-flex;gap:8px;align-items:center;margin:4px 14px 4px 0;font-size:.92rem}.ctl span{white-space:nowrap}.ctl input[type=range]{width:150px}.ctl b{min-width:5ch;font-variant-numeric:tabular-nums}.ctls{margin:6px 0 10px}
button.on{background:var(--acc);color:var(--bg);border-color:var(--acc)}
.tip{position:absolute;display:none;pointer-events:none;background:var(--bg);color:var(--fg);border:1px solid var(--fg);border-radius:6px;padding:4px 8px;font-size:.82rem;max-width:230px;z-index:5}
details.about,details.src{border:1px solid var(--line);border-radius:8px;padding:6px 12px;background:var(--card);margin:8px 0;max-width:90ch}details.about dt{font-weight:700;margin-top:6px}details.about dd{margin:0 0 0 1em;color:var(--mut)}details summary{cursor:pointer;font-weight:600}
.thumb body>*:not(main):not(script),.thumb p.lead{display:none!important}.thumb .ct-bar,.thumb header,.thumb details.about,.thumb .sc,.thumb .ctls,.thumb details.src,.thumb .ct-foot,.thumb .vq-hd,.thumb .note,.thumb h2{display:none!important}.card img{width:100%;border-radius:8px;display:block;margin-bottom:6px}
.sc{font-size:.85rem;border-radius:6px;padding:4px 10px;margin:6px 0;max-width:120ch}.sc.pass{background:#143d25;color:#c8f5d8}.sc.fail{background:#5a1616;color:#ffd7d7}
"""
CONTACT = ('<div class="ct-bar"><b>Michael Rendier</b><a href="mailto:the.wandering.god@gmail.com">✉ the.wandering.god@gmail.com</a><span class="ct-sep">·</span>'
           '<a href="https://facebook.com/rendier" target="_blank" rel="noopener">Facebook</a><span class="ct-sep">·</span>'
           '<a href="https://orcid.org/0009-0007-7239-6760" target="_blank" rel="noopener"><span class="ct-orcid">iD</span>ORCID 0009-0007-7239-6760</a></div>')
FOOT = ('<footer class="ct-foot"><div><b>Cody Michael Allison (Michael Rendier)</b></div><div>All repositories: <a href="https://github.com/michaelrendier" target="_blank" rel="noopener">github.com/michaelrendier</a>'
        ' · <a href="https://michaelrendier.github.io/" target="_blank" rel="noopener">michaelrendier.github.io</a> · License GPL-3.0-only</div></footer>')
DSTAR = """<pre class="dstar">d* faces (all four are needed to chart ln(10) in Universal Native Space):
  d*         = 0.24600          the value the code runs with (Boundary, σ_ζ=½ plane)
  d*_taut    = 0.246307201473  A_π/ln10, the Flow (radial unit)
  d*_RG      = dimension 8; numeric OPEN, no closed form  the Stability (centre r=0)
  d*_ln(10)  = 0.5671432904   d*_taut·ln10 = A_π, the Translator (log bridge)
Full story of d*: Ainulindale/wiki/17_alpha_omega_d_star.md; ~/.clauderc_canonical_maths @RCCM_FOUR_DSTAR; FourthAgePapers/DStarRG</pre>"""

SRC_COMMON = [("engines/operators/h_rb_hat/maths.py", "the scalar Ĥ_RB (facets, energies, σ_ζ sums)"), ("engines/operators/h_rb_hat/oblique_sigma_rb.py", "the documented sigma_rb map (ψ 16 in, sigma_rb 16 out)"), ("engines/operators/h_rb_hat/sigma16.py", "the two exploratory lifts (pages S1–S7 only)"),
              ("gallery/hrb/experiments.py", "every number on this page")]
LIT_COMMON = ["Moreno, G. (1998). The zero divisors of the Cayley–Dickson algebras over the real numbers. Bol. Soc. Mat. Mexicana 4, 13–28.",
              "Baez, J. C. (2002). The octonions. Bull. Amer. Math. Soc. 39, 145–205.",
              "Schafer, R. D. (1966). An Introduction to Nonassociative Algebras. Academic Press.",
              "Noether, E. (1918). Invariante Variationsprobleme. Nachr. Ges. Wiss. Göttingen, 235–257."]


DEB = "const deb=(f)=>{let t;return(...a)=>{clearTimeout(t);t=setTimeout(()=>f(...a),120);};};"   # debounce, for sliders that recompute a whole plane
ABOUT = {}   # slug -> (how to read it, what it shows, what it does not show); filled beside each page


def page(slug, num, title, lead, body, script, sources=(), lit=(), kind="canvas2d"):
    fn = f"{kind}_{slug}.html"
    ab = ABOUT.get(slug, ("", "", ""))
    about = ('<details class="about" open><summary>About this page</summary><dl><dt>How to read it</dt><dd>%s</dd><dt>What it shows</dt><dd>%s</dd><dt>What it does not show</dt><dd>%s</dd></dl></details>'
             '<p id="sc" class="sc">self-check: running…</p>') % ab
    if num.startswith("S"):
        body = ('<p class="note" style="border:1px solid var(--line);border-radius:8px;padding:8px 12px;background:var(--card)"><b>Exploratory.</b> This page uses one of two lifts of sigma_rb that were written for this gallery on 2026-11-25. '
                'They are not the documented map. The documented sigma_rb map is sigma_rb[k] = ψ[k]·conj ψ[k⊕4] (16 in, 16 out): see pages R1–R9.</p>' + body)
    def url(p):
        return "https://github.com/michaelrendier/TuringStack/blob/main/" + p[len("../TuringStack/"):] if p.startswith("../TuringStack/") else GH + p
    src = "".join(f'<li><a href="{url(p)}" target="_blank" rel="noopener">{p.replace("../", "")}</a> — {d}</li>' for p, d in list(sources) + SRC_COMMON)
    li = "".join(f"<li>{html.escape(x)}</li>" for x in list(lit) + LIT_COMMON)
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="icon" type="image/png" href="favicon.png"><style>{CSS}</style></head><body>{CONTACT}
<header><div class="nav"><a href="index.html">← H_RB gallery</a><button onclick="hrbTheme('dark')">dark</button> <button onclick="hrbTheme('light')">light</button></div>
<h1>{html.escape(title)}</h1><p class="lead">{lead}</p></header><main>{about}
{body}
<details class="src"><summary>Sources, status, literature and the d* faces</summary><h2>Sources and status</h2><p class="note">CALCULATED means this repository's code produced the number; a picture shows a space or a machinery, it is not evidence. Pages S1–S7 use two exploratory lifts that are definitions, labelled OPEN; pages R1–R9 use the documented map. Sigma is never written bare: sigma_riemann (σ_ζ), sigma_rb (σ_RB), see <a href="{GH}wiki/DISAMBIGUATION_NOTES.md">DISAMBIGUATION_NOTES</a>.</p>
<ul class="note">{src}</ul><h2>Literature</h2><ul class="note">{li}</ul>{DSTAR}</details>
</main>{FOOT}
<script src="data/hrb_data.js"></script><script src="hrb_math.js"></script><script src="hrb.js"></script><script>
const D=window.HRB, L=window.HRBLIB, X=window.HRBMATH, $=(id)=>document.getElementById(id);
try {{
{script}
L.report();
}} catch (e) {{ L.fail(e); }}
</script></body></html>"""
    open(os.path.join(HERE, fn), "w", encoding="utf-8").write(doc)
    return fn, num, title


def fig(id_, no, extra=""):
    return f'<div class="fig"><span class="imgno">{no}</span><canvas id="{id_}"></canvas>{extra}</div>'


P = []

# ───────────────────────────── the 16-component sigma_rb test bench ─────────────────────────────
ABOUT["direction_atlas"] = ("Each cell is one direction û on the sphere in the sedenion's 15 imaginary dimensions: the diagonal holds the 15 basis directions e_k, the upper triangle (e_i + e_j)/√2 and the lower triangle (e_i − e_j)/√2. Orange cells are zero-divisor directions. Hover for the numbers, click a cell for its invariants.",
    "Of the 210 pair directions exactly 84 are zero divisors (L_û has nullity 4, ad_û has rank 10); the 126 others and the 15 basis directions behave alike (rank 14).",
    "Random directions on S¹⁴ are never special (4,000 sampled). The numbers come from the engine's data; this page does not recompute the sedenion products.")
P.append(page("direction_atlas", "S1", "Direction atlas: what the 15 imaginary components do",
    "Input: one sedenion sigma_rb = sigma_riemann·e₀ + 15 imaginary components. Its imaginary part is a direction û on the sphere S¹⁴. Under lift B (Ĥ_RB = L_C, Ĥ_BR = R_C) the current balance is β·ad_û with ad_û = L_û − R_û. This page classifies every direction the algebra singles out.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S1") + '<p class="note" id="n1">Click a cell.</p><p class="note" id="n2"></p><p class="note">See also the <a href="../demarrais_boxkite/index.html">De Marrais box-kite gallery</a>, which builds the zero-divisor structure of the same algebra from the doubling rule; whether its 42 assessors and these 84 directions are the same objects is a comparison to make, not one assumed here.</p>',
    """const A=D.atlas,N=15,pairs={},basis={};let only=false,sel=null;
A.forEach((a)=>{if(a.kind==='pair')pairs[a.i+','+a.j+','+a.sign]=a;else basis[+a.label.slice(1)]=a;});
const look=(r,c)=>r===c?basis[r]:(r<c?pairs[r+','+c+',1']:pairs[c+','+r+',-1']);
L.choice($('ctl'),{label:'show',options:[[false,'all directions'],[true,'zero divisors only']],value:false,change:(v)=>{only=v;redraw();}});
const geo=(W)=>{const m=44,cs=(W-m-8)/N;return {m,cs};};
function redraw(){L.draw($('c1'),1,(g,W,H)=>{const {m,cs}=geo(W);$('c1')._F={m:{l:0,r:0,t:0,b:0},W,H,ix:(x)=>x,iy:(y)=>y};
  g.font='11px system-ui';g.textAlign='center';
  for(let r=1;r<=N;r++){g.fillStyle=L.css('--fg');g.fillText('e'+r,m+(r-0.5)*cs,m-8);g.textAlign='right';g.fillText('e'+r,m-6,m+(r-0.5)*cs+4);g.textAlign='center';
    for(let c=1;c<=N;c++){const a=look(r,c),zd=a.nullity_L===4,b=a.kind==='basis';g.fillStyle=L.css(b?'--c3':zd?'--c2':'--c1');g.globalAlpha=(only&&!zd)?0.12:(zd||b?1:0.55);g.fillRect(m+(c-1)*cs+1,m+(r-1)*cs+1,cs-2,cs-2);g.globalAlpha=1;}}
  if(sel){g.strokeStyle=L.css('--fg');g.lineWidth=3;g.strokeRect(m+(sel[1]-1)*cs+1,m+(sel[0]-1)*cs+1,cs-2,cs-2);g.lineWidth=1;}
  g.fillStyle=L.css('--mut');g.textAlign='left';g.fillText('upper triangle: (e_i + e_j)/√2     lower triangle: (e_i − e_j)/√2     diagonal: e_k     orange = zero divisor, blue = not, green = basis',m,H-2);});}
const cellAt=(X,Y)=>{const {m,cs}=geo($('c1')._F.W),c=Math.floor((X-m)/cs)+1,r=Math.floor((Y-m)/cs)+1;return (r>=1&&r<=N&&c>=1&&c<=N)?[r,c]:null;};
const info=(a)=>a.label+':  rank(ad_û) = '+a.rank_ad+',  nullity(L_û) = '+a.nullity_L+',  singular values of ad_û '+JSON.stringify(a.sv_ad)+',  of L_û '+JSON.stringify(a.sv_L);
redraw();
L.hover($('c1'),(x,y)=>{const c=cellAt(x,y);return c?info(look(c[0],c[1])).replace(/,  /g,'<br>'):null;});
L.press($('c1'),(x,y,X,Y,k)=>{if(k!=='down')return;const c=cellAt(X,Y);if(c){sel=c;$('n1').textContent=info(look(c[0],c[1]));redraw();}});
const zd=A.filter(a=>a.kind==='pair'&&a.nullity_L===4).length,nz=A.filter(a=>a.kind==='pair'&&a.nullity_L===0).length,bs=A.filter(a=>a.kind==='basis').length;
$('n2').textContent=bs+' basis directions, '+zd+' zero-divisor pair directions and '+nz+' other pair directions (210 in all). Random û on S¹⁴: '+D.random_classes.reduce((s,c)=>s+c.count,0)+' sampled, '+D.random_classes.length+' distinct classes, none special.';
const pc=D.pair_classes;L.check('class counts against the engine\\'s own tally (84, 126, 15)',Math.abs(zd-pc['nullity_L=4 rank_ad=10'])+Math.abs(nz-pc['nullity_L=0 rank_ad=14'])+Math.abs(bs-15),0);"""
    , [("engines/sedenion_algebra/box_kite/maths.py", "basis_mul: the sedenion structure constants")]))

ABOUT["cycle_basis"] = ("Slide the dial through the 15 imaginary basis directions e₁ … e₁₅. The first chart is the lift-A output vector for that direction, the second overlays all 15 outputs with their components sorted by size: if the 15 lines coincide, the directions are interchangeable. The numbers under it are the lift-B invariants for the chosen direction.",
    "In lift A the output lies in the plane (e₀, e_k) and carries no more information than the complex Dirichlet sum; in lift B all 15 directions give the same rank, singular values and nullity.",
    "Differences appear only for zero-divisor directions (S1, S4). This page merges the earlier pages S2 (gauge) and S3 (cycling).")
P.append(page("cycle_basis", "S2/S3", "Cycling the sedenion: every basis direction, both lifts",
    "For û = e₁ … e₁₅ at sigma_riemann = ½, τ = 3: the lift-A output vector and the lift-B invariants of Ĥ_RB − Ĥ_BR and Ĥ_RB. Lift A multiplies the real energies E_red, E_blue by p^(−sigma_rb); the output lies in the plane span(e₀, û) and depends on (sigma_riemann, τ) only.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S2") + fig("c2", "S3") + '<p class="note" id="n1"></p><p class="note" id="n2"></p>',
    """const C=D.cycle_basis; let k=1;
L.slider($('ctl'),{label:'û = e_k, k',min:1,max:15,step:1,value:1,fmt:(v)=>v.toFixed(0),input:(v)=>{k=Math.round(v);upd();}});
const srt=(a)=>a.map(Math.abs).sort((x,y)=>y-x);
function upd(){const c=C[k-1];
  L.bars($('c1'),c.A_total.map((v,i)=>({label:'e'+i,v})),{ylabel:'lift A output',title:'lift-A output vector for û = e'+k+' (all weight sits in e₀ and e'+k+')',aspect:0.35});
  L.lines($('c2'),C.map((d,i)=>({name:i+1===k?'e'+d.k+' (chosen)':'',x:srt(d.A_total).map((_,j)=>j),y:srt(d.A_total),colour:i+1===k?'--c2':'--c1'})),{xlabel:'component, sorted by size',ylabel:'|output|',title:'all 15 directions overlaid: the sorted outputs coincide',aspect:0.3,legend:false});
  $('n1').textContent='lift B for û = e'+k+': rank(Ĥ_RB − Ĥ_BR) = '+c.B_rank_asym+', singular values '+JSON.stringify(c.B_sv_asym)+', nullity(Ĥ_RB) = '+c.B_nullity_HRB;}
upd();
const base=srt(C[0].A_total),spread=Math.max(...C.map(d=>X.maxAbsDiff(srt(d.A_total),base)));
$('n2').textContent='largest difference between the sorted lift-A outputs of any two of the 15 directions: '+spread.toExponential(2)+';  spread of |Σ_RB| over 50 random directions at fixed (sigma_riemann, τ): '+Object.entries(D.lift_a_spread).map(([q,v])=>'('+q+') '+v.toExponential(1)).join(', ')+' (rounding).';
L.check('the 15 sorted outputs coincide',spread,1e-5);
L.check('lift B invariants identical for all 15',Math.max(...C.map(d=>Math.abs(d.B_rank_asym-C[0].B_rank_asym)+Math.abs(d.B_nullity_HRB-C[0].B_nullity_HRB)+X.maxAbsDiff(d.B_sv_asym,C[0].B_sv_asym))),1e-9);"""))

ABOUT["zero_divisor_action"] = ("The map is α(σ, τ), the real part of the truncated Dirichlet sum, recomputed here for any number of primes (the slider). Dots mark sign changes of α along σ. Hover for the exact value; click to read the slice α(σ) at that τ underneath. Under lift B, Ĥ_RB is singular where α = 0 only for the 84 zero-divisor directions.",
    "Where α changes sign: the places Ĥ_RB would act as a zero divisor if û is one of the 84 zero-divisor directions.",
    "Truncating the primes moves the pattern (20 primes against 168). The dots are sign changes of a truncated sum, not zeros of ζ.")
P.append(page("zero_divisor_action", "S4", "Where Ĥ_RB acts as a zero divisor",
    "Under lift B, C = α + β·û with α = Re, β = −Σ p^(−sigma_riemann) sin(τ ln p). L_C = α + β·L_û. For a zero-divisor direction L_û has nullity 4, so Ĥ_RB is singular exactly where α = 0. For a basis direction it is never singular. The picture is α over the (sigma_riemann, τ) plane with its zero set marked.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S4") + fig("c2", "S4b") + '<div class="fig"><span class="imgno">S4c</span><div id="t1"></div></div><p class="note" id="n1"></p>',
    """%DEB%
const P0=D.plane_p20,sig=P0.sigma_riemann,tau=P0.tau;let n=20,dots=true,tau0=14.1347,Z=null;
L.slider($('ctl'),{label:'primes',min:2,max:168,step:1,value:20,fmt:(v)=>v.toFixed(0),input:deb((v)=>{n=Math.round(v);draw();})});
L.choice($('ctl'),{label:'dots',options:[[true,'sign changes of α'],[false,'none']],value:true,change:(v)=>{dots=v;draw();}});
function slice(){const s=sig.map((_,j)=>X.alphaBeta(sig[j],tau0,D.primes168,n)[0]);
  L.lines($('c2'),[{name:'α(σ) at τ = '+tau0.toFixed(3),x:sig,y:s}],{xlabel:'sigma_riemann',ylabel:'α',title:'slice at the clicked τ = '+tau0.toFixed(3)+'  (click the map to move it)',aspect:0.3,legend:false,after:(F)=>{L.hline(F,0,'','--mut');L.vline(F,0.5,'½','--fg');}});}
function draw(){Z=X.plane(D.primes168,n,sig,tau).alpha;
  L.heat($('c1'),Z,{xmin:sig[0],xmax:sig.slice(-1)[0],ymin:tau[0],ymax:tau.slice(-1)[0],div:true,zmin:-8,zmax:8,xlabel:'sigma_riemann',ylabel:'τ = |Im sigma_rb|',title:'α(sigma_riemann, τ), '+n+' primes (colour clipped to ±8)',aspect:0.55,
    after:(F)=>{L.vline(F,0.5,'sigma_riemann=½','--fg');L.hline(F,tau0,'','--c4');if(dots){F.g.fillStyle='#000';for(let i=0;i<tau.length;i++)for(let j=0;j<sig.length-1;j++)if(Z[i][j]*Z[i][j+1]<0){F.g.beginPath();F.g.arc(F.px((sig[j]+sig[j+1])/2),F.py(tau[i]),1.3,0,7);F.g.fill();}}}});
  slice();}
draw();
L.hover($('c1'),(s,t)=>{const a=X.alphaBeta(s,t,D.primes168,n)[0];return 'sigma_riemann '+s.toFixed(3)+', τ '+t.toFixed(2)+'<br>α = '+a.toFixed(4)+(Math.abs(a)<0.05?'<br>near zero: Ĥ_RB singular here for a zero-divisor û':'');});
L.press($('c1'),(s,t,X_,Y,k)=>{if(k==='down'||k==='move'){tau0=Math.max(tau[0],Math.min(tau.slice(-1)[0],t));draw();}});
const z=D.zero_divisor_action;L.table($('t1'),['C = α + β·û','nullity of Ĥ_RB = L_C (engine)'],[['α=0, û a zero divisor',z['alpha=0,zd']],['α=0, û a basis direction',z['alpha=0,basis']],['α=1, û a zero divisor',z['alpha=1,zd']],['α=1, û a basis direction',z['alpha=1,basis']]]);
$('n1').textContent='Truncating to 20 primes matters: with 168 primes the pattern moves.';
const e=X.plane(D.primes168,20,sig,tau).alpha;let m=0;for(let i=0;i<tau.length;i++)for(let j=0;j<sig.length;j++)m=Math.max(m,Math.abs(e[i][j]-P0.alpha[i][j]));
L.check('α over the whole 141×321 grid, 20 primes',m,5.1e-6);
const e2=X.plane(D.primes168,168,sig,tau).alpha,Q=D.plane_p168;m=0;for(let i=0;i<tau.length;i++)for(let j=0;j<sig.length;j++)m=Math.max(m,Math.abs(e2[i][j]-Q.alpha[i][j]));
L.check('α over the whole grid, 168 primes',m,5.1e-6);""".replace('%DEB%',DEB)))

ABOUT["balance_plane"] = ("The map is β(σ, τ), the imaginary part of the Dirichlet sum, recomputed for any number of primes (slider). Hover for values; click to read two slices: β against σ at the clicked τ, and β against τ at the clicked σ. Dashed lines mark σ = ½, 1 and 2.",
    "The whole difference between a facet taken on the real axis and the same sigma_riemann with imaginary content: on the real axis (τ = 0) β ≡ 0, so a real sigma_rb has no current balance in this lift.",
    "It is the difference map of lift B, an exploratory definition (S pages), not the documented map.")
P.append(page("balance_plane", "S5", "The current balance β(sigma_riemann, τ): the difference map",
    "Ĥ_RB − Ĥ_BR = J_red + J_blue = β·ad_û. The magnitude β is the imaginary part of the Dirichlet sum at s = sigma_riemann + iτ; the direction content is ad_û. Where β = 0 the two operators coincide. On the real axis (τ = 0) β ≡ 0: a real sigma_rb has no current balance in this lift.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S5") + fig("c2", "S5b") + fig("c3", "S5c") + '<p class="note">This map is the whole difference between a facet taken on the real axis and the same sigma_riemann with imaginary content. It is also the quantity to compare against Navier–Stokes (page C1).</p>',
    """%DEB%
const P0=D.plane_p20,sig=P0.sigma_riemann,tau=P0.tau;let n=20,s0=1,t0=14.1347;
const ps=L.slider($('ctl'),{label:'primes',min:2,max:168,step:1,value:20,fmt:(v)=>v.toFixed(0),input:deb((v)=>{n=Math.round(v);draw();})});
L.button($('ctl'),'20 primes (the code list)',()=>{ps.set(20);n=20;draw();});
L.button($('ctl'),'168 primes',()=>{ps.set(168);n=168;draw();});
function slices(){
  L.lines($('c2'),[{name:'β(σ) at τ = '+t0.toFixed(2),x:sig,y:sig.map(s=>X.alphaBeta(s,t0,D.primes168,n)[1])}],{xlabel:'sigma_riemann',ylabel:'β',title:'slice at τ = '+t0.toFixed(2),aspect:0.28,legend:false,after:(F)=>{L.hline(F,0,'','--mut');L.vline(F,s0,'','--c4');}});
  L.lines($('c3'),[{name:'β(τ) at σ = '+s0.toFixed(2),x:tau,y:tau.map(t=>X.alphaBeta(s0,t,D.primes168,n)[1])}],{xlabel:'τ',ylabel:'β',title:'slice at sigma_riemann = '+s0.toFixed(2),aspect:0.28,legend:false,after:(F)=>{L.hline(F,0,'','--mut');L.vline(F,t0,'','--c4');}});}
function draw(){const Z=X.plane(D.primes168,n,sig,tau).beta;
  L.heat($('c1'),Z,{xmin:sig[0],xmax:sig.slice(-1)[0],ymin:tau[0],ymax:tau.slice(-1)[0],div:true,zmin:-8,zmax:8,xlabel:'sigma_riemann',ylabel:'τ = |Im sigma_rb|',title:'β(sigma_riemann, τ) (colour clipped to ±8), '+n+' primes',aspect:0.55,
    after:(F)=>{[0.5,1,2].forEach(s=>L.vline(F,s,'sigma_riemann='+s,'--fg'));L.vline(F,s0,'','--c4');L.hline(F,t0,'','--c4');}});slices();}
draw();
L.hover($('c1'),(s,t)=>{const b=X.alphaBeta(s,t,D.primes168,n)[1];return 'sigma_riemann '+s.toFixed(3)+', τ '+t.toFixed(2)+'<br>β = '+b.toFixed(4)+'<br>|J_red + J_blue| coefficient';});
L.press($('c1'),(s,t,X_,Y,k)=>{s0=Math.max(sig[0],Math.min(sig.slice(-1)[0],s));t0=Math.max(tau[0],Math.min(tau.slice(-1)[0],t));draw();});
let m=0;{const e=X.plane(D.primes168,20,sig,tau).beta;for(let i=0;i<tau.length;i++)for(let j=0;j<sig.length;j++)m=Math.max(m,Math.abs(e[i][j]-P0.beta[i][j]));}
L.check('β over the whole grid, 20 primes',m,5.1e-6);
m=0;{const e=X.plane(D.primes168,168,sig,tau).beta,Q=D.plane_p168;for(let i=0;i<tau.length;i++)for(let j=0;j<sig.length;j++)m=Math.max(m,Math.abs(e[i][j]-Q.beta[i][j]));}
L.check('β over the whole grid, 168 primes',m,5.1e-6);
L.check('β = 0 on the real axis (τ = 0)',Math.max(...X.plane(D.primes168,168,sig,[0]).beta[0].map(Math.abs)),1e-12);""".replace('%DEB%',DEB)))

ABOUT["gap_scan"] = ("Move τ along eight decades and choose σ = ½, ½ + Δ or ½ − Δ. The readouts give the current balance β, α and the straight line c₁·τ; the markers on the charts follow. Δ = A_π − d*·ln10 is the onset residual.",
    "Both lifts are analytic in (σ, τ): |β| = c₁·τ with c₁ = Σ p^(−½) ln p = 12.2034, slope 1 over the whole range and no feature at Δ; α is smooth through ½ ± Δ.",
    "Whether a string-theory observable sits at Δ cannot be tested here: neither lift defines one. GAP·1000·√2 = 1.000355 is recorded, not explained.")
P.append(page("gap_scan", "S6", "The Mass Gap scan: nothing special at 0.000707 in these lifts",
    "The onset residual Δ = A_π − d*·ln10 = 0.000707357533 (the number the author calls the Mass Gap; 1/(1000√2) = 0.000707107). Sweep τ across eight decades at sigma_riemann = ½ and ½ ± Δ, and sigma_riemann across ½ at τ = 0 and τ = Δ.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S6") + fig("c2", "S6b") + '<div class="fig"><span class="imgno">S6c</span><div id="t1"></div></div><p class="note" id="n1"></p><p class="note"><b>Result (CALCULATED): no structure at Δ in lift A or lift B.</b> The earlier claim that several models found string theory at this location is not reproduced by this test and stays unverified until an observable is stated.</p>',
    """const G=D.gap_scan,T=G.tau,pr=D.constants.primes,GAP=D.constants.GAP;let tau=GAP,off=0;
L.slider($('ctl'),{label:'τ',min:-8,max:1,step:0.01,value:GAP,log:true,fmt:(v)=>v.toExponential(2),input:(v)=>{tau=v;upd();}});
L.choice($('ctl'),{label:'sigma_riemann =',options:[[0,'½'],[1,'½ + Δ'],[-1,'½ − Δ']],value:0,change:(v)=>{off=v;upd();}});
function upd(){const s=0.5+off*GAP,ab=X.alphaBeta(s,tau,pr,20);
  L.lines($('c1'),[{name:'|β| at sigma_riemann=½',x:T,y:G.half.map(Math.abs)},{name:'sigma_riemann=½+Δ',x:T,y:G['half+gap'].map(Math.abs),dash:[4,3]},{name:'sigma_riemann=½−Δ',x:T,y:G['half-gap'].map(Math.abs),dash:[2,3]}],{logx:true,logy:true,xmin:1e-8,xmax:10,ymin:1e-7,ymax:20,xlabel:'τ = |Im sigma_rb|',ylabel:'|β| = |J_red+J_blue| coefficient',title:'current balance against τ; Δ marked, cursor = your τ',
    after:(F)=>{L.vline(F,GAP,'τ = Δ','--c2');L.vline(F,tau,'cursor','--fg');F.g.fillStyle=L.css('--fg');F.g.beginPath();F.g.arc(F.px(tau),F.py(Math.max(Math.abs(ab[1]),1e-7)),4,0,7);F.g.fill();}});
  L.lines($('c2'),[{name:'α at τ=0',x:G.sigma_riemann_near_half,y:G.alpha_near_half_tau0},{name:'α at τ=Δ',x:G.sigma_riemann_near_half,y:G.alpha_near_half_tauGAP,dash:[4,3]}],{xlabel:'sigma_riemann',ylabel:'α',title:'α near sigma_riemann = ½ (smooth)',after:(F)=>{L.vline(F,0.5,'½','--fg');L.vline(F,0.5+GAP,'½+Δ','--c2');L.vline(F,s,'cursor','--c4');}});
  $('n1').textContent='at sigma_riemann = '+s.toFixed(6)+', τ = '+tau.toExponential(3)+':  β = '+ab[1].toExponential(4)+',  α = '+ab[0].toFixed(6)+',  c₁·τ = '+(G.slope_const_c1*tau).toExponential(4)+',  |β|/τ = '+(Math.abs(ab[1])/tau).toFixed(4)+' (c₁ = '+G.slope_const_c1.toFixed(4)+')';}
L.table($('t1'),['quantity','value'],[['Δ = A_π − d*·ln10',GAP],['1/(1000√2)',D.constants.GAP_closed_form],['Δ·1000·√2',G.ratio_1000_sqrt2_gap],['c₁ = Σ p^(−½) ln p',G.slope_const_c1],['β(sigma_riemann=½, τ=Δ)',G.beta_at_tau_GAP],['c₁·Δ',G.tau_GAP_times_c1]]);
upd();
let m=0;T.forEach((t,i)=>{m=Math.max(m,Math.abs(X.alphaBeta(0.5,t,pr,20)[1]-G.half[i]),Math.abs(X.alphaBeta(0.5+GAP,t,pr,20)[1]-G['half+gap'][i]),Math.abs(X.alphaBeta(0.5-GAP,t,pr,20)[1]-G['half-gap'][i]));});
L.check('β along τ at σ = ½, ½ + Δ, ½ − Δ',m,1e-9);
L.check('c₁ = Σ p^(−½) ln p',Math.abs(pr.reduce((a,p)=>a+Math.log(p)/Math.sqrt(p),0)-G.slope_const_c1),1e-9);"""))

ABOUT["facet_table"] = ("Slide τ (or press a preset) and the three charts show α, β and |C| for every facet, recomputed from the Dirichlet sum at that facet's σ. At τ = 0 every β is zero; the presets are τ = 0, the first Riemann zero ordinate γ₁ and Δ.",
    "A facet is a value of the real scalar sigma_riemann (GR 2, Yang–Mills 1, Navier–Stokes 1 with Im = 0, QM and Riemann ½); the 15 imaginary components set the direction and, through τ, the size of the current balance.",
    "Yang–Mills and Navier–Stokes have the same scalar coupling sum (1.7428669168860038): in the scalar engine they are not distinguished. QM and Riemann also share one value (4.98963325).")
P.append(page("facet_table", "S7", "Facets as σ_ζ values: scalar engine and the 16D lift",
    "A facet in the scalar engine is a value of sigma_riemann (GR 2, Yang–Mills 1, Navier–Stokes 1 with Im = 0, QM and Riemann ½). The chart gives, for lift B, α, β and the size of the current balance at each facet for any τ; the presets are τ = 0, τ = γ₁ (the first Riemann zero ordinate) and τ = Δ.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "S7 α") + fig("c2", "S7 β") + fig("c3", "S7 |C|") + '<p class="note" id="n1"></p><p class="note">Coupling sums of the scalar engine (20 primes), for comparison: ' + '<span id="cs"></span></p>',
    """const pr=D.constants.primes,fac=[],seen={};D.facets.forEach((f)=>{const k=f.facet;if(!seen[k]){seen[k]=1;fac.push({name:k,s:f.sigma_riemann});}});let tau=0;
const sl=L.slider($('ctl'),{label:'τ',min:0,max:40,step:0.01,value:0,fmt:(v)=>v.toFixed(3),input:(v)=>{tau=v;upd();}});
L.button($('ctl'),'τ = 0',()=>{tau=0;sl.set(0);upd();});L.button($('ctl'),'τ = γ₁ (14.1347)',()=>{tau=14.1347;sl.set(tau);upd();});L.button($('ctl'),'τ = Δ',()=>{tau=D.constants.GAP;sl.set(tau);upd();});
function upd(){const v=fac.map(f=>{const ab=X.alphaBeta(f.s,tau,pr,20);return {l:f.name.replace(/ σ_ζ=.*/,'').slice(0,12)+' σ='+(+f.s.toFixed(3)),a:ab[0],b:ab[1],c:Math.hypot(ab[0],ab[1])};});
  L.bars($('c1'),v.map(x=>({label:x.l,v:x.a})),{ylabel:'α',title:'α = Re of the Dirichlet sum at τ = '+tau.toFixed(3),aspect:0.3});
  L.bars($('c2'),v.map(x=>({label:x.l,v:x.b})),{ylabel:'β',title:'β = −Σ p^(−σ) sin(τ ln p): the current-balance coefficient',aspect:0.3});
  L.bars($('c3'),v.map(x=>({label:x.l,v:x.c})),{ylabel:'|C|',title:'|C| = |α + β û|',aspect:0.3});
  $('n1').textContent='facets: '+fac.map(f=>f.name+' (σ = '+f.s+')').join('; ');}
upd();$('cs').textContent=Object.entries(D.scalar_facets_from_code).map(([k,v])=>k.replace('facet_','')+' '+v.toFixed(8)).join(', ');
L.check('α, β, |C| for all 18 engine rows (6 facets × 3 τ)',Math.max(...D.facets.map(f=>{const ab=X.alphaBeta(f.sigma_riemann,f.tau,pr,20);return Math.max(Math.abs(ab[0]-f.alpha),Math.abs(ab[1]-f.beta),Math.abs(Math.hypot(ab[0],ab[1])-f.modulus));})),1e-5);"""))

# ───────────────────────────── A. the operator (scalar engine) ─────────────────────────────
ABOUT["coupling_convergence"] = ("Slide the number of primes and add a curve of your own σ. Each curve is the partial sum of p^(−σ) over the first N primes. The dashed grey curve is 2√x/ln x at x = the N-th prime, the growth the text claims for σ = ½; the readout gives the ratio of the actual ½ sum to it.",
    "The sum converges for σ > 1; at ½ it keeps growing, and the ratio to 2√x/ln x is what tests the claim.",
    "The ratio tends to 1 only slowly, so at 168 primes it need not be near 1; the page reports the number.")
P.append(page("coupling_convergence", "A2", "Coupling-sum convergence per facet",
    "Partial sums of Σ p^(−sigma_riemann) over the first 168 primes for each facet value. Convergent for sigma_riemann > 1; the sum at ½ keeps growing like 2√x/ln x.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "A2") + '<p class="note" id="n1"></p>',
    """const P=D.primes168,keys=Object.keys(D.partial_sums),sg=[2,1,0.5,D.constants.D_STAR,0.3];let n=168,cs=0.7;
L.slider($('ctl'),{label:'primes N',min:2,max:168,step:1,value:168,fmt:(v)=>v.toFixed(0),input:(v)=>{n=Math.round(v);upd();}});
L.slider($('ctl'),{label:'your σ',min:-0.5,max:3,step:0.01,value:0.7,fmt:(v)=>v.toFixed(2),input:(v)=>{cs=v;upd();}});
const cum=(s,m)=>{let a=0;return Array.from({length:m},(_,i)=>(a+=Math.pow(P[i],-s)));};
function upd(){const xs=Array.from({length:n},(_,i)=>i+1),ref=xs.map((_,i)=>2*Math.sqrt(P[i])/Math.log(P[i]));
  L.lines($('c1'),keys.map((k,i)=>({name:k,x:xs,y:cum(sg[i],n)})).concat([{name:'your σ = '+cs.toFixed(2),x:xs,y:cum(cs,n),colour:'--c6'},{name:'2√x/ln x at x = p_N (σ = ½ growth)',x:xs,y:ref,dash:[3,4],colour:'--mut'}]),{logy:true,xlabel:'number of primes',ylabel:'partial sum',title:'Σ_{p≤p_N} p^(−sigma_riemann)',aspect:0.55});
  const h=cum(0.5,n);$('n1').textContent='at N = '+n+' (p_N = '+P[n-1]+'): the sum at σ = ½ is '+h[n-1].toFixed(4)+', 2√x/ln x is '+ref[n-1].toFixed(4)+', ratio '+(h[n-1]/ref[n-1]).toFixed(4)+'.';}
upd();
let m=0;keys.forEach((k,i)=>{const c=cum(sg[i],168);m=Math.max(m,X.maxAbsDiff(c,D.partial_sums[k]));});
L.check('five partial-sum curves, 168 primes',m,5.1e-7);"""))

ABOUT["term_explorer"] = ("Move σ, x, p and g₂: each dot's height is one prime's term p^(−σ)·E on a log axis, red and blue. The readouts give E_red, E_blue and their ratio.",
    "Both channels are multiplied by the same p^(−σ), so their ratio does not depend on σ: slide σ and the two curves move together.",
    "E_blue uses the engine's four-term Laurent series of ℘ (1/x² + g₂x²/20 + g₃x⁴/28 + g₂²x⁶/1200), which has a pole only at x = 0.")
P.append(page("term_explorer", "A3", "Term-by-term explorer",
    "One term of the scalar Ĥ_RB at prime p is p^(−sigma_riemann)·[E_red + E_blue]. Move sigma_riemann: the red and blue contributions of each prime change together, by the same factor.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "A3") + '<p class="note" id="n1"></p>',
    """const pr=D.constants.primes;let s=0.5,x=1,pm=1,g2=1,g3=0;
[['sigma_riemann',-0.5,3,0.01,0.5,(v)=>s=v],['x',0.05,3,0.01,1,(v)=>x=v],['p_momentum',0.1,3,0.01,1,(v)=>pm=v],['g₂',0,4,0.05,1,(v)=>g2=v],['g₃',-2,2,0.05,0,(v)=>g3=v]].forEach(([l,a,b,st,v,f])=>L.slider($('ctl'),{label:l,min:a,max:b,step:st,value:v,fmt:(q)=>q.toFixed(2),input:(q)=>{f(q);upd();}}));
function upd(){const Er=X.redE(x,pm),Eb=X.blueE(x,pm,g2,g3);
  L.lines($('c1'),[{name:'red term',x:pr,y:pr.map(p=>Math.pow(p,-s)*Er)},{name:'blue term',x:pr,y:pr.map(p=>Math.pow(p,-s)*Eb)}],{logy:true,ymin:1e-4,ymax:1e4,xlabel:'prime p',ylabel:'term',title:'p^(−sigma_riemann)·E',aspect:0.5});
  $('n1').textContent='E_red = x·p = '+Er.toFixed(4)+',  E_blue = ½p² + ℘ = '+Eb.toFixed(4)+',  ratio E_red/E_blue = '+(Er/Eb).toFixed(4)+' (the same at every σ).';}
upd();
const e1=D.energies.find(e=>Math.abs(e[0]-1)<1e-9);L.check('E_red, E_blue at x = 1, p = 1 against the engine',Math.max(Math.abs(X.redE(1,1)-e1[1]),Math.abs(X.blueE(1,1,1,0)-e1[2])),1e-12);"""))

ABOUT["red_vs_blue"] = ("Move p, g₂ and g₃ and slide the cursor along x. The curves are E_red = x·p and E_blue = ½p² + ℘(x). Where they cross, the energies balance; the readout lists the crossings.",
    "Red is the Berry–Keating xp; Blue is ½p² plus the engine's four-term Laurent series of the Weierstrass function: a single pole at x = 0.",
    "The true Weierstrass function has a pole at every lattice point; the engine's truncated series does not, so the earlier text 'poles at the lattice points' does not describe what is computed.")
P.append(page("red_vs_blue", "A4", "R̂ against B̂: xp against ½p² + ℘",
    "The two energies of the scalar engine: Red is the Berry–Keating xp, Blue is ½p² plus the engine's four-term Laurent series of the Weierstrass function ℘ (g₂, g₃), which has a single pole, at x = 0.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "A4") + '<p class="note" id="n1"></p>',
    """let pm=1,g2=1,g3=0,xc=1;
[['p_momentum',0.1,3,0.01,1,(v)=>pm=v],['g₂',0,4,0.05,1,(v)=>g2=v],['g₃',-2,2,0.05,0,(v)=>g3=v],['cursor x',-3,3,0.01,1,(v)=>xc=v]].forEach(([l,a,b,st,v,f])=>L.slider($('ctl'),{label:l,min:a,max:b,step:st,value:v,fmt:(q)=>q.toFixed(2),input:(q)=>{f(q);upd();}}));
function upd(){const xs=Array.from({length:301},(_,i)=>-3+i*0.02).filter(v=>Math.abs(v)>0.03),er=xs.map(v=>X.redE(v,pm)),eb=xs.map(v=>X.blueE(v,pm,g2,g3));
  L.lines($('c1'),[{name:'E_red = x·p',x:xs,y:er},{name:'E_blue = ½p² + ℘(x)',x:xs,y:eb}],{ymin:-6,ymax:30,xmin:-3,xmax:3,xlabel:'x',ylabel:'energy',title:'E_red and E_blue',aspect:0.5,after:(F)=>L.vline(F,xc,'cursor','--fg')});
  const cr=[];for(let i=1;i<xs.length;i++)if(xs[i-1]*xs[i]>0&&(er[i-1]-eb[i-1])*(er[i]-eb[i])<0)cr.push(((xs[i-1]+xs[i])/2).toFixed(2));
  $('n1').textContent='at x = '+xc.toFixed(2)+': E_red = '+X.redE(xc,pm).toFixed(4)+', E_blue = '+(Math.abs(xc)<0.03?'pole':X.blueE(xc,pm,g2,g3).toFixed(4))+';  the curves cross at x ≈ '+(cr.length?cr.join(', '):'nowhere in range')+'.';}
upd();
L.check('E_red and E_blue on the engine\\'s 61-point grid (p = 1, g₂ = 1, g₃ = 0)',Math.max(...D.energies.filter(e=>isFinite(e[2])).map(e=>Math.max(Math.abs(X.redE(e[0],1)-e[1]),Math.abs(X.blueE(e[0],1,1,0)-e[2])))),1e-12);"""))

ABOUT["reflection"] = ("Slide σ: the two dots mark the coupling sum at σ and at 1 − σ. They swap places as σ crosses ½, where the curves meet.",
    "The coupling sums at σ and 1 − σ are mirror images about ½; the functional equation s ↦ 1 − s is an involution whose fixed set is σ = ½.",
    "It is the sum over 20 primes, a toy of the functional equation, not a proof of it.")
P.append(page("reflection", "A5", "The reflection: sigma_riemann ↔ 1 − sigma_riemann",
    "R̂† = B̂ is the operator form of ξ(s) = ξ(1−s). The coupling sum at sigma_riemann and at 1 − sigma_riemann are mirror images about ½; the two curves cross at sigma_riemann = ½, value 4.98963.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "A5") + '<p class="note" id="n1"></p><p class="note">The functional equation s ↦ 1−s is an involution (ℤ₂), a discrete symmetry; its fixed set is sigma_riemann = ½ (Ainulindale wiki 99 §1).</p>',
    """const pr=D.constants.primes,xs=Array.from({length:101},(_,i)=>i/100);let s=0.3;
L.slider($('ctl'),{label:'sigma_riemann',min:0,max:1,step:0.01,value:0.3,fmt:(v)=>v.toFixed(2),input:(v)=>{s=v;upd();}});
const S=(a)=>X.coupling(a,pr,20);
function upd(){L.lines($('c1'),[{name:'Σ p^(−s)',x:xs,y:xs.map(S)},{name:'Σ p^(−(1−s))',x:xs,y:xs.map(a=>S(1-a)),dash:[5,4]}],{xlabel:'sigma_riemann',ylabel:'coupling sum (20 primes)',title:'sums at s and 1 − s',aspect:0.5,
    after:(F)=>{L.vline(F,0.5,'sigma_riemann = ½','--c2');[[s,S(s),'--c1'],[s,S(1-s),'--c2'],[1-s,S(1-s),'--c1']].forEach(([x,y,c])=>{F.g.fillStyle=L.css(c);F.g.beginPath();F.g.arc(F.px(x),F.py(y),5,0,7);F.g.fill();});}});
  $('n1').textContent='Σ p^(−s) at s = '+s.toFixed(2)+' is '+S(s).toFixed(5)+';  Σ p^(−(1−s)) at the same s is '+S(1-s).toFixed(5)+';  the first equals the second at 1 − s = '+(1-s).toFixed(2)+': '+S(1-(1-s)).toFixed(5)+'.';}
upd();
L.check('both curves against the engine (101 points)',Math.max(...D.reflection.map(r=>Math.max(Math.abs(S(r[0])-r[1]),Math.abs(S(1-r[0])-r[2])))),1e-9);"""))

ABOUT["phase_diagram"] = ("Slide σ: the strip under the chart names the theory the engine's sigma_to_theory gives at each σ, and the cursor reads its name and the Euler-product magnitude. The curve is the live product over 15 primes on a log axis.",
    "Which sigma_riemann projects which theory (GR at 2, Yang–Mills at 1, QM and Riemann at ½, the Fermat forbidden zone below ½), with the magnitude of the Euler product along the axis.",
    "The product diverges toward σ → 0 (about 2.6×10¹⁹ at σ = 0.021); the engine's stored table caps it at 10⁴ for plotting. The product uses 15 primes, not the 20 of the coupling sums.")
P.append(page("phase_diagram", "A6", "The sigma_riemann phase diagram",
    "Which sigma_riemann projects which theory, with the Euler-product magnitude along the axis (from h_rb_hat.sigma_phase_diagram; the engine takes 15 primes for the product).",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "A6") + fig("c2", "A6b") + '<p class="note" id="n1"></p>',
    """const pr=D.constants.primes;let s=0.5;
L.slider($('ctl'),{label:'sigma_riemann',min:0.02,max:2.5,step:0.01,value:0.5,fmt:(v)=>v.toFixed(2),input:(v)=>{s=v;upd();}});
const xs=Array.from({length:249},(_,i)=>0.02+i*0.01),eu=xs.map(v=>X.euler(v,0,pr,15)),col={'General Relativity':'--c1','Yang-Mills / Standard Model':'--c3','Quantum Mechanics / Riemann Zeros':'--c4','Fermat Forbidden Zone':'--c2','Trivial / Poincaré':'--mut','Intermediate coupling':'--c5'};
function upd(){
  L.lines($('c1'),[{name:'|Euler product|, 15 primes',x:xs,y:eu}],{logy:true,xlabel:'sigma_riemann',ylabel:'|Π(1−p^(−s))^(−1)|',title:'Euler product magnitude (uncapped)',aspect:0.45,legend:false,after:(F)=>{L.vline(F,0.5,'½','--c2');L.vline(F,1,'1','--c3');L.vline(F,2,'2','--c4');L.vline(F,s,'cursor','--fg');}});
  L.draw($('c2'),0.09,(g,W,H)=>{const l=62,r=18,w=W-l-r;let last=null,x0=l;const sx=(v)=>l+(v-0.02)/(2.5-0.02)*w;
    xs.concat([2.51]).forEach((v,i)=>{const t=i<xs.length?X.theory(v):null;if(t!==last||i===xs.length){if(last){g.fillStyle=L.css(col[last]);g.fillRect(x0,6,sx(Math.min(v,2.5))-x0,H-12);g.fillStyle=L.css('--bg');g.font='11px system-ui';g.textAlign='left';if(sx(Math.min(v,2.5))-x0>70)g.fillText(last.replace(' / Standard Model','').replace(' / Riemann Zeros','').replace('Forbidden Zone','forbidden'),x0+4,H/2+4);}x0=sx(v);last=t;}});
    g.strokeStyle=L.css('--fg');g.lineWidth=2;g.beginPath();g.moveTo(sx(s),0);g.lineTo(sx(s),H);g.stroke();g.lineWidth=1;});
  const k=Math.round((s-0.02)/0.01);$('n1').textContent='sigma_riemann = '+s.toFixed(2)+':  '+X.theory(s)+';  |Euler product| = '+eu[Math.max(0,Math.min(eu.length-1,k))].toPrecision(4);}
upd();
L.check('Euler magnitude on the engine\\'s 120-point grid (capped at 1e4 as stored)',Math.max(...D.phase_diagram.map((r,i)=>Math.abs(Math.min(X.euler(i/119*2.5,0,pr,15),1e4)-r.euler_mag)/r.euler_mag)),1e-9);
L.check('theory names on the engine\\'s grid (mismatches)',D.phase_diagram.filter(r=>!X.theory(r.sigma).startsWith(r.theory.split(' (')[0])).length,0);"""))

# ───────────────────────────── B. currents ─────────────────────────────
ABOUT["currents"] = ("Move x and p: J_red = C·E_red and J_blue = C·E_blue with C the 20-prime coupling sum at each σ (log axis). Their sum is dashed.",
    "In lift A both currents carry the same factor C, so their ratio E_red/E_blue is fixed whatever σ is.",
    "This is the lift-A reading (an exploratory definition), not the documented map.")
P.append(page("currents", "B1", "J_red and J_blue as paired currents (lift A)",
    "In lift A the two Noether-type currents are J_red = C·E_red and J_blue = C·E_blue. Their difference and sum carry the same factor C(sigma_rb).",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "B1") + '<p class="note" id="n1"></p><p class="note">J_red + J_blue is the torque of the precession picture; J_red − J_blue is the piston.</p>',
    """const pr=D.constants.primes,xs=Array.from({length:141},(_,i)=>-0.5+i*0.025);let x=1,pm=1;
L.slider($('ctl'),{label:'x',min:0.05,max:3,step:0.01,value:1,fmt:(v)=>v.toFixed(2),input:(v)=>{x=v;upd();}});L.slider($('ctl'),{label:'p_momentum',min:0.1,max:3,step:0.01,value:1,fmt:(v)=>v.toFixed(2),input:(v)=>{pm=v;upd();}});
function upd(){const Er=X.redE(x,pm),Eb=X.blueE(x,pm,1,0),S=(s)=>X.coupling(s,pr,20);
  L.lines($('c1'),[{name:'J_red',x:xs,y:xs.map(s=>S(s)*Er)},{name:'J_blue',x:xs,y:xs.map(s=>S(s)*Eb)},{name:'J_red + J_blue',x:xs,y:xs.map(s=>S(s)*(Er+Eb)),dash:[4,3]}],{logy:true,xlabel:'sigma_riemann',ylabel:'current',title:'lift A currents at x = '+x.toFixed(2)+', p_momentum = '+pm.toFixed(2),aspect:0.5,after:(F)=>L.vline(F,0.5,'½','--fg')});
  $('n1').textContent='E_red = '+Er.toFixed(4)+', E_blue = '+Eb.toFixed(4)+', E_red/E_blue = '+(Er/Eb).toFixed(4)+' (fixed at every σ).';}
upd();
L.check('coupling sum at ½ against the QM facet',Math.abs(X.coupling(0.5,pr,20)-D.scalar_facets_from_code.facet_quantum_mechanics),1e-12);
const e1=D.energies.find(e=>Math.abs(e[0]-1)<1e-9);L.check('E_red, E_blue at x = 1, p = 1',Math.max(Math.abs(X.redE(1,1)-e1[1]),Math.abs(X.blueE(1,1,1,0)-e1[2])),1e-12);"""))

ABOUT["amgm_balance"] = ("Move x, p and the prime. The solid line is the balance E_red − E_blue that sigma_rb_term returns, against σ; the dashed zero line is what its docstring says it should be on the critical line.",
    "The balance is computed from x and p only, so it is a flat line: the docstring claim 'zero on the critical line' cannot hold as a property of σ.",
    "The flag 'self_adjoint' in sigma_rb_term (|balance| < 10⁻¹⁰) is therefore true at every σ or at none. Recorded as finding VQ-9; the code is not changed in this pass.")
P.append(page("amgm_balance", "B2", "The scalar balance does not depend on sigma_riemann",
    "sigma_rb_term returns balance = E_red − E_blue and a flag 'self_adjoint' meaning |balance| < 10⁻¹⁰, and its docstring says the balance is zero on the critical line. The number does not contain sigma_riemann at all.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "B2") + '<p class="note" id="n1"></p><p class="note"><b>Finding (CALCULATED):</b> the docstring claim cannot hold, because balance is computed from x and p_momentum only; AM = GM of (J_red, J_blue) is likewise either true at every sigma_riemann or at none. Recorded as VQ-9 in the findings ledger; the code is not changed in this pass.</p>',
    """const xs=Array.from({length:31},(_,i)=>i*0.1);let x=1,pm=1;
L.slider($('ctl'),{label:'x',min:0.05,max:3,step:0.01,value:1,fmt:(v)=>v.toFixed(2),input:(v)=>{x=v;upd();}});L.slider($('ctl'),{label:'p_momentum',min:0.1,max:3,step:0.01,value:1,fmt:(v)=>v.toFixed(2),input:(v)=>{pm=v;upd();}});
function upd(){const b=X.redE(x,pm)-X.blueE(x,pm,1,0);
  L.lines($('c1'),[{name:'balance E_red − E_blue (computed)',x:xs,y:xs.map(()=>b)},{name:'what the docstring says on the critical line: 0',x:xs,y:xs.map(()=>0),dash:[5,4]}],{xlabel:'sigma_riemann',ylabel:'E_red − E_blue',title:'the balance is flat in sigma_riemann',aspect:0.45,ymin:Math.min(b,0)-1,ymax:Math.max(b,0)+1,after:(F)=>L.vline(F,0.5,'½','--c2')});
  $('n1').textContent='balance = '+b.toFixed(6)+' at every σ (largest change across σ: 0);  |balance| < 1e-10 is '+(Math.abs(b)<1e-10)+'.';}
upd();
L.check('balance against the engine, both stored cases',Math.max(...D.balance_scalar.map(r=>Math.max(Math.abs(X.redE(1,1)-X.blueE(1,1,1,0)-r[1]),Math.abs(X.redE(0.3,2)-X.blueE(0.3,2,1,0)-r[2])))),1e-12);"""))

ABOUT["x9_integrand"] = ("Slide E. J_red = e^(−(1−σ)E) and J_blue = e^(−σE); the dashed line is their product, flat at e^(−E).",
    "The product is e^(−E) for every σ, so the integral is e^(−E) times the path length and the claimed maximum at ½ does not follow.",
    "A path-dependent integrand is still to be settled (Ainulindale wiki 135 X-9).")
P.append(page("x9_integrand", "B3", "The L_(I|O) integrand: J_red·J_blue is constant",
    "Ledger item X-9: with J_red = e^(−(1−sigma_riemann)E) and J_blue = e^(−sigma_riemann·E) the product is e^(−E) for every sigma_riemann, so the integral is e^(−E)·path length and the claimed maximum at ½ does not follow.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "B3") + '<p class="note" id="n1"></p>',
    """const xs=Array.from({length:101},(_,i)=>i/100);let E=2;
L.slider($('ctl'),{label:'E',min:0,max:6,step:0.05,value:2,fmt:(v)=>v.toFixed(2),input:(v)=>{E=v;upd();}});
function upd(){L.lines($('c1'),[{name:'J_red = e^(−(1−s)E)',x:xs,y:xs.map(s=>Math.exp(-(1-s)*E))},{name:'J_blue = e^(−sE)',x:xs,y:xs.map(s=>Math.exp(-s*E))},{name:'J_red·J_blue',x:xs,y:xs.map(s=>Math.exp(-(1-s)*E)*Math.exp(-s*E)),dash:[5,4]}],{xlabel:'sigma_riemann',ylabel:'current',title:'E = '+E.toFixed(2),aspect:0.5,ymin:0,ymax:1.05,after:(F)=>L.vline(F,0.5,'½','--fg')});
  $('n1').textContent='product = e^(−E) = '+Math.exp(-E).toFixed(6)+' at every σ;  its integral over σ from 0 to 1 is the same number.';}
upd();
L.check('product against the engine (E = 2, 101 points)',Math.max(...D.x9.map(r=>Math.abs(Math.exp(-(1-r[0])*2)*Math.exp(-r[0]*2)-r[1]))),1e-12);"""))

ABOUT["crank"] = ("Press play to watch the hat axis sweep its cone; choose which d* sets the throw. The engine uses only the working value 0.246; the other two are drawn for comparison. The readouts give the half-angle θ = arctan(d*) and sin θ.",
    "The Witches Hat half-angle is the crank throw θ = arctan(d*) = 13.8203° at the working d*; one I→O→I cycle is one precession revolution, ω = (J_red + J_blue)/L_(I|O).",
    "d*_RG (dimension 8) has no numeric value, so it cannot be drawn. The reading of arctan(d*) as a crank throw is a definition (2026-06-17); no computation tests it.")
P.append(page("crank", "B4", "The oblique crank and the precession stroke",
    "The Witches Hat half-angle is the crank throw θ = arctan(d*) at the working value d* = 0.246, 13.8203°. One cycle I→O→I is one precession revolution; ω = (J_red + J_blue)/L_(I|O).",
    '<div class="ctls" id="ctl"></div><div class="fig"><span class="imgno">B4</span><svg id="sv" viewBox="0 0 700 380" style="width:100%"></svg></div><p class="note" id="n1"></p><p class="note">Effective torque τ_eff = τ·d*/√(1+d*²).</p>',
    """const C=D.constants;let d=C.D_STAR,phi=0,run=true,t0=0;
L.choice($('ctl'),{label:'d*',options:[[C.D_STAR,'working 0.246 (the engine)'],[C.D_STAR_TAUT,'taut 0.246307… (comparison)'],[C.A_PI,'A_π = 0.5671… (comparison)']],value:C.D_STAR,change:(v)=>{d=v;draw();}});
const pb=L.button($('ctl'),'pause',()=>{run=!run;pb.textContent=run?'pause':'play';if(run)requestAnimationFrame(tick);});
function draw(){const th=Math.atan(d),cx=350,cy=350,Lh=250,sv=L.css('--fg'),c1=L.css('--c1'),c2=L.css('--c2'),mut=L.css('--mut'),rx=Lh*Math.sin(th),ry=rx*0.28,top=cy-Lh*Math.cos(th),tx=cx+rx*Math.cos(phi),ty=top+ry*Math.sin(phi);
  $('sv').innerHTML='<line x1="'+cx+'" y1="'+cy+'" x2="'+cx+'" y2="'+(cy-Lh)+'" stroke="'+sv+'" stroke-width="2"/><ellipse cx="'+cx+'" cy="'+top+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="'+mut+'" stroke-dasharray="5 4"/><line x1="'+cx+'" y1="'+cy+'" x2="'+tx+'" y2="'+ty+'" stroke="'+c2+'" stroke-width="4"/><circle cx="'+tx+'" cy="'+ty+'" r="6" fill="'+c2+'"/>'+
  '<path d="M '+cx+' '+(cy-90)+' A 90 90 0 0 1 '+(cx+90*Math.sin(th))+' '+(cy-90*Math.cos(th))+'" fill="none" stroke="'+c1+'" stroke-width="2"/><text x="'+(cx+100)+'" y="'+(cy-95)+'" fill="'+c1+'" font-size="15">θ = arctan(d*) = '+(th*180/Math.PI).toFixed(4)+'°</text><text x="'+(cx-10)+'" y="'+(cy-Lh+4)+'" text-anchor="end" fill="'+sv+'" font-size="14">axis (real e₀)</text><text x="'+(cx+rx+16)+'" y="'+(top-16)+'" fill="'+mut+'" font-size="13">cone traced by the hat axis</text><text x="40" y="40" fill="'+sv+'" font-size="14">ω_prec = (J_red + J_blue) / L_(I|O)</text><text x="40" y="62" fill="'+sv+'" font-size="14">τ_eff = τ·d*/√(1+d*²) = τ·'+(d/Math.sqrt(1+d*d)).toFixed(5)+'</text>';
  $('n1').textContent='d* = '+d+':  θ = '+(th*180/Math.PI).toFixed(4)+'°,  sin θ = d*/√(1+d*²) = '+(d/Math.sqrt(1+d*d)).toFixed(6);}
function tick(ts){if(!run)return;phi=(ts/1800)%(2*Math.PI);draw();requestAnimationFrame(tick);}
draw();requestAnimationFrame(tick);
L.check('θ for the working d* and the taut d* against the engine (degrees)',Math.max(Math.abs(Math.atan(C.D_STAR)*180/Math.PI-D.crank.theta_deg),Math.abs(Math.atan(C.D_STAR_TAUT)*180/Math.PI-D.crank.theta_taut_deg)),1e-9);""", kind="svg"))

# ───────────────────────────── C. Navier–Stokes ─────────────────────────────
ABOUT["ns_vs_hrb"] = ("Choose σ and how far τ runs. The solid curve is the current-balance coefficient β(τ) for the facet with imaginary content (σ = 1 is Yang–Mills); the dashed line at zero is Navier–Stokes, which has Im = 0.",
    "The only difference between the NS and YM facets in this lift is the imaginary part: NS has zero current balance, YM at τ ≠ 0 has β(τ) as drawn.",
    "It fixes what the difference is in the present definition; it does not locate Navier–Stokes in Ĥ_RB (that is a question for equation space).")
P.append(page("ns_vs_hrb", "C1", "Navier–Stokes against Ĥ_RB",
    "In h_rb_hat the Navier–Stokes facet is sigma_riemann = 1 with Im = 0 and has the same coupling sum as Yang–Mills. Under lift B the real axis has β = 0 (Ĥ_RB = Ĥ_BR); the Yang–Mills facet is the same sigma_riemann with imaginary content. This page overlays the two.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "C1") + '<p class="note" id="n1"></p>',
    """const pr=D.constants.primes;let s=1,tm=40;
L.slider($('ctl'),{label:'sigma_riemann',min:0.1,max:3,step:0.01,value:1,fmt:(v)=>v.toFixed(2),input:(v)=>{s=v;upd();}});L.slider($('ctl'),{label:'τ range to',min:5,max:80,step:1,value:40,fmt:(v)=>v.toFixed(0),input:(v)=>{tm=v;upd();}});
function upd(){const ts=Array.from({length:401},(_,i)=>i*tm/400),b=ts.map(t=>X.alphaBeta(s,t,pr,20)[1]);
  L.lines($('c1'),[{name:'facet with imaginary content: β(τ) at sigma_riemann = '+s.toFixed(2),x:ts,y:b},{name:'Navier–Stokes: Im = 0 (β ≡ 0)',x:ts,y:ts.map(()=>0),dash:[5,4]}],{xlabel:'τ = |Im sigma_rb|',ylabel:'β (J_red + J_blue coefficient)',title:'difference between the facets at sigma_riemann = '+s.toFixed(2),aspect:0.5});
  const sf=D.scalar_facets_from_code;$('n1').textContent='scalar coupling sums: Yang–Mills '+sf.facet_yang_mills+', Navier–Stokes '+sf.facet_navier_stokes+', difference '+(sf.facet_yang_mills-sf.facet_navier_stokes)+';  largest |β| in this range '+Math.max(...b.map(Math.abs)).toFixed(4)+'.';}
upd();
const P=D.plane_p20,j=P.sigma_riemann.findIndex(v=>Math.abs(v-1)<1e-9);L.check('β(τ) at σ = 1 against the engine\\'s plane (321 values)',Math.max(...P.tau.map((t,i)=>Math.abs(X.alphaBeta(1,t,pr,20)[1]-P.beta[i][j]))),5.1e-6);"""))

ABOUT["halocline_reference"] = ("Set a window [a, b] on τ with the sliders. The shaded band is the window; the readout is the share of the total β² that lies in it, set against the share of the τ range the window covers. A ratio near 1 means the difference field is spread evenly; a localised interface would give a ratio well above 1.",
    "In lift B the difference field |β(τ)| at σ = 1 oscillates over the whole τ range (a sum of 20 oscillations) and is not localised.",
    "There is no fitted curve here: the earlier tanh reference was removed, because sliders on its centre and width would be fitting. A different definition of the difference would be a new test.")
P.append(page("halocline_reference", "C2", "Interface profile: how localised is the difference field?",
    "The halocline question: is the difference between the Navier–Stokes and Ĥ_RB shapes a localized interface? The difference field in lift B is |β(τ)| at sigma_riemann = 1. This page measures how concentrated it is in a window of τ that you choose.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "C2") + '<p class="note" id="n1"></p>',
    """const pr=D.constants.primes,ts=Array.from({length:401},(_,i)=>i*0.1),b=ts.map(t=>Math.abs(X.alphaBeta(1,t,pr,20)[1])),mx=Math.max(...b),tot=b.reduce((a,v)=>a+v*v,0);let a=15,w=10;
L.slider($('ctl'),{label:'window start a',min:0,max:39,step:0.1,value:15,fmt:(v)=>v.toFixed(1),input:(v)=>{a=v;upd();}});L.slider($('ctl'),{label:'width',min:1,max:40,step:0.1,value:10,fmt:(v)=>v.toFixed(1),input:(v)=>{w=v;upd();}});
function upd(){const e=Math.min(40,a+w);
  L.lines($('c1'),[{name:'|β(τ)| / max',x:ts,y:b.map(v=>v/mx)}],{xlabel:'τ',ylabel:'normalised',title:'the difference field at sigma_riemann = 1',aspect:0.45,legend:false,after:(F)=>{F.g.fillStyle=L.css('--c2');F.g.globalAlpha=0.18;F.g.fillRect(F.px(a),F.m.t,F.px(e)-F.px(a),F.H-F.m.t-F.m.b);F.g.globalAlpha=1;}});
  const inw=ts.reduce((s,t,i)=>s+((t>=a&&t<=e)?b[i]*b[i]:0),0)/tot,cover=(e-a)/40;
  $('n1').textContent='window ['+a.toFixed(1)+', '+e.toFixed(1)+']: holds '+(100*inw).toFixed(1)+'% of the total β², covers '+(100*cover).toFixed(1)+'% of the τ range;  concentration ratio '+(inw/cover).toFixed(3)+' (1 = spread evenly).';}
upd();
const P=D.plane_p20,j=P.sigma_riemann.findIndex(v=>Math.abs(v-1)<1e-9);L.check('β(τ) at σ = 1 against the engine\\'s plane',Math.max(...P.tau.map((t,i)=>Math.abs(X.alphaBeta(1,t,pr,20)[1]-P.beta[i][j]))),5.1e-6);"""))

# ───────────────────────────── D. Chladni / hypercomplex Laplacian ─────────────────────────────
ABOUT["stability_496"] = ("Each cell (b, a) is the product of two of the 496 composite elements e_i + e_j of T₃₂/GF(2); orange cells are exact zeros. Hover to see which two composites and what their product is; click a cell for its decomposition. The sliders zoom into a window of the map.",
    "Only two popcounts occur, 0 and 4. There are 7,936 exact zero products: 7,440 between different composites and 496 on the diagonal, where every composite squares to zero.",
    "It does not say what the zeros mean for SHA-1: that argument is in TuringStack's white paper and has its own record (ACA-026).")
P.append(page("stability_496", "D1", "The 496-bond stability map of T₃₂ (regenerated from the engine)",
    "Each of the C(32,2) = 496 composite elements e_i+e_j is multiplied by every other in T₃₂/GF(2); the colour is the popcount of the product, the distance from the zero-divisor locus (0 = exact zero divisor). The page recomputes the whole map in JavaScript and checks it against the Python engine.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "D1") + '<p class="note" id="n1"></p><p class="note" id="n2"></p>',
    """const tab=X.basisTable32(),C=X.composites32(),n=C.length,map=new Uint8Array(n*n);let zeros=0,diag=0;const hist={};
for(let a=0;a<n;a++)for(let b=0;b<n;b++){const pc=X.popcount(X.compProduct(tab,C[a],C[b]));map[a*n+b]=pc;hist[pc]=(hist[pc]||0)+1;if(pc===0){zeros++;if(a===b)diag++;}}
let x0=0,y0=0,span=n,mode='zeros';
const name=(k)=>'e'+C[k][0]+'+e'+C[k][1];
L.choice($('ctl'),{label:'show',options:[['zeros','zeros only'],['all','all popcounts']],value:'zeros',change:(v)=>{mode=v;render();}});
const sp=L.slider($('ctl'),{label:'window size',min:20,max:n,step:1,value:n,fmt:(v)=>v.toFixed(0),input:(v)=>{span=Math.round(v);x0=Math.min(x0,n-span);y0=Math.min(y0,n-span);xs.set(x0);ys.set(y0);render();}});
const xs=L.slider($('ctl'),{label:'b from',min:0,max:n-20,step:1,value:0,fmt:(v)=>v.toFixed(0),input:(v)=>{x0=Math.round(Math.min(v,n-span));render();}});
const ys=L.slider($('ctl'),{label:'a from',min:0,max:n-20,step:1,value:0,fmt:(v)=>v.toFixed(0),input:(v)=>{y0=Math.round(Math.min(v,n-span));render();}});
const pal={};
function render(){const cv=$('c1'),F=L.frame({cv,xmin:x0,xmax:x0+span,ymin:y0,ymax:y0+span,aspect:1,xlabel:'composite index b',ylabel:'composite index a',title:'popcount of e_a·e_b in T₃₂/GF(2), '+span+'×'+span+' cells'});
  const off=document.createElement('canvas');off.width=span;off.height=span;const og=off.getContext('2d'),im=og.createImageData(span,span),back=L.css('--line'),zc=L.css('--c2'),cols=[L.css('--c2'),L.css('--c1'),L.css('--c3'),L.css('--c4'),L.css('--c5')],rgb=(c)=>{const t=document.createElement('canvas').getContext('2d');t.fillStyle=c;t.fillRect(0,0,1,1);return t.getImageData(0,0,1,1).data;},B=rgb(back),Z=rgb(zc),K=Object.keys(hist).map(Number).sort((p,q)=>p-q).map((v,i)=>rgb(cols[i%5]));
  const kidx={};Object.keys(hist).map(Number).sort((p,q)=>p-q).forEach((v,i)=>kidx[v]=i);
  for(let r=0;r<span;r++)for(let c=0;c<span;c++){const a=y0+span-1-r,b=x0+c,pc=map[a*n+b],k=((r*span)+c)*4,col=mode==='zeros'?(pc===0?Z:B):K[kidx[pc]];im.data[k]=col[0];im.data[k+1]=col[1];im.data[k+2]=col[2];im.data[k+3]=255;}
  og.putImageData(im,0,0);F.g.imageSmoothingEnabled=false;F.g.drawImage(off,F.m.l,F.m.t,F.W-F.m.l-F.m.r,F.H-F.m.t-F.m.b);F.g.strokeStyle=L.css('--fg');F.g.strokeRect(F.m.l,F.m.t,F.W-F.m.l-F.m.r,F.H-F.m.t-F.m.b);}
render();L.reg($('c1'),render);
const cell=(x,y)=>{const b=Math.floor(x),a=Math.floor(y);return (a>=0&&a<n&&b>=0&&b<n)?[a,b]:null;};
L.hover($('c1'),(x,y)=>{const c=cell(x,y);if(!c)return null;const [a,b]=c,p=X.compProduct(tab,C[a],C[b]);return '('+name(a)+')·('+name(b)+')<br>popcount '+map[a*n+b]+(map[a*n+b]===0?' = exact zero':'')+'<br>product '+('0x'+p.toString(16).padStart(8,'0'));});
L.press($('c1'),(x,y,X_,Y,k)=>{if(k!=='down')return;const c=cell(x,y);if(!c)return;const [a,b]=c,p=X.compProduct(tab,C[a],C[b]),q=X.compProduct(tab,C[b],C[a]),bits=[];for(let i=0;i<32;i++)if((p>>>i)&1)bits.push('e'+i);
  $('n2').textContent='('+name(a)+')·('+name(b)+') = '+(bits.length?bits.join(' + '):'0')+'   [popcount '+bits.length+'];  in the other order: popcount '+X.popcount(q)+(a===b?';  a = b: a composite squared':'')+'.';});
$('n1').textContent=zeros+' exact zero products of '+(n*n)+' ('+(100*zeros/(n*n)).toFixed(2)+'%): '+diag+' on the diagonal (each composite squares to zero) + '+(zeros-diag)+' between different composites. Popcounts present: '+Object.entries(hist).map(([k,v])=>k+' ×'+v).join(', ')+'. The TuringStack legend\\'s 7,440 is the off-diagonal count.';
let bad=0;for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(map[a*n+b]!==D.chladni_496.popcount[a][b])bad++;
L.check('all 246,016 cells against the Python engine (cells that differ)',bad,0);"""
    , [("../TuringStack/udeo_crypto/sha1_chladni_stability.py", "the original figure"), ("../TuringStack/udeo_crypto/hypercomplex_laplacian.py", "t32_mul, trace_laplacian")]))

ABOUT["chladni_scales"] = ("Pick a Cayley–Dickson dimension. The chart is the distribution of nullity of L_w (the number of zero-divisor partners of w) over the sampled elements, computed here in JavaScript; the button draws a random element and gives its own numbers. 'compute all four' fills the scale curves.",
    "How zero-divisor access changes with scale: the mean nullity per dimension and the fraction of nilpotent elements at dimensions 4, 8, 16 and 32.",
    "Dimensions 4 and 8 use every element; 16 and 32 use samples (shown), so those means are estimates. The engine's dimension-16 number uses only the first 300 elements, which is a biased sample; the page shows both.")
P.append(page("chladni_scales", "D2", "The Laplacian across Cayley–Dickson scales",
    "Null-space dimension of L_w and the nilpotent fraction at each CD scale (4, 8, 16, 32), with the n-ball volume V(n). The page recomputes them in JavaScript.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "D2") + fig("c2", "D2b") + '<p class="note" id="n1"></p><p class="note" id="n2"></p>',
    """const S=D.chladni_scales,rnd=X.rng(32);let dim=8;const res={};
const randEl=(d)=>d===32?((Math.floor(rnd()*4294967296))>>>0)||1:(1+Math.floor(rnd()*((2**d)-1)));
function sample(d){if(d<=8)return Array.from({length:2**d-1},(_,i)=>i+1);const m=d===16?2300:400,out=[];if(d===16)for(let i=1;i<=300;i++)out.push(i);while(out.length<m)out.push(randEl(d));return out;}
function stats(d){if(res[d])return res[d];const el=sample(d),nl=el.map(w=>X.rankNullity(X.leftRows(w,d))[1]),mean=nl.reduce((a,b)=>a+b,0)/nl.length,nil=el.filter(w=>X.nilpotent(w,d)).length/el.length;
  const h=Array(d+1).fill(0);nl.forEach(v=>h[v]++);const first=d===16?nl.slice(0,300).reduce((a,b)=>a+b,0)/300:null;return res[d]={n:el.length,mean,nil,h,first};}
L.choice($('ctl'),{label:'dimension',options:[[4,'4'],[8,'8'],[16,'16'],[32,'32']],value:8,change:(v)=>{dim=v;upd();}});
L.button($('ctl'),'a random element',()=>{const w=randEl(dim),r=X.rankNullity(X.leftRows(w,dim));$('n2').textContent='w = 0x'+w.toString(16)+' (dimension '+dim+'):  nullity of L_w = '+r[1]+', rank '+r[0]+', nilpotent: '+X.nilpotent(w,dim)+', popcount '+X.popcount(w)+'.';});
L.button($('ctl'),'compute all four',()=>{[4,8,16,32].forEach(stats);upd();});
function upd(){const s=stats(dim),e=S.find(r=>r.dim===dim);
  L.bars($('c1'),s.h.map((v,i)=>({label:''+i,v:v/s.n})),{xlabel:'nullity of L_w',ylabel:'fraction of elements',title:'distribution of nullity, dimension '+dim+' ('+s.n+' elements'+(dim>8?', a sample':', all')+')',aspect:0.35});
  const ds=[4,8,16,32].filter(d=>res[d]);
  L.lines($('c2'),[{name:'mean nullity / dim (this page)',x:ds,y:ds.map(d=>res[d].mean/d)},{name:'nilpotent fraction (this page)',x:ds,y:ds.map(d=>res[d].nil),dash:[5,4]},{name:'mean nullity / dim (engine)',x:S.map(r=>r.dim),y:S.map(r=>r.mean_nullity/r.dim),colour:'--c3'}],{xlabel:'CD dimension',ylabel:'fraction',title:'zero-divisor access with scale (press "compute all four" to fill)',aspect:0.3,xmin:4,xmax:32});
  $('n1').textContent='dimension '+dim+': mean nullity '+s.mean.toFixed(3)+' (this page, '+s.n+' elements), nilpotent fraction '+s.nil.toFixed(3)+';  engine: mean nullity '+e.mean_nullity.toFixed(3)+', nilpotent fraction '+e.nilpotent_fraction.toFixed(3)+', V(n) = '+e.V_n.toExponential(3)+(dim===16?';  the engine\\'s dimension-16 mean uses only the first 300 elements ('+s.first.toFixed(3)+' on those, '+s.mean.toFixed(3)+' on the larger sample).':'.');}
upd();
[4,8].forEach(d=>{const s=stats(d),e=S.find(r=>r.dim===d);L.check('dimension '+d+': mean nullity over every element',Math.abs(s.mean-e.mean_nullity),1e-12);});
L.check('dimension 16: mean nullity over the first 300 elements (what the engine used)',Math.abs(stats(16).first-S.find(r=>r.dim===16).mean_nullity),1e-12);""",
    [("../TuringStack/udeo_crypto/hypercomplex_laplacian.py", "spectral_profile, multiscale_spectrum")]))

ABOUT["trace_laplacian_sha1"] = ("Click bits to build any 32-bit word, type a hex value, or load one of the nine SHA-1 constants. The second row of squares is Δ(w) = w·0xFFFFFFFF; the number of set bits in it is the spectral distance. The bars underneath show the distance after flipping each single bit of w.",
    "Δ(w) is zero exactly when w is nilpotent: the zero-divisor locus is the exact nodal set of the trace Laplacian. The five SHA-1 IV constants sit at distance 0, the four round constants at 32.",
    "A word at distance 0 is a statement about T₃₂/GF(2); what it implies for SHA-1's security is the white paper's argument and has its own record (ACA-026).")
P.append(page("trace_laplacian_sha1", "D3", "Trace-Laplacian of the SHA-1 constants",
    "Δ(w) = w·0xFFFFFFFF is zero exactly when w is nilpotent. The five IV constants have spectral distance 0; the four round constants have distance 32. Build your own word below.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "D3") + fig("c2", "D3b") + '<p class="note" id="n1"></p>',
    """let w=D.sha1[0].w>>>0;const hex=L.h('input',{type:'text',size:'10',value:'0x'+w.toString(16).toUpperCase().padStart(8,'0')});
$('ctl').appendChild(L.h('label',{class:'ctl'},[L.h('span',{text:'hex '}),hex]));
D.sha1.forEach(r=>L.button($('ctl'),r.name,()=>{w=r.w>>>0;sync();}));L.button($('ctl'),'random',()=>{w=Math.floor(Math.random()*4294967296)>>>0;sync();});L.button($('ctl'),'clear',()=>{w=0;sync();});
hex.addEventListener('change',()=>{const v=parseInt(hex.value,16);if(isFinite(v)){w=v>>>0;sync();}});
function sync(){hex.value='0x'+w.toString(16).toUpperCase().padStart(8,'0');upd();}
L.draw($('c1'),0.2,()=>{});
function upd(){const t=X.traceLap(w,32);
  L.draw($('c1'),0.2,(g,W,H)=>{const m=70,bw=(W-m-100)/32;$('c1')._F={m:{l:0,r:0,t:0,b:0},W,H,ix:(x)=>x,iy:(y)=>y};g.font='12px monospace';g.textAlign='left';g.fillStyle=L.css('--fg');g.fillText('w',10,H*0.32);g.fillText('Δ(w)',10,H*0.78);
    for(let k=0;k<32;k++){const bit=(w>>>(31-k))&1,lb=(t.lap>>>(31-k))&1;g.fillStyle=bit?L.css('--c1'):L.css('--line');g.fillRect(m+k*bw,H*0.12,bw-2,H*0.32);g.fillStyle=lb?L.css('--c2'):L.css('--line');g.fillRect(m+k*bw,H*0.58,bw-2,H*0.32);}
    g.fillStyle=L.css('--fg');g.fillText('distance '+t.dist,m+32*bw+10,H*0.78);g.fillText(t.nilpotent?'nilpotent':'not nilpotent',m+32*bw+10,H*0.32);});
  const fl=Array.from({length:32},(_,k)=>X.traceLap((w^(1<<(31-k)))>>>0,32).dist);
  L.bars($('c2'),fl.map((v,k)=>({label:''+(31-k),v})),{xlabel:'bit flipped',ylabel:'distance after the flip',title:'spectral distance after flipping each single bit of w',aspect:0.28});
  $('n1').textContent='w = 0x'+w.toString(16).toUpperCase().padStart(8,'0')+',  Δ(w) = 0x'+t.lap.toString(16).toUpperCase().padStart(8,'0')+',  spectral distance '+t.dist+',  on the nodal line: '+t.nodal+',  nilpotent: '+t.nilpotent+(t.nodal===t.nilpotent||w===0?'  (nodal = nilpotent, as the theorem says)':'  (THEOREM VIOLATED)');}
upd();
L.press($('c1'),(x,y,X_,Y,k)=>{if(k!=='down')return;const F=$('c1')._F,m=70,bw=(F.W-m-100)/32,i=Math.floor((X_-m)/bw);if(i>=0&&i<32&&Y<F.H*0.5){w=(w^(1<<(31-i)))>>>0;sync();}});
let agree=0,total=2000;for(let i=0;i<total;i++){const v=Math.floor(Math.random()*4294967296)>>>0,tt=X.traceLap(v,32);if(tt.nodal===tt.nilpotent||v===0)agree++;}
L.check('nodal ⇔ nilpotent on 2,000 random words (disagreements)',total-agree,0);
L.check('the nine SHA-1 spectral distances against the engine (mismatches)',D.sha1.filter(r=>X.traceLap(r.w>>>0,32).dist!==r.dist).length,0);""",
    [("../TuringStack/udeo_crypto/hypercomplex_laplacian.py", "trace_laplacian"), ("../TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md", "the white paper")], ["Stevens, M. et al. (2017). The first collision for full SHA-1. CRYPTO 2017, LNCS 10401, 570–596."]))

# ───────────────────────────── E. monad / oblique gear ─────────────────────────────
ABOUT["tilt_axis"] = ("Drag the bars of ψ: the left bar of each pair of bars is the real part, the right one the imaginary part, and the two members of a ⊕4 pair sit side by side. The two charts below recompute sigma_rb[k] = ψ[k]·conj ψ[k⊕4] at once. The ψ travels in the page address to the other R pages.",
    "The documented map: sixteen components in, sixteen out, and only eight independent values come out: the tilt (real part, driven) and the axis (imaginary part, conserved).",
    "Nothing about the facets, Navier–Stokes or the scalar balance; this is one formula. The starting ψ is the seed-20260831 vector of oblique_gear_test.py.")
P.append(page("tilt_axis", "R1", "The documented map: sigma_rb[k] = ψ[k]·conj ψ[k⊕4], tilt and axis",
    "The sedenion input ψ (16 components, real or complex) goes in; the sedenion sigma_rb (16 components) comes out. sigma_rb[k⊕4] = conj sigma_rb[k] exactly, so the real part (sigma_rb_tilt, ⊕4-even, the driven part) and the imaginary part (sigma_rb_axis, ⊕4-odd, the conserved anchor) are two 8-vectors. Sixteen components carry eight values.",
    fig("c0", "R1 ψ") + fig("c1", "R1") + fig("c2", "R1b") + '<p class="note" id="n1"></p><p><button id="rs">reset to the seed ψ</button> <button id="rn">random ψ</button></p>' + '<p class="note">Carry this ψ to: <span id="pl"></span></p>',
    """const seed=D.doc.psi, rnd=X.rng(20261217), psi=L.psi.get(seed), f4=(v)=>v.toFixed(4);
function upd(){
  const t=X.tiltAxis(psi), s=X.sigSelf(psi), sr=t.s;
  L.bars($('c1'),t.tilt.map((v,i)=>({label:'k='+X.REP[i],v})),{xlabel:'pair (k, k⊕4)',ylabel:'Re',title:'sigma_rb_tilt = Re sigma_rb[k] (⊕4-even, driven)'});
  L.bars($('c2'),t.axis.map((v,i)=>({label:'k='+X.REP[i],v})),{xlabel:'pair (k, k⊕4)',ylabel:'Im',title:'sigma_rb_axis = Im sigma_rb[k] (⊕4-odd, conserved)'});
  let resid=0; for(let k=0;k<16;k++){const a=sr[k],b=sr[k^4];resid=Math.max(resid,Math.hypot(a[0]-b[0],a[1]+b[1]));}
  $('n1').textContent='pairing residual max|sigma_rb[k⊕4] − conj sigma_rb[k]| = '+resid.toExponential(2)+';  Σ tilt = '+f4(t.tilt.reduce((a,b)=>a+b,0))+';  sigma_self = '+f4(s[0])+' (p_red '+f4(s[1])+', p_blue '+f4(s[2])+')';
  L.psi.put(psi);
}
const ed=L.psiEditor($('c0'),psi,upd); upd();
const setPsi=(q)=>{q.forEach((z,k)=>{psi[k][0]=z[0];psi[k][1]=z[1];});ed();upd();};
$('rs').onclick=()=>setPsi(seed);
$('rn').onclick=()=>setPsi(Array.from({length:16},()=>[X.gauss(rnd),X.gauss(rnd)]));
L.psi.links($('pl'),[['canvas2d_tilt_axis.html','R1 tilt and axis'],['canvas2d_split_1_7.html','R2 the 1 + 7 split'],['canvas2d_gear_rotation.html','R4 gear rotation'],['canvas2d_balance_sweep.html','R6 balancing'],['canvas2d_saddle_flow.html','R9 gear flow']]);
let m=0;D.doc.parity.forEach((q)=>{const t=X.tiltAxis(q.psi),s=X.sigSelf(q.psi);m=Math.max(m,X.maxAbsDiff(t.tilt,q.tilt),X.maxAbsDiff(t.axis,q.axis),Math.abs(s[0]-q.sigma_self));});
L.check('tilt, axis and sigma_self on 5 engine psi',m,1e-12);
L.check('seed psi: real parts of sigma_rb',X.maxAbsDiff(X.sigmaRb(seed).map(z=>z[0]),D.doc.sigma_rb_re),1e-12);"""))

# ───────────────────────────── F. repo-wide ─────────────────────────────
ABOUT["census"] = ("Click a column heading to sort the table and chart that column for the top repositories. The counts are pattern matches of the names Ĥ_RB / h_rb_hat, 0_RB, sigma_rb and J_red / J_blue per repository.",
    "Where the operator's names appear, by repository.",
    "It is a snapshot (date shown) of name mentions, not of use; the per-file rows it was built from are no longer on disk, so it cannot be regenerated, only kept.")
P.append(page("census", "F1", "Where Ĥ_RB appears: reference census by repository",
    "Pattern counts of Ĥ_RB / h_rb_hat, 0_RB, Σ_RB / sigma_rb names and J_red / J_blue across the repositories (docs/HRB_REFERENCE_CENSUS.md). Archives, worktrees and build output excluded.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "F1") + '<div class="fig"><span class="imgno">F1b</span><div id="t1"></div></div><p class="note" id="n1"></p>',
    """const C=D.census,names=Object.keys(C),cols=[['H','Ĥ_RB'],['Z','0_RB'],['S','sigma_rb names'],['J','J'],['files','files'],['code','code'],['doc','docs'],['notebook','notebooks']];let key='H',desc=true;
L.choice($('ctl'),{label:'chart',options:cols.map(c=>[c[0],c[1]]),value:'H',change:(v)=>{key=v;upd();}});
function upd(){const ks=names.slice().sort((a,b)=>desc?C[b][key]-C[a][key]:C[a][key]-C[b][key]);
  L.bars($('c1'),ks.slice(0,14).map(k=>({label:k.slice(0,9),v:C[k][key]})),{ylabel:cols.find(c=>c[0]===key)[1],title:'top repositories by '+cols.find(c=>c[0]===key)[1],aspect:0.42});
  const t=L.h('table',{},[L.h('thead',{},[L.h('tr',{},[L.h('th',{text:'repo'})].concat(cols.map(c=>{const th=L.h('th',{text:c[1]+(key===c[0]?(desc?' ▼':' ▲'):''),style:'cursor:pointer'});th.addEventListener('click',()=>{if(key===c[0])desc=!desc;else{key=c[0];desc=true;}upd();});return th;})))]),
    L.h('tbody',{},ks.map(k=>L.h('tr',{},[L.h('td',{text:k})].concat(cols.map(c=>L.h('td',{text:''+C[k][c[0]]}))))))]);
  $('t1').replaceChildren(t);}
upd();$('n1').textContent='Snapshot of '+D.census_snapshot_of+'; '+names.length+' repositories.';
L.check('per repository: files = code + notebooks + docs + html (mismatches)',names.filter(k=>C[k].files!==C[k].code+C[k].doc+C[k].notebook+C[k].html).length,0);""",
    [("docs/HRB_REFERENCE_CENSUS.md", "the per-file census")]))

ABOUT["dependency_flow"] = ("Hover a box to light its links; click it to open it on GitHub. Left: the ValaQuenta engines whose Python imports or mentions h_rb_hat. Right: the sibling repositories with Python files that mention it.",
    "The reach of h_rb_hat, computed by searching the source tree when the data was built (not typed by hand).",
    "A mention is not a use: the search is for the name in .py files. Notebooks and documents are not searched.")
P.append(page("dependency_flow", "F2", "Dependency flow of h_rb_hat",
    "h_rb_hat is imported or named by the engines on the left and appears in Python files of the repositories on the right. Both lists are computed by searching the source tree (experiments.py), not typed.",
    '<div class="fig"><span class="imgno">F2</span><svg id="sv" viewBox="0 0 900 460" style="width:100%"></svg></div><p class="note" id="n1"></p>',
    """const E=D.deps,fg=L.css('--fg'),c1=L.css('--c1'),c2=L.css('--c2'),line=L.css('--line'),up=E.h_rb_hat,dn=E.downstream_repos,rowU=Math.min(60,400/up.length),rowD=Math.min(60,400/dn.length);
let s='<rect x="360" y="190" width="180" height="50" rx="10" fill="none" stroke="'+c2+'" stroke-width="2.5"/><text x="450" y="221" text-anchor="middle" fill="'+fg+'" font-size="16">h_rb_hat</text>';
up.forEach((m,i)=>{const y=14+i*rowU;s+='<g class="dn" data-m="'+m+'" style="cursor:pointer"><path d="M240 '+(y+17)+' L360 215" stroke="'+line+'" stroke-width="1.5" fill="none"/><rect x="20" y="'+y+'" width="220" height="34" rx="8" fill="var(--card)" stroke="'+c1+'"/><text x="130" y="'+(y+22)+'" text-anchor="middle" fill="'+fg+'" font-size="14">'+m+'</text></g>';});
dn.forEach((m,i)=>{const y=14+i*rowD;s+='<g class="dn" data-m="'+m+'" style="cursor:pointer"><path d="M540 215 L660 '+(y+17)+'" stroke="'+line+'" stroke-width="1.5" fill="none"/><rect x="660" y="'+y+'" width="220" height="34" rx="8" fill="var(--card)" stroke="'+c1+'"/><text x="770" y="'+(y+22)+'" text-anchor="middle" fill="'+fg+'" font-size="14">'+m+'</text></g>';});
s+='<text x="130" y="450" text-anchor="middle" fill="'+fg+'" font-size="13">engines that name h_rb_hat</text><text x="770" y="450" text-anchor="middle" fill="'+fg+'" font-size="13">repositories with .py files naming it</text>';$('sv').innerHTML=s;
const gh='https://github.com/michaelrendier/';
document.querySelectorAll('g.dn').forEach(g=>{const m=g.dataset.m,isUp=up.includes(m);g.addEventListener('pointerenter',()=>{g.querySelector('rect').setAttribute('stroke-width','3.5');g.querySelector('path').setAttribute('stroke',c2);g.querySelector('path').setAttribute('stroke-width','3');});g.addEventListener('pointerleave',()=>{g.querySelector('rect').setAttribute('stroke-width','1');g.querySelector('path').setAttribute('stroke',line);g.querySelector('path').setAttribute('stroke-width','1.5');});g.addEventListener('click',()=>window.open(isUp?gh+'ValaQuenta/blob/main/wiki/'+m+'.md':gh+m,'_blank','noopener'));});
$('n1').textContent=up.length+' engines and '+dn.length+' repositories. '+E.computed_by;""", kind="svg"))

ABOUT["sigma_collisions"] = ("Type in the filter to narrow the table. Paste any text into the box and press check: every bare sigma is highlighted, meaning a σ or 'sigma' that is not one of the named tokens (sigma_riemann, sigma_rb, σ_ζ, σ_RB, ...).",
    "Every sigma in this project carries its own name; a search for a bare sigma pulls the wrong context.",
    "The check is a pattern match, not a parser: it flags σ followed by anything other than an underscore, ζ or a subscript digit, and 'sigma' followed by anything other than an underscore or a letter.")
P.append(page("sigma_collisions", "F3", "The sigma disambiguation matrix",
    "Every sigma carries its own name. Searching for a bare sigma pulls the wrong context; search for the token. Paste text below to find bare sigmas in it.",
    '<div class="ctls" id="ctl"></div><div class="fig"><span class="imgno">F3</span><div id="t1"></div></div><div class="fig"><span class="imgno">F3b</span><textarea id="ta" rows="6" style="width:100%;font:13px monospace;background:var(--bg);color:var(--fg);border:1px solid var(--line)"></textarea><p><button id="go" type="button">check</button></p><p id="out" class="note"></p></div>',
    """const rows=[['σ_ζ','sigma_riemann','Re s, the Dirichlet/Euler exponent; critical line ½','h_rb_hat, tier7_cosmos, berry_keating'],
['σ_RB (16-component input)','sigma_rb','real scalar sigma_riemann plus 15 imaginary components','h_rb_hat/sigma16.py'],
['σ_RB tilt / axis','sigma_rb_tilt, sigma_rb_axis','Re and Im of ψ[k]·conj ψ[k⊕4]','oblique_gear, VAPMIP monads'],
['σ_self','sigma_self','red/(red+blue), a derived scalar','VAPMIP'],
['σ_val','sigma_valuation','the σ-valuation and σ-faces','Ainulindale SIGMA_VALUATION_FULL'],
['σ-stratum','sigma_stratum','σ₀…σ₄ nested inclusion levels (σ₄ = string / ground state)','box_kite, Ainulindale wiki'],
['σ_exp','sigma_expansion','the σ-expansion engine','sigma_expansion'],['σ_cav','sigma_cavitation','the cavitation library','sigma_cavitation'],
['σ_std','sigma_std, stdev','standard deviation','bell_curve'],['σ_Pauli','sigma_pauli_x…','Pauli matrices (code names sigma_x/y/z: rename queued)','tier6_physics']];
const fl=L.h('input',{type:'search',placeholder:'filter the table'});$('ctl').appendChild(L.h('label',{class:'ctl'},[L.h('span',{text:'filter '}),fl]));
function tab(){const q=fl.value.toLowerCase();L.table($('t1'),['written','token','meaning','engines (seen)'],rows.filter(r=>!q||r.join(' ').toLowerCase().includes(q)));}
fl.addEventListener('input',tab);tab();
const BARE=/σ(?![_ζ₀-₉])|sigma(?![_A-Za-z])/g;
const lint=(t)=>{const out=[];let m;BARE.lastIndex=0;while((m=BARE.exec(t)))out.push(m.index);return out;};
function check(){const t=$('ta').value,hits=lint(t);let html='',last=0;hits.forEach(i=>{html+=t.slice(last,i).replace(/</g,'&lt;')+'<mark>'+t.slice(i,i+(t.startsWith('σ',i)?1:5))+'</mark>';last=i+(t.startsWith('σ',i)?1:5);});html+=t.slice(last).replace(/</g,'&lt;');$('out').innerHTML='<b>'+hits.length+' bare sigma'+(hits.length===1?'':'s')+'</b>: '+html;}
$('ta').value='The coupling sigma = 1 gives Yang–Mills, while sigma_riemann = ½ is the critical line. At σ=½ the balance is σ_self-dependent, and σ_RB is the input. A σ₀ level sits below.';$('go').onclick=check;check();
const cases=[['sigma_riemann',0],['sigma = 1',1],['σ_ζ',0],['σ=½',1],['sigma_rb tilt',0],['σ₀',0],['σ and sigma',2]];
L.check('the bare-sigma pattern on 7 cases (wrong counts)',cases.filter(([t,n])=>lint(t).length!==n).length,0);"""))

# ───────────────────────────── R. the documented sigma_rb map ─────────────────────────────
ABOUT["split_1_7"] = ("Pick tilt or axis. The first chart is the eight values with their mean (the kept scalar); the second is what is left once the mean is taken off: seven independent struts. Drag ψ in the top chart and both follow.",
    "Each 8-vector is its mean plus seven struts that sum to zero: the scalar sigma_self reads only the mean, so it cannot see the struts.",
    "It does not say the struts carry meaning; only that the scalar discards them.")
P.append(page("split_1_7", "R2", "The 1 + 7 split: one kept scalar, seven struts",
    "Each 8-vector is its mean (the kept scalar, the point-shadow sigma_self reads) plus seven struts (the residual). The seven are what the scalar discards and what a path recovers piece by piece.",
    '<div class="ctls" id="ctl"></div>' + fig("c0", "R2 ψ") + fig("c1", "R2") + fig("c2", "R2b") + '<p class="note" id="n1"></p>' + '<p class="note">Carry this ψ to: <span id="pl"></span></p>',
    """const seed=D.doc.psi, psi=L.psi.get(seed); let which='tilt';
const ch=L.choice($('ctl'),{label:'show',options:[['tilt','tilt (driven)'],['axis','axis (conserved)']],value:'tilt',change:(v)=>{which=v;upd();}});
function upd(){
  const t=X.tiltAxis(psi), v=which==='tilt'?t.tilt:t.axis, mean=v.reduce((a,b)=>a+b,0)/8, st=v.map(x=>x-mean);
  L.bars($('c1'),v.map((x,i)=>({label:'pair '+X.REP[i],v:x})),{ylabel:which,title:'sigma_rb_'+which+': eight values; dashed = their mean, the kept scalar ('+mean.toFixed(5)+')',after:(F)=>L.hline(F,mean,'mean','--c2')});
  L.bars($('c2'),st.map((x,i)=>({label:'strut '+i,v:x})),{ylabel:which+' − mean',title:'minus the mean: the eight sum to '+st.reduce((a,b)=>a+b,0).toExponential(1)+', so seven are independent'});
  $('n1').textContent='mean = '+mean.toFixed(5)+';  largest strut = '+Math.max(...st.map(Math.abs)).toFixed(5);
  L.psi.put(psi);
}
const ed=L.psiEditor($('c0'),psi,upd); upd(); L.psi.links($('pl'),[['canvas2d_tilt_axis.html','R1 tilt and axis'],['canvas2d_split_1_7.html','R2 the 1 + 7 split'],['canvas2d_gear_rotation.html','R4 gear rotation'],['canvas2d_balance_sweep.html','R6 balancing'],['canvas2d_saddle_flow.html','R9 gear flow']]);
const t0=X.tiltAxis(seed),S=D.doc.split_1_7,m1=t0.tilt.reduce((a,b)=>a+b,0)/8,m2=t0.axis.reduce((a,b)=>a+b,0)/8;
L.check('seed psi: tilt and axis means',Math.max(Math.abs(m1-S.tilt_mean),Math.abs(m2-S.axis_mean)),1e-12);
L.check('seed psi: the 7 struts',Math.max(X.maxAbsDiff(t0.tilt.map(x=>x-m1),S.tilt_struts),X.maxAbsDiff(t0.axis.map(x=>x-m2),S.axis_struts)),1e-12);"""))

ABOUT["pair_planes"] = ("Each chord joins the two members of a ⊕4 pair. Slide a pair's angle φ: the pair is (cos φ, sin φ). φ = 0 is a lone component, +45° in phase, −45° in antiphase. The chord thickens and changes colour with its tilt (red positive, blue negative).",
    "A lone component is invisible to sigma_rb and sits at sigma_self = ½; an in-phase pair gives 1, an antiphase pair 0; sigma_rb has support only on that pair.",
    "It is not a picture of the sedenion; only of how the eight pair-planes add into sigma_self when each pair holds unit energy.")
P.append(page("pair_planes", "R3", "Cycling through the sedenion: single components and ⊕4 pairs",
    "A lone component ψ = e_k has no partner, so sigma_rb = 0 and sigma_self = ½: every basis element sits at the critical-line value. Two members of a ⊕4 pair, in phase, give sigma_self = 1; in antiphase, sigma_self = 0; sigma_rb has support on exactly that pair.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "R3") + fig("c2", "R3b") + '<p class="note" id="n1"></p>',
    """const phis=Array(8).fill(0), blank=()=>Array.from({length:16},()=>[0,0]), deg=Math.PI/180;
const build=()=>{const p=blank();X.REP.forEach((j,i)=>{p[j]=[Math.cos(phis[i]),0];p[j^4]=[Math.sin(phis[i]),0];});return p;};
const sl=X.REP.map((j,i)=>L.slider($('ctl'),{label:'e'+j+'↔e'+(j^4)+' φ°',min:-90,max:90,step:1,value:0,fmt:(v)=>v.toFixed(0),input:(v)=>{phis[i]=v*deg;upd();}}));
const setAll=(a)=>{sl.forEach((s,i)=>{s.set(a);phis[i]=a*deg;});upd();};
L.button($('ctl'),'all lone (0°)',()=>setAll(0));L.button($('ctl'),'all in phase (+45°)',()=>setAll(45));L.button($('ctl'),'all antiphase (−45°)',()=>setAll(-45));
const single=(phi)=>{const p=blank();p[0]=[Math.cos(phi),0];p[4]=[Math.sin(phi),0];return X.sigSelf(p)[0];};
function upd(){
  const psi=build(), s=X.sigSelf(psi), tl=X.tiltAxis(psi).tilt;
  L.draw($('c1'),0.55,(g,W,H)=>{const cx=W/2,cy=H/2,R=Math.min(W,H)*0.40,pos=(k)=>[cx+R*Math.cos(2*Math.PI*k/16-Math.PI/2),cy+R*Math.sin(2*Math.PI*k/16-Math.PI/2)];
    X.REP.forEach((j,i)=>{const a=pos(j),b=pos(j^4),t=tl[i];g.strokeStyle=L.css(Math.abs(t)<0.02?'--mut':t>0?'--c2':'--c1');g.lineWidth=2+10*Math.abs(t)/0.5;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});
    g.lineWidth=1;for(let k=0;k<16;k++){const p=pos(k);g.fillStyle=L.css('--card');g.strokeStyle=L.css('--fg');g.beginPath();g.arc(p[0],p[1],15,0,7);g.fill();g.stroke();g.fillStyle=L.css('--fg');g.font='12px system-ui';g.textAlign='center';g.fillText('e'+k,p[0],p[1]+4);}
    g.font='15px system-ui';g.fillText('sigma_self = '+s[0].toFixed(4),cx,cy-4);g.font='12px system-ui';g.fillStyle=L.css('--mut');g.fillText('p_red '+s[1].toFixed(3)+'   p_blue '+s[2].toFixed(3),cx,cy+16);});
  const xs=[...Array(181)].map((_,i)=>-90+i);
  L.lines($('c2'),[{name:'one pair alone, unit energy',x:xs,y:xs.map(d=>single(d*deg))}],{xlabel:'φ (degrees)',ylabel:'sigma_self',title:'sigma_self of one pair against its angle; dots = the eight pairs now',ymin:0,ymax:1,aspect:0.35,
    after:(F)=>{phis.forEach((p)=>{F.g.fillStyle=L.css('--c2');F.g.beginPath();F.g.arc(F.px(p/deg),F.py(single(p)),4,0,7);F.g.fill();});L.hline(F,0.5,'½','--mut');}});
  $('n1').textContent='eight pairs at unit energy: sigma_self = ½ + Σ tilt / (p_red + p_blue) = '+s[0].toFixed(5)+';  tilts '+tl.map(t=>t.toFixed(3)).join(', ');
}
upd();
let m=0;D.doc.pairs.forEach((r)=>{const [a,b]=r.pair.split('↔').map(Number),sg=r.phase==='in-phase'?1:-1,p=blank();p[a]=[Math.SQRT1_2,0];p[b]=[sg*Math.SQRT1_2,0];m=Math.max(m,Math.abs(X.tiltAxis(p).tilt[X.REP.indexOf(a)]-r.tilt_j),Math.abs(X.sigSelf(p)[0]-r.sigma_self));});
L.check('the 16 engine pair cases (tilt, sigma_self)',m,1e-12);
m=0;D.doc.single.forEach((r)=>{const p=blank();p[r.k]=[1,0];m=Math.max(m,Math.abs(X.sigSelf(p)[0]-r.sigma_self),Math.abs(Math.max(...X.sigmaRb(p).map(z=>Math.hypot(z[0],z[1])))-r.max_sigma_rb));});
L.check('the 16 engine single-component cases',m,1e-12);"""))

ABOUT["gear_rotation"] = ("Choose a pair and turn θ (or press play). The diagram shows the pair plane: the real parts as one arrow, the imaginary parts as another, with a ring of teeth that turns with θ. The curves show the pair's tilt and axis; the dashed line is the law, and the dot follows θ.",
    "Rotating one ⊕4 plane leaves that pair's axis unchanged and drives its tilt by cos2θ·tilt + ½ sin2θ·(|ψ_j|² − |ψ_{j⊕4}|²).",
    "It shows one pair; the other seven are untouched here.")
P.append(page("gear_rotation", "R4", "Gear rotation: the axis is invariant, the tilt is driven",
    "Rotate one ⊕4 plane by θ. The axis of that pair does not change (it is what the gear turns around); the tilt follows cos2θ·tilt + ½ sin2θ·(|ψ_j|² − |ψ_{j⊕4}|²).",
    '<div class="ctls" id="ctl"></div>' + fig("c0", "R4 ψ") + fig("c1", "R4") + fig("c2", "R4b") + '<p class="note" id="n1">Solid: tilt computed from the rotated ψ. Dashed: the law.</p>' + '<p class="note">Carry this ψ to: <span id="pl"></span></p>',
    """const seed=D.doc.psi, psi=L.psi.get(seed); let jIdx=2, theta=0, timer=null;
const pairC=L.choice($('ctl'),{label:'pair',options:X.REP.map((j,i)=>[i,'e'+j+'↔e'+(j^4)]),value:2,change:(v)=>{jIdx=v;upd();}});
const sl=L.slider($('ctl'),{label:'θ',min:0,max:6.2832,step:0.01,value:0,fmt:(v)=>v.toFixed(3)+' rad',input:(v)=>{theta=v;upd();}});
const pb=L.button($('ctl'),'play',()=>{if(timer){clearInterval(timer);timer=null;pb.textContent='play';}else{pb.textContent='pause';timer=setInterval(()=>{theta=(theta+0.03)%6.2832;sl.set(theta);upd();},30);}});
function upd(){
  const j=X.REP[jIdx], r=X.rotPair(psi,j,theta), t0=X.tiltAxis(psi), t=X.tiltAxis(r);
  const d2=psi[j][0]**2+psi[j][1]**2-psi[j^4][0]**2-psi[j^4][1]**2, law=(th)=>Math.cos(2*th)*t0.tilt[jIdx]+0.5*Math.sin(2*th)*d2, th=[...Array(181)].map((_,i)=>i*6.2832/180);
  L.draw($('c1'),0.5,(g,W,H)=>{const cx=W/2,cy=H/2,R=Math.min(W,H)*0.40,sc=R/2.5;g.strokeStyle=L.css('--line');g.beginPath();g.moveTo(cx-R,cy);g.lineTo(cx+R,cy);g.moveTo(cx,cy-R);g.lineTo(cx,cy+R);g.stroke();
    g.strokeStyle=L.css('--mut');g.lineWidth=7;g.setLineDash([6,8]);g.lineDashOffset=-theta*R*0.8;g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();g.setLineDash([]);g.lineWidth=1;
    const arrow=(x,y,c)=>{g.strokeStyle=L.css(c);g.lineWidth=3;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+x*sc,cy-y*sc);g.stroke();g.fillStyle=L.css(c);g.beginPath();g.arc(cx+x*sc,cy-y*sc,5,0,7);g.fill();g.lineWidth=1;};
    arrow(r[j][0],r[j^4][0],'--c1');arrow(r[j][1],r[j^4][1],'--c2');g.fillStyle=L.css('--fg');g.font='12px system-ui';g.textAlign='left';
    g.fillText('horizontal: e'+j+'   vertical: e'+(j^4)+'   blue = real parts, orange = imaginary parts',12,H-10);g.fillText('θ = '+theta.toFixed(3)+' rad',12,18);});
  L.lines($('c2'),[{name:'tilt (computed from the rotated ψ)',x:th,y:th.map(a=>X.tiltAxis(X.rotPair(psi,j,a)).tilt[jIdx])},{name:'cos2θ·tilt + ½ sin2θ·Δ|ψ|²',x:th,y:th.map(law),dash:[5,4]},{name:'axis (computed)',x:th,y:th.map(a=>X.tiltAxis(X.rotPair(psi,j,a)).axis[jIdx])}],
    {xlabel:'θ',ylabel:'pair '+jIdx,title:'pair e'+j+'↔e'+(j^4)+' turned through 2π',aspect:0.4,after:(F)=>{L.vline(F,theta,'θ','--fg');}});
  $('n1').textContent='tilt '+t.tilt[jIdx].toFixed(5)+' (law '+law(theta).toFixed(5)+'),  axis '+t.axis[jIdx].toFixed(5)+' (before turning: '+t0.axis[jIdx].toFixed(5)+');  difference tilt − law = '+(t.tilt[jIdx]-law(theta)).toExponential(1);
  L.psi.put(psi);
}
const ed=L.psiEditor($('c0'),psi,upd); upd(); L.psi.links($('pl'),[['canvas2d_tilt_axis.html','R1 tilt and axis'],['canvas2d_split_1_7.html','R2 the 1 + 7 split'],['canvas2d_gear_rotation.html','R4 gear rotation'],['canvas2d_balance_sweep.html','R6 balancing'],['canvas2d_saddle_flow.html','R9 gear flow']]);
const G=D.doc.gear,ts=seed,j2=X.REP[2];
L.check('engine gear curve: tilt of pair 2 over 121 angles',X.maxAbsDiff(G.theta.map(a=>X.tiltAxis(X.rotPair(ts,j2,a)).tilt[2]),G.tilt_j),1e-12);
L.check('engine gear curve: axis of pair 2 (invariant)',X.maxAbsDiff(G.theta.map(a=>X.tiltAxis(X.rotPair(ts,j2,a)).axis[2]),G.axis_j),1e-12);"""))

ABOUT["sigma_self_law"] = ("Each dot is one random ψ: horizontal = the closed form ½ + Σ tilt / (p_red + p_blue), vertical = sigma_self computed from the red and blue energies. The second chart is the residual on a log scale. Move the seed to draw new ψ. The 'perturb the law' slider changes the closed form by a fraction ε, so you can watch the check fail.",
    "sigma_self equals ½ + Σ tilt / (p_red + p_blue) for every ψ, to rounding.",
    "It does not show the law is deep: it is an algebraic identity of the definitions. The perturbation slider is there so that the check can say no.")
P.append(page("sigma_self_law", "R5", "sigma_self = ½ + Σ tilt / (p_red + p_blue)",
    "300 random complex ψ: sigma_self computed from the red and blue energies against the closed form. sigma_self = ½ exactly when the tilts sum to zero.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "R5") + fig("c2", "R5b") + '<p class="note" id="n1"></p>',
    """let seedv=1000, eps=0, pts=[];
const gen=()=>{const r=X.rng(seedv);pts=[];for(let n=0;n<300;n++){const q=Array.from({length:16},()=>[X.gauss(r),X.gauss(r)]),t=X.tiltAxis(q).tilt.reduce((a,b)=>a+b,0),s=X.sigSelf(q);pts.push({ts:t/(s[1]+s[2]),val:s[0]});}};
L.slider($('ctl'),{label:'seed',min:0,max:9999,step:1,value:1000,fmt:(v)=>v.toFixed(0),input:(v)=>{seedv=v;gen();upd();}});
L.slider($('ctl'),{label:'perturb the law by ε',min:0,max:0.05,step:0.001,value:0,fmt:(v)=>v.toFixed(3),input:(v)=>{eps=v;upd();}});
function upd(){
  const law=pts.map(p=>0.5+(1+eps)*p.ts), res=pts.map((p,i)=>Math.max(Math.abs(p.val-law[i]),1e-17)), mx=Math.max(...res);
  L.scatter($('c1'),[{name:'engine data (seeds 1000…1299, Python)',x:D.doc.sigma_self_law.map(r=>r[0]),y:D.doc.sigma_self_law.map(r=>r[1]),colour:'--mut',r:1.6},{name:'this page (JavaScript)',x:law,y:pts.map(p=>p.val),colour:'--c2',r:2.4}],{xlabel:'½ + (1+ε)·Σ tilt / (p_red + p_blue)',ylabel:'sigma_self computed',title:'300 random psi against the closed form',aspect:0.5,xmin:0,xmax:1,ymin:0,ymax:1,
    after:(F)=>{F.g.strokeStyle=L.css('--fg');F.g.setLineDash([5,4]);F.g.beginPath();F.g.moveTo(F.px(0),F.py(0));F.g.lineTo(F.px(1),F.py(1));F.g.stroke();F.g.setLineDash([]);}});
  L.scatter($('c2'),[{name:'|computed − law|',x:res.map((_,i)=>i),y:res,colour:'--c1'}],{logy:true,xlabel:'ψ number',ylabel:'residual',title:'residual (floored at 1e-17)',aspect:0.3,xmin:0,xmax:299,ymin:1e-18,ymax:1,legend:false});
  $('n1').textContent='largest residual '+mx.toExponential(2)+(mx<1e-12?' : the law holds to rounding.':' : THE LAW DOES NOT HOLD for the perturbed closed form (ε = '+eps.toFixed(3)+').');
}
gen();upd();
let m=0;D.doc.parity.forEach((q)=>{const t=X.tiltAxis(q.psi).tilt.reduce((a,b)=>a+b,0),s=X.sigSelf(q.psi);m=Math.max(m,Math.abs(s[0]-(0.5+t/(s[1]+s[2]))));});
L.check('law on 5 engine psi',m,1e-12);
L.check('the engine\\'s own 300 points against the diagonal',Math.max(...D.doc.sigma_self_law.map(r=>Math.abs(r[0]-r[1]))),1e-12);"""))

ABOUT["balance_sweep"] = ("Slide λ from 0 (as drawn) to 1 (every pair turned to its zero-tilt angle). The bars are the eight tilts of the partly balanced ψ; the curves show Σ tilt, |axis| and sigma_self over the whole sweep with a marker at λ.",
    "Σ tilt falls to 0 and sigma_self reaches ½ while the axis norm stays constant to 10⁻⁹.",
    "It does not show that balancing is a physical process; it is the rotation the engine defines.")
P.append(page("balance_sweep", "R6", "Balancing the gear: Σ tilt goes to 0 while the axis stays",
    "Rotate every pair a fraction λ of the way to its zero-tilt angle. Σ tilt falls to 0 and sigma_self reaches ½; |axis| is constant to 10⁻⁹ (test T6).",
    '<div class="ctls" id="ctl"></div>' + fig("c0", "R6 ψ") + fig("c1", "R6") + fig("c2", "R6b") + '<p class="note" id="n1"></p>' + '<p class="note">Carry this ψ to: <span id="pl"></span></p>',
    """const psi=L.psi.get(D.doc.psi7); let lam=0;
L.slider($('ctl'),{label:'λ',min:0,max:1,step:0.01,value:0,fmt:(v)=>v.toFixed(2),input:(v)=>{lam=v;upd();}});
function upd(){
  const lams=[...Array(101)].map((_,i)=>i/100), row=(l)=>{const p=X.balanced(psi,l),t=X.tiltAxis(p);return [t.tilt.reduce((a,b)=>a+b,0),Math.hypot(...t.axis),X.sigSelf(p)[0]];}, all=lams.map(row), cur=X.balanced(psi,lam), tc=X.tiltAxis(cur);
  L.bars($('c1'),tc.tilt.map((v,i)=>({label:'pair '+X.REP[i],v})),{ylabel:'tilt',title:'the eight tilts at λ = '+lam.toFixed(2)});
  L.lines($('c2'),[{name:'Σ tilt',x:lams,y:all.map(r=>r[0])},{name:'|axis|',x:lams,y:all.map(r=>r[1])},{name:'sigma_self',x:lams,y:all.map(r=>r[2])}],{xlabel:'λ (fraction of the way to balance)',ylabel:'value',title:'the sweep',aspect:0.4,after:(F)=>L.vline(F,lam,'λ','--fg')});
  const r=row(lam);$('n1').textContent='Σ tilt = '+r[0].toFixed(6)+';  |axis| = '+r[1].toFixed(9)+' (at λ = 0: '+all[0][1].toFixed(9)+');  sigma_self = '+r[2].toFixed(6);
  L.psi.put(psi);
}
const ed=L.psiEditor($('c0'),psi,upd); upd(); L.psi.links($('pl'),[['canvas2d_tilt_axis.html','R1 tilt and axis'],['canvas2d_split_1_7.html','R2 the 1 + 7 split'],['canvas2d_gear_rotation.html','R4 gear rotation'],['canvas2d_balance_sweep.html','R6 balancing'],['canvas2d_saddle_flow.html','R9 gear flow']]);
const S=D.doc.balance_sweep,b7=D.doc.psi7;
L.check('engine sweep (seed 7): Σ tilt',X.maxAbsDiff(S.map(r=>X.tiltAxis(X.balanced(b7,r[0])).tilt.reduce((a,b)=>a+b,0)),S.map(r=>r[1])),1e-12);
L.check('engine sweep (seed 7): |axis| and sigma_self',Math.max(X.maxAbsDiff(S.map(r=>Math.hypot(...X.tiltAxis(X.balanced(b7,r[0])).axis)),S.map(r=>r[2])),X.maxAbsDiff(S.map(r=>X.sigSelf(X.balanced(b7,r[0]))[0]),S.map(r=>r[3]))),1e-12);"""))

ABOUT["strut_blind_delta"] = ("Set the onset residual Δ (the mean tilt), the pair energy E and the spread of the struts, then draw struts. Every draw has mean Δ but a different distribution; the dots show how far sigma_self lands from ½ + Δ/E (log scale).",
    "sigma_self is strut-blind: it equals ½ + Δ/E whatever the distribution of the tilt across the eight struts, to rounding, as long as every |tilt| ≤ E/2.",
    "It does not say Δ is special: the same holds for any mean. When some |tilt| exceeds E/2 the embedding saturates and the law fails; the page shows that too.")
P.append(page("strut_blind_delta", "R7", "Feeding the onset residual into the tilt: sigma_self = ½ + Δ/E",
    "Wiki 123: type Δ = A_π − d*·ln10 = 0.000707357533 into sigma_rb_tilt as the mean across the 8 struts, with each pair energy E fixed. sigma_self is strut-blind: ½ + Δ/E whatever the distribution of the tilt across the struts. The result lies on the sigma_riemann = ½ facet, not at string theory; the string / M-theory route is the sigma-stratum argument (wiki 25 §VII), a separate object.",
    '<div class="ctls" id="ctl"></div>' + fig("c1", "R7") + fig("c2", "R7b") + '<p class="note" id="n1"></p>',
    """const rnd=X.rng(11), hist=[]; let tt=null;
const dl=L.slider($('ctl'),{label:'Δ (mean tilt)',min:-6,max:-0.7,step:0.01,value:D.doc.delta,log:true,fmt:(v)=>v.toExponential(3),input:()=>{redraw();}});
const en=L.slider($('ctl'),{label:'E',min:-0.3,max:1,step:0.01,value:1,log:true,fmt:(v)=>v.toFixed(3),input:()=>{redraw();}});
const sp=L.slider($('ctl'),{label:'spread of struts',min:0,max:0.5,step:0.01,value:0.3,fmt:(v)=>v.toFixed(2)});
function draw1(){const u=Array.from({length:8},()=>(rnd()*2-1)*sp.get()),m=u.reduce((a,b)=>a+b,0)/8;tt=u.map(x=>x-m);}
function result(){const E=en.get(),d=dl.get(),t=tt.map(x=>x+d),s=X.sigSelf(X.embedTilt(t,E))[0],pred=0.5+d/E;return {t,s,pred,sat:t.some(x=>Math.abs(x)>E/2)};}
function redraw(){const r=result(),E=en.get();
  L.bars($('c1'),r.t.map((v,i)=>({label:'strut '+i,v})),{ylabel:'tilt',title:'the eight tilts of this draw (|tilt| must stay below E/2 = '+(E/2).toFixed(3)+')',after:(F)=>{L.hline(F,E/2,'E/2','--c2');L.hline(F,-E/2,'','--c2');}});
  $('n1').textContent='sigma_self from the red and blue energies = '+r.s.toFixed(12)+';  ½ + Δ/E = '+r.pred.toFixed(12)+';  difference '+(r.s-r.pred).toExponential(2)+(r.sat?'   (saturated: some |tilt| > E/2, the law does not apply)':'');}
function addHist(){const r=result();hist.push(Math.max(Math.abs(r.s-r.pred),1e-17));if(hist.length>300)hist.shift();
  L.scatter($('c2'),[{name:'|difference|',x:hist.map((_,i)=>i),y:hist,colour:'--c1'}],{logy:true,xlabel:'draw',ylabel:'|σ_self − (½ + Δ/E)|',title:'every draw so far (floored at 1e-17)',aspect:0.3,xmin:0,xmax:Math.max(hist.length,10),ymin:1e-18,ymax:1,legend:false});}
L.button($('ctl'),'draw struts',()=>{draw1();redraw();addHist();});
L.button($('ctl'),'draw 100',()=>{for(let i=0;i<100;i++){draw1();addHist();}redraw();});
draw1();redraw();addHist();
const S=D.doc.strut_blind;
L.check('the 3 engine strut distributions (embedding)',Math.max(...S.trials.map(t=>Math.abs(X.sigSelf(X.embedTilt(t.tilt,1))[0]-t.sigma_self))),1e-12);
L.check('½ + Δ/E for the 4 engine energies',Math.max(...S.by_energy.map(r=>Math.abs(0.5+D.doc.delta/r[0]-r[1]))),1e-12);"""))

ABOUT["rectifier_law"] = ("Drag the eight bars to set the strut direction u (it is re-centred and normalised). The curve is sigma_self − ½ against the strut scale λ on log axes, for the embedding and for the closed form. Slide λ to move the cursor; the dashed vertical line is where the first sign flips.",
    "Below the first sign flip the struts are invisible and sigma_self = 1; above it the deviation falls as 1/λ (slope −1).",
    "It is the energy-unnormalised embedding only; the energy-normalised one is R7.")
P.append(page("rectifier_law", "R8", "The rectifier law",
    "For the energy-unnormalised embedding, sigma_self = ½ + 4Δ/Σ|Δ + λ·u_k|. Below the first sign flip the struts are invisible and sigma_self = 1; above it the deviation falls as 1/λ (slope −1).",
    '<div class="ctls" id="ctl"></div>' + fig("c0", "R8 u") + fig("c1", "R8") + '<p class="note" id="n1"></p>',
    """const u0=D.doc.rectifier_u.slice(), dl=D.doc.delta; let lamc=1;
const dS=L.slider($('ctl'),{label:'Δ',min:-6,max:-1,step:0.01,value:dl,log:true,fmt:(v)=>v.toExponential(2),input:()=>upd()});
L.slider($('ctl'),{label:'cursor λ',min:-6,max:5,step:0.05,value:1,log:true,fmt:(v)=>v.toExponential(2),input:(v)=>{lamc=v;upd();}});
const unit=(u)=>{const m=u.reduce((a,b)=>a+b,0)/8,c=u.map(x=>x-m),n=Math.hypot(...c)||1;return c.map(x=>x/n);};
const lams=Array.from({length:45},(_,i)=>Math.pow(10,-6+11*i/44));
function upd(){
  const d=dS.get(),u=unit(u0),emb=lams.map(l=>X.rectEmbed(u.map(x=>d+l*x))),cf=lams.map(l=>X.rectSigma(u.map(x=>d+l*x))), neg=Math.max(...u.map(x=>-x)), flip=neg>0?d/neg:null;
  L.lines($('c1'),[{name:'embedding',x:lams,y:emb.map(v=>Math.abs(v-0.5))},{name:'closed form',x:lams,y:cf.map(v=>Math.abs(v-0.5)),dash:[5,4]}],{logx:true,logy:true,xlabel:'λ (strut scale)',ylabel:'|sigma_self − ½|',title:'inverse first power at large λ',aspect:0.45,ymin:1e-6,ymax:1,
    after:(F)=>{L.vline(F,lamc,'cursor','--fg');if(flip)L.vline(F,flip,'first sign flip','--c2');}});
  const tt=u.map(x=>d+lamc*x),i1=lams.findIndex(l=>l>=1e3),i2=lams.findIndex(l=>l>=1e5),slope=(Math.log(Math.abs(cf[i2]-0.5))-Math.log(Math.abs(cf[i1]-0.5)))/(Math.log(lams[i2])-Math.log(lams[i1]));
  $('n1').textContent='at the cursor: embedding '+X.rectEmbed(tt).toFixed(8)+', closed form '+X.rectSigma(tt).toFixed(8)+';  first sign flip at λ = '+(flip?flip.toExponential(3):'none (no negative strut)')+';  log-log slope between λ = 10³ and 10⁵: '+slope.toFixed(3);}
L.barEditor($('c0'),u0,{lim:1,labels:u0.map((_,i)=>'u'+i),title:'strut direction u (drag; re-centred and normalised for the curve)',onChange:()=>upd()});upd();
const R=D.doc.rectifier,uu=D.doc.rectifier_u,d0=D.doc.delta;
L.check('engine rectifier curve, embedding',Math.max(...R.map(r=>Math.abs(X.rectEmbed(uu.map(x=>d0+r[0]*x))-r[1]))),1e-12);
L.check('engine rectifier curve, closed form',Math.max(...R.map(r=>Math.abs(X.rectSigma(uu.map(x=>d0+r[0]*x))-r[2]))),1e-12);"""))

ABOUT["saddle_flow"] = ("Press play. The bars are the eight tilts of ψ as the gear train drives each pair by its own tilt; the second bar chart is d2_k = |ψ_k|² − |ψ_{k⊕4}|² for each pair: positive means that pair's zero-tilt angle repels, negative that it attracts. The charts below plot max |tilt| (log) and |axis| step by step. Choose a start: balanced plus noise, a generic ψ, or your own ψ from the editor. The readout keeps a running total of the change in phase volume.",
    "Each pair is an independent pendulum, dφ/dt = (g·E_k/2) sin 2φ, so the flow is a gradient flow, not a Hamiltonian one: it changes phase volume by Π(1 + g·d2_k) per step (contracting when most d2_k are negative, expanding when they are positive). The balanced state the engine builds has all eight pairs repelling (a source); its eight growth rates are log(1 + g·d2_k + (g·d2_k)²/2)/g for this midpoint step (the d2_k themselves in the continuous limit), and the recorded 6.141 is the largest of them (the continuous value is 6.147). A generic ψ flows to a state with all pairs attracting. |ψ|² and |axis| are conserved.",
    "It does not say the flow is physical. A flow that conserves a volume (a Hamiltonian one) is the Euler top, built separately in VAPMIP/Currentwork/EulerTop. An earlier version of this page called σ_self = ½ a saddle; the measured classification is source or sink, with a saddle only for mixed signs.")
P.append(page("saddle_flow", "R9", "The gear flow: sources, sinks and the change of phase volume",
    "Drive the gear train by its own tilt (midpoint integrator). A generic ψ flows into balance (max |tilt| → 0). From the balanced state the engine builds, any perturbation grows exponentially at the largest d2_k (the 2026-08-31 record of 6.141 is the midpoint step's value of it). |axis| is conserved on both branches; phase volume is not.",
    '<div class="ctls" id="ctl"></div>' + fig("c0", "R9 ψ") + fig("c3", "R9 tilts") + fig("c4", "R9 d2") + fig("c1", "R9") + fig("c2", "R9b") + '<p class="note" id="n1"></p>' + '<p class="note">Carry this ψ to: <span id="pl"></span></p>',
    """const gen0=L.psi.get(D.doc.psi), rnd=X.rng(5), psiEd=gen0; let p=null, steps=0, vol=0, mt=[], ax=[], run=false, start='balanced', gain=0.0125, noise=1e-9;
const ch=L.choice($('ctl'),{label:'start',options:[['balanced','balanced + noise'],['generic','generic ψ (seed 3)'],['mine','my ψ (editor)']],value:'balanced',change:(v)=>{start=v;reset();}});
L.slider($('ctl'),{label:'noise',min:-12,max:-3,step:0.1,value:1e-9,log:true,fmt:(v)=>v.toExponential(0),input:(v)=>{noise=v;reset();}});
L.slider($('ctl'),{label:'gain',min:0.002,max:0.03,step:0.0005,value:0.0125,fmt:(v)=>v.toFixed(4),input:(v)=>{gain=v;reset();}});
const pb=L.button($('ctl'),'play',()=>{run=!run;pb.textContent=run?'pause':'play';if(run)loop();});
L.button($('ctl'),'one step',()=>{one();show();});L.button($('ctl'),'restart',()=>reset());
function reset(){const base=start==='generic'?D.doc.flow['generic psi'].p0:start==='mine'?psiEd:X.balanced(D.doc.psi7,1);
  p=(start==='balanced')?base.map(z=>[z[0]+noise*X.gauss(rnd),z[1]+noise*X.gauss(rnd)]):base.map(z=>z.slice());steps=0;vol=0;mt=[];ax=[];record();show();}
function record(){const t=X.tiltAxis(p);mt.push(Math.max(...t.tilt.map(Math.abs)));ax.push(Math.hypot(...t.axis));}
const d2of=(q)=>X.REP.map(k=>q[k][0]**2+q[k][1]**2-q[k^4][0]**2-q[k^4][1]**2);
function one(){vol+=d2of(p).reduce((a,d)=>a+Math.log(Math.abs(1+gain*d)),0);p=X.step(p,gain);steps++;record();}
function loop(){if(!run)return;for(let i=0;i<3&&steps<2500;i++)one();show();const last=mt[steps];if(steps>=2500||!isFinite(last)||last>1e8){run=false;pb.textContent='play';if(!isFinite(last)||last>1e8)$('n1').textContent+='   — stopped: the tilt has grown past 1e8 (the saddle pushes a perturbation out exponentially).';return;}requestAnimationFrame(loop);}
function show(){const t=X.tiltAxis(p),xs=mt.map((_,i)=>i);
  L.bars($('c3'),t.tilt.map((v,i)=>({label:'pair '+X.REP[i],v})),{ylabel:'tilt',title:'tilts now (step '+steps+')',aspect:0.25});
  const dd=d2of(p);L.bars($('c4'),dd.map((v,i)=>({label:'pair '+X.REP[i],v,colour:v>0?'--c2':'--c1'})),{ylabel:'d2_k',title:'d2_k: positive (orange) = this pair repels, negative (blue) = attracts; per-step volume change = Π(1 + g·d2_k)',aspect:0.25});
  L.lines($('c1'),[{name:'max |tilt|',x:xs,y:mt.map(v=>Math.max(v,1e-16))}],{logy:true,xlabel:'step',ylabel:'max |tilt|',title:'balanced + noise grows; generic decays',aspect:0.4,xmin:0,xmax:Math.max(steps,50),ymin:1e-14,ymax:10,legend:false});
  L.lines($('c2'),[{name:'|axis|',x:xs,y:ax}],{xlabel:'step',ylabel:'|axis|',title:'the axis is conserved',aspect:0.25,xmin:0,xmax:Math.max(steps,50),legend:false});
  const lam=steps>=40?(Math.log(mt[40])-Math.log(mt[10]))/(30*gain):NaN;
  $('n1').textContent='step '+steps+';  max |tilt| '+mt[steps].toExponential(3)+';  |axis| '+ax[steps].toFixed(9)+' (start '+ax[0].toFixed(9)+');  Lyapunov rate from steps 10 to 40 = '+(isNaN(lam)?'(after step 40)':lam.toFixed(3)+' per unit flow time')+';  pairs repelling '+dd.filter(v=>v>0).length+' of 8;  log of the phase volume relative to the start: '+vol.toFixed(3)+(vol<0?' (contracting)':' (expanding)');}
const ed=L.psiEditor($('c0'),psiEd,()=>{L.psi.put(psiEd);if(start==='mine')reset();});reset();L.psi.links($('pl'),[['canvas2d_tilt_axis.html','R1 tilt and axis'],['canvas2d_split_1_7.html','R2 the 1 + 7 split'],['canvas2d_gear_rotation.html','R4 gear rotation'],['canvas2d_balance_sweep.html','R6 balancing'],['canvas2d_saddle_flow.html','R9 gear flow']]);
let me=0;for(const lab of Object.keys(D.doc.flow)){const F=D.doc.flow[lab];let q=F.p0;for(let n=0;n<100;n++){const t=X.tiltAxis(q).tilt;me=Math.max(me,Math.abs(Math.max(...t.map(Math.abs))-F.max_abs_tilt[n])/Math.max(F.max_abs_tilt[n],1e-300));q=X.step(q,F.gain);}}
L.check('engine flows, first 100 steps (both starts), relative',me,1e-6);
const pos=(q)=>X.REP.filter(k=>q[k][0]**2+q[k][1]**2-q[k^4][0]**2-q[k^4][1]**2>0).length;
L.check('the engine\\'s balanced + noise start: pairs repelling (8 expected, difference)',Math.abs(pos(D.doc.flow['balanced + 1e-9 noise'].p0)-8),0);"""))

# index
GROUPS = [("Code flow chart", ["FC1"]), ("The documented sigma_rb map: ψ (16) in, sigma_rb (16) out", ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9"]),
          ("Exploratory lifts (my own definitions on 2026-11-25, NOT the documented map)", ["S1", "S2/S3", "S4", "S5", "S6", "S7"]),
          ("A. The operator (scalar engine)", ["A2", "A3", "A4", "A5", "A6"]), ("B. J_red and J_blue", ["B1", "B2", "B3", "B4"]),
          ("C. Navier–Stokes against Ĥ_RB", ["C1", "C2"]), ("D. Chladni and the hypercomplex Laplacian", ["D1", "D2", "D3"]),
          ("F. Repository-wide", ["F1", "F2", "F3"])]
byno = {n: (fn, t) for fn, n, t in P}
byno["FC1"] = ("svg_flowchart_h_rb_hat.html", "Code flow chart: the h_rb_hat engine (derived from the source)")
def thumb(fn):
    t = "FLOW" if "flowchart" in fn else fn[:-5]
    src = "../thumbs/hrb_flow.png" if t == "FLOW" else f"../thumbs/pages/hrb__{t}.jpg"
    return f"<a href='{fn}'><img src='{src}' alt=''></a>"


cards = ""
for g, nos in GROUPS:
    cards += f"<h2>{html.escape(g)}</h2><div class='grid'>" + "".join(f"<div class='card'>{thumb(byno[n][0])}<span class='tag'>{n}</span><a href='{byno[n][0]}'>{html.escape(byno[n][1])}</a></div>" for n in nos) + "</div>"
idx = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>H_RB Data Gallery</title>
<link rel="icon" type="image/png" href="favicon.png"><style>{CSS}</style></head><body>{CONTACT}<header><h1>Ĥ_RB data gallery</h1>
<p class="lead">The Noether Current Operator (J_red the Noether current, J_blue the Noether information current; Ĥ_RB − Ĥ_BR = J_red + J_blue), drawn from the ValaQuenta engine <code>h_rb_hat</code>. Every number is produced by importing the engines (<code>gallery/hrb/experiments.py</code>); a picture shows a space or a machinery, it is not evidence.</p></header><main>
<p class="note"><b>How the pages work (2026-12-17):</b> every page has controls you can move, an About panel (how to read it, what it shows, what it does not), and a self-check line: the page recomputes something in JavaScript (<code>hrb_math.js</code>, ports of the Python engines) and compares it with the engine's own numbers, and says so when they disagree. On the R pages ψ travels in the page address, so what you set on one page is on the next. Not built: see <code>gallery/hrb/PENDING.md</code>.</p>
<p class="note"><b>What the documented sigma_rb map gives (R1–R9, CALCULATED; the numbers match the 2026-08-31 record):</b> (1) ψ in, sigma_rb out, two 8-vectors: tilt (Re, driven) and axis (Im, conserved), eight values in sixteen components. (2) A lone component is invisible to sigma_rb and sits at sigma_self = ½; a ⊕4 pair gives sigma_self 1 (in phase) or 0 (antiphase). (3) sigma_self = ½ + Σ tilt/(p_red + p_blue); feeding Δ = 0.000707 into the tilt gives ½ + Δ/E whatever the struts do, so it lands on the sigma_riemann = ½ facet. (4) the gear flow is a gradient flow of eight pendula, not a Hamiltonian one: the balanced state is a source whose growth rates are the d2_k (the recorded ≈ 6.1 is the largest), and a generic ψ flows to a sink. <b>The exploratory lifts (S1–S7) are not the documented map</b>; they found the 84 zero-divisor directions of the sedenion and no feature at Δ, and are kept only as exploratory data. The scalar balance E_red − E_blue of <code>sigma_rb_term</code> does not contain sigma_riemann (finding VQ-9).</p>
{cards}{DSTAR}</main>{FOOT}</body></html>"""
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(idx)
open(os.path.join(HERE, "serve_gallery.sh"), "w").write('#!/bin/bash\n# Serve the whole ValaQuenta gallery folder on loopback only (the pages load ../vq_lib and ../thumbs), then open the H_RB index. Stop with: pkill -f "http.server $PORT"\nPORT=${1:-8790}; DIR="$(cd "$(dirname "$0")/.." && pwd)"\ncurl -s -o /dev/null "http://127.0.0.1:$PORT/hrb/index.html" || { nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIR" >/dev/null 2>&1 & sleep 1; }\nxdg-open "http://127.0.0.1:$PORT/hrb/index.html" >/dev/null 2>&1\n')
os.chmod(os.path.join(HERE, "serve_gallery.sh"), 0o755)
print(len(P), "pages + index")
