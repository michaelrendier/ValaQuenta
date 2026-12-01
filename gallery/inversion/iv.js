/* SPDX-License-Identifier: GPL-3.0-only. inversion gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/engines/operators/inversion/maths.py (0.2) and circle_atlas/maths.py (0.2) so the self-check compares like with like.
   Everything is compared with window.IVDATA, baked by build_data.py from the Python engines. */
(function () {
  'use strict';
  const D = window.IVDATA || null, K = {data: D};
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  K.PI = Math.PI;
  const cadd = (a, b) => [a[0] + b[0], a[1] + b[1]], csub = (a, b) => [a[0] - b[0], a[1] - b[1]], cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  const cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; }, cabs = a => Math.hypot(a[0], a[1]);
  K.cadd = cadd; K.csub = csub; K.cmul = cmul; K.cdiv = cdiv; K.cabs = cabs;
  // inversion of radius 1 about the point P: z -> P + 1/conj(z - P)
  K.invAbout = (z, P) => { const w = csub(z, P), d = w[0] * w[0] + w[1] * w[1]; return [P[0] + w[0] / d, P[1] + w[1] / d]; };
  K.circ3 = (p, q, r) => { const d = 2 * (p[0] * (q[1] - r[1]) + q[0] * (r[1] - p[1]) + r[0] * (p[1] - q[1])); const a = p[0] * p[0] + p[1] * p[1], b = q[0] * q[0] + q[1] * q[1], c = r[0] * r[0] + r[1] * r[1];
    const ux = (a * (q[1] - r[1]) + b * (r[1] - p[1]) + c * (p[1] - q[1])) / d, uy = (a * (r[0] - q[0]) + b * (p[0] - r[0]) + c * (q[0] - p[0])) / d; return {c: [ux, uy], r: Math.hypot(p[0] - ux, p[1] - uy)}; };
  // the image of the unit circle under the inversion about P: a circle, or a line when P is on the circle (collinear image points)
  K.imageOfUnitCircle = P => { const pts = [.3, 2.1, 4.4].map(t => K.invAbout([Math.cos(t), Math.sin(t)], P)); const cross = (pts[1][0] - pts[0][0]) * (pts[2][1] - pts[0][1]) - (pts[1][1] - pts[0][1]) * (pts[2][0] - pts[0][0]);
    if (Math.abs(cross) < 1e-9) { const d = csub(pts[1], pts[0]), n = cabs(d); return {line: true, point: pts[0], dir: [d[0] / n, d[1] / n]}; } const o = K.circ3(...pts); return {line: false, c: o.c, r: o.r}; };
  // J_N: (r, θ) → (1/r, θ + π/2), i.e. z → i / conj(z)
  K.J = (r, t) => [1 / r, t + Math.PI / 2];
  K.Jz = z => cdiv([0, 1], [z[0], -z[1]]);
  K.polar = z => [Math.hypot(z[0], z[1]), Math.atan2(z[1], z[0])];
  K.rect = (r, t) => [r * Math.cos(t), r * Math.sin(t)];
  K.order = () => { const z0 = [K.rect(1.3, .4), K.rect(.37, 2.1)]; let z = z0.slice(); for (let n = 1; n <= 12; n++) { z = z.map(w => { const [r, t] = K.polar(w), [r2, t2] = K.J(r, t); return K.rect(r2, t2); }); if (z.every((w, i) => cabs(csub(w, z0[i])) < 1e-9)) return n; } return 0; };
  K.fixedSet = n => { let best = Infinity, circle = Infinity; for (let i = 0; i < n; i++) { const th = 2 * Math.PI * i / n; for (let j = 0; j < n; j++) { const r = Math.exp(Math.log(.25) + Math.log(16) * j / (n - 1)), [r2, t2] = K.J(r, th); best = Math.min(best, cabs(csub(K.rect(r2, t2), K.rect(r, th)))); }
    const [r2, t2] = K.J(1, th); circle = Math.min(circle, cabs(csub(K.rect(r2, t2), K.rect(1, th)))); } return {min: best, circle}; };
  // Smith chart: Γ = (z − 1)/(z + 1) (z a normalised impedance r + jx)
  K.cayley = z => cdiv(csub(z, [1, 0]), cadd(z, [1, 0]));
  K.cayleyInv = g => cdiv(cadd([1, 0], g), csub([1, 0], g));
  // the curvature of Schwarzschild at the horizon r = 2M (G = c = 1): K = 48 M² / r⁶; the Gaussian curvature of the horizon sphere of radius 2M is 1/(2M)²
  K.kretschmann = (M, r) => 48 * M * M / Math.pow(r, 6);
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    D.images.forEach((im, i) => { const r = K.imageOfUnitCircle(im.P); t('image of the unit circle about P #' + i + ' (line or circle)', r.line === im.line && (im.line ? Math.abs(r.dir[0] * im.dir[0] + r.dir[1] * im.dir[1]) > 1 - 1e-9 && Math.abs((r.point[0] - im.point[0]) * im.dir[1] - (r.point[1] - im.point[1]) * im.dir[0]) < 1e-9 : Math.abs(r.c[0] - im.c[0]) < 1e-9 && Math.abs(r.c[1] - im.c[1]) < 1e-9 && Math.abs(r.r - im.r) < 1e-9)); });
    t('J_N orbit of (1.3, 0.4): five points equal the engine', (() => { let [r, th] = [1.3, .4]; return D.orbit.every(([R, T], i) => { const ok1 = Math.abs(r - R) < 1e-12 && Math.abs(th - T) < 1e-12; [r, th] = K.J(r, th); return ok1; }); })());
    t('order of J_N is 4 (computed) and equals the engine', K.order() === 4 && D.order === 4);
    const fs = K.fixedSet(90); t('no fixed point: minimum displacement equals the engine', Math.abs(fs.min - D.fixed.min) < 1e-12 && fs.min > 1.4); t('on the unit circle every point moves by √2', Math.abs(fs.circle - Math.SQRT2) < 1e-9 && Math.abs(D.fixed.circle - Math.SQRT2) < 1e-9);
    t('J_N(z) = i/z̄ agrees with (1/r, θ + π/2)', (() => { const z = [1.1, -.7], [r, th] = K.polar(z), [r2, t2] = K.J(r, th), a = K.rect(r2, t2), b = K.Jz(z); return cabs(csub(a, b)) < 1e-12; })());
    D.cayley.forEach(([z, g], i) => { const q = K.cayley(z); t('Cayley map Γ = (z−1)/(z+1), sample ' + i, cabs(csub(q, g)) < 1e-12 && cabs(csub(K.cayleyInv(g), z)) < 1e-9); });
    t('the imaginary axis maps to the unit circle |Γ| = 1', [-5, -1, -.3, 0, .4, 2, 9].every(x => Math.abs(cabs(K.cayley([0, x])) - 1) < 1e-12));
    t('Re z > 0 (passive) maps inside |Γ| < 1; Re z < 0 (active) outside', [[.3, .2], [2, -3], [.01, 9]].every(z => cabs(K.cayley(z)) < 1) && [[-.3, .2], [-2, -3], [-.01, 9]].every(z => cabs(K.cayley(z)) > 1));
    t('the quarter turn of J_N is a rotation of Γ by π/2 (an eighth of a wavelength of line)', cabs(csub(K.cmul(D.quarter[0], [0, 1]), D.quarter[1])) < 1e-12);
    t('four eighth-wavelength steps (half a wavelength) return Γ', (() => { let g = D.quarter[0]; for (let k = 0; k < 4; k++) g = K.cmul(g, [0, 1]); return cabs(csub(g, D.quarter[0])) < 1e-12; })());
    D.K.forEach(([M, k, g], i) => t('curvature at the horizon, M = ' + M, Math.abs(K.kretschmann(M, 2 * M) - k) < 1e-12 * Math.max(1, k) && Math.abs(1 / Math.pow(2 * M, 2) - g) < 1e-15));
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (inversion 0.2, circle_atlas 0.2)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.IV = K;
})();
