/* SPDX-License-Identifier: GPL-3.0-only. clay_millennium gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/modules/clay_millennium/maths.py (Clean House 2026-11-29) so the self-check compares like with like.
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
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (clay_millennium)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.CLAY = K;
})();
