/* SPDX-License-Identifier: GPL-3.0-only. pi_derivations gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the body of the Python route in ValaQuenta/engines/foundations/pi_derivations/maths.py (0.2) so the self-check compares like with like; nothing here reads
   Math.PI to compute a route (Math.PI appears only in the self-check as the comparison reference, and in axes labels). Everything is compared with window.PDDATA,
   baked by build_data.py from the Python engine. */
(function () {
  'use strict';
  const D = window.PDDATA || null, K = {data: D};
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  K.REF = Math.PI;                                   // comparison only
  // ---------------- series and products (the engine's own forms) ----------------
  K.leibniz = n => { let s = 0, prev = 0; for (let k = 0; k < n; k++) { prev = s; s += (k % 2 ? -1 : 1) / (2 * k + 1); } return 4 * (s + prev) / 2; };
  K.madhava = n => { let s = 0; for (let k = 0; k < n; k++) s += Math.pow(-1 / 3, k) / (2 * k + 1); return Math.sqrt(12) * s; };
  K.machin = n => { const at = x => { let s = 0; for (let k = 0; k < n; k++) s += Math.pow(-1, k) * Math.pow(x, 2 * k + 1) / (2 * k + 1); return s; }; return 4 * (4 * at(1 / 5) - at(1 / 239)); };
  K.wallis = n => { let p = 1; for (let k = 1; k <= n; k++) p *= (2 * k) * (2 * k) / ((2 * k - 1) * (2 * k + 1)); return 2 * p; };
  K.viete = n => { let a = 0, prod = 1; for (let i = 0; i < n; i++) { a = Math.sqrt(2 + a); prod *= a / 2; } return 2 / prod; };
  K.basel = n => { let s = 0; for (let k = n; k >= 1; k--) s += 1 / (k * k); s += 1 / n - 1 / (2 * n * n); return Math.sqrt(6 * s); };
  K.agm = n => { let a = 1, b = 1 / Math.SQRT2, t = .25, p = 1; for (let i = 0; i < n; i++) { const an = (a + b) / 2; b = Math.sqrt(a * b); t -= p * (a - an) * (a - an); a = an; p *= 2; } return (a + b) * (a + b) / (4 * t); };
  K.archimedes = n => { let s = 1, m = 6; for (let i = 0; i < n; i++) { s = s / Math.sqrt(2 + Math.sqrt(4 - s * s)); m *= 2; } return m * s / 2; };
  // ---------------- lattice counts (constructed): the disc and the 4-ball ----------------
  K.discCountDirect = M => { let c = 0; const r = Math.floor(Math.sqrt(M)); for (let x = -r; x <= r; x++) for (let y = -r; y <= r; y++) if (x * x + y * y <= M) c++; return c; };
  K.discCountDivisors = M => { let t = 0; for (let d = 1; d <= M; d += 2) t += (((d - 1) / 2) % 2 === 0 ? 1 : -1) * Math.floor(M / d); return 1 + 4 * t; };
  K.gaussCircle = M => K.discCountDivisors(M) / M;
  K.jacobi4 = M => { let t = 0; for (let d = 1; d <= M; d++) if (d % 4) t += d * Math.floor(M / d); return Math.sqrt(2 * (1 + 8 * t)) / M; };
  // ---------------- Gauss–Legendre and the volumes of balls built from slices ----------------
  K.gl = n => { const x = [], w = []; for (let i = 0; i < n; i++) { let z = Math.cos(3.14 * (i + .75) / (n + .5)), pp; for (let it = 0; it < 100; it++) { let p1 = 1, p2 = 0; for (let j = 0; j < n; j++) { const p3 = p2; p2 = p1; p1 = ((2 * j + 1) * z * p2 - j * p3) / (j + 1); } pp = n * (z * p1 - p2) / (z * z - 1); const dz = p1 / pp; z -= dz; if (Math.abs(dz) < 1e-15) break; } x.push(z); w.push(2 / ((1 - z * z) * pp * pp)); } return {x, w}; };
  // (Newton's iteration for the nodes starts from the ASSIGNED guess 3.14 in the cosine; the converged nodes do not depend on it. No route reads Math.PI.)
  K.ballVolumes = (nmax, order) => { const {x, w} = K.gl(order); const V = [1, 2];
    for (let k = 2; k <= nmax; k++) { let s = 0; for (let i = 0; i < order; i++) { const xi = x[i], dt = 3 * (1 - xi * xi) / 2 * w[i], sq = (1 - xi * xi) * Math.sqrt(4 - xi * xi) / 2; s += dt * V[k - 1] * Math.pow(sq, k - 1); } V.push(s); } return V; };
  // ---------------- integrals ----------------
  K.simpson = (f, a, b, n) => { const h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2); return s * h / 3; };
  K.planck = x => x === 0 ? 0 : x * x * x / (Math.exp(x) - 1);
  K.stefanBoltzmann = steps => Math.pow(15 * K.simpson(K.planck, 0, 100, steps), .25);
  // exact Bernoulli numbers B_0..B_n as BigInt fractions [num, den]
  const gcd = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
  const fr = (n, d) => { if (d < 0n) { n = -n; d = -d; } const g = gcd(n, d) || 1n; return [n / g, d / g]; };
  const fadd = (a, b) => fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]), fmulI = (a, k) => fr(a[0] * k, a[1]), fdivI = (a, k) => fr(a[0], a[1] * k);
  K.bernoulli = n => { const B = [[1n, 1n]]; for (let m = 1; m <= n; m++) { let s = [0n, 1n]; let c = 1n; for (let k = 0; k < m; k++) { /* C(m+1,k) */ if (k > 0) c = c * BigInt(m + 2 - k) / BigInt(k); s = fadd(s, fmulI(B[k], c)); } B.push(fdivI([-s[0], s[1]], BigInt(m + 1))); } return B; };
  K.zetaEven = n => { const B = K.bernoulli(2 * n)[2 * n]; const b = Number(B[0]) / Number(B[1]); let z = 0; for (let k = 1; k < 2000; k++) z += Math.pow(k, -2 * n); let f = 1; for (let i = 2; i <= 2 * n; i++) f *= i; return .5 * Math.pow(2 * z * f / Math.abs(b), 1 / (2 * n)); };
  K.cEstimate = zeros => { const cs = zeros.map((g, i) => { const n = i + 1; let lo = 1, hi = 20; for (let t = 0; t < 60; t++) { const mid = (lo + hi) / 2, N = (g / mid) * (Math.log(g / mid) - 1) + 7 / 8; if (N > n - .5) lo = mid; else hi = mid; } return (lo + hi) / 2; }); const half = cs.slice(Math.floor(cs.length / 2)); return {cs, c: half.reduce((s, v) => s + v, 0) / half.length}; };
  // ---------------- flows ----------------
  K.rk4 = (f, y, h) => { const add = (a, b, s) => a.map((v, i) => v + s * b[i]); const k1 = f(y), k2 = f(add(y, k1, h / 2)), k3 = f(add(y, k2, h / 2)), k4 = f(add(y, k3, h)); return y.map((v, i) => v + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])); };
  K.sweepPath = (f, y0, h, maxPhi, cap) => { const pts = [[0, y0[0]]]; let y = y0.slice(), phi = 0; while (phi < (maxPhi || 12)) { const yn = K.rk4(f, y, h); if (yn[0] < 0 && phi > .5) { const e = phi + h * y[0] / (y[0] - yn[0]); pts.push([e, 0]); return {sweep: e, pts}; } y = yn; phi += h; pts.push([phi, y[0]]); if (y[0] > (cap === undefined ? Infinity : cap)) return {sweep: null, pts, captured: true}; } return {sweep: null, pts}; };
  K.flatSweep = h => K.sweepPath(y => [y[1], -y[0]], [0, 1], h, 12).sweep;
  K.schwSweep = (eps, h) => K.sweepPath(y => [y[1], 3 * y[0] * y[0] - y[0]], [0, eps], h, 60, .5);          // u = 1/r in units of M: u > 1/2 is inside the horizon
  K.richardson = (eps0, levels, h) => { let T = []; for (let k = 0; k < levels; k++) T.push(K.schwSweep(eps0 / Math.pow(2, k), h).sweep); for (let lev = 1; lev < levels; lev++) { const nx = []; for (let i = 0; i < T.length - 1; i++) nx.push((Math.pow(2, lev) * T[i + 1] - T[i]) / (Math.pow(2, lev) - 1)); T = nx; } return T[0]; };
  K.hopfPeriod = h => { let x = [.5, -.3, .7, .2]; const n = Math.hypot(...x); x = x.map(v => v / n); const x0 = x.slice(), f = v => [-v[1], v[0], -v[3], v[2]], v0 = f(x0); let phi = 0;
    for (;;) { const xn = K.rk4(f, x, h), phin = phi + h; if (phin > 1) { const d0 = x.reduce((s, v, i) => s + (v - x0[i]) * v0[i], 0), d1 = xn.reduce((s, v, i) => s + (v - x0[i]) * v0[i], 0); if ((d0 < 0 && d1 >= 0) || (d0 > 0 && d1 <= 0)) if (Math.hypot(...x.map((v, i) => v - x0[i])) < .05) return (phi + h * Math.abs(d0) / (Math.abs(d0) + Math.abs(d1))) / 2; } x = xn; phi = phin; } };
  K.signHalfTurn = () => { const im = t => { let term = 1, tot = 0; for (let k = 1; k < 60; k++) { term *= t / k; if (k % 4 === 1) tot += term; else if (k % 4 === 3) tot -= term; } return tot; }; let lo = 2, hi = 4; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; if (im(m) > 0) lo = m; else hi = m; } return (lo + hi) / 2; };
  // sedenion product (Cayley–Dickson), for exp(θa) with a a zero divisor
  const conj = v => v.map((x, i) => i ? -x : x);
  const mul = (a, b) => { const n = a.length; if (n === 1) return [a[0] * b[0]]; const h = n / 2, a1 = a.slice(0, h), a2 = a.slice(h), b1 = b.slice(0, h), b2 = b.slice(h);
    const l1 = mul(a1, b1), l2 = mul(conj(b2), a2), r1 = mul(b2, a1), r2 = mul(a2, conj(b1)); return l1.map((x, i) => x - l2[i]).concat(r1.map((x, i) => x + r2[i])); };
  K.mul = mul;
  K.expRe = (u, theta) => { let term = Array(16).fill(0); term[0] = 1; let tot = term.slice(); const tu = u.map(x => x * theta); for (let k = 1; k < 40; k++) { term = mul(term, tu).map(x => x / k); tot = tot.map((x, i) => x + term[i]); } return tot; };
  K.zeroDivisorCircle = () => { const u = Array(16).fill(0); u[1] = u[10] = 1 / Math.SQRT2; let lo = 1, hi = 2; for (let i = 0; i < 45; i++) { const m = (lo + hi) / 2; if (K.expRe(u, m)[0] > 0) lo = m; else hi = m; } return lo + hi; };
  // ---------------- the Apollonian gasket by Boyd's rule, and Möbius maps ----------------
  K.gasketCount = Kmax => { let count = 3, area = 1 / 4 + 1 / 4 + 1 / 9; const st = [[[-1, 2, 2, 3], -1]]; while (st.length) { const [q, last] = st.pop(); for (let i = 0; i < 4; i++) { if (i === last) continue; const e = 2 * (q[0] + q[1] + q[2] + q[3] - q[i]) - q[i]; if (e > Kmax) continue; count++; area += 1 / (e * e); const nq = q.slice(); nq[i] = e; st.push([nq, i]); } } return {inner: count, withOuter: count + 1, area}; };
  const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]], cadd = (a, b) => [a[0] + b[0], a[1] + b[1]], cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; };
  K.cmul = cmul; K.cadd = cadd; K.cdiv = cdiv;
  K.moebius = (M, z) => cdiv(cadd(cmul(M[0], z), M[1]), cadd(cmul(M[2], z), M[3]));       // M = [a, b, c, d], each a complex [re, im]
  K.circ3 = (p, q, r) => { const d = 2 * (p[0] * (q[1] - r[1]) + q[0] * (r[1] - p[1]) + r[0] * (p[1] - q[1])); if (Math.abs(d) < 1e-14) return null;
    const a = p[0] * p[0] + p[1] * p[1], b = q[0] * q[0] + q[1] * q[1], c = r[0] * r[0] + r[1] * r[1]; const ux = (a * (q[1] - r[1]) + b * (r[1] - p[1]) + c * (p[1] - q[1])) / d, uy = (a * (r[0] - q[0]) + b * (p[0] - r[0]) + c * (q[0] - p[0])) / d; return {c: [ux, uy], r: Math.hypot(p[0] - ux, p[1] - uy)}; };
  K.imageCircle = (M, c, r) => { const pts = [0.3, 2.1, 4.4].map(t => K.moebius(M, [c[0] + r * Math.cos(t), c[1] + r * Math.sin(t)])); return K.circ3(...pts); };
  // gasket circles with centres: complex Descartes on (k, k z); the quadruple starts at the cited board (bend 3, centre −2i/3)
  K.gasketCircles = (Kmax, limit) => { const out = [{k: -1, z: [0, 0]}, {k: 2, z: [-.5, 0]}, {k: 2, z: [.5, 0]}, {k: 3, z: [0, -2 / 3]}]; const st = [[out.slice(), -1]];
    while (st.length && out.length < (limit || 4000)) { const [q, last] = st.pop(); for (let i = 0; i < 4; i++) { if (i === last) continue; const o = q.filter((_, j) => j !== i); const e = 2 * (o[0].k + o[1].k + o[2].k) - q[i].k; if (e > Kmax) continue;
      const kz = o.map(c => [c.k * c.z[0], c.k * c.z[1]]), kzo = [q[i].k * q[i].z[0], q[i].k * q[i].z[1]]; const nz = [2 * (kz[0][0] + kz[1][0] + kz[2][0]) - kzo[0], 2 * (kz[0][1] + kz[1][1] + kz[2][1]) - kzo[1]]; const c = {k: e, z: [nz[0] / e, nz[1] / e]}; out.push(c); const nq = q.slice(); nq[i] = c; st.push([nq, i]); } }
    return out; };
  // ---------------- self-check ----------------
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); }, close = (a, b, tol) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(b));
    for (const [nm, fn] of [['gregory_leibniz', K.leibniz], ['wallis', K.wallis], ['basel', K.basel], ['madhava', K.madhava], ['machin', K.machin], ['viete', K.viete], ['gauss_legendre', K.agm]])
      for (const [k, v] of Object.entries(D.series[nm])) t(nm + ' ' + k, close(fn(+k), v, 1e-11));
    for (const [k, v] of Object.entries(D.archimedes)) t('archimedes ' + k, close(K.archimedes(+k), v, 1e-12));
    for (const [M, v] of Object.entries(D.gauss_circle)) { t('gauss circle ' + M, close(K.gaussCircle(+M), v, 1e-12)); if (+M <= 10000) t('disc count by direct count equals the divisor sum ' + M, K.discCountDirect(+M) === K.discCountDivisors(+M)); }
    for (const [M, v] of Object.entries(D.jacobi_four)) t('jacobi four squares ' + M, close(K.jacobi4(+M), v, 1e-12));
    const V = K.ballVolumes(14, 60); V.forEach((v, i) => t('ball volume V' + i, close(v, D.ball_volumes[i], 1e-10)));
    t('stefan_boltzmann', close(K.stefanBoltzmann(20000), D.stefan_boltzmann_20000, 1e-12));
    for (const [k, v] of Object.entries(D.zeta_even)) t('zeta even n=' + k, close(K.zetaEven(+k), v, 1e-10));
    const ce = K.cEstimate(D.zero_density.zeros); t('zero density c', close(ce.c, D.zero_density.c_estimate_half, 1e-10));
    t('straight line sweep', close(K.flatSweep(1e-3), D.sweeps['flat_h1e-3'], 1e-10));
    for (const [e, v] of Object.entries(D.sweeps.eps)) t('schwarzschild sweep eps=' + e, close(K.schwSweep(+e, 1e-3).sweep, v, 1e-10));
    t('schwarzschild limit', close(K.richardson(4e-3, 4, 1e-3), D.sweeps['limit_h1e-3'], 1e-9));
    t('hopf fibre period', close(K.hopfPeriod(1e-3), D['hopf_h1e-3'], 1e-9));
    t('sign half turn', close(K.signHalfTurn(), D.sign_half_turn, 1e-12));
    t('zero divisor circle', close(K.zeroDivisorCircle(), D.zero_divisor_circle, 1e-11));
    const g = K.gasketCount(1499); t('gasket count 5628 inner', g.inner === D.gasket.count_1499); t('gasket count with the outer circle equals the cited 5629', g.withOuter === D.gasket.cited);
    const chain = []; for (let k = 0; k <= 7; k++) { const im = K.imageCircle([[0, 0], [1, 0], [1, 0], [0, 0]], [0, 2 * k], 1); chain.push(Math.round(Math.abs(1 / im.r))); }
    t('chain bends 4k^2 − 1 (|bend|)', chain.every((b, k) => b === Math.abs(4 * k * k - 1)));
    const zs = [[.3, .2], [-1.1, .7], [2.2, -.4]]; t('Γ(z) = 1/(1 + 2z) is the composite of w = 1/z and Γ = w/(w + 2)', zs.every(z => { const w = K.moebius([[0, 0], [1, 0], [1, 0], [0, 0]], z), a = K.moebius([[1, 0], [0, 0], [1, 0], [2, 0]], w), b = K.cdiv([1, 0], K.cadd([1, 0], [2 * z[0], 2 * z[1]])); return Math.hypot(a[0] - b[0], a[1] - b[1]) < 1e-12; }));
    t('every kind count of the engine is reproduced by the table', ['emergent', 'constructed', 'library', 'identity'].every(k => D.routes.filter(r => r.kind === k).length === D.kind_counts[k]));
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (pi_derivations 0.2, circle_atlas 0.2)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.PD = K;
})();
