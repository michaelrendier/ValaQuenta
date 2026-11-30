"""gallery/two_trees/build_pages.py -- the Two Trees gallery: six pages from the two_trees engine and nine views of the AbrikosovTree header image. Run: python3 gallery/two_trees/build_pages.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from build_visual_pages import emit
GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
AT = "https://michaelrendier.github.io/AbrikosovTree/image_gallery/Abrikosov_Atlas_Gallery.html"
SOURCES = [(GH + "engines/riemann_and_primes/two_trees/maths.py", "two_trees/maths.py", "partition, mingling_crossings, dirichlet_split, zero_divisor_locus, zero_unfold_residual, silver_leaves"),
           (GH + "tests/test_two_trees.py", "tests/test_two_trees.py", "the 18 tests"), (GH + "wiki/two_trees.md", "wiki/two_trees.md", "the API page with the computed values"),
           ("https://github.com/michaelrendier/AbrikosovTree/tree/two-trees/engine", "AbrikosovTree/engine", "two_trees.py, telperion_engine.py: the layouts the nine views draw (the tower, the lattice in plane k, the Fano tower)"),
           ("https://github.com/michaelrendier/RiemannHypothesisProof/blob/main/rhp/twotrees_zeta.py", "RiemannHypothesisProof/rhp/twotrees_zeta.py", "the Dirichlet split T + L = ζ − 1"),
           (AT, "The AbrikosovTree atlas gallery", "the author's own renders of the zero tree and the Cayley–Dickson lattice (images)")]
REFS = [("H. M. Edwards, Riemann's Zeta Function (the explicit formula for ψ(x), used on view 6; cited, not re-read).", None),
        ("G. Moreno (1998), The zero divisors of the Cayley-Dickson algebras over the real numbers, Bol. Soc. Mat. Mexicana 4 (zero divisors of the sedenions and G₂; cited, not re-read).", None),
        ("R. de Marrais, the box-kite papers (the 42 assessors in seven box-kites; the counts here are recomputed by the engine).", "https://arxiv.org/abs/math/0011260"),
        ("The AbrikosovTree header image (Gemini-generated, nine panels): the nine views here are drawn from the engine's own layouts, one per panel.", "https://michaelrendier.github.io/assets/headers/AbrikosovTree.jpg")]
def A(*kv): return list(kv)
PRE = r"""
const COL={tel:'#3b6fd8',lau:'#d9622b',min:'#c9a227',gap:'#d6336c'}; const GAP=D.gap; const sig=n=>V.sieve(n);
const tower=k=>({k,dim:2**k,sigma:1-k/4,twist:k*22.5});
const nm=['ℝ','ℂ','ℍ','𝕆','𝕊','T₃₂','T₆₄','T₁₂₈','T₂₅₆'];
"""
pages = []
def P(fname, title, sub, body, about, script): pages.append(dict(fname=fname, title=title, sub=sub, body=body, about=about, script=PRE + script))
P("canvas2d_tt_partition.html", "Primes against composites: the three crossings", "Telperion (primes), Laurelin (composites) and the Mingling {0, 1}: the running counts meet at n = 9, 11, 13 and never again.",
  """<div class="card"><div class="row"><label>n up to <input type="range" id="N" min="20" max="400" value="60"></label><span id="rd"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "the number of primes up to n (blue) and of composites up to n (orange). They are equal at exactly three values of n, marked in gold. Below, their difference."),
    ("What it does not show", "the closeness of the crossings to e² (7.389): the crossings are 9, 11, 13, and the page reports the ratios without making a claim; no count was kept of what else could have matched."),
    ("Check", "the page sieves to 100,000 and counts 9592 primes, 90,407 composites and 2 for {0, 1}; it finds the crossings by counting to 20,000 and compares them with the engine's count to 10⁶.")),
  r"""
const S=V.sieve(100000); V.check('primes to 1e5', S.length===D.part.telperion, S.length); V.check('composites to 1e5', 100001-S.length-2===D.part.laurelin);
const isP=new Uint8Array(20001); V.sieve(20000).forEach(p=>isP[p]=1); let pi=0,cp=0,cr=[],last=0; for(let n=2;n<=20000;n++){ isP[n]?pi++:cp++; if(pi===cp) cr.push(n); if(pi>=cp) last=n; } V.check('crossings equal the engine', cr.join()===D.crossings.join(), cr.join()); V.check('last n with primes >= composites', last===D.last_ge, last);
const cv=$('cv'), W=Math.min(900,innerWidth-40);
function draw(){ const N=+$('N').value, g=V.fit(cv,W,340); let pi=0,cp=0,P=[],C=[]; for(let n=2;n<=N;n++){ isP[n]?pi++:cp++; P.push(pi); C.push(cp); } const mx=Math.max(pi,cp), X=n=>40+(n-2)/(N-2)*(W-60), Y=v=>200-v/mx*170;
  g.strokeStyle=COL.tel; g.beginPath(); P.forEach((v,i)=>i?g.lineTo(X(i+2),Y(v)):g.moveTo(X(2),Y(v))); g.stroke(); g.strokeStyle=COL.lau; g.beginPath(); C.forEach((v,i)=>i?g.lineTo(X(i+2),Y(v)):g.moveTo(X(2),Y(v))); g.stroke();
  const mid=300, dm=Math.max(...P.map((v,i)=>Math.abs(v-C[i]))); V.line(g,40,mid,W-20,mid,css('--mut')); g.strokeStyle='#555'; g.beginPath(); P.forEach((v,i)=>{ const y=mid-(v-C[i])/dm*30; i?g.lineTo(X(i+2),y):g.moveTo(X(2),y); }); g.stroke();
  const cs=cr.filter(n=>n<=N); cs.forEach(n=>{ V.dot(g,X(n),Y(P[n-2]),5,COL.min); V.txt(g,'n='+n,X(n)-10,Y(P[n-2])-10,{c:COL.min,f:'bold 12px system-ui'}); });
  V.txt(g,'primes ≤ n (blue) · composites ≤ n (orange) · gold: equal',40,16,{f:'bold 13px system-ui'}); V.txt(g,'difference π(n) − composites(n)',40,mid-34,{c:css('--mut')}); $('rd').innerHTML=`<span class="tag">N = ${N}</span><span class="tag">primes ${pi}</span><span class="tag">composites ${cp}</span>`;
  $('info').innerHTML=`Crossings up to 20,000: ${cr.join(', ')} (ratios to e²: ${cr.map(n=>(n/Math.E**2).toFixed(2)).join(', ')} — reported, not interpreted). After n = ${last} composites exceed primes at every n checked.`; }
$('N').oninput=draw; draw();
""")
P("canvas2d_tt_split.html", "Splitting ζ: Telperion's T and Laurelin's L", "T = −ζ′/ζ lives on the prime powers; L = ζ − 1 − T has weight on every n, the primes included.",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div><canvas id="cv2" style="margin-top:12px"></canvas></div>""",
  A(("What it shows", "top: the Dirichlet weight of each n ≥ 2 in T (Λ(n), blue) and in L (1 − Λ(n), orange). Λ(n) = ln p on prime powers and 0 elsewhere, so the weight of L on a prime p is 1 − ln p, which is negative for p ≥ 3. Bottom: |T|, |L| and |ζ − 1| along s = 2 + it from the series."),
    ("What it does not show", "that L is 'the composites': L has weight on the primes, so the split of ζ is by weight, not the partition of the integers into primes and composites."),
    ("Check", "the page sums the weights to 20,000 terms and compares T, L and ζ − 1 with the closed forms computed by mpmath at 2, 2 + 3i and 2 + 10i (to the truncation error, about 10⁻³).")),
  r"""
const NT=20000, lam=new Float64Array(NT+1); for(const p of V.sieve(NT)){ let q=p; while(q<=NT){ lam[q]=Math.log(p); q*=p; } }
const ser=(sg,t)=>{ let T=[0,0],L=[0,0],Z=[0,0]; for(let n=2;n<=NT;n++){ const m=Math.exp(-sg*Math.log(n)), a=-t*Math.log(n), c=Math.cos(a)*m, s=Math.sin(a)*m; T[0]+=lam[n]*c; T[1]+=lam[n]*s; L[0]+=(1-lam[n])*c; L[1]+=(1-lam[n])*s; Z[0]+=c; Z[1]+=s; } return {T,L,Z}; };
let ok=true, worst=0; for(const e of D.split){ if(e.s[0]!==2) continue; const r=ser(2,e.s[1]); const dz=Math.hypot(r.Z[0]-e.zeta[0]+1,r.Z[1]-e.zeta[1]), dT=Math.hypot(r.T[0]-e.T[0],r.T[1]-e.T[1]), dL=Math.hypot(r.L[0]-e.L[0],r.L[1]-e.L[1]); worst=Math.max(worst,dz,dT,dL); if(Math.max(dz,dT,dL)>5e-3) ok=false; }
V.check('series T, L, zeta-1 equal the closed forms at three points (worst '+worst.toExponential(1)+')', ok);
V.check('T supported on prime powers only', [...Array(200).keys()].every(n=>n<2||((lam[n]>0)===(function(m){ for(let p=2;p<=m;p++) if(m%p===0){ while(m%p===0) m/=p; return m===1; } return false; })(n))));
const W=Math.min(900,innerWidth-40), cv=$('cv'), g=V.fit(cv,W,240), N=64, bw=(W-60)/N; for(let n=2;n<N;n++){ const x=40+(n-2)*bw; const a=lam[n]*22, b=(1-lam[n])*22; g.fillStyle=COL.tel; g.fillRect(x,120-a,bw/2-1,a); g.fillStyle=COL.lau; g.fillRect(x+bw/2,b>=0?120-b:120,bw/2-1,Math.abs(b)); }
V.line(g,40,120,W-20,120,css('--mut')); V.txt(g,'weights by n: T = Λ(n) (blue), L = 1 − Λ(n) (orange); primes have negative L-weight beyond 2',40,16,{f:'bold 13px system-ui'}); for(let n=2;n<N;n+=6) V.txt(g,String(n),40+(n-2)*bw,226,{f:'10px system-ui',c:css('--mut')});
const cv2=$('cv2'), g2=V.fit(cv2,W,220); const pts=[]; for(let t=0;t<=30;t+=.4){ const r=ser(2,t); pts.push([t,Math.hypot(...r.T),Math.hypot(...r.L),Math.hypot(r.Z[0]-1,r.Z[1])]); }
const mx=Math.max(...pts.map(p=>Math.max(p[1],p[2],p[3]))); [[1,COL.tel],[2,COL.lau],[3,css('--mut')]].forEach(([c,col])=>{ g2.strokeStyle=col; g2.beginPath(); pts.forEach((p,i)=>{ const x=40+p[0]/30*(W-60), y=190-p[c]/mx*160; i?g2.lineTo(x,y):g2.moveTo(x,y); }); g2.stroke(); });
V.txt(g2,'|T| (blue), |L| (orange), |ζ−1| (grey) along s = 2 + it, t = 0 … 30',40,16,{f:'bold 13px system-ui'}); $('info').innerHTML='T + L = ζ − 1 holds term by term: the two weights sum to 1 at every n.';
""")
P("canvas2d_tt_tower.html", "The twist of the two trees through the Cayley–Dickson tower", "Θ(k) = k × 22.5°, Telperion turning one way and Laurelin the other: an assigned input, drawn.",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "nine dials, one per level k = 0 … 8 (ℝ, ℂ, ℍ, 𝕆, 𝕊, T₃₂ … T₂₅₆): the blue needle is Telperion's twist +Θ(k), the orange needle Laurelin's −Θ(k); σ(k) = 1 − k/4 and the dimension 2ᵏ are printed. ℍ (k = 2, σ = ½) is the level the author calls the Mingling; 𝕊 (k = 4) is where the norm first fails."),
    ("What it does not show", "a measurement. The angle 22.5° = π/8 and the opposite windings are the author's definitions (ASSIGNED in the engine); nothing here derives them. The only computed facts are σ(k), the dimension, and that the norm first fails at dimension 16 (the zero-divisor page)."),
    ("Check", "the page recomputes the nine rows and compares them with the engine's cd_tower.")),
  r"""
let ok=true; D.tower.forEach((r,k)=>{ const t=tower(k); if(t.dim!==r.dim||Math.abs(t.sigma-r.sigma)>1e-12||Math.abs(t.twist-r.telperion_twist_deg)>1e-9||Math.abs(-t.twist-r.laurelin_twist_deg)>1e-9) ok=false; }); V.check('nine tower rows equal the engine', ok&&D.tower.length===9);
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,W*.78), cw=W/3, ch=W*.26;
for(let k=0;k<9;k++){ const cx=(k%3)*cw+cw/2, cy=Math.floor(k/3)*ch+ch/2+6, r=Math.min(cw,ch)*.36, t=tower(k); g.strokeStyle=k===2?COL.min:k===4?COL.gap:css('--line'); g.lineWidth=k===2||k===4?2.5:1; g.beginPath(); g.arc(cx,cy,r,0,2*PI); g.stroke(); g.lineWidth=1;
  for(let i=0;i<16;i++){ const a=i*PI/8; V.line(g,cx+r*Math.cos(a),cy-r*Math.sin(a),cx+r*.9*Math.cos(a),cy-r*.9*Math.sin(a),css('--line')); }
  const a1=t.twist*PI/180; V.line(g,cx,cy,cx+r*Math.cos(a1),cy-r*Math.sin(a1),COL.tel,3); V.line(g,cx,cy,cx+r*Math.cos(-a1),cy-r*Math.sin(-a1),COL.lau,3);
  V.txt(g,`k=${k}  ${nm[k]}  dim ${t.dim}`,cx,cy-r-8,{a:'center',f:'bold 12px system-ui'}); V.txt(g,`σ=${t.sigma}  Θ=${t.twist}°`,cx,cy+r+16,{a:'center',c:css('--mut'),f:'12px system-ui'}); }
