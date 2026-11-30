"""gallery/nightmare_group/build_pages.py -- six pages of the Nightmare Group gallery (the Monster and its 70 siblings). Run: python3 gallery/nightmare_group/build_pages.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from build_visual_pages import emit
GH = "https://github.com/michaelrendier/ValaQuenta/blob/main/"
SOURCES = [(GH + "engines/number_theory_and_crypto/nightmare_group/maths.py", "nightmare_group/maths.py", "the functions every page recomputes (schellekens_census, slot_map, theta_niemeier, monster_order_from_degrees, heegner_j_values, fermat_curve_counts)"),
           (GH + "engines/number_theory_and_crypto/nightmare_group/data.py", "nightmare_group/data.py", "the cited tables (Schellekens' 71 entries, the 194 Monster degrees)"),
           (GH + "tests/test_nightmare_group.py", "tests/test_nightmare_group.py", "the 30 tests, including the specimen tests that perturb the cited data"),
           (GH + "wiki/nightmare_group.md", "wiki/nightmare_group.md", "the API page with the computed values"),
           ("https://github.com/michaelrendier/FourthAgePapers/tree/main/MonsterSiblings", "FourthAgePapers/MonsterSiblings", "the earlier engine and paper this engine re-measures")]
REFS = [("A. N. Schellekens (1993), Meromorphic c = 24 conformal field theories, Commun. Math. Phys. 153, 159; arXiv:hep-th/9205072 (the 71 entries; table read 2026-11-30).", "https://arxiv.org/abs/hep-th/9205072"),
        ("J. van Ekeren, S. Möller, N. R. Scheithauer (2017), Construction and classification of holomorphic vertex operator algebras, arXiv:1507.08142 (entry 62 corrected).", "https://arxiv.org/abs/1507.08142"),
        ("OEIS A001379, the degrees of the irreducible representations of the Monster.", "https://oeis.org/A001379"),
        ("V. Tatitscheff (2019), A short introduction to Monstrous Moonshine, arXiv:1902.03118.", "https://arxiv.org/abs/1902.03118"),
        ("A. Weil (1949), Numbers of solutions of equations in finite fields, Bull. AMS 55 (the bound used on the Fermat page; cited, not re-read).", None)]
def A(*kv): return list(kv)
pages = []
# ---------------------------------------------------------------- 1 the 71
pages.append(dict(fname="canvas2d_ng_grid.html", title="The 71 weight-one structures, ordered by r = (N − 24)/24",
  sub="Schellekens' list of the holomorphic vertex operator algebras of central charge 24: the moonshine module, the Leech lattice, 23 Niemeier lattices, 46 more.",
  body="""<div class="card"><div class="row"><label>order by <select id="ord"><option value="r">r = (N − 24)/24</option><option value="no">entry number</option><option value="N">N = dim V₁</option></select></label>
<span id="leg"></span></div><canvas id="cv"></canvas><div class="info" id="info">Move over a cell.</div></div>""",
  about=A(("What it shows", "each of the 71 entries as one cell, coloured by kind: the moonshine module V♮ (V₁ = 0, automorphism group the Monster), the Leech lattice VOA, the 23 Niemeier lattice VOAs, and the remaining siblings. The cell is placed by r = (N − 24)/24, which is the Coxeter number for a lattice entry."),
          ("What it does not show", "a map of the 71 onto anything about the Fermat equation. r is a number defined from N alone; this page does not claim what it means."),
          ("Check", "the page recomputes dim V₁ from the listed algebras (Lie algebra dimensions) and the very strange formula h∨/k = (N − 24)/24 for each of the 69 non-abelian entries, and counts 24 lattice entries and 47 others."),
          ("Cited table", "the 71 rows are Schellekens (1993) Table 1 with the correction of entry 62; the engine's tests perturb a multiplicity and are caught.")),
  script=r"""
