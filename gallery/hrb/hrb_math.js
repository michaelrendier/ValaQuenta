/* hrb_math.js -- JavaScript ports of the Python engines the H_RB gallery draws, so a page can recompute live and check itself against the engine's data.
   Pure functions, no DOM: used in the browser (window.HRBMATH) and under node (module.exports) by gallery/hrb/test_hrb_math.js.
   Sources (each port names its Python original):
     engines/operators/h_rb_hat/oblique_sigma_rb.py  -> sigmaRb, tiltAxis, pRB, sigSelf, rotPair, balanceAngle, balanced, step, embedTilt, rectSigma
     engines/operators/h_rb_hat/maths.py             -> coupling sums, redE, blueW, blueE, euler, theory
     TuringStack/udeo_crypto/hypercomplex_laplacian.py -> t32mul, leftRows, rankNullity, traceLap
   A port is a second implementation: when it agrees with the engine's own numbers (data/hrb_data.js) that is a check; when it does not, the page says so. */
(function (root) {
  const M = {};
  M.REP = [0, 1, 2, 3, 8, 9, 10, 11];
  // ── complex numbers as [re, im] ──
  const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  M.cmul = cmul;
  // ── oblique_sigma_rb.py ──
  M.sigmaRb = (psi) => psi.map((z, k) => { const w = psi[k ^ 4]; return cmul(z, [w[0], -w[1]]); });
  M.tiltAxis = (psi) => { const s = M.sigmaRb(psi); return { tilt: M.REP.map((j) => s[j][0]), axis: M.REP.map((j) => s[j][1]), s }; };
  M.pRB = (psi) => { let r = 0, b = 0; M.REP.forEach((k) => { const a = psi[k], c = psi[k ^ 4]; r += (a[0] + c[0]) ** 2 + (a[1] + c[1]) ** 2; b += (a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2; }); return [r / 2, b / 2]; };
  M.sigSelf = (psi) => { const [r, b] = M.pRB(psi); return [r / (r + b), r, b]; };
  M.rotPair = (psi, j, th) => {
    const a = j, b = j ^ 4, c = Math.cos(th), s = Math.sin(th), o = psi.map((z) => z.slice());
    o[a] = [c * psi[a][0] - s * psi[b][0], c * psi[a][1] - s * psi[b][1]];
    o[b] = [s * psi[a][0] + c * psi[b][0], s * psi[a][1] + c * psi[b][1]];
    return o;
  };
  const abs2 = (z) => z[0] * z[0] + z[1] * z[1];
  M.balanceAngle = (psi, k) => {
    const w = psi[k ^ 4], z = cmul(psi[k], [w[0], -w[1]]), d2 = abs2(psi[k]) - abs2(w);
    return (d2 || z[0]) ? 0.5 * Math.atan2(-2 * z[0], d2) : 0;
  };
  M.balanced = (psi, lam) => { let p = psi; M.REP.forEach((k) => { p = M.rotPair(p, k, lam * M.balanceAngle(p, k)); }); return p; };
  M.step = (p, g) => {   // the midpoint step of the gallery's gear flow (experiments.py _step)
    const t0 = M.tiltAxis(p).tilt; let h = p;
    M.REP.forEach((k, i) => { h = M.rotPair(h, k, 0.5 * g * t0[i]); });
    const t1 = M.tiltAxis(h).tilt; let out = p;
    M.REP.forEach((k, i) => { out = M.rotPair(out, k, g * t1[i]); });
    return out;
  };
  M.embedTilt = (tilt, energy) => {
    const psi = Array.from({ length: 16 }, () => [0, 0]);
    M.REP.forEach((j, i) => {
      const phi = 0.5 * Math.asin(Math.max(-1, Math.min(1, 2 * tilt[i] / energy)));
      psi[j] = [Math.sqrt(energy) * Math.cos(phi), 0]; psi[j ^ 4] = [Math.sqrt(energy) * Math.sin(phi), 0];
    });
    return psi;
  };
  M.rectSigma = (tilt) => { const s = tilt.reduce((a, t) => a + Math.abs(t), 0); return 0.5 + (tilt.reduce((a, t) => a + t, 0) / 2) / s; };
  // the rectifier page's own embedding: a = sign·sqrt|t|, b = sqrt|t|  (experiments.py E12)
  M.rectEmbed = (tt) => { let red = 0, blue = 0; tt.forEach((t) => { const b = Math.sqrt(Math.abs(t)), a = Math.sign(t) * b; red += (a + b) ** 2 / 2; blue += (a - b) ** 2 / 2; }); return red / (red + blue); };
  // ── maths.py ──
  M.coupling = (sigma, primes, n) => { let s = 0; for (let i = 0; i < n; i++) s += Math.pow(primes[i], -sigma); return s; };
  M.alphaBeta = (sigma, tau, primes, n) => {   // Re and -Im-sine sums of the Dirichlet sum at s = sigma + i tau
    let a = 0, b = 0; for (let i = 0; i < n; i++) { const p = primes[i], w = Math.pow(p, -sigma), l = Math.log(p) * tau; a += w * Math.cos(l); b -= w * Math.sin(l); }
    return [a, b];
  };
  M.plane = (primes, n, sig, tau) => {   // alpha and beta over a (tau, sigma) grid, for the first n primes; rows are tau, columns sigma
    const lnp = primes.slice(0, n).map(Math.log), W = sig.map((s) => primes.slice(0, n).map((p) => Math.pow(p, -s))), A = [], B = [];
    for (const t of tau) {
      const c = lnp.map((l) => Math.cos(t * l)), sn = lnp.map((l) => Math.sin(t * l)), ra = new Array(sig.length), rb = new Array(sig.length);
      for (let j = 0; j < sig.length; j++) { let a = 0, b = 0; const w = W[j]; for (let q = 0; q < n; q++) { a += w[q] * c[q]; b -= w[q] * sn[q]; } ra[j] = a; rb[j] = b; }
      A.push(ra); B.push(rb);
    }
    return { alpha: A, beta: B };
  };
  M.redE = (x, p) => x * p;
  M.blueW = (x, g2, g3) => {   // the engine's 4-term Laurent series of the Weierstrass function: 1/x² + g2 x²/20 + g3 x⁴/28 + g2² x⁶/1200
    if (Math.abs(x) < 1e-9) return Infinity;
    const x2 = x * x; return 1 / x2 + g2 * x2 / 20 + g3 * x2 * x2 / 28 + g2 * g2 * x2 * x2 * x2 / 1200;
  };
  M.blueE = (x, p, g2, g3) => { const w = M.blueW(x, g2, g3); return w === Infinity ? Infinity : 0.5 * p * p + w; };
  M.euler = (sigma, t, primes, n) => {   // |Π (1 − p^−s)^−1| over the first n primes, skipping a vanishing factor as the engine does
    let re = 1, im = 0;
    for (let i = 0; i < n; i++) {
      const p = primes[i], w = Math.pow(p, -sigma), l = Math.log(p) * t, fr = 1 - w * Math.cos(l), fi = w * Math.sin(l), m = fr * fr + fi * fi;
      if (Math.sqrt(m) < 1e-15) continue;
      const ir = fr / m, ii = -fi / m; [re, im] = [re * ir - im * ii, re * ii + im * ir];
    }
    return Math.hypot(re, im);
  };
  M.theory = (s) => s >= 1.9 ? 'General Relativity' : Math.abs(s - 1) < 0.05 ? 'Yang-Mills / Standard Model' : Math.abs(s - 0.5) < 0.05 ? 'Quantum Mechanics / Riemann Zeros'
    : (s > 0 && s < 0.5) ? 'Fermat Forbidden Zone' : s <= 0 ? 'Trivial / Poincaré' : 'Intermediate coupling';
  // ── hypercomplex_laplacian.py (Cayley–Dickson over GF(2)) ──
  M.t32mul = function t(a, b, dim) {
    if (dim === 1) return (a & b) >>> 0;
    const half = dim >>> 1, mask = half === 32 ? 0xFFFFFFFF : ((1 << half) - 1) >>> 0;
    const a1 = (a & mask) >>> 0, a2 = (a >>> half) >>> 0, b1 = (b & mask) >>> 0, b2 = (b >>> half) >>> 0;
    const lo = (t(a1, b1, half) ^ t(b2, a2, half)) >>> 0, hi = (t(b2, a1, half) ^ t(a2, b1, half)) >>> 0;
    return (lo | (hi << half)) >>> 0;
  };
  M.popcount = (v) => { v = v >>> 0; let c = 0; while (v) { v &= v - 1; c++; } return c; };
  M.nilpotent = (w, dim) => w !== 0 && M.t32mul(w, w, dim) === 0;
  M.leftRows = (w, dim) => {
    const cols = []; for (let j = 0; j < dim; j++) cols.push(M.t32mul(w, (1 << j) >>> 0, dim));
    const rows = new Array(dim).fill(0);
    for (let j = 0; j < dim; j++) for (let i = 0; i < dim; i++) if ((cols[j] >>> i) & 1) rows[i] |= (1 << j);
    return rows;
  };
  M.rankNullity = (rows) => {
    const dim = rows.length, m = rows.slice(); let rank = 0;
    for (let col = 0; col < dim; col++) {
      let piv = -1; for (let r = rank; r < dim; r++) if ((m[r] >>> col) & 1) { piv = r; break; }
      if (piv < 0) continue;
      [m[rank], m[piv]] = [m[piv], m[rank]];
      for (let r = 0; r < dim; r++) if (r !== rank && ((m[r] >>> col) & 1)) m[r] ^= m[rank];
      rank++;
    }
    return [rank, dim - rank];
  };
  M.traceLap = (w, dim) => { const T = dim === 32 ? 0xFFFFFFFF : ((1 << dim) - 1) >>> 0, lap = M.t32mul(w, T, dim); return { lap, dist: M.popcount(lap), nodal: lap === 0, nilpotent: M.nilpotent(w, dim) }; };
  M.basisTable32 = () => { const t = []; for (let i = 0; i < 32; i++) { t.push([]); for (let j = 0; j < 32; j++) t[i].push(M.t32mul((1 << i) >>> 0, (1 << j) >>> 0, 32)); } return t; };
  M.composites32 = () => { const c = []; for (let i = 0; i < 32; i++) for (let j = i + 1; j < 32; j++) c.push([i, j]); return c; };
  M.compProduct = (tab, a, b) => { let r = 0; for (const i of a) for (const j of b) r ^= tab[i][j]; return r >>> 0; };
  // ── small utilities ──
  M.rng = (seed) => { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  M.gauss = (r) => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  M.maxAbsDiff = (a, b) => { let m = 0; for (let i = 0; i < a.length; i++) m = Math.max(m, Math.abs(a[i] - b[i])); return m; };
  if (typeof module !== 'undefined' && module.exports) module.exports = M; else root.HRBMATH = M;
})(typeof window !== 'undefined' ? window : globalThis);