$('info').innerHTML='Blue needle: Telperion +Θ(k). Orange needle: Laurelin −Θ(k). Gold ring: ℍ (σ = ½). Pink ring: 𝕊, the first level with zero divisors. <b>Assigned input, not a result.</b>';
""")
P("canvas2d_tt_zd.html", "The sedenion zero divisors: 42 assessors, 7 box-kites, 336 products that cancel", "Where the norm first fails: pick a zero-divisor diagonal and see its four annihilators and the four-term cancellation.",
  """<div class="card"><div class="row"><label>diagonal <select id="sel"></select></label></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "the 84 zero-divisor diagonals e_a ± e_{b+8} of the sedenions. Choose one: the page lists the four diagonals it annihilates and, for each, the four basis products e_a·e_c, e_a·e_{d+8}, e_{b+8}·e_c, e_{b+8}·e_{d+8} with their signs, which cancel in two opposite pairs. The seven hexagons are the box-kites; each holds six assessors."),
    ("What it does not show", "G₂: the identification of this locus with Aut(𝕆) is Moreno's theorem (cited). The octonions, a division algebra, have no such pair (the engine counts 0)."),
    ("Check", "the page builds the Cayley–Dickson multiplication itself and compares all 256 basis products with the engine's table; counts 84 diagonals, 336 ordered zero-product pairs (4 each) and 42 assessors in 7 groups of 6.")),
  r"""
const conj=a=>a.map((x,i)=>i?-x:x), add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>a.map((x,i)=>x-b[i]);
const cmul=(a,b)=>{ const n=a.length; if(n===1) return [a[0]*b[0]]; const h=n/2, a1=a.slice(0,h),a2=a.slice(h),b1=b.slice(0,h),b2=b.slice(h); return sub(cmul(a1,b1),cmul(conj(b2),a2)).concat(add(cmul(b2,a1),cmul(a2,conj(b1)))); };
const e=i=>{ const v=Array(16).fill(0); v[i]=1; return v; }; let tabOk=true; for(let i=0;i<16;i++) for(let j=0;j<16;j++){ const p=cmul(e(i),e(j)), k=p.findIndex(x=>x!==0); if(p[k]!==D.mul[i][j][0]||k!==D.mul[i][j][1]) tabOk=false; } V.check('256 basis products equal the engine table', tabOk);
const diag=[]; for(let a=1;a<8;a++) for(let b=1;b<8;b++) for(const s of [1,-1]) diag.push([a,b,s]); const vec=d=>{ const v=Array(16).fill(0); v[d[0]]+=1; v[d[1]+8]+=d[2]; return v; };
const pairs=[]; const zero=v=>v.every(x=>Math.abs(x)<1e-12); for(const x of diag) for(const y of diag) if(zero(cmul(vec(x),vec(y)))) pairs.push([x,y]);
const killers=new Map(); pairs.forEach(([x,y])=>{ const k=x.join(); if(!killers.has(k)) killers.set(k,[]); killers.get(k).push(y); });
V.check('336 ordered zero-product pairs', pairs.length===D.zd.ordered_zd_pairs, pairs.length); V.check('84 diagonals, 4 annihilators each', killers.size===84&&[...killers.values()].every(v=>v.length===4), killers.size);
const ks=Object.keys(D.kites); V.check('7 box-kites of 6 assessors (42)', ks.length===7&&ks.every(s=>D.kites[s].length===6)&&D.zd.assessors===42);
const list=[...killers.keys()], sel=$('sel'); sel.innerHTML=list.map((k,i)=>{ const [a,b,s]=k.split(',').map(Number); return `<option value="${i}">e${a} ${s>0?'+':'−'} e${b+8}</option>`; }).join('');
const lab=d=>`(e${d[0]} ${d[2]>0?'+':'−'} e${d[1]+8})`;
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,230);
ks.forEach((s,i)=>{ const cx=56+i*(W-112)/6, cy=100, r=34; D.kites[s].forEach((as,j)=>{ const a=j*PI/3-PI/2, x=cx+r*Math.cos(a), y=cy+r*Math.sin(a); V.dot(g,x,y,6,V.PAL[i%8]); V.txt(g,as.join(','),x,y+(y<cy?-9:17),{a:'center',f:'10px system-ui',c:css('--mut')}); D.kites[s].forEach((bs,m)=>{ if(m>j&&Math.abs(m-j)!==3){ const a2=m*PI/3-PI/2; V.line(g,x,y,cx+r*Math.cos(a2),cy+r*Math.sin(a2),V.PAL[i%8],1); } }); });
  V.txt(g,'box-kite '+s,cx,cy+r+34,{a:'center',f:'bold 12px system-ui'}); });
V.txt(g,'the seven box-kites (strut 1 … 7); each hexagon is six assessors (a, b); lines join assessors that are not opposite',30,18,{f:'bold 13px system-ui'});
function show(){ const k=list[+sel.value], x=k.split(',').map(Number), ys=killers.get(k); let h=`<b>${lab(x)}</b> annihilates: ${ys.map(lab).join(', ')}<br>`; const tbl=ys.map(y=>{ const terms=[[1,[x[0],y[0]]],[y[2],[x[0],y[1]+8]],[x[2],[x[1]+8,y[0]]],[x[2]*y[2],[x[1]+8,y[1]+8]]].map(([c,[i,j]])=>{ const [sg,ix]=D.mul[i][j]; return `${c*sg>0?'+':'−'}e${ix}`; }); return `${lab(y)}: ${terms.join(' ')}`; }); $('info').innerHTML=h+'four basis terms for each (they cancel in two opposite pairs):<br>'+tbl.join('<br>'); }
sel.onchange=show; show(); let two=0; pairs.forEach(([x,y])=>{ const acc={}; [[1,[x[0],y[0]]],[y[2],[x[0],y[1]+8]],[x[2],[x[1]+8,y[0]]],[x[2]*y[2],[x[1]+8,y[1]+8]]].forEach(([c,[i,j]])=>{ const [sg,ix]=D.mul[i][j]; acc[ix]=(acc[ix]||0)+c*sg; }); if(Object.keys(acc).length===2&&Object.values(acc).every(v=>v===0)) two++; }); V.check('all 336 products cancel as two opposite pairs', two===336, two);
""")
P("canvas2d_tt_zeros.html", "The zeros unfolded: index against the smooth count", "The first 100 Riemann zeros (computed, not typed) against w(γ) = (γ/2π)ln(γ/2π) − γ/2π.",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "for each of the first 100 zeros γₙ the offset n − w(γₙ), where w is the smooth part of the zero-counting function. The offsets sit around 1.375 and wander by S(T): the points are the zeros, the line the mean."),
    ("What it does not show", "a prediction of 1.375 by this page. The engine predicts it from the Riemann–Siegel theta (3/2 plus the mean of θ(γₙ)/π − w(γₙ)) and finds 1.37507 against the measured 1.37497; here the mean is recomputed from the baked zeros."),
    ("Check", "the page recomputes w for each zero and the mean offset, and compares the mean with the engine's value.")),
  r"""
const Z=D.zeros, w=g=>{ const x=g/(2*PI); return x*Math.log(x)-x; }, off=Z.map((g,i)=>(i+1)-w(g)); const mean=off.reduce((a,b)=>a+b,0)/off.length; V.check('mean of n − w(γ_n) equals the engine', V.close(mean,D.unfold,1e-9), mean); V.check('100 zeros, increasing', Z.length===100&&Z.every((z,i)=>i===0||z>Z[i-1]));
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,300); const lo=Math.min(...off)-.2, hi=Math.max(...off)+.2, X=i=>40+i/99*(W-60), Y=v=>260-(v-lo)/(hi-lo)*230;
V.line(g,40,Y(mean),W-20,Y(mean),COL.gap,1,[5,4]); off.forEach((v,i)=>V.dot(g,X(i),Y(v),3.2,COL.tel)); V.txt(g,'n − w(γₙ) for the first 100 zeros; dashed = mean '+mean.toFixed(4),40,16,{f:'bold 13px system-ui'}); for(let v=Math.ceil(lo*2)/2;v<=hi;v+=.5) V.txt(g,v.toFixed(1),8,Y(v)+4,{f:'11px system-ui',c:css('--mut')});
$('info').innerHTML=`first zeros: ${Z.slice(0,5).map(z=>z.toFixed(6)).join(', ')} … · mean offset ${mean.toFixed(5)} (engine: ${D.unfold.toFixed(5)})`;
""")
P("canvas2d_tt_mod16.html", "Primes modulo 16 and the silver leaves", "How the primes spread over the eight odd residues, with the Niemeier-gap residues {1, 11, 15} marked.",
  """<div class="card"><div class="row"><label>primes up to <select id="N"><option value="1000">1,000</option><option value="100000">100,000</option><option value="1000000" selected>1,000,000</option></select></label><span id="rd"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "the number of primes in each odd residue class mod 16. The residues 1, 11 and 15, which the Coxeter numbers of the Niemeier lattices do not reach (the 'silver leaves'), are in pink."),
    ("What it does not show", "anything about the Monster: by Dirichlet's theorem the eight odd classes are equally likely, so the three gap classes hold 3/8 = 37.5 % of the primes, as the bars show. The share is a property of mod 16."),
    ("Check", "the page sieves to a million and compares the counts with the engine's; the gap residues {1, 11, 15} are the engine's, derived from the Niemeier Coxeter numbers.")),
  r"""
const cv=$('cv'), W=Math.min(900,innerWidth-40);
function draw(){ const N=+$('N').value, ps=V.sieve(N).filter(p=>p>2), cnt={}; for(let r=1;r<16;r+=2) cnt[r]=0; ps.forEach(p=>cnt[p%16]++); if(N===1000000) V.check('counts mod 16 equal the engine', Object.keys(cnt).every(r=>cnt[r]===D.silver[r]), JSON.stringify(cnt)); V.check('gap residues from the engine', GAP.join()==='1,11,15');
  const g=V.fit(cv,W,260), mx=Math.max(...Object.values(cnt)), keys=Object.keys(cnt).map(Number); keys.forEach((r,i)=>{ const x=50+i*(W-80)/8, h=cnt[r]/mx*190, gap=GAP.includes(r); g.fillStyle=gap?COL.gap:'#9aa4c4'; g.fillRect(x,220-h,(W-80)/8-14,h); V.txt(g,String(cnt[r]),x+(W-80)/16-7,214-h,{a:'center',f:'11px system-ui'}); V.txt(g,'≡ '+r,x+(W-80)/16-7,240,{a:'center',f:'bold 12px system-ui'}); });
  const share=GAP.reduce((s,r)=>s+cnt[r],0)/ps.length; $('rd').innerHTML=`<span class="tag">share on {1,11,15} = ${(share*100).toFixed(2)} %</span><span class="tag">3/8 = 37.50 %</span>`; $('info').innerHTML=`${ps.length} odd primes up to ${N}. Pink: the Niemeier-gap residues.`; }
$('N').onchange=draw; draw(); V.checks=V.checks.filter((c,i,a)=>a.findIndex(d=>d[0]===c[0])===i);
""")
# ============================ the nine views of the AbrikosovTree header image ==================================
VIEWS = "These nine pages draw the nine panels of the AbrikosovTree header image (a Gemini-generated picture) from the engine's own layouts. A panel's labels were read from the image; where the engine has the data it is computed (primes, zeros, Fano lines, counts), and where the panel is a schematic the page says so."
def V9(n, fname, title, sub, body, about, script): P(fname, f"View {n} of the AbrikosovTree header: {title}", sub, body, about, script)
V9(1, "canvas2d_tt_view1_stereo.html", "the tree T₂₅₆ in the plane of level k", "Primes and composites in the plane of level k, Telperion winding one way and Laurelin the other (panel 1: 'Stereographic projection tree T₂₅₆').",
  """<div class="card"><div class="row"><label>level k <input type="range" id="k" min="0" max="8" value="4"></label><span id="rd"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "every integer 2 … 240 placed at radius ln n and angle ±(spiral + k × 22.5°): primes (blue, Telperion, +) and composites (orange, Laurelin, −); pink rings mark primes on the gap residues mod 16. The 16 spokes are the 22.5° quantum."), ("What it does not show", "a projection with a derived geometry: the placement is the engine's layout (lattice_in_plane), an assigned drawing rule. The panel's axis label λₙ and its k-rings are the same rule."), ("Check", "the page counts the primes among 2 … 240 (52) and 187 composites, and 9592 primes to 10⁵.")),
  VIEWS_JS if False else r"""
const NN=240, pr=new Set(V.sieve(NN)); V.check('52 primes and 187 composites in 2..240', pr.size===52&&NN-1-pr.size===187, pr.size); V.check('9592 primes to 1e5', V.sieve(100000).length===D.part.telperion);
const cv=$('cv'), S=Math.min(640,innerWidth-40), g=V.fit(cv,S,S), cx=S/2, cy=S/2, sc=S*.42/Math.log(NN);
function draw(){ const k=+$('k').value, th=k*22.5*PI/180; g.clearRect(0,0,S,S); for(let i=0;i<16;i++){ const a=i*PI/8; V.line(g,cx,cy,cx+S*.45*Math.cos(a),cy-S*.45*Math.sin(a),css('--line')); } [10,100].forEach(n=>{ g.strokeStyle=css('--line'); g.beginPath(); g.arc(cx,cy,sc*Math.log(n),0,2*PI); g.stroke(); V.txt(g,'n='+n,cx+sc*Math.log(n)+3,cy-3,{c:css('--mut'),f:'10px system-ui'}); });
  const span=Math.log(NN)-Math.log(2); for(let n=2;n<=NN;n++){ const r=Math.log(n), base=(r-Math.log(2))/span*3*2*PI, p=pr.has(n), a=(p?1:-1)*(base+th); const x=cx+sc*r*Math.cos(a), y=cy-sc*r*Math.sin(a); V.dot(g,x,y,p?3.4:2.4,p?COL.tel:COL.lau); if(p&&GAP.includes(n%16)){ g.strokeStyle=COL.gap; g.beginPath(); g.arc(x,y,6,0,2*PI); g.stroke(); } }
  $('rd').innerHTML=`<span class="tag">k = ${k} (${nm[k]})</span><span class="tag">twist ${(k*22.5)}°</span>`; $('info').innerHTML='Blue: primes, twisting +. Orange: composites, twisting −. Pink ring: p mod 16 ∈ {1, 11, 15}. <b>Assigned layout, drawn.</b>'; }
$('k').oninput=draw; draw();
""")
V9(2, "canvas2d_tt_view2_stack.html", "the tiered parallel cross-section stack", "Nine planes k = 0 … 8, each holding the prime leaves at that level's twist, coloured by p mod 16 (panel 2).",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "the planes of the tower as a stack seen obliquely; each carries the 46 primes below 200 at radius ln p and angle p's spiral position + k × 22.5°, coloured by p mod 16 (pink ring = gap residue). The vertical line is the common axis."), ("What it does not show", "a physical stack; the stacking and the twist are the engine's assigned layout."), ("Check", "46 primes below 200, and every residue class mod 16 present among odd primes.")),
  r"""
const ps=V.sieve(200); V.check('46 primes below 200', ps.length===46, ps.length); V.check('all eight odd residues occur', new Set(ps.filter(p=>p>2).map(p=>p%16)).size===8);
const cv=$('cv'), W=Math.min(900,innerWidth-40), H=640, g=V.fit(cv,W,H), cx=W/2, sc=W*.2/Math.log(200), span=Math.log(200)-Math.log(2);
for(let k=8;k>=0;k--){ const y0=70+(8-k)*62, ty=k*22.5*PI/180; g.strokeStyle=css('--line'); g.beginPath(); g.ellipse(cx,y0,W*.24,W*.075,0,0,2*PI); g.stroke(); V.txt(g,`k=${k}  ${nm[k]}`,cx+W*.26,y0+4,{f:'bold 12px system-ui'});
  ps.forEach(p=>{ const r=Math.log(p), a=(r-Math.log(2))/span*6*PI+ty, x=cx+sc*r*Math.cos(a)*1.15, y=y0+sc*r*Math.sin(a)*.34; V.dot(g,x,y,3,V.PAL[(p%16>>1)%8]); if(GAP.includes(p%16)){ g.strokeStyle=COL.gap; g.beginPath(); g.arc(x,y,5.5,0,2*PI); g.stroke(); } }); }
V.line(g,cx,40,cx,H-30,css('--mut'),1,[4,4]); V.txt(g,'primes < 200 in each plane, coloured by p mod 16 (odd residues); pink ring: 1, 11, 15',20,20,{f:'bold 13px system-ui'}); $('info').innerHTML='Nine planes of the Cayley–Dickson tower, k = 0 at the bottom. <b>Assigned layout.</b>';
""")
V9(3, "canvas2d_tt_view3_fano.html", "the Fano network and the Monster gap", "The seven points and seven lines of the Fano plane, the number of Fano planes at each level, and the gap {e₁, e₁₁, e₁₅} (panel 3).",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "left: the Fano plane (7 points on a heptagon, 7 lines each through three points; the 3 chords of a line are drawn). Right: levels k = 3 … 8 with 2^(k−3) Fano planes (1, 2, 4, 8, 16, 32). The pink cells are the elements e₁, e₁₁, e₁₅ of the 16 sedenion basis elements: the three Niemeier-gap residues."), ("What it does not show", "that those three basis elements are special in the algebra; they are the gap residues read as indices."), ("Check", "the page verifies the seven lines are a projective plane of order 2 (each pair of points on exactly one line) and computes 2^(k−3).")),
  r"""
const F=D.fano; const cnt={}; F.forEach(l=>{ for(let i=0;i<3;i++) for(let j=i+1;j<3;j++){ const k=[l[i],l[j]].sort().join(); cnt[k]=(cnt[k]||0)+1; } }); V.check('Fano plane: 21 pairs, each on one line', Object.keys(cnt).length===21&&Object.values(cnt).every(v=>v===1));
V.check('2^(k-3) planes at k=3..8: 1,2,4,8,16,32', [3,4,5,6,7,8].map(k=>2**(k-3)).join()==='1,2,4,8,16,32'); V.check('gap = {1, 11, 15}', GAP.join()==='1,11,15');
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,420), cx=190, cy=210, R=150; const pt=i=>[cx+R*Math.cos(-PI/2+i*2*PI/7), cy+R*Math.sin(-PI/2+i*2*PI/7)];
F.forEach((l,i)=>{ g.strokeStyle=V.PAL[i%8]; g.globalAlpha=.55; g.beginPath(); l.forEach((p,j)=>{ const [x,y]=pt(p-1); j?g.lineTo(x,y):g.moveTo(x,y); }); g.closePath(); g.stroke(); g.globalAlpha=1; });
for(let p=1;p<=7;p++){ const [x,y]=pt(p-1); V.dot(g,x,y,8,COL.tel); V.txt(g,'e'+p,x+(x<cx?-24:12),y+4,{f:'bold 13px system-ui'}); }
for(let k=3;k<=8;k++){ const y=60+(k-3)*52; g.fillStyle=V.PAL[(k-3)%8]; g.globalAlpha=.25; g.fillRect(420,y,W-440,40); g.globalAlpha=1; V.txt(g,`k = ${k}  ${nm[k]}`,430,y+16,{f:'bold 12px system-ui'}); V.txt(g,`${2**(k-3)} Fano plane${k===3?'':'s'}`,430,y+33,{c:css('--mut')}); }
V.txt(g,'sedenion basis e0 … e15:',420,24,{f:'bold 12px system-ui'}); for(let i=0;i<16;i++){ const x=420+(i%8)*50, y=34+Math.floor(i/8)*0; }
for(let i=0;i<16;i++){ const x=420+i*((W-440)/16); g.fillStyle=GAP.includes(i)?COL.gap:css('--line'); g.fillRect(x,30,(W-440)/16-2,16); V.txt(g,String(i),x+2,43,{f:'9px system-ui',c:GAP.includes(i)?'#fff':css('--mut')}); }
V.txt(g,'Fano plane: 7 points, 7 lines (triangles)',60,22,{f:'bold 13px system-ui'}); $('info').innerHTML='Pink: the Niemeier-gap indices {1, 11, 15} among the 16 sedenion basis elements.';
""")
V9(4, "canvas2d_tt_view4_cascade.html", "the recursive tree and the fallen composites", "A binary tree of levels k = 8, 6, 4, 2, 0 with its leaves at λₙ = 2π/γₙ, the Sedenion Equator (k = 4) dashed (panel 4).",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "sixteen leaves at the positions ±λₙ = ±2π/γₙ for the first eight Riemann zeros (computed), joined upward in pairs through levels k = 0, 2, 4, 6, 8; the dashed line is k = 4, where the zero divisors begin. Below it the edges are red: the 'fallen' cascades."), ("What it does not show", "a derived tree: the branching is the engine's schematic binary layout. Only the leaf coordinates come from the zeros."), ("Check", "λₙ = 2π/γₙ recomputed from the baked zeros; 16 leaves, 1 + 2 + 4 + 8 = 15 inner nodes.")),
  r"""
const Z=D.zeros.slice(0,8), lam=Z.map(z=>2*PI/z), leaves=lam.map(l=>-l).concat(lam).sort((a,b)=>a-b); V.check('16 leaves at ±2π/γ for 8 zeros', leaves.length===16&&leaves.every((x,i)=>i===0||x>leaves[i-1])); V.check('λ_1 = 2π/14.134725 = 0.4445', Math.abs(lam[0]-0.44450)<1e-4, lam[0]);
const cv=$('cv'), W=Math.min(900,innerWidth-40), H=420, g=V.fit(cv,W,H), X=l=>W/2+l/0.46*(W/2-50), Yk={0:370,2:290,4:210,6:130,8:50};
let level=leaves.map(l=>({x:X(l),l})); const lv=[level]; for(const k of [2,4,6,8]){ const nxt=[]; const prev=lv[lv.length-1]; for(let i=0;i<prev.length;i+=2) nxt.push({x:(prev[i].x+prev[i+1].x)/2}); lv.push(nxt); }
const ks=[0,2,4,6,8]; V.line(g,30,Yk[4],W-30,Yk[4],css('--mut'),1,[6,5]); V.txt(g,'k = 4: the Sedenion Equator (first zero divisors)',34,Yk[4]-6,{c:css('--mut')});
lv.forEach((nodes,li)=>{ if(li===0) return; nodes.forEach((n,i)=>{ const a=lv[li-1][2*i], b=lv[li-1][2*i+1], fall=ks[li]<=4; [a,b].forEach(c=>V.line(g,n.x,Yk[ks[li]],c.x,Yk[ks[li-1]],fall?COL.lau:COL.tel,1.4)); }); });
lv.forEach((nodes,li)=>nodes.forEach(n=>V.dot(g,n.x,Yk[ks[li]],li===0?3.5:5,li===0?COL.lau:ks[li]>4?COL.tel:COL.min)));
ks.forEach(k=>V.txt(g,'k='+k,6,Yk[k]+4,{f:'bold 12px system-ui'})); V.txt(g,'λₙ = 2π/γₙ (first 8 zeros, ±)',W/2,H-8,{a:'center',c:css('--mut')}); $('info').innerHTML='Blue edges above the equator, orange below (fallen composites). <b>Schematic branching; leaves computed from the zeros.</b>';
""")
V9(5, "canvas2d_tt_view5_isometric.html", "pillars and planar tiers", "Isometric tiers for k = 0, 2, 4, 6, 8 with pillars between them and the Fano heptagon in the core (panel 5).",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "five square tiers in isometric view, one for each even level, joined by four pillars; the Fano heptagon sits on the top tier. Dimensions on the sides are the Cayley–Dickson dimensions 2ᵏ."), ("What it does not show", "any computed quantity beyond the dimensions and the Fano lines; the drawing is a schematic of the tower."), ("Check", "dimensions 1, 4, 16, 64, 256 and the 7 Fano lines.")),
  r"""
V.check('dimensions at k=0,2,4,6,8', [0,2,4,6,8].map(k=>2**k).join()==='1,4,16,64,256'); V.check('7 Fano lines', D.fano.length===7);
const cv=$('cv'), W=Math.min(800,innerWidth-40), H=520, g=V.fit(cv,W,H), cx=W/2, iso=(x,y,z)=>[cx+(x-y)*.866*W*.2, 400+(x+y)*.5*W*.2*.6-z]; const ks=[0,2,4,6,8], hz=k=>k*50;
ks.forEach(k=>{ const z=hz(k)*0.9, c=[iso(-1,-1,z),iso(1,-1,z),iso(1,1,z),iso(-1,1,z)]; g.fillStyle=V.PAL[(k/2)%8]; g.globalAlpha=.2; g.beginPath(); c.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p)); g.closePath(); g.fill(); g.globalAlpha=1; g.strokeStyle=css('--fg'); g.stroke(); const [lx,ly]=iso(1,1,z); V.txt(g,`k=${k}  dim ${2**k}`,lx+8,ly+4,{f:'bold 12px system-ui'}); });
for(const [sx,sy] of [[-1,-1],[1,-1],[1,1],[-1,1]]){ const a=iso(sx,sy,hz(0)*.9), b=iso(sx,sy,hz(8)*.9); V.line(g,a[0],a[1],b[0],b[1],css('--mut'),3); }
const topz=hz(8)*.9, pt=i=>iso(.7*Math.cos(-PI/2+i*2*PI/7),.7*Math.sin(-PI/2+i*2*PI/7),topz); D.fano.forEach((l,i)=>{ g.strokeStyle=V.PAL[i%8]; g.beginPath(); l.forEach((p,j)=>{ const q=pt(p-1); j?g.lineTo(...q):g.moveTo(...q); }); g.closePath(); g.stroke(); }); for(let p=0;p<7;p++){ const q=pt(p); V.dot(g,q[0],q[1],4,COL.tel); }
V.txt(g,'tiers k = 0, 2, 4, 6, 8; the Fano heptagon on the top tier',20,22,{f:'bold 13px system-ui'}); $('info').innerHTML='<b>Schematic.</b> The tier spacing is arbitrary; the dimensions and the Fano lines are the engine\u2019s.';
""")
V9(6, "canvas2d_tt_view6_explicit.html", "the explicit formula as an interference pattern", "ψ(x) built from n zeros, as an image: the error of the n-zero sum against the exact count, for x = 2 … 100 (panel 6).",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "columns: the number of zeros included (0 … 100); rows: x from 2 to 100. The grey level is ψₙ(x) − ψ(x), the explicit-formula sum with n zero pairs minus the exact Chebyshev function ψ(x) = Σ_{p^m ≤ x} ln p. The stripes are the oscillating terms x^ρ/ρ; they cancel the steps of ψ as n grows."), ("What it does not show", "π(x) itself (ψ is the formula's natural object; π follows from it); the first 100 zeros are computed by mpmath."), ("Check", "the page computes ψ exactly by sieving and the n-zero sums from the baked zeros and checks that the mean absolute error falls as zeros are added (n = 0, 5, 20, 100).")),
  r"""
const Z=D.zeros, X0=2, X1=100, xs=[]; for(let x=X0;x<=X1;x+=.25) xs.push(x+.001); const ps=V.sieve(100); const psi=x=>{ let s=0; for(const p of ps){ for(let q=p;q<=x;q*=p) s+=Math.log(p); } return s; };
const term=(x,g)=>2*Math.sqrt(x)*(.5*Math.cos(g*Math.log(x))+g*Math.sin(g*Math.log(x)))/(.25+g*g); const base=x=>x-Math.log(2*PI)-.5*Math.log(1-1/(x*x));
const err=xs.map(x=>{ const out=[]; let s=base(x); const ex=psi(x); out.push(s-ex); for(let n=0;n<Z.length;n++){ s-=term(x,Z[n]); out.push(s-ex); } return out; });
const mae=n=>err.reduce((a,e)=>a+Math.abs(e[n]),0)/err.length; const m=[0,5,20,100].map(mae); V.check('mean |ψₙ − ψ| falls as zeros are added', m[0]>m[1]&&m[1]>m[2]&&m[2]>m[3], m.map(v=>v.toFixed(2)).join(' > '));
const cv=$('cv'), W=Math.min(900,innerWidth-40), H=380, g=V.fit(cv,W,H), cw=(W-70)/101, rh=(H-50)/xs.length; for(let i=0;i<xs.length;i++) for(let n=0;n<=100;n++){ const v=Math.max(-1,Math.min(1,err[i][n]/4)), c=Math.round(128+v*127); g.fillStyle=`rgb(${c},${c},${c})`; g.fillRect(60+n*cw,30+i*rh,cw+.5,rh+.5); }
V.txt(g,'columns: zeros included (0…100) · rows: x = 2 … 100 · grey: ψₙ(x) − ψ(x), clipped at ±4',10,18,{f:'bold 12px system-ui'}); V.txt(g,'x=2',20,44,{f:'10px system-ui',c:css('--mut')}); V.txt(g,'x=100',14,H-12,{f:'10px system-ui',c:css('--mut')});
$('info').innerHTML=`Mean |error| with 0, 5, 20, 100 zeros: ${m.map(v=>v.toFixed(2)).join(', ')}.`;
""")
V9(7, "canvas2d_tt_view7_shells.html", "shells at the quaternion level", "Sixteen circles, one per 22.5° step, with the four quaternion units on the axes (panel 7: 'shell architecture and critical transition line at quaternions (k = 2)').",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "sixteen circles of equal radius, each passing through the origin with its centre at angle j × 22.5°; they overlap in a rosette. The four points on the axes are the quaternion units ±1, ±i marks of level k = 2 (σ = ½)."), ("What it does not show", "a gravastar or any physical shell: the panel's title speaks of one, but nothing in the engine computes a shell. This is a geometric drawing of the 16-fold angular quantum, and is labelled so."), ("Check", "16 circles × 22.5° = 360°; each circle passes through the origin.")),
  r"""
V.check('16 steps of 22.5 degrees close the circle', 16*22.5===360); const cv=$('cv'), S=Math.min(620,innerWidth-40), g=V.fit(cv,S,S), cx=S/2, cy=S/2, R=S*.2; let thru=true;
for(let j=0;j<16;j++){ const a=j*PI/8, x=cx+R*Math.cos(a), y=cy-R*Math.sin(a); if(Math.abs(Math.hypot(x-cx,y-cy)-R)>1e-9) thru=false; g.strokeStyle=V.PAL[j%8]; g.globalAlpha=.7; g.beginPath(); g.arc(x,y,R,0,2*PI); g.stroke(); g.globalAlpha=1; }
V.check('each circle passes through the origin', thru); [[1,0,'1'],[0,1,'i'],[-1,0,'−1'],[0,-1,'−i']].forEach(([a,b,t])=>{ V.dot(g,cx+2*R*a,cy-2*R*b,6,COL.min); V.txt(g,t,cx+2*R*a*1.12-4,cy-2*R*b*1.12+4,{f:'bold 13px system-ui'}); }); V.txt(g,'k = 2 (ℍ, σ = ½): the four units on the axes',20,22,{f:'bold 13px system-ui'}); $('info').innerHTML='<b>Geometric drawing, no shell is computed.</b>';
""")
V9(8, "canvas2d_tt_view8_roots.html", "the root structure of T₂₅₆", "Levels k = 3 … 8 as rows of 2^(k−3) Fano planes, joined to their parents, with the mirror image below (panel 8: '32 interlocking Fano planes … negative space conjugate').",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "a diamond: the row for level k holds 2^(k−3) points (1, 2, 4, 8, 16, 32 at k = 3 … 8), each joined to the two points below it; the same diagram is mirrored beneath, the 'negative space' of the panel. At k = 8 there are 32 Fano planes, the T₂₅₆ count."), ("What it does not show", "an interlocking of planes as a computed object; the rows and joins are the doubling pattern, the 'conjugate' mirror is a drawing."), ("Check", "2^(k−3) = 1, 2, 4, 8, 16, 32 and 32 × 8 = 256.")),
  r"""
V.check('32 Fano planes at k=8', 2**(8-3)===32); V.check('32 x 8 = 256 = 2^8', 32*8===256); const cv=$('cv'), W=Math.min(900,innerWidth-40), H=520, g=V.fit(cv,W,H), mid=H/2;
const rows=[3,4,5,6,7,8].map(k=>Array.from({length:2**(k-3)},(_,i)=>({x:W/2+((i+.5)/2**(k-3)-.5)*(W-80)*(.25+.75*(k-3)/5)}))); const Y=(r,s)=>mid+s*(30+r*38);
[1,-1].forEach(s=>{ rows.forEach((row,r)=>{ row.forEach((n,i)=>{ if(r>0){ const p=rows[r-1][i>>1]; V.line(g,p.x,Y(r-1,s),n.x,Y(r,s),s>0?COL.tel:COL.lau,1); } }); }); rows.forEach((row,r)=>row.forEach(n=>V.dot(g,n.x,Y(r,s),r===5?3:4,s>0?COL.tel:COL.lau))); });
rows.forEach((row,r)=>V.txt(g,`k=${r+3}: ${row.length}`,8,Y(r,1)+4,{f:'11px system-ui'})); V.txt(g,'rows of 2^(k−3) Fano planes; below the line, its mirror',W/2,18,{a:'center',f:'bold 13px system-ui'}); $('info').innerHTML='<b>Doubling pattern drawn twice (a mirror); the counts are 2^(k−3).</b>';
""")
V9(9, "canvas2d_tt_view9_canopy.html", "the canopy and the roots", "Branches labelled ℍ, 𝕆, ℂ with the real numbers as leaves, T₂₅₆ as the root anchor (panel 9: 'Symbolic representation of visible canopy').",
  """<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  A(("What it shows", "a tree drawn from the trunk (the root anchor T₂₅₆) upward through the quaternion and octonion branches to complex branches and real leaves; the leaves are the primes below 100, one per tip. The roots below are the same tree mirrored, 'subterranean'."), ("What it does not show", "a computed tree. The panel is symbolic by its own title; the only data are the 25 primes below 100, drawn as leaves."), ("Check", "25 primes below 100.")),
  r"""
const ps=V.sieve(100); V.check('25 primes below 100', ps.length===25); const cv=$('cv'), W=Math.min(800,innerWidth-40), H=560, g=V.fit(cv,W,H), gy=370, tx=W/2; g.fillStyle=css('--line'); g.fillRect(0,gy,W,H-gy);
let li=0; function branch(x,y,len,ang,depth,lab){ const x2=x+len*Math.cos(ang), y2=y-len*Math.sin(ang); V.line(g,x,y,x2,y2,css('--fg'),Math.max(1,depth*1.6)); if(depth===0){ const p=ps[li++%ps.length]; V.dot(g,x2,y2,4,V.PAL[(p%16>>1)%8]); return; } branch(x2,y2,len*.68,ang+.42,depth-1); branch(x2,y2,len*.68,ang-.42,depth-1); }
V.line(g,tx,gy,tx,gy-120,css('--fg'),7); branch(tx,gy-120,95,PI/2+.5,3); branch(tx,gy-120,95,PI/2-.5,3); branch(tx,gy-120,80,PI/2,3);
V.dot(g,tx,gy,9,css('--fg')); V.txt(g,'T₂₅₆ root anchor',tx+14,gy+4,{f:'bold 12px system-ui'}); V.txt(g,'ℍ quaternion branches',20,gy-110,{c:css('--mut')}); V.txt(g,'𝕆 octonion branches',20,gy-190,{c:css('--mut')}); V.txt(g,'ℂ complex branches',20,gy-260,{c:css('--mut')}); V.txt(g,'ℝ real leaves = the primes below 100',20,gy-330,{c:css('--mut')});
function root(x,y,len,ang,depth){ const x2=x+len*Math.cos(ang), y2=y+len*Math.sin(ang); V.line(g,x,y,x2,y2,css('--fg'),Math.max(1,depth*1.4)); if(depth>0){ root(x2,y2,len*.72,ang+.45,depth-1); root(x2,y2,len*.72,ang-.45,depth-1); } } root(tx,gy,50,PI/2+.6,3); root(tx,gy,50,PI/2-.6,3); root(tx,gy,50,PI/2,3); V.txt(g,'earthly roots (the mirror)',20,gy+30,{c:css('--mut')});
$('info').innerHTML='<b>Symbolic.</b> Only the leaves carry data (25 primes below 100).';
""")
emit(HERE, "two_trees", "The Two Trees gallery", "Telperion (the primes) and Laurelin (the factors): pictures of the computed facts, and the nine views of the AbrikosovTree header image. The author's own renders of the zero tree are in the <a href=\"" + AT + "\">AbrikosovTree atlas gallery</a>.", "tt_data.js", "TTDATA", pages, SOURCES, REFS)
