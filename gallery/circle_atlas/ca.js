/* SPDX-License-Identifier: GPL-3.0-only. circle_atlas gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/engines/foundations/circle_atlas/maths.py (0.2) so the self-check compares like with like. Everything is compared with
   window.CADATA, baked by build_data.py from the Python engines. */
(function () {
  'use strict';
  const D = window.CADATA || null, K = {data: D};
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  K.PI = Math.PI;                                    // for drawing only
  // ---------------- inversion ----------------
  K.inv = z => { const d = z[0] * z[0] + z[1] * z[1]; return [z[0] / d, z[1] / d]; };          // z → 1/z̄ = z/|z|²
  K.enclosure = (centre, steps, invert) => { const corners = [[1, 1], [-1, 1], [-1, -1], [1, -1], [1, 1]], per = Math.floor(steps / 4); let tot = 0;
    const T = invert ? K.inv : (z => z), cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; };
    for (let s = 0; s < 4; s++) { const a = corners[s], b = corners[s + 1]; for (let k = 0; k < per; k++) {
      const p0 = T([centre[0] + a[0] + (b[0] - a[0]) * k / per, centre[1] + a[1] + (b[1] - a[1]) * k / per]), p1 = T([centre[0] + a[0] + (b[0] - a[0]) * (k + 1) / per, centre[1] + a[1] + (b[1] - a[1]) * (k + 1) / per]);
      const q = cdiv([p1[0] - p0[0], p1[1] - p0[1]], [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2]); tot += q[1]; } } return tot / 2; };
  // ---------------- Hopf ----------------
  K.hopf = (a, b) => [2 * (a[0] * b[0] + a[1] * b[1]), 2 * (a[1] * b[0] - a[0] * b[1]), a[0] * a[0] + a[1] * a[1] - b[0] * b[0] - b[1] * b[1]];   // a = z1, b = z2 as [re, im]
  K.rotc = (z, t) => [z[0] * Math.cos(t) - z[1] * Math.sin(t), z[0] * Math.sin(t) + z[1] * Math.cos(t)];
  // ---------------- polygon: Gauss–Wantzel through φ(n) a power of 2 ----------------
  K.phi = n => { let r = n, m = n; for (let p = 2; p * p <= m; p++) if (m % p === 0) { while (m % p === 0) m /= p; r -= r / p; } if (m > 1) r -= r / m; return r; };
  K.constructible = Nmax => { const out = []; for (let n = 3; n <= Nmax; n++) { const f = K.phi(n); if ((f & (f - 1)) === 0) out.push(n); } return out; };
  // ---------------- the ray equation u'' + u = 3u² (units M = 1) ----------------
  K.rk4 = (f, y, h) => { const add = (a, b, s) => a.map((v, i) => v + s * b[i]); const k1 = f(y), k2 = f(add(y, k1, h / 2)), k3 = f(add(y, k2, h / 2)), k4 = f(add(y, k3, h)); return y.map((v, i) => v + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])); };
  K.fS = y => [y[1], 3 * y[0] * y[0] - y[0]];
  K.outcome = (b, h) => { h = h || 2e-3; let y = [0, 1 / b], phi = 0, umax = 0; while (phi < 60) { const yn = K.rk4(K.fS, y, h); umax = Math.max(umax, yn[0]); if (yn[0] > .5) return {out: 'captured', umax}; if (yn[0] < 0 && phi > .3) return {out: 'escaped', umax}; y = yn; phi += h; } return {out: 'captured', umax}; };
  K.bcrit = () => { let lo = 4, hi = 7; for (let i = 0; i < 40; i++) { const mid = (lo + hi) / 2; if (K.outcome(mid).out === 'captured') lo = mid; else hi = mid; } return {b: (lo + hi) / 2, hi}; };
  K.growth = (phiEnd, n) => { const eps = 1e-8, h = phiEnd / n; let y = [1 / 3 + eps, 0]; for (let i = 0; i < n; i++) y = K.rk4(K.fS, y, h); return (y[0] - 1 / 3) / eps; };
  K.rayPath = (b, h) => { h = h || 5e-4; let y = [0, 1 / b], phi = 0; const pts = [[0, 0]]; while (phi < 60) { const yn = K.rk4(K.fS, y, h); y = yn; phi += h; pts.push([phi, y[0]]); if (y[0] > .5) return {pts, captured: true}; if (y[0] < 0 && phi > .3) return {pts, captured: false}; } return {pts, captured: true}; };
  // ---------------- the BAO ring: the constructed Alcock–Paczyński stretch (as the Python) ----------------
  K.apRatio = aPar => { const g = []; for (let i = 0; i < 801; i++) g.push(-200 + 400 * i / 800); const rs = 105, w = 12; let mx = 0, my = 0;
    for (let j = 0; j < 801; j++) for (let i = 0; i < 801; i++) { const X = g[i], Y = g[j], r = Math.hypot(X, Y / aPar), xi = Math.exp(-(r - rs) * (r - rs) / (2 * w * w)); if (xi > .999) { mx = Math.max(mx, Math.abs(X)); my = Math.max(my, Math.abs(Y)); } } return my / mx; };
  // ---------------- 3-D helpers: yaw, pitch, orthographic ----------------
  K.proj = (p, yaw, pitch) => { const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch); const x = p[0] * cy + p[2] * sy, z = -p[0] * sy + p[2] * cy, y = p[1] * cp - z * sp, z2 = p[1] * sp + z * cp; return [x, y, z2]; };
  K.stereo = x => { const d = 1 - x[0]; return [x[1] / d, x[2] / d, x[3] / d]; };
  // ---------------- self-check ----------------
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); }, close = (a, b, tol) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(b));
    // Grassmannian dimension 2(N − 2) against the measured Jacobian rank
    Object.entries(D.grassmannian).forEach(([N, r]) => t('Gr(2,' + N + ') dimension 2(N−2)', r === 2 * (+N - 2)));
    // Hopf image along the fibre against the engine
    const w = D.hopf.w, z1 = [w[0], w[1]], z2 = [w[2], w[3]];
    D.hopf.samples.forEach(([ph, im]) => { const h = K.hopf(K.rotc(z1, ph), K.rotc(z2, ph)); t('Hopf image at φ = ' + ph, im.every((v, i) => Math.abs(v - h[i]) < 1e-12)); });
    t('Hopf image is constant along the fibre (spread < 1e-12)', (() => { let mx = 0; const h0 = K.hopf(z1, z2); for (let k = 0; k < 360; k++) { const h = K.hopf(K.rotc(z1, k * Math.PI / 180), K.rotc(z2, k * Math.PI / 180)); mx = Math.max(mx, Math.hypot(h[0] - h0[0], h[1] - h0[1], h[2] - h0[2])); } return mx < 1e-12; })());
    // inversion
    D.inversion.points.forEach((p, i) => { const q = K.inv(p), r = D.inversion.images[i]; t('inversion of point ' + i, Math.hypot(q[0] - r[0], q[1] - r[1]) < 1e-12); });
    t('inversion swaps inside and outside for every sample', D.inversion.points.every(p => (Math.hypot(...p) < 1) === (Math.hypot(...K.inv(p)) > 1)));
    t('winding residue inside the loop equals the engine', close(K.enclosure([0, 0], 40000, true), D.inversion.inside_residue, 1e-12));
    t('winding residue outside the loop is 0 and equals the engine', Math.abs(K.enclosure([3, 0], 40000, true) - D.inversion.outside_residue) < 1e-12);
    // polygon
    const cons = K.constructible(200); t('constructible n ≤ 200 (Gauss–Wantzel through φ(n)) equals the engine', JSON.stringify(cons) === JSON.stringify(D.polygon.constructible) && D.polygon.agree);
    // cardioid: the two preimages of a boundary point sum to 2
    t('cardioid preimages sum to 2 and exactly one is on the unit circle', (() => { for (let k = 1; k < 120; k++) { const th = k * 2 * Math.PI / 120, mu = [Math.cos(th), Math.sin(th)], c = [mu[0] / 2 - (mu[0] * mu[0] - mu[1] * mu[1]) / 4, mu[1] / 2 - (2 * mu[0] * mu[1]) / 4];
      const d = [1 - 4 * c[0], -4 * c[1]], m = Math.hypot(...d), sq = [Math.sqrt((m + d[0]) / 2), Math.sign(d[1] || 1) * Math.sqrt((m - d[0]) / 2)], r1 = [1 - sq[0], -sq[1]], r2 = [1 + sq[0], sq[1]]; const on1 = Math.abs(Math.hypot(...r1) - 1) < 1e-9, on2 = Math.abs(Math.hypot(...r2) - 1) < 1e-9; if (on1 === on2) return false; } return D.cardioid.preimages === 2 && D.cardioid.fourier_terms === 2; })());
    // the ray equation: critical orbit and instability, the same RK4 as the engine
    const bc = K.bcrit(); t('critical impact parameter by bisection', Math.abs(bc.b - D.photon.bcrit_measured) < 1e-9); t('critical impact parameter against 3√3', Math.abs(bc.b - D.photon.bcrit_closed) < 1e-3);
    t('turning radius at b just above critical', Math.abs(1 / K.outcome(bc.hi + 1e-6).umax - D.photon.turning) < 1e-9);
    Object.entries(D.photon.growth).forEach(([ph, v]) => t('instability / cosh φ at φ = ' + ph, Math.abs(K.growth(+ph, 4000) / Math.cosh(+ph) - v) < 1e-6));   // the growth is (y − 1/3)/ε with ε = 1e-8: rounding of the difference is amplified to about 1e-8, so the tolerance is 1e-6
    // BAO: the constructed stretch
    t('Alcock–Paczyński stretch of the constructed ring', Math.abs(K.apRatio(1.1) - D.bao.ap_ratio) < 1e-9);
    t('BAO numbers are the baked CAMB values (r_drag and the peak of r²ξ)', D.bao.rdrag_Mpc > 147 && D.bao.rdrag_Mpc < 147.1 && Math.abs(D.bao.r2xi_peak_Mpc / D.bao.rdrag_Mpc - D.bao.peak_over_rdrag) < 1e-12);
    t('every viewport row carries a TO residual and a FROM status', D.viewports.length === 25 && D.viewports.every(v => v.to_residual >= 0 && (v.from_ok === null) === !v.from_checked));
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (circle_atlas 0.2)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.CA = K;
})();
