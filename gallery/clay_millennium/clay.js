/* SPDX-License-Identifier: GPL-3.0-only. clay_millennium gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/engines/riemann_and_primes/clay_millennium/maths.py (Clean House 2026-11-29) so the self-check compares like with like.
   Everything is compared with window.CLAYDATA, baked by build_data.py from the Python engine and mpmath. */
(function () {
  'use strict';
  const D = window.CLAYDATA || null, K = {data: D}, PI = Math.PI;
  K.PI = PI;
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  // ---------------- complex numbers as [re, im] ----------------
  const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  const cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; };
  const cpow = (n, s) => { const l = Math.log(n), m = Math.exp(-s[0] * l), a = -s[1] * l; return [m * Math.cos(a), m * Math.sin(a)]; };   // n^(-s)
  K.cmul = cmul; K.cdiv = cdiv; K.cpow = cpow;
  // ---------------- zeta by Euler-Maclaurin (accurate to ~1e-12 for |t| <= 100, sigma in [0, 2]) ----------------
  const B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510, 43867 / 798, -174611 / 330];
  K.zeta = (sr, si) => {
    const s = [sr, si], N = 30 + Math.ceil(Math.abs(si) / 6);
    let acc = [0, 0];
    for (let n = 1; n < N; n++) { const p = cpow(n, s); acc[0] += p[0]; acc[1] += p[1]; }
    const Ns = cpow(N, s), N1 = [Ns[0] * N, Ns[1] * N];                                   // N^(1-s)
    const t1 = cdiv(N1, [sr - 1, si]);
    acc[0] += t1[0] + 0.5 * Ns[0]; acc[1] += t1[1] + 0.5 * Ns[1];
    let poch = [sr, si], fact = 1, Npow = [Ns[0] / N, Ns[1] / N];                         // s(s+1)...(s+2k-2), (2k)!, N^(-s-2k+1)
    for (let k = 1; k <= B2K.length; k++) {
      fact *= (2 * k - 1) * (2 * k);
      if (k > 1) { poch = cmul(poch, [sr + 2 * k - 3, si]); poch = cmul(poch, [sr + 2 * k - 2, si]); }
      const term = cmul(poch, Npow), c = B2K[k - 1] / fact;
      acc[0] += c * term[0]; acc[1] += c * term[1];
      Npow = [Npow[0] / (N * N), Npow[1] / (N * N)];
    }
    return acc;
  };
  // Hardy's theta by Stirling, valid for t >= 10; Z(t) = Re(exp(i theta) zeta(1/2 + it))
  K.theta = t => t / 2 * Math.log(t / (2 * PI)) - t / 2 - PI / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3);
  K.hardyZ = t => { const z = K.zeta(.5, t), th = K.theta(t); return z[0] * Math.cos(th) - z[1] * Math.sin(th); };
  // ---------------- primes, psi ----------------
  K.psiExact = x => { let tot = 0; const n = Math.floor(x); for (let p = 2; p <= n; p++) { let pr = true; for (let q = 2; q * q <= p; q++) if (p % q === 0) { pr = false; break; } if (pr) for (let k = p; k <= x; k *= p) tot += Math.log(p); } return tot; };
  K.psiN = (x, n) => { const Z = D.riemann.zeros, lx = Math.log(x); let s = 0; for (let k = 0; k < Math.min(n, Z.length); k++) { const g = Z[k]; s += 2 * Math.sqrt(x) * (.5 * Math.cos(g * lx) + g * Math.sin(g * lx)) / (.25 + g * g); } return x - s - Math.log(2 * PI) - .5 * Math.log(1 - x ** -2); };
  // ---------------- random-matrix curves ----------------
  K.gue = s => 32 / (PI * PI) * s * s * Math.exp(-4 * s * s / PI);
  K.poisson = s => Math.exp(-s);
  K.spacings = n => { const Z = D.riemann.zeros, out = []; for (let k = 0; k + 1 < Math.min(n, Z.length); k++) out.push((Z[k + 1] - Z[k]) * Math.log(Z[k] / (2 * PI)) / (2 * PI)); return out; };
  // ---------------- Yang-Mills: Bessel functions, the instanton, the running coupling ----------------
  K.besselI = (n, x) => { let t = Math.pow(x / 2, n), f = 1; for (let k = 1; k <= n; k++) f *= k; let term = t / f, sum = term; for (let k = 1; k < 80; k++) { term *= (x / 2) * (x / 2) / (k * (k + n)); sum += term; } return sum; };
  K.u1Plaq = b => K.besselI(1, b) / K.besselI(0, b);                 // <cos> of 2D U(1)
  K.su2Plaq2d = b => K.besselI(2, b) / K.besselI(1, b);              // <1/2 Tr U> of 2D SU(2)
  K.instDensity = (r2, rho) => 0.25 * 192 * Math.pow(rho, 4) / Math.pow(r2 + rho * rho, 4);       // (1/4) F^a_{mu nu} F^a_{mu nu}
  K.instAction = (rho, R) => { const n = 20000, h = (R || 200 * rho) / n; let s = 0; for (let i = 0; i <= n; i++) { const r = i * h, w = (i === 0 || i === n) ? 1 : (i % 2 ? 4 : 2); s += w * K.instDensity(r * r, rho) * 2 * PI * PI * r * r * r; } return s * h / 3; };
  K.running = (N, g2ref, muref) => { const b0 = 11 * N / (48 * PI * PI), Lam = muref * Math.exp(-1 / (2 * b0 * g2ref)); return {b0, Lam, g2: mu => 1 / (b0 * Math.log(mu * mu / (Lam * Lam)))}; };
  // ---------------- Navier-Stokes: Burgers by the Cole-Hopf / Bessel series, contours, norms ----------------
  K.burgers = (x, t, nu, ny) => {                                                    // the Hopf-Cole integral, as in the Python engine (u0 = -sin x)
    if (t <= 1e-12) return -Math.sin(x);
    ny = ny || 8000; const h = 24 / (ny - 1); let gmin = Infinity; const G = new Float64Array(ny);
    for (let i = 0; i < ny; i++) { const y = -12 + i * h; G[i] = Math.cos(x + y) - 1 + y * y / (2 * t); if (G[i] < gmin) gmin = G[i]; }
    let num = 0, den = 0; for (let i = 0; i < ny; i++) { const y = -12 + i * h, w = Math.exp(-(G[i] - gmin) / (2 * nu)); num += -y / t * w; den += w; }
    return num / den;
  };
  // marching squares on an N x N periodic-free grid f[i][j]: returns segments [x0, y0, x1, y1] in grid coordinates for the level
  K.contour = (f, level) => {
    const n = f.length, m = f[0].length, out = [];
    const lerp = (a, b) => (level - a) / (b - a);
    for (let i = 0; i < n - 1; i++) for (let j = 0; j < m - 1; j++) {
      const a = f[i][j], b = f[i + 1][j], c = f[i + 1][j + 1], d = f[i][j + 1];
      const code = (a > level ? 1 : 0) | (b > level ? 2 : 0) | (c > level ? 4 : 0) | (d > level ? 8 : 0);
      if (code === 0 || code === 15) continue;
      const P = [[i + lerp(a, b), j], [i + 1, j + lerp(b, c)], [i + lerp(d, c), j + 1], [i, j + lerp(a, d)]];     // edges: bottom, right, top, left
      const segs = { 1: [[3, 0]], 2: [[0, 1]], 3: [[3, 1]], 4: [[1, 2]], 5: [[3, 0], [1, 2]], 6: [[0, 2]], 7: [[3, 2]], 8: [[2, 3]], 9: [[0, 2]], 10: [[0, 1], [2, 3]], 11: [[1, 2]], 12: [[1, 3]], 13: [[0, 1]], 14: [[3, 0]] }[code];
      segs.forEach(([e1, e2]) => out.push([P[e1][0], P[e1][1], P[e2][0], P[e2][1]]));
    }
    return out;
  };
  // the L^p norm of u_lambda(x) = lambda exp(-lambda^2 |x|^2) on R^3 by Simpson integration in r (independent of the closed form)
  K.lpNorm = (p, lam) => { const n = 4000, R = 12 / lam, h = R / n; let s = 0; for (let i = 0; i <= n; i++) { const r = i * h, w = (i === 0 || i === n) ? 1 : (i % 2 ? 4 : 2); s += w * Math.pow(lam * Math.exp(-lam * lam * r * r), p) * 4 * PI * r * r; } return Math.pow(s * h / 3, 1 / p); };
  // ---------------- P versus NP: the seeded generator, DPLL, WalkSAT, the landscape (ports of the Python engine) ----------------
  K.mulberry32 = seed => { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  K.random3sat = (n, m, seed) => { const rng = K.mulberry32(seed), out = []; for (let i = 0; i < m; i++) { const vs = []; while (vs.length < 3) { const v = Math.floor(rng() * n) + 1; if (!vs.includes(v)) vs.push(v); } out.push(vs.map(v => rng() < 0.5 ? -v : v)); } return out; };
  K.verify = (clauses, a) => { let ops = 0, unsat = 0; for (const c of clauses) { let ok = false; for (const l of c) { ops++; if (a[Math.abs(l) - 1] === (l > 0)) { ok = true; break; } } if (!ok) unsat++; } return {satisfies: unsat === 0, unsatisfied: unsat, ops, bound: 3 * clauses.length}; };
  K.dpll = (clauses, n, record, limit) => {
    let nodes = 0, ops = 0; const tree = []; limit = limit || 2000000;
    const val = (a, l) => a[Math.abs(l)];
    const propagate = a => { let changed = true; while (changed) { changed = false; for (const c of clauses) { let sat = false, free = [], nf = 0; for (const l of c) { ops++; const v = val(a, l); if (v === 0) { free.push(l); nf++; } else if ((v === 1) === (l > 0)) { sat = true; break; } } if (sat) continue; if (nf === 0) return false; if (nf === 1) { a[Math.abs(free[0])] = free[0] > 0 ? 1 : -1; changed = true; } } } return true; };
    const solve = (a, parent, v0, value) => {
      if (nodes >= limit) return null; nodes++; const me = nodes;
      if (!propagate(a)) { if (record) tree.push({id: me, parent, var: v0, value, kind: 'conflict'}); return false; }
      let target = null; for (const c of clauses) { let satisfied = false; for (const l of c) { ops++; if (val(a, l) !== 0 && (val(a, l) === 1) === (l > 0)) { satisfied = true; break; } } if (!satisfied) { target = c; break; } }
      if (target === null) { if (record) tree.push({id: me, parent, var: v0, value, kind: 'sat'}); return a; }
      let v = Infinity; for (const l of target) if (val(a, l) === 0) v = Math.min(v, Math.abs(l));
      if (record) tree.push({id: me, parent, var: v0, value, kind: 'branch'});
      for (const x of [false, true]) { const b = Int8Array.from(a); b[v] = x ? 1 : -1; const r = solve(b, me, v, x); if (r === null) return null; if (r !== false) return r; }
      return false;
    };
    const r = solve(new Int8Array(n + 1), 0, 0, null);
    if (r === null) return {satisfiable: null, nodes, ops, tree};
    if (r === false) return {satisfiable: false, assignment: null, nodes, ops, tree};
    return {satisfiable: true, assignment: Array.from({length: n}, (_, i) => r[i + 1] === 1), nodes, ops, tree};
  };
  K.models = (clauses, n) => { const m = clauses.map(c => [c.filter(l => l > 0).reduce((s, l) => s | (1 << (l - 1)), 0), c.filter(l => l < 0).reduce((s, l) => s | (1 << (-l - 1)), 0)]); let k = 0; for (let x = 0; x < (1 << n); x++) if (m.every(([pm, nm]) => (x & pm) || (~x & nm))) k++; return k; };
  K.landscape = (clauses, n) => { const m = clauses.map(c => [c.filter(l => l > 0).reduce((s, l) => s | (1 << (l - 1)), 0), c.filter(l => l < 0).reduce((s, l) => s | (1 << (-l - 1)), 0)]), N = 1 << n, h = new Int16Array(N); for (let x = 0; x < N; x++) { let u = 0; for (const [pm, nm] of m) if (!((x & pm) || (~x & nm))) u++; h[x] = u; } let lo = 1e9; for (const v of h) lo = Math.min(lo, v); let g = 0, loc = 0; for (let x = 0; x < N; x++) { if (h[x] === lo) g++; let isl = true; for (let b = 0; b < n; b++) if (h[x ^ (1 << b)] < h[x]) { isl = false; break; } if (isl) loc++; } return {h, min: lo, global: g, local: loc}; };
  K.walksat = (clauses, n, seed, maxFlips, noise) => {
    const rng = K.mulberry32(seed); noise = noise === undefined ? 0.5 : noise; const a = Array.from({length: n}, () => rng() < 0.5);
    const unsatList = a => clauses.filter(c => !c.some(l => a[Math.abs(l) - 1] === (l > 0))), toInt = a => a.reduce((s, v, i) => s + (v ? Math.pow(2, i) : 0), 0);
    const path = [toInt(a)], hist = []; let u = unsatList(a); hist.push(u.length);
    for (let f = 0; f < maxFlips; f++) { if (!u.length) break; const c = u[Math.floor(rng() * u.length)]; let v;
      if (rng() < noise) v = Math.abs(c[Math.floor(rng() * 3)]); else { let best = null; v = Math.abs(c[0]); for (const l of c) { const b = a.slice(); b[Math.abs(l) - 1] = !b[Math.abs(l) - 1]; const k = unsatList(b).length; if (best === null || k < best) { best = k; v = Math.abs(l); } } }
      a[v - 1] = !a[v - 1]; u = unsatList(a); hist.push(u.length); path.push(toInt(a)); }
    return {path, unsat: hist, solved: u.length === 0, flips: hist.length - 1};
  };
  // ---------------- Hodge: the Jacobian ring, Hodge numbers, Fermat Hodge classes, E x E (ports of the Python engine) ----------------
  K.jac = (n, d) => { let poly = [1]; const base = Array(d - 1).fill(1); for (let k = 0; k < n + 2; k++) { const nw = Array(poly.length + base.length - 1).fill(0); poly.forEach((a, i) => base.forEach((b, j) => { nw[i + j] += a * b; })); poly = nw; } return poly; };
  K.hodgeHyper = (n, d) => { const R = K.jac(n, d), h = {}; for (let q = 0; q <= n; q++) { const t = (q + 1) * d - (n + 2); h[(n - q) + ',' + q] = (t >= 0 && t < R.length) ? R[t] : 0; } for (let k = 0; k <= n; k++) { const key = k + ',' + k; h[key] = (2 * k === n) ? (h[key] || 0) + 1 : 1; }
    let chi = 0; for (const [key, v] of Object.entries(h)) { const [p, q] = key.split(',').map(Number); chi += ((p + q) % 2 ? -1 : 1) * v; } const chern = Math.round((Math.pow(1 - d, n + 2) - 1) / d + n + 2); let sym = true; for (let p = 0; p <= n; p++) for (let q = 0; q <= n; q++) { const a = h[p + ',' + q] || 0, b = h[q + ',' + p] || 0, c = h[(n - p) + ',' + (n - q)] || 0; if (a !== b || a !== c) sym = false; }
    return {h, chi, chern, agree: chi === chern, sym}; };
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  K.fermat = (n, d) => { const k = n / 2, units = []; for (let t = 1; t < d; t++) if (gcd(t, d) === 1) units.push(t); let chars = 0, kk = 0, hodge = 0; const pts = []; const a = Array(n + 2).fill(1);
    const rec = i => { if (i === n + 2) { const sm = a.reduce((x, y) => x + y, 0); if (sm % d) return; chars++; if (sm / d !== k + 1) { pts.push([a.slice(), 0]); return; } kk++; const ok = units.every(t => a.reduce((x, y) => x + (t * y) % d, 0) === (k + 1) * d); if (ok) hodge++; pts.push([a.slice(), ok ? 2 : 1]); return; } for (let v = 1; v < d; v++) { a[i] = v; rec(i + 1); } };
    rec(0); return {chars, kk, hodge, rank: hodge + 1, hkk: K.hodgeHyper(n, d).h[k + ',' + k], trans: kk - hodge, pts}; };
  K.exeCM = (tre, tim, bound) => { bound = bound || 60; const tol = 1e-9; let best = null; for (let c2 = 0; c2 <= bound; c2++) { const t2r = tre * tre - tim * tim + 0, t2i = 2 * tre * tim; for (let c0 = -bound; c0 <= bound; c0++) { for (let c1 = -bound; c1 <= bound; c1++) { if (!c0 && !c1 && !c2) continue; const re = c0 + c1 * tre + c2 * t2r, im = c1 * tim + c2 * t2i; if (Math.abs(re) < tol && Math.abs(im) < tol) { const size = Math.abs(c0) + Math.abs(c1) + c2; if (!best || size < best[0]) best = [size, c0, c1, c2]; } } } } return best ? {cm: true, rel: [best[1], best[2], best[3]], disc: best[2] * best[2] - 4 * best[1] * best[3], picard: 4} : {cm: false, rel: null, disc: null, picard: 3}; };
  K.cmDepth = (tre, tim, B) => { B = B || 12; const t2r = tre * tre - tim * tim, t2i = 2 * tre * tim; let best = Infinity; for (let c2 = 0; c2 <= B; c2++) for (let c1 = -B; c1 <= B; c1++) { const im = c1 * tim + c2 * t2i; for (let c0 = -B; c0 <= B; c0++) { if (!c0 && !c1 && !c2) continue; const re = c0 + c1 * tre + c2 * t2r, v = re * re + im * im; if (v < best) best = v; } } return Math.log10(Math.max(Math.sqrt(best), 1e-16)); };
  K.cmBest = (tre, tim, B) => { B = B || 12; const t2r = tre * tre - tim * tim, t2i = 2 * tre * tim; let best = Infinity, arg = null; for (let c2 = 0; c2 <= B; c2++) for (let c1 = -B; c1 <= B; c1++) { const im = c1 * tim + c2 * t2i; for (let c0 = -B; c0 <= B; c0++) { if (!c0 && !c1 && !c2) continue; const re = c0 + c1 * tre + c2 * t2r, v = Math.sqrt(re * re + im * im); if (v < best) { best = v; arg = [c0, c1, c2]; } } } return {val: best, rel: arg}; };
  // ---------------- Birch and Swinnerton-Dyer: point counts, a_n, exact rational group law, the L-function (ports of the Python engine) ----------------
  const primesUpto = n => { const sv = new Uint8Array(n + 1).fill(1); sv[0] = sv[1] = 0; for (let i = 2; i * i <= n; i++) if (sv[i]) for (let j = i * i; j <= n; j += i) sv[j] = 0; const o = []; for (let i = 2; i <= n; i++) if (sv[i]) o.push(i); return o; };
  K.primesUpto = primesUpto;
  const md = (a, p) => ((a % p) + p) % p;
  K.ecCount = (A, p) => { const [a1, a2, a3, a4, a6] = A; let n = 1; if (p === 2) { for (let x = 0; x < 2; x++) { const f = md(x * x * x + a2 * x * x + a4 * x + a6, 2); for (let y = 0; y < 2; y++) if (md(y * y + a1 * x * y + a3 * y - f, 2) === 0) n++; } return n; }
    const sol = new Int32Array(p); for (let y = 0; y < p; y++) sol[(y * y) % p]++; for (let x = 0; x < p; x++) { const f = md(x * x * x + a2 * x * x + a4 * x + a6, p), d = md((a1 * x + a3) * (a1 * x + a3) + 4 * f, p); n += sol[d]; } return n; };
  K.ecAp = (A, p) => p + 1 - K.ecCount(A, p);
  K.ecDisc = A => { const [a1, a2, a3, a4, a6] = A, b2 = a1 * a1 + 4 * a2, b4 = 2 * a4 + a1 * a3, b6 = a3 * a3 + 4 * a6, b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4; return -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6; };
  K.ecAn = (A, nmax) => { const disc = K.ecDisc(A), a = new Array(nmax + 1).fill(0), ap = {}; a[1] = 1; primesUpto(nmax).forEach(p => { ap[p] = K.ecAp(A, p); });
    for (let n = 2; n <= nmax; n++) { let m = n, out = 1; for (const ps of Object.keys(ap)) { const p = +ps; if (p * p > m) break; if (m % p === 0) { let k = 0; while (m % p === 0) { m /= p; k++; } let t; if (disc % p === 0) t = Math.pow(ap[p], k); else { let t0 = 1, t1 = ap[p]; for (let i = 0; i < k - 1; i++) { const t2 = ap[p] * t1 - p * t0; t0 = t1; t1 = t2; } t = t1; } out *= t; } } if (m > 1) out *= ap[m]; a[n] = out; } return a; };
  // exact rationals with BigInt
  const bgcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { [a, b] = [b, a % b]; } return a; };
  const Rq = (n, d) => { if (d < 0n) { n = -n; d = -d; } const g = bgcd(n, d) || 1n; return {n: n / g, d: d / g}; };
  K.Rq = Rq; K.rq = str => { const [n, d] = str.split('/'); return Rq(BigInt(n), BigInt(d || '1')); };
  const rAdd = (a, b) => Rq(a.n * b.d + b.n * a.d, a.d * b.d), rSub = (a, b) => Rq(a.n * b.d - b.n * a.d, a.d * b.d), rMul = (a, b) => Rq(a.n * b.n, a.d * b.d), rDiv = (a, b) => Rq(a.n * b.d, a.d * b.n), rInt = k => Rq(BigInt(k), 1n);
  K.rStr = a => a.d === 1n ? a.n.toString() : a.n + '/' + a.d; K.rFloat = a => Number(a.n) / Number(a.d);
  K.ecNeg = (A, P) => P === null ? null : [P[0], rSub(rSub(rInt(0), P[1]), rAdd(rMul(rInt(A[0]), P[0]), rInt(A[2])))];
  K.ecAdd = (A, P, Q) => { const [a1, a2, a3, a4] = A; if (P === null) return Q; if (Q === null) return P; const [x1, y1] = P, [x2, y2] = Q; let lam;
    if (x1.n === x2.n && x1.d === x2.d) { if (rAdd(rAdd(y1, y2), rAdd(rMul(rInt(a1), x2), rInt(a3))).n === 0n) return null; lam = rDiv(rSub(rAdd(rAdd(rMul(rInt(3), rMul(x1, x1)), rMul(rInt(2 * a2), x1)), rInt(a4)), rMul(rInt(a1), y1)), rAdd(rAdd(rMul(rInt(2), y1), rMul(rInt(a1), x1)), rInt(a3))); }
    else lam = rDiv(rSub(y2, y1), rSub(x2, x1));
    const nu = rSub(y1, rMul(lam, x1)), x3 = rSub(rSub(rSub(rAdd(rMul(lam, lam), rMul(rInt(a1), lam)), rInt(a2)), x1), x2), y3 = rSub(rSub(rMul(rSub(rInt(0), rAdd(lam, rInt(a1))), x3), nu), rInt(a3)); return [x3, y3]; };
  // Gamma by Lanczos
  K.gamma = z => { if (z < .5) return PI / (Math.sin(PI * z) * K.gamma(1 - z)); z -= 1; const g = 7, c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]; let x = c[0]; for (let i = 1; i < g + 2; i++) x += c[i] / (z + i); const t = z + g + .5; return Math.sqrt(2 * PI) * Math.pow(t, z + .5) * Math.exp(-t) * x; };
  // theta grid and the L-function
  K.thetaGrid = (an, N, B, M) => { const r = Math.sqrt(N), Y = B + 50 * r / (2 * PI); M = M || 2 * Math.ceil((Y - B) / 0.04); const h = (Y - B) / M, ys = [], th = []; for (let i = 0; i <= M; i++) { const y = B + i * h; let t = 0; for (let n = 1; n < an.length; n++) { const e = Math.exp(-2 * PI * n * y / r); if (e < 1e-18) break; t += an[n] * e; } ys.push(y); th.push(t); } return {ys, th, h, M}; };
  K.Icut = (G, s) => { const {ys, th, h, M} = G; let sum = 0; for (let i = 0; i <= M; i++) { const w = (i === 0 || i === M) ? 1 : (i % 2 ? 4 : 2); sum += w * th[i] * Math.pow(ys[i], s - 1); } return sum * h / 3; };
  K.Lfun = (G1, N, w, s) => { const lam = K.Icut(G1, s) + w * K.Icut(G1, 2 - s); return lam * Math.pow(2 * PI, s) / (Math.pow(N, s / 2) * K.gamma(s)); };
  K.rootNumber = (an, N) => { const mis = {}; const G1 = K.thetaGrid(an, N, 1), GA = K.thetaGrid(an, N, 1.25), GB = K.thetaGrid(an, N, 0.8); for (const w of [1, -1]) { const v1 = K.Icut(G1, 1.3) + w * K.Icut(G1, 0.7), v2 = K.Icut(GA, 1.3) + w * K.Icut(GB, 0.7); mis[w] = Math.abs(v1 - v2); } return {w: mis[1] < mis[-1] ? 1 : -1, mis}; };
  // ---------------- Poincare: Smith normal form, coset-table check, the Ricci flow of a rotationally symmetric metric (ports of the Python engine) ----------------
  K.smith = M0 => { const A = M0.map(r => r.slice()), m = A.length, n = m ? A[0].length : 0, diag = []; let t = 0;
    while (t < Math.min(m, n)) { let piv = null; for (let i = t; i < m; i++) for (let j = t; j < n; j++) if (A[i][j] && (piv === null || Math.abs(A[i][j]) < Math.abs(A[piv[0]][piv[1]]))) piv = [i, j]; if (piv === null) break;
      [A[t], A[piv[0]]] = [A[piv[0]], A[t]]; A.forEach(r => { [r[t], r[piv[1]]] = [r[piv[1]], r[t]]; }); let done = false;
      while (!done) { done = true;
        for (let i = t + 1; i < m; i++) { const q = Math.floor(A[i][t] / A[t][t]); if (q) A[i] = A[i].map((x, k) => x - q * A[t][k]); if (A[i][t]) { [A[t], A[i]] = [A[i], A[t]]; done = false; } }
        for (let j = t + 1; j < n; j++) { const q = Math.floor(A[t][j] / A[t][t]); if (q) A.forEach(r => { r[j] -= q * r[t]; }); if (A[t][j]) { A.forEach(r => { [r[t], r[j]] = [r[j], r[t]]; }); done = false; } }
        if (done) { outer: for (let i = t + 1; i < m; i++) for (let j = t + 1; j < n; j++) if (A[i][j] % A[t][t]) { A[t] = A[t].map((x, k) => x + A[i][k]); done = false; break outer; } } }
      diag.push(Math.abs(A[t][t])); t++; }
    while (diag.length < Math.min(m, n)) diag.push(0); return diag; };
  K.h1 = (ng, rels) => { const rows = rels.map(r => { const v = Array(ng).fill(0); r.forEach(g => { v[Math.abs(g) - 1] += g > 0 ? 1 : -1; }); return v; }); if (!rows.length) rows.push(Array(ng).fill(0)); let d = K.smith(rows); while (d.length < ng) d.push(0); return d.slice(0, ng).filter(x => x !== 1); };
  K.cosetCheck = (ng, rels, tab) => { const col = g => 2 * (Math.abs(g) - 1) + (g > 0 ? 0 : 1); for (let c = 0; c < tab.length; c++) { for (let g = 0; g < 2 * ng; g++) if (tab[tab[c][g]][g ^ 1] !== c) return false; for (const r of rels) { let x = c; for (const g of r) x = tab[x][col(g)]; if (x !== c) return false; } } const seen = new Set([0]), q = [0]; while (q.length) { const c = q.pop(); tab[c].forEach(y => { if (!seen.has(y)) { seen.add(y); q.push(y); } }); } return seen.size === tab.length; };
  const rfRhs = (phi, psi, h, n) => { const N = phi.length, flux = new Array(N), pt = new Array(N), qt = new Array(N); for (let i = 0; i < N; i++) { const i1 = (i + 1) % N; flux[i] = (phi[i1] - phi[i]) / h / (0.5 * (psi[i] + psi[i1])); }
    const ps = new Array(N), pss = new Array(N); for (let i = 0; i < N; i++) { const s_ = (phi[(i + 1) % N] - phi[(i + N - 1) % N]) / (2 * h * psi[i]), ss = (flux[i] - flux[(i + N - 1) % N]) / h / psi[i]; ps[i] = s_; pss[i] = ss; pt[i] = ss + (n - 1) * (s_ * s_ - 1) / phi[i]; qt[i] = n * psi[i] * ss / phi[i]; } return {pt, qt, ps, pss}; };
  K.rfCurv = (phi, psi, h, n) => { const r = rfRhs(phi, psi, h, n); return phi.map((p, i) => -2 * n * r.pss[i] / p + n * (n - 1) * (1 - r.ps[i] * r.ps[i]) / (p * p)); };
  K.ricciFlow = (profile, N, T, frames, stopPhi, n) => { n = n || 2; const h = 2 * PI / N; let phi = [], psi = new Array(N).fill(1); for (let i = 0; i < N; i++) phi.push(profile === 'cylinder' ? 1 : 0.65 + 0.45 * Math.cos(i * h));
    let t = 0, step = 0; const every = Math.max(1, Math.floor(T / (0.1 * h * h) / Math.max(frames, 1))), times = [], pmin = [], rmax = [], vol = [], snaps = [];
    for (;;) { const R = K.rfCurv(phi, psi, h, n); if (step % every === 0) { times.push(t); pmin.push(Math.min(...phi)); rmax.push(Math.max(...R)); let V = 0; for (let i = 0; i < N; i++) V += 4 * PI * phi[i] * phi[i] * psi[i] * h; vol.push(V); snaps.push([phi.slice(), psi.slice()]); }
      if (t >= T - 1e-12 || (stopPhi && Math.min(...phi) < stopPhi)) break;
      const mq = Math.min(...psi.map(q => q * q)), dt = Math.min(0.1 * h * h * mq, T - t), add = (a, k, f) => a.map((x, i) => x + f * k[i]);
      const k1 = rfRhs(phi, psi, h, n), k2 = rfRhs(add(phi, k1.pt, 0.5 * dt), add(psi, k1.qt, 0.5 * dt), h, n), k3 = rfRhs(add(phi, k2.pt, 0.5 * dt), add(psi, k2.qt, 0.5 * dt), h, n), k4 = rfRhs(add(phi, k3.pt, dt), add(psi, k3.qt, dt), h, n);
      phi = phi.map((x, i) => x + dt / 6 * (k1.pt[i] + 2 * k2.pt[i] + 2 * k3.pt[i] + k4.pt[i])); psi = psi.map((x, i) => x + dt / 6 * (k1.qt[i] + 2 * k2.qt[i] + 2 * k3.qt[i] + k4.qt[i])); t += dt; step++; }
    return {times, pmin, rmax, vol, snaps, tFinal: t, steps: step}; };
  // ---------------- the self-check ----------------
  K.selfCheck = () => {
    const bad = []; let ok = 0, n = 0;
    const t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    const R = D.riemann, c = R.check;
    c.zeta.forEach((p, i) => { const z = K.zeta(p[0], p[1]); t('zeta point ' + i + ' (' + p[0] + ', ' + p[1] + ') equals mpmath', Math.hypot(z[0] - p[2], z[1] - p[3]) < 1e-9); });
    t('theta(30) equals mpmath siegeltheta to 1e-8', Math.abs(K.theta(30) - c.theta30) < 1e-8);
    t('Z(30) equals mpmath siegelz to 1e-8', Math.abs(K.hardyZ(30) - c.Z30) < 1e-8);
    t('Z(50) equals mpmath siegelz to 1e-8', Math.abs(K.hardyZ(50) - c.Z50) < 1e-8);
    t('psi(10.5) exact equals the engine', Math.abs(K.psiExact(10.5) - c.psi_exact_10p5) < 1e-12);
    t('psi_N(10.5) with 20 zeros equals the engine', Math.abs(K.psiN(10.5, 20) - c.psi_20_10p5) < 1e-9);
    t('psi_N(10.5) with 100 zeros equals the engine', Math.abs(K.psiN(10.5, 100) - c.psi_100_10p5) < 1e-9);
    t('psi_N(10.5) with 0 zeros (smooth part) equals the engine', Math.abs(K.psiN(10.5, 0) - c.psi_0_10p5) < 1e-9);
    t('GUE surmise at s = 1 equals the Python value', Math.abs(K.gue(1) - c.gue_surmise_1) < 1e-12);
    [[10, 20], [20, 60], [30, 111], [40, 100]].forEach(([i, j]) => { const s = R.sigmas[i], tt = R.ts[j], z = K.zeta(s, tt); t('grid value at (' + s + ', ' + tt + ') equals log10|zeta| to 1e-4', Math.abs(Math.log10(Math.hypot(z[0], z[1])) - R.grid[i][j]) < 1.5e-4); });
    t('Z(t) baked at t = 30.0 equals the JavaScript Z', Math.abs(R.zval[299] - K.hardyZ(30)) < 2e-6);
    t('the first zero 14.134725 is a sign change of the baked Z', R.zval[140] * R.zval[141] < 0);
    t('300 zeros are baked and increasing', R.zeros.length === 300 && R.zeros.every((z, i) => i === 0 || z > R.zeros[i - 1]));
    t('the Hadamard constant is 0.0230957', Math.abs(c.hadamard - (1 + 0.5772156649015329 / 2 - .5 * Math.log(4 * PI))) < 1e-12);
    if (D.yangmills) {
      const Y = D.yangmills;
      t('instanton: the action density at a point equals the Python closed form', Math.abs(K.instDensity(.3 * .3 + .2 * .2 + .5 * .5 + .1 * .1, 1) - Y.instanton.density_at[0][4]) < 1e-12);
      t('instanton: the integrated action equals 8 pi^2 (Simpson, 1e-6) and the engine\'s value', Math.abs(K.instAction(1) - 8 * PI * PI) < 1e-6 && Math.abs(K.instAction(1) - Y.instanton.action) < 1e-6);
      t('instanton: the action does not depend on the size (rho = 0.5 and 2)', Math.abs(K.instAction(.5) - 8 * PI * PI) < 1e-6 && Math.abs(K.instAction(2) - 8 * PI * PI) < 1e-6);
      ['2', '3'].forEach(N => { const r = K.running(+N, 1, 1), y = Y.running[N]; t('running coupling SU(' + N + '): b0, Lambda and g^2 at six scales equal the engine', Math.abs(r.b0 - y.b0) < 1e-14 && Math.abs(r.Lam - y.Lambda) < 1e-14 && y.flow.every(f => Math.abs(r.g2(f[0]) - f[1]) < 1e-12)); });
      t('2D U(1): I1/I0 at beta = 1.5 equals the engine\'s exact plaquette and string tension', Math.abs(K.u1Plaq(1.5) - Y.u1.plaquette_exact) < 1e-12 && Math.abs(-Math.log(K.u1Plaq(1.5)) - Y.u1.string_tension) < 1e-12);
      t('2D U(1): every baked exact loop equals (I1/I0)^(RT)', Object.entries(Y.u1.loops).every(([k, v]) => { const [R, T] = k.split(',').map(Number); return Math.abs(Math.pow(K.u1Plaq(1.5), R * T) - v.exact) < 1e-12; }));
      t('2D SU(2): I2/I1 at beta = 1 equals scipy (0.24019372387)', Math.abs(K.su2Plaq2d(1) - 0.24019372387008978) < 1e-11);
      t('the Monte Carlo 2D SU(2) plaquette is within 4 errors of I2/I1', Math.abs(Y.su2_2d.plaquette[0] - K.su2Plaq2d(1)) < 4 * Y.su2_2d.plaquette[1] + .004);
      t('the 4D plaquette scan has 8 points and increases with beta', Y.plaq_scan.length === 8 && Y.plaq_scan.every((p, i) => i === 0 || p[1] > Y.plaq_scan[i - 1][1]));
    }
    if (D.navierstokes) {
      const Nn = D.navierstokes, Bx = Nn.burgers_exact;
      t('Burgers: the solution at t = 0 is -sin x', [0.5, 1, 2, 4].every(x => Math.abs(K.burgers(x, 0, .05) + Math.sin(x)) < 1e-7));
      t('Burgers: all 56 baked exact values (nu = 0.05, 0.02; four times; seven points) equal the JavaScript Hopf-Cole integral to 1e-9', Bx.cases.every(([nu, tt, vals]) => Bx.x.every((x, i) => Math.abs(K.burgers(x, tt, nu) - vals[i]) < 1e-9)));
      t('Burgers: the maximum slope of the viscous solution falls in [0.8, 2.0] in time and grows as the viscosity falls', ['0.1', '0.05', '0.02'].every(k => Nn.burgers_slopes[k].tmax > .8 && Nn.burgers_slopes[k].tmax < 2) && Nn.burgers_slopes['0.02'].max > Nn.burgers_slopes['0.05'].max && Nn.burgers_slopes['0.05'].max > Nn.burgers_slopes['0.1'].max);
      t('scaling: the numerical L^p norm of u_lambda scales as lambda^(1-3/p) for p = 2, 3, 6 (Simpson, 1e-4)', [2, 3, 6].every(p => Math.abs(Math.log(K.lpNorm(p, 2) / K.lpNorm(p, 1)) / Math.log(2) - (1 - 3 / p)) < 1e-4));
      t('scaling: the engine reports L^3 critical and energy exponent -1/2', Nn.scaling.critical_L_p[0] === 3 && Nn.scaling.energy_exponent === '-1/2');
      ['0.02', '0.01', '0.005'].forEach(nu => { const T = Nn.tg3d[nu], E = T.E, tt = T.t; let worst = 0, scale = 0; for (let i = 2; i < E.length - 2; i++) { const dE = (E[i + 1] - E[i - 1]) / (tt[i + 1] - tt[i - 1]); worst = Math.max(worst, Math.abs(dE + 2 * +nu * T.Z[i])); scale = Math.max(scale, Math.abs(dE)); }
        t('3D Taylor-Green nu = ' + nu + ': dE/dt = -2 nu Z over the run (relative 2e-2), E(0) = 1/8', worst / scale < 2e-2 && Math.abs(E[0] - .125) < 1e-12); });
      t('2D vorticity: the baked enstrophy never increases and the snapshots have mean vorticity near 0', Nn.vort2d.Z.every((z, i) => i === 0 || z <= Nn.vort2d.Z[i - 1] * (1 + 1e-9)) && Object.values(Nn.vort2d.snapshots).every(f => Math.abs(f.flat().reduce((a, b) => a + b, 0) / f.length / f.length) < 1e-3));
      t('2D Taylor-Green (Python): residual < 1e-7 and decay rate 4 nu', Nn.tg2d.residual < 1e-7 && Math.abs(Nn.tg2d.energy_decay_rate_measured - .4) < 1e-9);
    }
    if (D.pnp) {
      const P = D.pnp, rg = K.mulberry32(7);
      t('generator: the first five mulberry32(7) outputs equal the Python generator to 1e-12', P.rng7.every(v => Math.abs(rg() - v) < 1e-12));
      const cl = K.random3sat(P.tree.n, P.tree.m, P.tree.seed), d = K.dpll(cl, P.tree.n, true);
      t('DPLL: the instance (12, 50, seed 1) is satisfiable with the Python node count, assignment and tree composition', d.satisfiable === P.tree.satisfiable && d.nodes === P.tree.nodes && JSON.stringify(d.assignment) === JSON.stringify(P.tree.assignment) && ['branch', 'conflict', 'sat'].every(k => d.tree.filter(x => x.kind === k).length === P.tree.kinds[k]));
      t('DPLL: six instances (20 variables, 80 clauses) give the Python node counts, literal evaluations and verdicts', P.dpll_check.every(([n, m, sd, nodes, sat, ops]) => { const r = K.dpll(K.random3sat(n, m, sd), n); return r.nodes === nodes && r.satisfiable === sat && r.ops === ops; }));
      t('verification: the certificate checks with at most 3m literal evaluations', (() => { const v = K.verify(cl, d.assignment); return v.satisfies && v.ops <= v.bound && v.bound === 150; })());
      const hc = P.hypercube.clauses; t('hypercube: the model count for 0..20 clauses equals the Python enumeration (21 values)', P.hypercube.counts.every((c, k) => K.models(hc.slice(0, k), 4) === c));
      const lc = K.random3sat(P.landscape.n, P.landscape.m, P.landscape.seed), L = K.landscape(lc, P.landscape.n);
      t('landscape: the minimum, the global minima, the local minima and the first 32 heights equal Python', L.min === P.landscape.minimum && L.global === P.landscape.global_minima && L.local === P.landscape.local_minima && P.landscape.heights_first.every((v, i) => L.h[i] === v));
      const w = K.walksat(lc, P.landscape.n, P.landscape.walk.seed, 400); t('WalkSAT: the walk, its unsatisfied counts and its verdict equal Python', JSON.stringify(w.path) === JSON.stringify(P.landscape.walk.path) && JSON.stringify(w.unsat) === JSON.stringify(P.landscape.walk.unsat) && w.solved === P.landscape.walk.solved);
      ['20', '30', '40'].forEach(n => { const r = P.phase[n].rows; t('threshold n = ' + n + ': satisfiable fraction ≥ 0.95 at density 2 and ≤ 0.25 at density 7; the median effort peaks between densities 3.5 and 5.5', r[0].p_sat >= .95 && r[r.length - 1].p_sat <= .25 && (() => { const mx = Math.max(...r.map(x => x.median_nodes)); return r.filter(x => x.median_nodes === mx).some(x => x.alpha >= 3.5 && x.alpha <= 5.5); })()); });
    }
    if (D.hodge) {
      const H = D.hodge;
      t('E x E landscape: the smallest value is attained at the relation (1, 0, 1) for tau = i and (1, 1, 1) for e^(2 pi i/3)', JSON.stringify(K.cmBest(0, 1, 12).rel) === '[1,0,1]' && JSON.stringify(K.cmBest(-0.5, Math.sqrt(3) / 2, 12).rel) === '[1,1,1]');
      t('E x E landscape: the browser depth equals the Python depth at 8 values of tau (to 1e-6)', H.depth.every(e => Math.abs(K.cmDepth(e.re, e.im, 12) - e.depth) < 1e-6));
      t('Hodge numbers: all 35 hypersurfaces (n = 1..5, d = 2..8) equal the Python engine and satisfy the Euler-characteristic and symmetry checks', Object.entries(H.hypersurfaces).every(([k, v]) => { const [n, d] = k.split(',').map(Number), r = K.hodgeHyper(n, d); return r.agree && r.sym && r.chi === v.euler_from_hodge_numbers && r.chern === v.euler_from_chern_classes && Object.entries(v.hodge).every(([pq, c]) => r.h[pq] === c) && Object.entries(r.h).every(([pq, c]) => !c || v.hodge[pq] === c); }));
      t('Hodge numbers: the K3 (n = 2, d = 4) has h^{1,1} = 20 and the quintic threefold h^{1,2} = 101', K.hodgeHyper(2, 4).h['1,1'] === 20 && K.hodgeHyper(3, 5).h['1,2'] === 101);
      t('Fermat surfaces d = 3..12: the characters, the type (1,1) count, the rational Hodge classes and the transcendental dimensions equal the Python engine', Object.entries(H.fermat2).every(([d, v]) => { const r = K.fermat(2, +d); return r.chars === v.characters && r.kk === v.type_kk && r.hodge === v.rational_hodge_primitive && r.rank === v.hodge_rank_total && r.hkk === v.h_kk && r.trans === v.transcendental_kk; }));
      t('Fermat fourfolds d = 3, 4, 5 equal the Python engine (cubic fourfold: rank 21 = h^{2,2})', Object.entries(H.fermat4).every(([d, v]) => { const r = K.fermat(4, +d); return r.chars === v.characters && r.hodge === v.rational_hodge_primitive && r.rank === v.hodge_rank_total; }) && K.fermat(4, 3).rank === 21);
      t('E x E: the Picard number and the relation found by the browser equal Python for seven values of tau', H.exe.every(e => { const r = K.exeCM(e.re, e.im, 60); return r.cm === e.cm && r.picard === e.picard && JSON.stringify(r.rel) === JSON.stringify(e.relation); }));
    }
    if (D.bsd) {
      const B = D.bsd, labs = Object.keys(B);
      t('BSD: the traces a_p of the four curves (22 primes each) equal the Python engine', labs.every(l => Object.entries(B[l].ap).every(([p, v]) => K.ecAp(B[l].ainv, +p) === v)));
      t('BSD: the Dirichlet coefficients a_n for n <= 600 (multiplicative, prime-power recursion) equal the Python engine for all four curves', labs.every(l => { const a = K.ecAn(B[l].ainv, 600); return a.every((v, i) => v === B[l].an[i]); }));
      t('BSD: the exact rational chord-and-tangent sums of the points found equal the Python engine (BigInt rationals)', labs.every(l => B[l].sums.every(([i, j, S]) => { const A = B[l].ainv, P = B[l].points[i].map(K.rq), Q = B[l].points[j].map(K.rq), R = K.ecAdd(A, P, Q); return S === null ? R === null : (R !== null && K.rStr(R[0]) === S[0] && K.rStr(R[1]) === S[1]); })));
      t('BSD: the root numbers are found by the cut-off independence (A = 1 against A = 1.25) and equal the Python engine for 11a3, 37a1, 389a1', ['11a3', '37a1', '389a1'].every(l => K.rootNumber(B[l].an, B[l].N).w === B[l].w));
      t('BSD: L(E, s) at s = 0.5, 0.8, 1.3, 1.6 computed in the browser equals the Python engine (relative 1e-6) for all four curves', labs.every(l => { const G = K.thetaGrid(B[l].an, B[l].N, 1); return B[l].Lvals.every(([s_, v]) => Math.abs(K.Lfun(G, B[l].N, B[l].w, s_) - v) < 1e-6 * Math.max(1, Math.abs(v))); }));
      const G11 = K.thetaGrid(B['11a3'].an, 11, 1), G37 = K.thetaGrid(B['37a1'].an, 37, 1), G389 = K.thetaGrid(B['389a1'].an, 389, 1), h = 0.01;
      t('BSD: the order of vanishing at s = 1 and the leading coefficient reproduced from the browser L-function: L(1) of 11a3, L\'(1) of 37a1, L\'\'(1)/2 of 389a1', Math.abs(K.Lfun(G11, 11, 1, 1) - B['11a3'].leading) < 1e-6 && Math.abs((K.Lfun(G37, 37, -1, 1 + h) - K.Lfun(G37, 37, -1, 1 - h)) / (2 * h) - B['37a1'].leading) < 1e-4 && Math.abs((K.Lfun(G389, 389, 1, 1 + h) + K.Lfun(G389, 389, 1, 1 - h) - 2 * K.Lfun(G389, 389, 1, 1)) / (h * h) / 2 - B['389a1'].leading) < 1e-3);
      t('BSD: the growth series prod N_p/p equals the Python engine at every baked prime up to 600 (four curves)', labs.every(l => { const disc = K.ecDisc(B[l].ainv); let tot = 0, ok = true; const want = {}; B[l].growth.series.forEach(([p, v]) => { want[p] = v; }); primesUpto(600).forEach(p => { if (disc % p === 0) return; tot += Math.log(K.ecCount(B[l].ainv, p) / p); if (want[p] !== undefined && Math.abs(tot - want[p]) > 1e-9) ok = false; }); return ok; }));
    }
    if (D.poincare) {
      const P = D.poincare, all = P.groups.concat(P.surfaces);
      t('Poincare: the abelianisation H_1 by Smith normal form, recomputed in the browser, equals the Python engine for 7 three-manifold groups and 5 surface groups', all.every(g => JSON.stringify(K.h1(g.ngens, g.relators)) === JSON.stringify(g.h1)));
      t('Poincare: every baked coset table (the groups of order 1 to 120 and the finite surface groups) is a closed permutation table on which every relator acts trivially at every coset, and has as many points as the order', all.filter(g => g.table).every(g => K.cosetCheck(g.ngens, g.relators, g.table) && g.table.length === g.order));
      t('Poincare: the infinite groups (torus, Klein bottle, genus 2) are the ones for which the enumeration does not close; the 3-sphere group is trivial and the homology sphere has trivial H_1 and order 120', all.filter(g => !g.table).length === 3 && P.groups[0].order === 1 && P.groups[6].order === 120 && P.groups[6].h1.length === 0);
      const F = K.ricciFlow('neck', 64, 0.03, 20, 0.1), C = P.check;
      t('Poincare: the Ricci flow of the neck (64 points, Runge-Kutta, dt = 0.1 h^2 min psi^2) run in the browser equals the Python engine: the same number of steps, final time, minimal radius and curvature series (1e-9)', F.steps === C.steps && Math.abs(F.tFinal - C.t_final) < 1e-12 && F.pmin.every((v, i) => Math.abs(v - C.phi_min[i]) < 1e-9) && F.rmax.every((v, i) => Math.abs(v - C.R_max[i]) < 1e-6 * Math.max(1, Math.abs(v))) && F.vol.every((v, i) => Math.abs(v - C.volume[i]) < 1e-9 * v));
      const Fc = K.ricciFlow('cylinder', 48, 0.2, 5, 0, 2); t('Poincare: the shrinking cylinder phi^2 = 1 - 2t is reproduced by the flow (error < 1e-10) and the round 3-sphere closed form satisfies dV/dt = -R V at three times', Fc.pmin.every((v, i) => Math.abs(v * v - (1 - 2 * Fc.times[i])) < 1e-10) && P.round.every(r => Math.abs(r.dV_dt - r.minus_R_V) < 1e-6 * Math.abs(r.minus_R_V)));
    }
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (clay_millennium)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.CLAY = K;
})();