const R=D.rows, kcol={moonshine:'#9b59b6',leech:'#2e9b5a',lattice:'#3b6fd8',sibling:'#d9622b'};
const lieDim=(t,n)=>({A:n*(n+2),B:n*(2*n+1),C:n*(2*n+1),D:n*(2*n-1),E:{6:78,7:133,8:248}[n],F:52,G:14,U:1}[t]);
const dual=(t,n)=>({A:n+1,B:2*n-1,C:n+1,D:2*n-2,E:{6:12,7:18,8:30}[n],F:9,G:4}[t]);
let dimOk=0,strOk=0,na=0;
for(const x of R){ if(x.comp.length&&x.comp[0][0]!=='U'){ na++; let d=0,ok=true; for(const [t,n,k,m] of x.comp){ d+=m*lieDim(t,n); if(Math.abs(dual(t,n)/k-(x.N-24)/24)>1e-9) ok=false; } if(d===x.N) dimOk++; if(ok) strOk++; } }
V.check('69 non-abelian entries', na===69, na); V.check('dim V1 = N for all', dimOk===69, dimOk); V.check('very strange formula for all', strOk===69, strOk);
const nl=R.filter(x=>x.kind==='lattice'||x.kind==='leech').length; V.check('24 lattice entries (23 Niemeier + Leech)', nl===24, nl); V.check('47 others (moonshine + 46)', R.length-nl===47, R.length-nl);
$('leg').innerHTML=Object.entries({moonshine:'V♮ (Monster)',leech:'Leech lattice',lattice:'Niemeier lattice',sibling:'other sibling'}).map(([k,v])=>`<span class="sw" style="background:${kcol[k]}"></span>${v}`).join('');
const cv=$('cv'), W=Math.min(940,innerWidth-40), cols=Math.floor(W/84), cw=W/cols, ch=64; let order=[];
function draw(){ const key=$('ord').value; order=R.slice().sort((a,b)=>a[key]-b[key]||a.no-b.no); const rows=Math.ceil(order.length/cols), g=V.fit(cv,W,rows*ch+4);
  order.forEach((x,i)=>{ const cx=(i%cols)*cw, cy=Math.floor(i/cols)*ch; g.fillStyle=kcol[x.kind]; g.globalAlpha=.85; g.fillRect(cx+2,cy+2,cw-4,ch-4); g.globalAlpha=1;
    V.txt(g,'#'+x.no,cx+8,cy+20,{c:'#fff',f:'bold 13px system-ui'}); V.txt(g,'N='+x.N,cx+8,cy+38,{c:'#fff',f:'11px system-ui'}); V.txt(g,'r='+(Number.isInteger(x.r)?x.r:x.r.toFixed(2)),cx+8,cy+54,{c:'#fff',f:'11px system-ui'}); }); }
V.tip(cv,(mx,my)=>{ const i=Math.floor(my/ch)*cols+Math.floor(mx/cw); const x=order[i]; return x?`<b>#${x.no} ${x.label}</b><br>N = dim V₁ = ${x.N}, r = ${x.r}<br>${x.kind}`:null; });
$('ord').onchange=draw; draw();
"""))
# ---------------------------------------------------------------- 2 the ring
pages.append(dict(fname="canvas2d_ng_ring.html", title="The slot ring: the 71 entries placed modulo 16",
  sub="Each entry sits on the residue of r = (N − 24)/24 modulo 16; the Niemeier lattices miss {1, 11, 15} and the siblings fill them.",
  body="""<div class="card"><canvas id="cv"></canvas><div class="info" id="info">Move over a residue.</div></div>""",
  about=A(("What it shows", "sixteen slots on a circle. A dot is an entry with an integer r: blue for a lattice entry, orange for a sibling, green the Leech lattice (r = 0), purple the moonshine module (r = −1, the same slot as 15). Red-ringed slots are the Niemeier gap {1, 11, 15}, the residues of the Coxeter numbers that no Niemeier lattice reaches."),
          ("What it does not show", "that 16 is special: the same placement completes every modulus up to 18 (the engine's slot_scan, a table in the wiki page), and 12 entries have a half-integer r and no integer slot. Read as an arithmetic fact about the list, not as a map of the Fermat equation, which is open."),
          ("Check", "the page recomputes each entry's residue from its N and compares the entries on each slot with the engine's slot map.")),
  script=r"""
