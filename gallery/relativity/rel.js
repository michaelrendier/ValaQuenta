/* SPDX-License-Identifier: GPL-3.0-only. relativity gallery: the shared library. Raw JavaScript, no libraries, no network.
   Boosts and the Thomas-Wigner rotation, the Schwarzschild orbit and light-ray equations (RK4 in the angle), Peters' binary-pulsar
   formula, and the jurisdiction (set-membership) table.  Everything is recomputed here and compared with window.RELDATA, which
   build_data.py bakes from the Python engine (ValaQuenta/engines/physics/relativity, version 0.2). */
(function () {
  'use strict';
  const D = window.RELDATA || null, K = {data: D};
  // ---- Minkowski: boosts on (ct, x, y, z), the same layout as minkowski.boost
  K.gamma = b => 1 / Math.sqrt(1 - b * b);
  K.boost = v => {
    const b2 = v[0] * v[0] + v[1] * v[1] + v[2] * v[2], g = 1 / Math.sqrt(1 - b2), L = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
    L[0][0] = g; for (let i = 0; i < 3; i++) { L[0][i + 1] = -g * v[i]; L[i + 1][0] = -g * v[i]; }
    if (b2 > 0) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) L[i + 1][j + 1] += (g - 1) * v[i] * v[j] / b2;
    return L;
  };
  K.mm = (A, B) => A.map(r => B[0].map((_, j) => r.reduce((s, a, k) => s + a * B[k][j], 0)));
  K.mv = (A, x) => A.map(r => r.reduce((s, a, k) => s + a * x[k], 0));
  K.thomasWigner = (b1, b2) => {
    const L = K.mm(K.boost([0, b2, 0]), K.boost([b1, 0, 0])), u0 = L[0][0], u = [L[1][0] / u0, L[2][0] / u0, L[3][0] / u0];
    // Python: Bc = boost(-u[1:]/u[0]) with u = L e0, then R = Bc^-1 L; the inverse of boost(v) is boost(-v), so Bc^-1 = boost(u) with u = L[1:,0]/L[0,0].
    const R = K.mm(K.boost(u), L);
    const tr = R[1][1] + R[2][2] + R[3][3], cosM = (tr - 1) / 2, g1 = K.gamma(b1), g2 = K.gamma(b2), cosF = (g1 + g2) / (1 + g1 * g2);
    return {cosMeasured: cosM, cosFormula: cosF, angleDeg: Math.acos(Math.max(-1, Math.min(1, cosM))) * 180 / Math.PI, R};
  };
  K.velAdd = (a, b) => (a + b) / (1 + a * b);
  // ---- RK4 in the angle phi with an event found by bisecting the last step
  function rk4(f, y, h) {
    const k1 = f(y), k2 = f(y.map((v, i) => v + h / 2 * k1[i])), k3 = f(y.map((v, i) => v + h / 2 * k2[i])), k4 = f(y.map((v, i) => v + h * k3[i]));
    return y.map((v, i) => v + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
  }
  function integrate(f, y0, h, phiMax, g, skipPhi, keep) {
    let y = y0.slice(), phi = 0, pts = [[0, y[0], y[1]]];
    while (phi < phiMax) {
      const yn = rk4(f, y, h);
      if (phi + h > skipPhi && g(y) > 0 && g(yn) <= 0) {            // a downward crossing inside this step: bisect on the step length
        let lo = 0, hi = h; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; (g(rk4(f, y, m)) > 0 ? lo = m : hi = m); }
        const s = (lo + hi) / 2; pts.push([phi + s, ...rk4(f, y, s)]); return {phiEnd: phi + s, pts};
      }
      y = yn; phi += h; if (keep) pts.push([phi, y[0], y[1]]);
    }
    return {phiEnd: NaN, pts};
  }
  // orbit: u'' + u = M/L^2 + 3 M u^2, u = 1/r, L^2 = M p, from periapsis (u' = 0) to the next one (u' crosses 0 downward)
  K.orbit = (p, e, M) => {
    M = M || 1; const L2 = M * p, u0 = (1 + e) / p, f = y => [y[1], M / L2 - y[0] + 3 * M * y[0] * y[0]];
    const r = integrate(f, [u0, 0], 4e-4, 4 * Math.PI, y => y[1], 1.0, true);
    return {advance: r.phiEnd - 2 * Math.PI, formula: 6 * Math.PI * M / p, pts: r.pts};
  };
  // display only: N periapsis-to-periapsis turns of the same orbit equation (the pictured path; the numbers above come from K.orbit)
  K.orbitPath = (p, e, N, M) => {
    M = M || 1; const L2 = M * p, f = y => [y[1], M / L2 - y[0] + 3 * M * y[0] * y[0]], adv = K.orbit(p, e, M).advance, h = 4e-4, total = N * (2 * Math.PI + adv);
    let y = [(1 + e) / p, 0], phi = 0; const pts = [[0, y[0]]];
    while (phi < total) { y = rk4(f, y, h); phi += h; pts.push([phi, y[0]]); }
    return pts;
  };
  // light: u'' + u = 3 M u^2 from u = 0 with u' = 1/b, until u returns to 0
  K.light = (b, M) => {
    M = M || 1; const f = y => [y[1], -y[0] + 3 * M * y[0] * y[0]];
    const r = integrate(f, [0, 1 / b], 4e-4, 4 * Math.PI, y => y[0], 1e-3, true);
    return {deflection: r.phiEnd - Math.PI, first: 4 * M / b, second: 4 * M / b * (1 + 15 * Math.PI * M / (16 * b)), pts: r.pts};
  };
  // ---- Peters (1964), SI units, the same constants as the engine
  K.fe = e => (1 + 73 / 24 * e * e + 37 / 96 * Math.pow(e, 4)) / Math.pow(1 - e * e, 3.5);
  K.pbdot = (Pb, e, m1, m2) => {
    const G = D.const.G, C = D.const.C, Msun = D.const.GM_SUN / G;
    return -(192 * Math.PI / 5) * Math.pow(G, 5 / 3) / Math.pow(C, 5) * Math.pow(Pb / (2 * Math.PI), -5 / 3) * K.fe(e) * (m1 * m2) * Math.pow(m1 + m2, -1 / 3) * Math.pow(Msun, 5 / 3);
  };
  // ---- jurisdictions: the set-membership test
  K.verdict = (space, op) => { const s = D.spaces[space]; return s.legal.includes(op) ? 'legal' : s.illegal.includes(op) ? 'illegal' : 'undeclared'; };
  K.operations = () => Object.keys(D.crossing);
  K.isCrossing = op => { let l = false, i = false; Object.keys(D.spaces).forEach(s => { const v = K.verdict(s, op); if (v === 'legal') l = true; if (v === 'illegal') i = true; }); return l && i; };
  // ---- drawing helpers
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  // ---- the self-check: this file against the Python numbers
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    D.boosts.forEach(([b1, b2, cosPy, angPy, vadd]) => { const w = K.thomasWigner(b1, b2); t('TW cos ' + b1 + ',' + b2, Math.abs(w.cosMeasured - cosPy) < 1e-12 && Math.abs(w.angleDeg - angPy) < 1e-6);
      t('TW formula ' + b1 + ',' + b2, Math.abs(w.cosFormula - w.cosMeasured) < 1e-12); t('velocity addition', Math.abs(K.velAdd(b1, b2) - vadd) < 1e-14); });
    D.orbit.forEach(([p, e, adv]) => t('orbit p=' + p + ' e=' + e, Math.abs(K.orbit(p, e).advance - adv) < 1e-7));
    D.light.forEach(([b, d]) => t('light b=' + b, Math.abs(K.light(b).deflection - d) < 1e-7));
    D.pulsar.curve.forEach(([e, py]) => t('Pbdot e=' + e, Math.abs(K.pbdot(D.pulsar.Pb_s, e, D.pulsar.m1, D.pulsar.m2) / py - 1) < 1e-12));
    Object.keys(D.crossing).forEach(op => { t('crossing ' + op, K.isCrossing(op) === D.crossing[op].crossing);
      Object.keys(D.spaces).forEach(s => t('verdict ' + s + '/' + op, (D.crossing[op].legal_in.includes(s) ? 'legal' : D.crossing[op].illegal_in.includes(s) ? 'illegal' : 'undeclared') === K.verdict(s, op))); });
    const el = document.getElementById('selfcheck');
    if (el) { el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (relativity 0.2)</span>'
      : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>'; }
    return {ok, n, bad};
  };
  window.REL = K;
})();
