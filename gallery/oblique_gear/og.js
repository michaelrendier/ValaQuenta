/* SPDX-License-Identifier: GPL-3.0-only. oblique_gear gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/engines/operators/oblique_gear/maths.py (0.2) so the self-check compares like with like.
   Everything is compared with window.OGDATA, baked by build_data.py from the Python engine and the public SPARC tables. */
(function () {
  'use strict';
  const D = window.OGDATA || null, K = {data: D}, PI = Math.PI;
  K.PI = PI;
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  const mod = (a, m) => ((a % m) + m) % m;
  K.mod = mod;
  // ---------------- Wankel geometry ----------------
  K.apex = (phi, R, e, k, ratio) => { const r = ratio === undefined ? 1 / 3 : ratio, th = r * phi + 2 * PI * k / 3; return [e * Math.cos(phi) + R * Math.cos(th), e * Math.sin(phi) + R * Math.sin(th)]; };
  K.arcPoints = (phi, R, e, k, n) => { const a = phi + 2 * PI * k, b = a + 2 * PI, out = []; for (let i = 0; i <= n; i++) out.push(K.apex(a + (b - a) * i / n, R, e, 0)); return out; };
  K.area = (phi, R, e, k, n) => { n = n || 480; const p = K.arcPoints(phi, R, e, k, n); let s = 0; for (let i = 0; i <= n; i++) { const a = p[i], b = p[(i + 1) % (n + 1)]; s += a[0] * b[1] - b[0] * a[1]; } return Math.abs(0.5 * s); };
  const cycCache = {};
  K.cycle = (R, e) => { const key = R + ':' + e; if (cycCache[key]) return cycCache[key]; const N = 2161, ph = [], A = []; for (let i = 0; i < N; i++) { ph.push(6 * PI * i / (N - 1)); A.push(K.area(ph[i], R, e, 0)); }
    const ext = []; for (let i = 1; i < N - 1; i++) if ((A[i] - A[i - 1]) * (A[i + 1] - A[i]) < 0) ext.push([ph[i], A[i] < A[i - 1] ? 'min' : 'max']);
    const i0 = ext.findIndex(x => x[1] === 'min'), seq = ext.slice(i0).concat(ext.slice(0, i0).map(x => [x[0] + 6 * PI, x[1]]));
    return cycCache[key] = {p0: seq[0][0], b1: seq[1][0], t2: seq[2][0], b2: seq[3][0], amin: Math.min(...A), amax: Math.max(...A), ext: ext.map(x => x[0] * 180 / PI)}; };
  K.volume = (u, cr, R, e) => { const c = K.cycle(R, e); return 1 / (cr - 1) + (K.area(c.p0 + u, R, e, 0) - c.amin) / (c.amax - c.amin); };
  // the ideal-cycle pressure of one chamber (a MODEL with assumed inputs); closure that caches the volumes at the stroke boundaries
  K.model = (cr, n, rise, R, e) => { const c = K.cycle(R, e), u1 = c.b1 - c.p0, u2 = c.t2 - c.p0, u3 = c.b2 - c.p0, vb = K.volume(u1, cr, R, e), vt = K.volume(u2, cr, R, e);
    const P = u => { u = mod(u, 6 * PI); if (u < u1) return 1; const v = K.volume(u, cr, R, e); if (u < u2) return Math.pow(vb / v, n); if (u < u3) return Math.pow(vb / vt, n) * rise * Math.pow(vt / v, n); return 1; };
    return {P, V: u => K.volume(u, cr, R, e), u1, u2, u3}; };
  K.portPhase = (phi, psi) => psi - mod(psi - phi, 2 * PI);
  K.contactSpeed = (ratio, rr, rp, phi0, h) => { rr = rr || 3; rp = rp || 2; phi0 = phi0 === undefined ? 0.7 : phi0; h = h || 1e-6; const e = rr - rp, th = p => ratio * p, psi0 = phi0 + PI - th(phi0);
    const pt = p => [e * Math.cos(p) + rr * Math.cos(psi0 + th(p)), e * Math.sin(p) + rr * Math.sin(psi0 + th(p))], a = pt(phi0 + h), b = pt(phi0 - h); return Math.hypot(a[0] - b[0], a[1] - b[1]) / (2 * h); };
  // ---------------- angles ----------------
  K.thetaCrank = d => Math.atan(d) * 180 / PI;
  K.tangentDeg = x => Math.atan((2 / PI) / (1 + x * x)) * 180 / PI;
  K.matchX = d => Math.sqrt(2 / (PI * d) - 1);
  K.helixDeg = (d, L) => Math.atan(PI * d / L) * 180 / PI;
  // ---------------- SPARC fraction ----------------
  K.fractions = (rows, q, nmin, yd, yb) => { const out = []; rows.forEach(r => { if (q !== null && r.q !== q) return; if (r.pts < nmin) return; const vf = (r.o[0][0] + r.o[1][0] + r.o[2][0]) / 3; if (vf < 5) return;
      const vb = r.o.map(p => Math.sqrt(Math.max(p[1] * p[1] + yd * p[2] * p[2] + yb * p[3] * p[3], 0))).reduce((a, b) => a + b, 0) / 3; out.push(vb * vb / (vf * vf)); }); return out; };
  K.stats = f => { const n = f.length, m = f.reduce((a, b) => a + b, 0) / n, sd = Math.sqrt(f.reduce((a, b) => a + (b - m) * (b - m), 0) / (n - 1)), s = f.slice().sort((a, b) => a - b), med = n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
    const z = 1.959964, tc = z + (Math.pow(z, 3) + z) / (4 * (n - 1)) + (5 * Math.pow(z, 5) + 16 * Math.pow(z, 3) + 3 * z) / (96 * Math.pow(n - 1, 2)), h = tc * sd / Math.sqrt(n); return {n, mean: m, sd, median: med, ci: [m - h, m + h]}; };
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    const W = D.wankel, R = W.R, E = W.E;
    let mx = 0; W.areas.forEach(([p, k, a]) => { mx = Math.max(mx, Math.abs(K.area(p, R, E, k) - a) / a); });
    t('chamber area, 36 values (12 shaft angles × 3 chambers), equals the engine (max relative difference ' + mx.toExponential(1) + ')', mx < 1e-9);
    const c = K.cycle(R, E);
    t('the extrema of one chamber are at 90°, 360°, 630°, 900° (270° apart: four strokes in 1080°)', c.ext.length === 4 && c.ext.every((x, i) => Math.abs(x - W.extrema_deg[i]) < 0.2) && c.ext.every((x, i) => i === 0 || Math.abs(x - c.ext[i - 1] - 270) < 0.5));
    t('swept area A_max − A_min equals 3√3·R·E to 1e-5 and the engine\'s value', Math.abs((c.amax - c.amin) - 3 * Math.sqrt(3) * R * E) / (3 * Math.sqrt(3) * R * E) < 2e-5 && Math.abs((c.amax - c.amin) - W.swept) < 1e-9);
    t('the three chambers always sum to the same area (spread < 1e-9)', [0.4, 1.3, 2.2, 3.9, 5.5, 7.7, 11.1].map(p => K.area(p, R, E, 0) + K.area(p, R, E, 1) + K.area(p, R, E, 2)).reduce((a, b, i, arr) => Math.max(a, Math.abs(b - arr[0])), 0) < 1e-9);
    const m = K.model(W.defaults.cr, W.defaults.n, W.defaults.rise, R, E);
    t('chamber volume at 14 phases equals the engine', W.vols.every(([u, v]) => Math.abs(m.V(u) - v) < 1e-9));
    t('model pressure at 14 phases equals the engine (an ideal cycle with assumed inputs)', W.press.every(([u, p]) => Math.abs(m.P(u) - p) < 1e-7 * Math.max(1, p)));
    t('sensor waveform at a fixed port, 15 values, equals the engine and has period 2π', W.ports.every(([phi, psi, v]) => Math.abs(m.P(K.portPhase(phi, psi)) - v) < 1e-7 * Math.max(1, v) && Math.abs(m.P(K.portPhase(phi + 2 * PI, psi)) - v) < 1e-7 * Math.max(1, v)));
    t('gear ratio: the contact point is at rest for 1/3 and moves for 1/2 (ring 3, pinion 2), and 1/4 for ring 4, pinion 3', K.contactSpeed(1 / 3) < 1e-6 && Math.abs(K.contactSpeed(.5) - W.speeds.wrong) < 1e-6 && K.contactSpeed(.25, 4, 3) < 1e-6 && Math.abs(W.speeds.right) < 1e-6);
    const A = D.angles;
    t('θ_crank = arctan d* at 0.246 and Ω/ln 10; the angle moved by half a unit of the last digit', Math.abs(K.thetaCrank(A.D_STAR) - A.theta_working) < 1e-10 && Math.abs(K.thetaCrank(A.D_STAR_TAUT) - A.theta_taut) < 1e-10 && Math.abs((K.thetaCrank(A.D_STAR + 5e-4) - K.thetaCrank(A.D_STAR - 5e-4)) / 2 - A.input_uncertainty) < 1e-5);
    t('the galaxy tangent at r_t is arctan(1/π) = 17.6568° and the deviation is 3.8364° = 142 times the tolerance', Math.abs(K.tangentDeg(1) - A.tangent_deg) < 1e-10 && Math.abs(A.tangent_deg - A.theta_working - A.deviation) < 1e-10 && Math.abs(A.deviation / A.input_uncertainty - A.ratio) < 1e-9);
    t('matching radius x = √(2/(π d*) − 1); the near match to cbrt 2 is smaller than the movement of x under the rounding of d*', Math.abs(K.matchX(A.D_STAR) - A.x_working) < 1e-12 && Math.abs(K.matchX(A.D_STAR_TAUT) - A.x_taut) < 1e-12 && Math.abs(Math.abs(Math.cbrt(2) - A.x_working) - A.nearest_gap) < 1e-12 && A.nearest_gap < A.x_uncertainty);
    D.helix.samples.forEach(([d, L, b], i) => t('helix angle from lead, sample ' + i + ' (tan β = π d / L)', Math.abs(K.helixDeg(d, L) - b) < 1e-10));
    if (D.sparc) {
      const S = D.sparc, f = K.stats(K.fractions(S.rows, 1, 8, .5, .5));
      t('SPARC: N = 97 and the mean baryonic fraction 0.249005 (Q = 1, ≥ 8 points, M/L 0.5) equal the engine', f.n === S.N && f.n === 97 && Math.abs(f.mean - S.mean) < 1e-9 && Math.abs(f.sd - S.sd) < 1e-9);
      t('SPARC: the 95% interval equals the engine\'s [0.2262, 0.2718] (Cornish–Fisher t, 2e-5)', Math.abs(f.ci[0] - S.ci95[0]) < 2e-5 && Math.abs(f.ci[1] - S.ci95[1]) < 2e-5);
      t('SPARC: the M/L sweep rows equal the engine (8 values)', S.sweep.every(r => Math.abs(K.stats(K.fractions(S.rows, 1, 8, r.ml, r.ml)).mean - r.mean) < 1e-9));
      let lo = .1, hi = 1.5; for (let i = 0; i < 40; i++) { const mid = (lo + hi) / 2; if (K.stats(K.fractions(S.rows, 1, 8, mid, mid)).mean > S.d_star) hi = mid; else lo = mid; }
      t('SPARC: the M/L at which the mean equals 0.246 is 0.4905 (bisection equals the engine)', Math.abs((lo + hi) / 2 - S.ml_at_d_star) < 1e-9);
      t('SPARC: the Q = 2 subsample (n ≥ 4) gives 0.2994', Math.abs(K.stats(K.fractions(S.rows, 2, 4, .5, .5)).mean - S.q2_mean) < 1e-9);
    }
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (oblique_gear 0.2)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.OG = K;
})();