const R=D.rows.filter(x=>Number.isInteger(x.r)); const slot=x=>((x.r%16)+16)%16, by={}; for(let k=0;k<16;k++) by[k]={lat:[],sib:[]};
R.forEach(x=>{ (x.kind==='sibling'||x.kind==='moonshine'?by[slot(x)].sib:by[slot(x)].lat).push(x.no); });
let ok=true; for(let k=0;k<16;k++){ const e=D.slot16[k]; const a=by[k].lat.slice().sort((p,q)=>p-q).join(), b=e.lattice.slice().sort((p,q)=>p-q).join(), c=by[k].sib.slice().sort((p,q)=>p-q).join(), d=e.non_lattice.slice().sort((p,q)=>p-q).join(); if(a!==b||c!==d) ok=false; }
V.check('slot of every entry equals the engine slot map', ok); const gapOk=[1,11,15].every(k=>by[k].lat.length===0); V.check('no Niemeier lattice on 1, 11, 15', gapOk);
V.check('12 half-integer entries have no integer slot', D.rows.length-R.length===12, D.rows.length-R.length);
const cv=$('cv'), S=Math.min(640,innerWidth-40), g=V.fit(cv,S,S), cx=S/2, cy=S/2, Rr=S*.36; const pos=k=>{ const a=-PI/2+k*2*PI/16; return [cx+Rr*Math.cos(a),cy+Rr*Math.sin(a),a]; };
g.strokeStyle=css('--line'); g.beginPath(); g.arc(cx,cy,Rr,0,2*PI); g.stroke();
for(let k=0;k<16;k++){ const [x,y,a]=pos(k); const gap=[1,11,15].includes(k); if(gap){ g.strokeStyle='#d6336c'; g.lineWidth=2; g.beginPath(); g.arc(x,y,16,0,2*PI); g.stroke(); g.lineWidth=1; }
  V.dot(g,x,y,5,css('--mut')); V.txt(g,String(k),cx+(Rr+34)*Math.cos(a),cy+(Rr+34)*Math.sin(a),{a:'center',b:'middle',f:'bold 14px system-ui'});
  const col=(n,c,off)=>{ for(let i=0;i<n;i++){ const rr=Rr-30-off-i*9; V.dot(g,cx+rr*Math.cos(a),cy+rr*Math.sin(a),3.6,c); } };
  col(by[k].lat.length,'#3b6fd8',0); col(by[k].sib.length,'#d9622b',by[k].lat.length*9+4); }
V.dot(g,cx,cy,0,'#000'); V.txt(g,'inner dots: lattice (blue), then siblings (orange); red ring = Niemeier gap',cx,S-8,{a:'center',c:css('--mut')});
V.tip(cv,(mx,my)=>{ for(let k=0;k<16;k++){ const [x,y]=pos(k); const dx=mx-x,dy=my-y, ang=Math.atan2(my-cy,mx-cx), a2=-PI/2+k*2*PI/16; if(Math.hypot(mx-cx,my-cy)>Rr-150 && Math.hypot(mx-cx,my-cy)<Rr+45 && Math.abs(Math.atan2(Math.sin(ang-a2),Math.cos(ang-a2)))<.15) return `<b>slot ${k}</b>${[1,11,15].includes(k)?' (Niemeier gap)':''}<br>lattice entries: ${by[k].lat.join(', ')||'none'}<br>siblings: ${by[k].sib.join(', ')||'none'}`; } return null; });
"""))
# ---------------------------------------------------------------- 3 theta
pages.append(dict(fname="canvas2d_ng_theta.html", title="Theta of a Niemeier lattice and the universal dim V₂ = 196884",
  sub="θ = E₄³ + (R − 720)Δ for a lattice with R roots; divided by η²⁴ it gives J + N, whose q¹ coefficient is 196884 whatever R is.",
  body="""<div class="card"><div class="row"><label>lattice <select id="sel"></select></label><span id="rd"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div></div>""",
  about=A(("What it shows", "the first theta coefficients of the chosen lattice (the number of lattice vectors of norm 0, 2, 4, 6, 8 divided by 1, then the roots R, …) and the character of its lattice VOA: 1, N = R + 24, 196884, 21493760. The 196884 does not depend on the lattice."),
          ("What it does not show", "the Monster acting on anything; the Leech lattice (R = 0) has 196560 vectors of minimal norm 4, the kissing number, and the engine's moonshine module has the same 196884."),
          ("Check", "the page builds E₄, Δ and η⁻²⁴ as power series in q, forms θ and the character, and compares both with the engine's output for all 24 lattices.")),
  script=r"""
