/* SPDX-License-Identifier: GPL-3.0-only. derivation_chain gallery: the shared library. Raw JavaScript, no libraries, no network.
   Each routine mirrors the Python of ValaQuenta/engines/riemann_and_primes/derivation_chain/maths.py (0.2) so the self-check compares like with like.
   Everything is compared with window.DCDATA, baked by build_data.py from the Python engine (mpmath for ξ, PARI for the curves). */
(function () {
  'use strict';
  const D = window.DCDATA || null, K = {data: D};
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  K.PI = Math.PI; K.LN10 = Math.log(10);
  // |Π_p (1 − p^(−s))^(−1)| over the first primes, s = σ + it: the truncated Euler product the engine uses
  K.eulerAbs = (sigma, t, primes) => { let re = 1, im = 0; primes.forEach(p => { const a = Math.pow(p, -sigma), th = t * Math.log(p), fr = 1 - a * Math.cos(th), fi = a * Math.sin(th), d = fr * fr + fi * fi;
      const qr = fr / d, qi = -fi / d, nr = re * qr - im * qi, ni = re * qi + im * qr; re = nr; im = ni; }); return Math.hypot(re, im); };
  // Lambert W(1) by Newton: w e^w = 1
  K.lambertW1 = () => { let w = 0.5; for (let i = 0; i < 60; i++) { const e = Math.exp(w); w -= (w * e - 1) / (e * (w + 1)); } return w; };
  K.gap = d => K.lambertW1() - d * K.LN10;                                  // A_PI − d*·ln 10
  // the thirteen simple weight functions of tower_weight_null, in the engine's order
  K.dims = [1, 2, 4, 8];
  K.weights = [d => d, d => d * d, Math.sqrt, d => Math.log(d + 1), d => Math.log2(d + 1), d => Math.log2(d), Math.log, d => 1, d => d * Math.log(d), d => 1 / d, d => d + 1, d => Math.log2(d) + 1, d => Math.log(d) + 1];
  K.towerValues = dstar => K.weights.map(f => dstar * K.dims.reduce((s, d) => s + f(d), 0));
  K.parseRat = s => { const q = s.split('/'); return q.length === 2 ? (+q[0]) / (+q[1]) : +q[0]; };
  K.onCurve = (a, x, y) => Math.abs(y * y + a[2] * y - (x * x * x + a[1] * x * x + a[3] * x + a[4]));
  // the landscape: terraces of run d (digits) and rise Ω (nats) under the cone z = ln10·r; the spiral T: x → x^(1+i d*), u = ln x
  K.spiral = (d, N, n) => { const W = K.lambertW1(), out = []; for (let k = 0; k <= n; k++) { const u = N * W * k / n; out.push([u / K.LN10, d * u, u]); } return out; };
  K.proj = (p, yaw, pitch, scale, cx, cy) => { const cyw = Math.cos(yaw), syw = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    const x = p[0] * cyw - p[1] * syw, y = p[0] * syw + p[1] * cyw, z = p[2];               // yaw about the vertical (ln) axis
    const sx = x, sy = z * cp + y * sp, dep = y * cp - z * sp;                              // pitch tilts the vertical axis toward the viewer
    return [cx + scale * sx, cy - scale * sy, dep]; };
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    const C = D.conj, W = K.lambertW1();
    let mx = 0, mc = 0; C.t.forEach((tt, i) => { mx = Math.max(mx, Math.abs(K.eulerAbs(0.5, tt, C.primes) - C.euler15[i])); mc = Math.max(mc, Math.abs(K.eulerAbs(0.5, -tt, C.primes) - C.euler15_neg[i])); });
    t('15-prime Euler product at s = ½ + it, 401 values of t, equals the engine (max difference ' + mx.toExponential(1) + ')', mx < 1e-9);
    t('|E(½ − it)| equals |E(½ + it)| at every t (a complex number and its conjugate)', mc < 1e-9 && C.t.every((tt, i) => Math.abs(K.eulerAbs(0.5, -tt, C.primes) - K.eulerAbs(0.5, tt, C.primes)) < 1e-12));
    C.xipairs.forEach((p, i) => t('ξ(s) = ξ(1−s) in the baked mpmath values, sample ' + i, Math.hypot(p.xi[0] - p.xi_1ms[0], p.xi[1] - p.xi_1ms[1]) < 1e-12 * Math.max(1e-6, Math.hypot(...p.xi)) + 1e-18));
    t('the engine\'s zeros are minima of |ξ| on the grid (first two)', [C.zeros[0], C.zeros[1]].every(z => { const i = Math.round(z * 10); return C.xi_abs[i] < C.xi_abs[Math.max(0, i - 3)] && C.xi_abs[i] < C.xi_abs[i + 3]; }));
    const G = D.gap;
    t('Lambert W(1) by Newton equals the baked A_PI (1e-15)', Math.abs(W - G.A_PI) < 1e-15);
    t('d* taut = W(1)/ln 10 equals the baked value', Math.abs(W / K.LN10 - G.taut) < 1e-15);
    t('gap A_PI − d*·ln 10 for 31 values of d* equals the engine (1e-14)', G.d.every((d, i) => Math.abs(K.gap(d) - G.gap[i]) < 1e-14));
    t('the gap at the working value 0.246 equals GAP = 0.000707357533…', Math.abs(K.gap(0.246) - G.GAP_working) < 1e-14 && Math.abs(G.GAP_working - 0.000707357533) < 1e-9);
    t('the gap is zero at d* = d*_taut and changes sign there', Math.abs(K.gap(G.taut)) < 1e-15 && K.gap(G.taut - 1e-4) > 0 && K.gap(G.taut + 1e-4) < 0);
    const T = D.tower, tv = K.towerValues(T.dstar_working);
    t('the thirteen tower weights recomputed equal the engine', tv.every((v, i) => Math.abs(v - T.values[i]) < 1e-12));
    const dist = tv.map(v => Math.abs(v - K.LN10)), bi = dist.indexOf(Math.min(...dist));
    t('the closest weight to ln 10 and its distance equal the engine', T.names[bi] === T.closest && Math.abs(dist[bi] - T.closest_distance) < 1e-12);
    const gr = Array.from({length: T.grid_n}, (_, k) => 1 + 3 * k / (T.grid_n - 1)), near = gr.map(x => Math.min(...tv.map(v => Math.abs(v - x))));
    t('the fraction of grid targets in [1, 4] reached as closely equals the engine\'s grid count', Math.abs(near.filter(x => x <= dist[bi] + 1e-12).length / T.grid_n - T.fraction_grid) < 1e-12);
    const hist = new Array(30).fill(0); near.forEach(x => hist[Math.min(29, Math.floor(x / 0.02))]++);
    t('the histogram of nearest distances equals the engine\'s', hist.every((h, i) => h === T.hist[i]));
    t('the engine\'s three printed hypotheses: log₂(dim+1) is the closest of the three', (() => { const e = T.engine_three; return e.slice().sort((a, b) => a[2] - b[2])[0][0] === 'log₂(dim+1)'; })());
    D.ranks.curves.forEach(c => { let mr = 0; c.points.forEach(p => { mr = Math.max(mr, K.onCurve(c.ainvs, p.x, p.y), Math.abs(K.parseRat(p.xs) - p.x) + Math.abs(K.parseRat(p.ys) - p.y)); });
      t('curve ' + c.label + ': ' + c.points.length + ' rational points lie on the curve (max residual ' + mr.toExponential(1) + ')', mr < 1e-8 * Math.max(1, ...c.points.map(p => Math.abs(p.y)))); });
    t('ranks: rank = analytic rank on the four curves; the typed rank is wrong only for y²=x³−x²−2x', D.ranks.curves.every(c => c.rank_lo === c.rank_hi && c.rank_lo === c.analytic_rank) && D.ranks.curves.map(c => c.typed === c.rank_lo).join() === 'true,true,true,false');
    const Lz = D.ranks.lambda.zeta, LE = D.ranks.lambda.E32;
    t('Λ_ζ(s) = Λ_ζ(1−s) on the baked grid (centre ½)', Lz.Lambda.every((v, i) => Math.abs(v - Lz.Lambda[Lz.Lambda.length - 1 - i]) < 1e-9 * Math.max(1, Math.abs(v))));
    t('Λ_E(s) = Λ_E(2−s) on the baked grid (centre 1)', LE.Lambda.every((v, i) => Math.abs(v - LE.Lambda[LE.Lambda.length - 1 - i]) < 1e-9 * Math.max(1, Math.abs(v))));
    t('Λ_E is NOT symmetric about ½: Λ_E(0.4) ≠ Λ_E(0.6)', (() => { const i4 = LE.s.findIndex(s => Math.abs(s - 0.4) < 1e-9), i6 = LE.s.findIndex(s => Math.abs(s - 0.6) < 1e-9); return Math.abs(LE.Lambda[i4] - LE.Lambda[i6]) > 1e-3; })());
    const L = D.land;
    t('landscape: d*_taut, the rise Ω per step and the slope ln 10 = Ω/d*_taut', Math.abs(L.taut - W / K.LN10) < 1e-15 && Math.abs(L.A_PI / L.taut - K.LN10) < 1e-14 && Math.abs(L.step_per_decade - 1 / L.taut) < 1e-12);
    t('landscape: the crossing X* = e^Ω has log₁₀ X* = d*_taut and ln X* = Ω', Math.abs(Math.log10(Math.exp(W)) - L.taut) < 1e-14 && Math.abs(Math.log(L.X_star) - L.A_PI) < 1e-14 && Math.abs(L.X_star - Math.exp(W)) < 1e-13);
    L.spiral.forEach((s, j) => { const mine = K.spiral(s.d, L.N, 240); t('landscape: the spiral x^(1+i d*) for d* = ' + s.d.toFixed(5) + ' (241 points) equals the engine', mine.every((p, i) => Math.abs(p[0] - s.pts[i][0]) < 1e-12 && Math.abs(p[1] - s.pts[i][1]) < 1e-12 && Math.abs(p[2] - s.pts[i][2]) < 1e-12)); });
    t('landscape: after n steps of the working run the cone misses the terrace by n × GAP (n = 6)', Math.abs(6 * (L.working * K.LN10) - 6 * L.A_PI + 6 * L.gap_per_step) < 1e-12);
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (derivation_chain 0.2)</span>' : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.DC = K;
})();
