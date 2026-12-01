/* SPDX-License-Identifier: GPL-3.0-only. tier8_sedenion gallery: the shared library. Raw JavaScript, no libraries, no network.
   The Cayley-Dickson product, the left-multiplication matrix L_a, its singular values (square roots of the eigenvalues of L^T L by Jacobi rotations),
   the zero-divisor partners of a unit a, the de Sitter attractor and the logarithmic law of the zeta mean square.  Everything computed here is compared
   with window.T8DATA, which build_data.py bakes from the Python engine (ValaQuenta/engines/sedenion_algebra/tier8_sedenion, version 0.2).  The zeta values themselves are
   baked from mpmath (a complex zeta function is not reimplemented here). */
(function () {
  'use strict';
  const D = window.T8DATA || null, K = {data: D};
  const conj = v => v.map((x, i) => i ? -x : x);
  const mul = (a, b) => { const n = a.length; if (n === 1) return [a[0] * b[0]]; const h = n / 2, a1 = a.slice(0, h), a2 = a.slice(h), b1 = b.slice(0, h), b2 = b.slice(h);
    const l1 = mul(a1, b1), l2 = mul(conj(b2), a2), r1 = mul(b2, a1), r2 = mul(a2, conj(b1)); return l1.map((x, i) => x - l2[i]).concat(r1.map((x, i) => x + r2[i])); };
  K.mul = mul;
  K.unit = (k, n) => Array.from({length: n || 16}, (_, i) => +(i === k));
  K.norm = v => Math.sqrt(v.reduce((s, x) => s + x * x, 0));
  K.leftMatrix = a => { const n = a.length, cols = Array.from({length: n}, (_, k) => mul(a, K.unit(k, n))); return a.map((_, r) => cols.map(c => c[r])); };
  // symmetric eigenvalues by cyclic Jacobi rotations
  K.symEig = M => {
    const n = M.length, A = M.map(r => r.slice());
    for (let sweep = 0; sweep < 60; sweep++) {
      let off = 0; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) off += A[i][j] * A[i][j];
      if (off < 1e-26) break;
      for (let p = 0; p < n - 1; p++) for (let q = p + 1; q < n; q++) {
        if (Math.abs(A[p][q]) < 1e-300) continue;
        const th = (A[q][q] - A[p][p]) / (2 * A[p][q]), t = Math.sign(th || 1) / (Math.abs(th) + Math.sqrt(th * th + 1)), c = 1 / Math.sqrt(t * t + 1), s = t * c;
        for (let k = 0; k < n; k++) { const kp = A[k][p], kq = A[k][q]; A[k][p] = c * kp - s * kq; A[k][q] = s * kp + c * kq; }
        for (let k = 0; k < n; k++) { const pk = A[p][k], qk = A[q][k]; A[p][k] = c * pk - s * qk; A[q][k] = s * pk + c * qk; }
      }
    }
    return A.map((r, i) => r[i]);
  };
  K.singularValues = a => {
    const L = K.leftMatrix(a), n = a.length, G = Array.from({length: n}, (_, i) => Array.from({length: n}, (_, j) => { let s = 0; for (let k = 0; k < n; k++) s += L[k][i] * L[k][j]; return s; }));
    return K.symEig(G).map(x => Math.sqrt(Math.max(0, x))).sort((x, y) => y - x);
  };
  // the partners of a = (e_i + s e_j)/sqrt 2: every b = (e_k + g e_l)/sqrt 2 with a b = 0
  K.partners = (i, j, s) => {
    const a = K.unit(0).map((_, m) => (m === i ? 1 : m === j ? s : 0) / Math.SQRT2), out = [];
    for (const g of [1, -1]) for (let k = 0; k < 16; k++) for (let l = k + 1; l < 16; l++) {
      const b = K.unit(0).map((_, m) => (m === k ? 1 : m === l ? g : 0) / Math.SQRT2); if (K.norm(mul(a, b)) < 1e-12) out.push([k, l, g]);
    }
    return out;
  };
  K.productNorm = (i, j, s, k, l, g) => { const a = K.unit(0).map((_, m) => (m === i ? 1 : m === j ? s : 0) / Math.SQRT2), b = K.unit(0).map((_, m) => (m === k ? 1 : m === l ? g : 0) / Math.SQRT2); return K.norm(mul(a, b)); };
  K.omegaLambda = (a, OL, OM) => OL / (OL + OM * Math.pow(a, -3));
  K.lnLaw = T => Math.log(T / (2 * Math.PI)) + 2 * D.euler_gamma - 1;
  K.acousticScale = th => Math.PI / (th / 100);
  K.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  K.fit = (cv, w, h) => { const dpr = window.devicePixelRatio || 1; cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return g; };
  K.rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  K.gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
  K.selfCheck = () => {
    let ok = 0, n = 0; const bad = [], t = (name, cond) => { n++; if (cond) ok++; else bad.push(name); };
    D.gain_vectors.forEach((v, i) => { const sv = K.singularValues(v.a); t('singular values #' + i, sv.length === v.sv.length && sv.every((x, k) => Math.abs(x - v.sv[k]) < 1e-9)); });
    Object.keys(D.partners).forEach(key => { const [i, j, s] = key.split(',').map(Number), js = K.partners(i, j, s), py = D.partners[key];
      t('partners ' + key, js.length === py.length && js.every(p => py.some(q => q[0] === p[0] && q[1] === p[1] && q[2] === p[2]))); });
    t('first named pair has norm 1', Math.abs(K.productNorm(1, 10, 1, 4, 7, 1) - 1) < 1e-12);
    D.desitter.forEach(([a, v]) => t('Omega_Lambda a=' + a, Math.abs(K.omegaLambda(a, D.planck.omega_l, D.planck.omega_m) - v) < 1e-12));
    t('acoustic scale', Math.abs(K.acousticScale(D.planck.hundred_theta) - D.l_A) < 1e-9);
    t('A_PI squared sigma', Math.abs((D.A_PI * D.A_PI - D.planck.omega_m) / D.planck.err - D.census.find(c => c.id === 'C3c').measured.sigma) < 1e-9);
    t('GAP', Math.abs(D.A_PI - 0.246 * Math.log(10) - D.census.find(c => c.id === 'C5').measured.GAP) < 1e-12);
    t('1104/196560 = 23/4095 (BigInt)', 1104n * 4095n === 23n * 196560n && 1104 + 97152 + 98304 === 196560);
    D.zeta.forEach(([T, m]) => t('zeta mean square within 0.3 of ln(T/2pi) + 2 gamma - 1 for T >= 40 (the error term oscillates, E(T) = O(T^(1/2+eps))), T=' + T, T < 40 || Math.abs(m - K.lnLaw(T)) < 0.3));
    t('the mean square is more than 1 away from A_PI for T >= 50 (it is not constant)', D.zeta.every(([T, m]) => T < 50 || Math.abs(m - D.A_PI) > 1));
    const el = document.getElementById('selfcheck');
    if (el) el.innerHTML = ok === n ? '<span class="ok">self-check: ' + ok + ' of ' + n + ' JavaScript values equal the Python engine\'s (tier8_sedenion 0.2)</span>'
      : '<span class="bad">self-check: ' + (n - ok) + ' of ' + n + ' differ: ' + bad.slice(0, 6).join('; ') + '</span>';
    return {ok, n, bad};
  };
  window.T8 = K;
})();