const Nn=7, sig3=n=>{let s=0;for(let d=1;d<=n;d++)if(n%d===0)s+=d**3;return s;}; const mulS=(a,b)=>{const c=Array(Nn).fill(0);for(let i=0;i<Nn;i++)for(let j=0;i+j<Nn;j++)c[i+j]+=a[i]*b[j];return c;};
const E4=[1,...Array.from({length:Nn-1},(_,i)=>240*sig3(i+1))]; let prod=[1,...Array(Nn-1).fill(0)]; for(let n=1;n<Nn;n++){ const f=Array(Nn).fill(0); f[0]=1; f[n]=-1; for(let k=0;k<24;k++) prod=mulS(prod,f); }  // prod(1-q^n)^24
const Delta=[0,...prod.slice(0,Nn-1)]; let inv=[1,...Array(Nn-1).fill(0)]; for(let n=1;n<Nn;n++){ const f=Array(Nn).fill(0); f[0]=1; for(let m=n;m<Nn;m+=n) f[m]=1; for(let k=0;k<24;k++) inv=mulS(inv,f); }  // 1/prod
const E43=mulS(mulS(E4,E4),E4); const theta=R=>E43.map((c,i)=>c+(R-720)*Delta[i]);
const sel=$('sel'), keys=Object.keys(D.theta).map(Number).sort((a,b)=>a-b); sel.innerHTML=keys.map(R=>`<option value="${R}">${D.theta[R].label}  (R=${R})</option>`).join('');
let all=true, v2=true; for(const R of keys){ const t=theta(R), ch=mulS(t,inv); const e=D.theta[R]; for(let i=0;i<5;i++) if(t[i]!==e.theta[i]) all=false; for(let i=0;i<4;i++) if(ch[i+0]!==e.chi[i]) all=false; if(ch[2]!==196884) v2=false; }
V.check('theta and character equal the engine for all 24 lattices', all); V.check('q^1 coefficient 196884 for every lattice', v2); V.check('Leech kissing number', theta(0)[2]===D.kiss && D.kiss===196560, theta(0)[2]);
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,300);
function draw(){ const R=+sel.value, t=theta(R), ch=mulS(t,inv); g.clearRect(0,0,W,300); const lab=['norm 0','norm 2','norm 4','norm 6','norm 8'];
  const vals=t.slice(0,5), mx=Math.log10(Math.max(...vals)+1); vals.forEach((v,i)=>{ const h=Math.log10(v+1)/mx*210, x=40+i*100; g.fillStyle='#3b6fd8'; g.fillRect(x,250-h,60,h); V.txt(g,String(v),x+30,244-h,{a:'center',f:'12px system-ui'}); V.txt(g,lab[i],x+30,270,{a:'center',c:css('--mut')}); });
  V.txt(g,'theta coefficients (log scale)',40,18,{f:'bold 13px system-ui'});
  const cs=ch.slice(0,4); V.txt(g,'character of the lattice VOA, from q^-1:  '+cs.map(V.fmtBig).join(',  ')+',  …',540,40,{f:'bold 13px system-ui'}); V.txt(g,'q^-1: 1 (vacuum) · q^0: N = R + 24 = '+(R+24)+' (= dim V₁) · q^1: 196884 for every lattice',540,64,{c:css('--mut')});
  $('rd').innerHTML=`<span class="tag">R = ${R}</span><span class="tag">N = ${R+24}</span>`; $('info').innerHTML=`Theta: ${vals.join(', ')}. J + N = ${cs.map(V.fmtBig).join(', ')}. ${R===0?'The Leech lattice: 196560 vectors of norm 4.':''}`; }
sel.onchange=draw; draw();
"""))
# ---------------------------------------------------------------- 4 degrees
pages.append(dict(fname="canvas2d_ng_degrees.html", title="The Monster from its 194 degrees, and the supersingular primes",
  sub="The sum of the squares of the 194 irreducible degrees is the order of the Monster; its 15 prime factors are the primes with genus-0 X₀⁺(p).",
  body="""<div class="card"><canvas id="cv"></canvas><div class="info" id="info"></div><canvas id="cv2" style="margin-top:12px"></canvas></div>""",
  about=A(("What it shows", "top: the 194 degrees sorted (log scale); the page sums their squares and prints the result and its prime factorisation. Bottom: for each prime up to 300 the genus of X₀⁺(p) computed by the engine; the primes where it is 0 are marked."),
          ("What it does not show", "any reason the two lists agree; the agreement is the computed fact (the supersingular primes, Ogg)."),
          ("Check", "the page sums squares in exact integers (BigInt), compares with the engine's order, factors it by trial division, and compares the 15 primes with the genus-zero primes baked from the engine. The degrees are the cited OEIS A001379 list.")),
  script=r"""
const deg=D.degrees; let s=0n; deg.forEach(d=>s+=BigInt(d)*BigInt(d)); const degN=deg.map(Number); V.check('194 degrees', deg.length===194, deg.length); V.check('sum of squares = order (exact)', s.toString()===D.order);
let m=s; const fac={}; for(const p of V.sieve(100)){ while(m%BigInt(p)===0n){ m/=BigInt(p); fac[p]=(fac[p]||0)+1; } } V.check('factors completely over the primes below 100', m===1n);
const fp=Object.keys(fac).map(Number); V.check('15 prime factors equal the engine', fp.join()===D.primes15.join(), fp.length);
const ge=Object.entries(D.genus).filter(([p,gv])=>Math.abs(gv)<1e-9).map(([p])=>+p).sort((a,b)=>a-b); V.check('genus-0 primes equal the factor primes', ge.join()===fp.join(), ge.length);
const W=Math.min(900,innerWidth-40), cv=$('cv'), g=V.fit(cv,W,240), sd=degN.slice().sort((a,b)=>a-b), mx=Math.log10(sd[sd.length-1]);
sd.forEach((d,i)=>{ const x=30+i*(W-40)/sd.length, h=Math.log10(d)/mx*180; g.fillStyle='#3b6fd8'; g.fillRect(x,215-h,Math.max(1,(W-40)/sd.length-1),h); }); V.txt(g,'194 degrees, sorted, log scale (largest '+V.fmtBig(deg.slice().sort((a,b)=>BigInt(a)<BigInt(b)?-1:1)[193])+')',30,16,{f:'bold 13px system-ui'});
$('info').innerHTML=`Σ χ(1)² = <b>${V.fmtBig(s.toString())}</b><br>= ${fp.map(p=>p+(fac[p]>1?'<sup>'+fac[p]+'</sup>':'')).join(' · ')}`;
const cv2=$('cv2'), g2=V.fit(cv2,W,200), ps=Object.keys(D.genus).map(Number).sort((a,b)=>a-b), gm=Math.max(...Object.values(D.genus));
ps.forEach((p,i)=>{ const x=30+i*(W-40)/ps.length, h=D.genus[p]/gm*140, z=Math.abs(D.genus[p])<1e-9; g2.fillStyle=z?'#d6336c':'#9aa4c4'; g2.fillRect(x,170-Math.max(h,z?8:0),Math.max(2,(W-40)/ps.length-2),Math.max(h,z?8:0)); if(z) V.txt(g2,String(p),x+2,186,{f:'10px system-ui',c:'#d6336c'}); });
V.txt(g2,'genus of X₀⁺(p) for each prime p < 300; pink = genus 0 (the Monster primes)',30,16,{f:'bold 13px system-ui'});
"""))
# ---------------------------------------------------------------- 5 heegner
pages.append(dict(fname="canvas2d_ng_heegner.html", title="Heegner numbers and the values of j",
  sub="The nine imaginary quadratic fields of class number one; j at each is an integer, a perfect cube.",
  body="""<div class="card"><table id="tb"></table><canvas id="cv" style="margin-top:10px"></canvas><div class="info" id="info"></div></div>""",
  about=A(("What it shows", "the nine fundamental discriminants of class number 1 (found by counting reduced binary quadratic forms), and j(τ) at each, an integer which is a perfect cube: −640320³ for D = −163. The bar chart is log |j|."),
          ("What it does not show", "a link to the Monster beyond j itself: j − 744 = q⁻¹ + 196884q + … is the Monster's character series, which is what the other pages compute."),
          ("Check", "the page counts reduced forms to find the discriminants of class number 1 up to 200 (it finds exactly nine), and takes the integer cube root of each baked j with BigInt. The value e^{π√163} − 640320³ − 744 = −7.5 × 10⁻¹³ is computed by the engine in 60-digit arithmetic; it needs more digits than a browser has, so it is shown, not recomputed.")),
  script=r"""
const isFund=d=>{ const m=-d; const mod4=((d%4)+4)%4; if(mod4===1) return sqfree(m); if(mod4===0){ const q=d/4, q4=((q%4)+4)%4; return (q4===2||q4===3)&&sqfree(Math.abs(q)); } return false; };
const sqfree=n=>{ for(let p=2;p*p<=n;p++) if(n%(p*p)===0) return false; return true; };
const classNo=d=>{ let h=0; for(let a=1;a*a<=-d/3+1;a++) for(let b=-a+1;b<=a;b++){ if((b*b-d)%(4*a)) continue; const c=(b*b-d)/(4*a); if(c<a) continue; if(a===c&&b<0) continue; h++; } return h; };
const found=[]; for(let d=-3;d>=-200;d--) if(isFund(d)&&classNo(d)===1) found.push(d); V.check('nine class-number-one discriminants up to 200', found.length===9, found.join());
V.check('they equal the engine list', found.slice().sort((a,b)=>b-a).join()===D.heegner.map(x=>x.D).sort((a,b)=>b-a).join());
const icbrt=n=>{ const neg=n<0n; let x=neg?-n:n; let lo=0n, hi=1n; while(hi*hi*hi<=x) hi*=2n; while(lo<hi){ const mid=(lo+hi)/2n; if(mid*mid*mid<x) lo=mid+1n; else hi=mid; } return {c:lo, exact:lo*lo*lo===x, neg}; };
let cubes=true; $('tb').innerHTML='<tr><th>D</th><th>j</th><th>cube root</th></tr>'+D.heegner.map(h=>{ const r=icbrt(BigInt(h.j)); if(!r.exact) cubes=false; return `<tr><td>${h.D}</td><td class="mono">${V.fmtBig(h.j)}</td><td class="mono">${r.neg?'−':''}${r.c}</td></tr>`; }).join('');
V.check('every j is a perfect cube', cubes);
const cv=$('cv'), W=Math.min(900,innerWidth-40), g=V.fit(cv,W,220), n=D.heegner.length; D.heegner.forEach((h,i)=>{ const v=Math.log10(Math.abs(Number(h.j))+1), x=40+i*(W-60)/n, hh=v/18*170; g.fillStyle='#d9622b'; g.fillRect(x,190-hh,(W-60)/n-12,hh); V.txt(g,'D='+h.D,x,206,{f:'11px system-ui'}); });
V.txt(g,'log10 |j(τ)|, D = −3 … −163',40,16,{f:'bold 13px system-ui'});
$('info').innerHTML=`e<sup>π√163</sup> − 640320³ − 744 = ${(D.e_resid??-7.5e-13).toExponential(2)} (computed to 60 digits by the engine)`;
"""))
# ---------------------------------------------------------------- 6 fermat
pages.append(dict(fname="canvas2d_ng_fermat.html", title="Fermat curves over finite fields, and the Fermat cubic",
  sub="Points on xⁿ + yⁿ = zⁿ mod p against the Weil band, the primes with no solution, and the trace of the conductor-27 curve.",
  body="""<div class="card"><div class="row"><label>n <select id="n"><option>3</option><option>4</option><option>5</option></select></label><span id="rd"></span></div><canvas id="cv"></canvas><div class="info" id="info"></div>
<canvas id="cv2" style="margin-top:12px"></canvas><div class="info" id="info2"></div></div>""",
  about=A(("What it shows", "top: for each prime p the number of projective points N on xⁿ + yⁿ = zⁿ over F_p, as its difference N − (p + 1) from the generic count, inside the Weil band ±2g√p (g = (n−1)(n−2)/2). Red marks a prime with no solution with xyz ≠ 0 (the exceptional primes; none beyond the Weil threshold). Bottom: the trace a_p of the Fermat cubic (the elliptic curve of conductor 27) inside ±2√p; it is 0 for every p ≡ 2 mod 3."),
          ("What it does not show", "that the Fermat equation defines the primes, or a link to the Monster; this is the Fermat side of the engine, shown as it computes."),
          ("Check", "the page counts the solutions by brute force for every prime up to 130, compares with the engine, and counts the points of y² + y = x³ − 7 for a_p (every p ≤ 200 except 3).")),
  script=r"""
const cnt=(p,n)=>{ const pw=new Array(p).fill(0); for(let x=0;x<p;x++){ let v=1; for(let i=0;i<n;i++) v=(v*x)%p; pw[x]=v; } const h={}; pw.forEach(v=>h[v]=(h[v]||0)+1); let c=0; for(let a=0;a<p;a++){ const t=((1-pw[a])%p+p)%p; c+=h[t]||0; } return c; };
let ok=true; for(const n of [3,4,5]) for(const [p,aff] of D.fermat[n].counts) if(cnt(p,n)!==aff) ok=false; V.check('affine counts equal the engine for n=3,4,5 and p<=130', ok);
const infPts=(p,n)=>{ let c=0; for(let t=0;t<p;t++){ let v=1; for(let i=0;i<n;i++) v=(v*t)%p; if((v+1)%p===0) c++; } return c; };   // points with z=0: (t:1:0), t^n = -1
const exc=(n)=>D.fermat[n].counts.filter(([p,aff])=>{ /* solutions with xyz != 0: aff minus the points with x=0 or y=0 */ let b=0; for(let y=0;y<p;y++){ let v=1; for(let i=0;i<n;i++) v=(v*y)%p; if(v===1) b++; } return aff-2*b<=0; }).map(([p])=>p);
let eok=true; for(const n of [3,4,5]) if(exc(n).join()!==D.fermat[n].exceptional.filter(p=>p<=130).join()) eok=false; V.check('exceptional primes equal the engine (p<=130)', eok);
const ap=p=>{ let c=1; for(let x=0;x<p;x++) for(let y=0;y<p;y++) if((y*y+y-x*x*x+7)%p===0) c++; return p+1-c; }; let aok=true; for(const [p,a] of D.cubic){ if(p>200) continue; if(ap(p)!==a) aok=false; if(p%3===2&&a!==0) aok=false; } V.check('a_p of the Fermat cubic equals the engine; zero for p = 2 mod 3', aok);
const W=Math.min(900,innerWidth-40), cv=$('cv'), cv2=$('cv2');
function draw(){ const n=+$('n').value, G=D.fermat[n].genus, rows=D.fermat[n].counts, g=V.fit(cv,W,260), pm=rows[rows.length-1][0], ex=exc(n); const yb=2*G*Math.sqrt(pm)+2;
  const X=p=>40+p/pm*(W-60), Y=d=>130-d/yb*110; g.fillStyle='rgba(59,111,216,.12)'; g.beginPath(); g.moveTo(X(2),Y(2*G*Math.sqrt(2))); for(const [p] of rows) g.lineTo(X(p),Y(2*G*Math.sqrt(p))); for(let i=rows.length-1;i>=0;i--) g.lineTo(X(rows[i][0]),Y(-2*G*Math.sqrt(rows[i][0]))); g.fill();
  V.line(g,40,Y(0),W-20,Y(0),css('--mut'));
  let worst=0; for(const [p,aff] of rows){ const N=aff+infPts(p,n), d=N-(p+1); worst=Math.max(worst,Math.abs(d)/(2*G*Math.sqrt(p))); V.dot(g,X(p),Y(d),3,ex.includes(p)?'#d6336c':'#2e9b5a'); }
  V.txt(g,`n = ${n}, genus ${G}: N − (p+1) per prime p; band ±2g√p`,40,16,{f:'bold 13px system-ui'}); $('rd').innerHTML=`<span class="tag">max |dev| / bound = ${worst.toFixed(3)}</span><span class="tag">exceptional primes: ${ex.join(', ')||'none'}</span>`;
  $('info').innerHTML=`Green: N − (p+1) inside the band; red: the prime has no solution with xyz ≠ 0 (all small).`;
  const g2=V.fit(cv2,W,200), pts=D.cubic, pm2=200, X2=p=>40+p/pm2*(W-60), Y2=a=>100-a/30*85; g2.fillStyle='rgba(217,98,43,.12)'; g2.beginPath(); pts.forEach(([p],i)=>{ i?g2.lineTo(X2(p),Y2(2*Math.sqrt(p))):g2.moveTo(X2(p),Y2(2*Math.sqrt(p))); }); for(let i=pts.length-1;i>=0;i--) g2.lineTo(X2(pts[i][0]),Y2(-2*Math.sqrt(pts[i][0]))); g2.fill(); V.line(g2,40,Y2(0),W-20,Y2(0),css('--mut'));
  pts.forEach(([p,a])=>V.dot(g2,X2(p),Y2(a),3,p%3===2?'#9aa4c4':'#d9622b')); V.txt(g2,'a_p of the Fermat cubic (conductor 27) against ±2√p; grey = p ≡ 2 mod 3, a_p = 0',40,16,{f:'bold 13px system-ui'}); $('info2').innerHTML='Orange: p ≡ 1 mod 3 (a_p = −L with 4p = L² + 27M²).'; }
$('n').onchange=draw; draw();
"""))
emit(HERE, "nightmare_group", "The Nightmare Group gallery", "The Monster and its 70 siblings: the 71 holomorphic c = 24 vertex operator algebras, and the Fermat side of the engine.", "ng_data.js", "NGDATA", pages, SOURCES, REFS)
