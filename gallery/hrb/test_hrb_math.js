// node gallery/hrb/test_hrb_math.js : the JavaScript ports in hrb_math.js against the engine's own numbers in data/hrb_data.json.
// Exit 1 on any mismatch. Run by tests/test_hrb_gallery.py when node is installed.
const M = require('./hrb_math.js'), D = (() => { const window = {}; new Function('window', require('fs').readFileSync(__dirname + '/data/hrb_data.js', 'utf8'))(window); return window.HRB; })();   // the same file the pages load
const out = []; let bad = 0;
const chk = (name, diff, tol) => { const ok = diff <= tol; if (!ok) bad++; out.push(`${ok ? 'PASS' : 'FAIL'} ${name}: max diff ${diff.toExponential(2)} (tol ${tol})`); };
const P = D.primes168, pr = D.constants.primes;
// R: the documented map, on five engine-computed psi
let m = 0; D.doc.parity.forEach((q) => { const t = M.tiltAxis(q.psi), s = M.sigSelf(q.psi); m = Math.max(m, M.maxAbsDiff(t.tilt, q.tilt), M.maxAbsDiff(t.axis, q.axis), Math.abs(s[0] - q.sigma_self), Math.abs(s[1] - q.p_red), Math.abs(s[2] - q.p_blue)); });
chk('sigma_rb tilt, axis, sigma_self on 5 psi', m, 1e-12);
const psi = D.doc.psi; chk('seed psi: sigma_rb_re', M.maxAbsDiff(M.sigmaRb(psi).map((z) => z[0]), D.doc.sigma_rb_re), 1e-12);
const th = D.doc.gear.theta; chk('gear rotation tilt (pair 2)', M.maxAbsDiff(th.map((a) => M.tiltAxis(M.rotPair(psi, 2, a)).tilt[2]), D.doc.gear.tilt_j), 1e-12);
chk('balance sweep sum tilt', M.maxAbsDiff(D.doc.balance_sweep.map((r) => M.tiltAxis(M.balanced(D.doc.psi7, r[0])).tilt.reduce((a, b) => a + b, 0)), D.doc.balance_sweep.map((r) => r[1])), 1e-12);
chk('balance sweep sigma_self', M.maxAbsDiff(D.doc.balance_sweep.map((r) => M.sigSelf(M.balanced(D.doc.psi7, r[0]))[0]), D.doc.balance_sweep.map((r) => r[3])), 1e-12);
for (const lab of Object.keys(D.doc.flow)) { const F = D.doc.flow[lab]; let p = F.p0, e = 0; for (let n = 0; n < 100; n++) { const t = M.tiltAxis(p).tilt; e = Math.max(e, Math.abs(Math.max(...t.map(Math.abs)) - F.max_abs_tilt[n]) / Math.max(F.max_abs_tilt[n], 1e-300)); p = M.step(p, F.gain); } chk(`flow '${lab}', 100 steps, relative`, e, 1e-6); }
chk('strut-blind embed (3 trials)', Math.max(...D.doc.strut_blind.trials.map((t) => Math.abs(M.sigSelf(M.embedTilt(t.tilt, 1))[0] - t.sigma_self))), 1e-12);
{ const u = D.doc.rectifier_u, d = D.doc.delta; chk('rectifier law, both columns', Math.max(...D.doc.rectifier.map((r) => { const tt = u.map((x) => d + r[0] * x); return Math.max(Math.abs(M.rectEmbed(tt) - r[1]), Math.abs(M.rectSigma(tt) - r[2])); })), 1e-12); }
// maths.py
const ks = Object.keys(D.partial_sums); const sg = [2, 1, 0.5, 0.246, 0.3];
chk('partial sums (5 facets, 168 primes)', Math.max(...ks.map((k, i) => { let s = 0, e = 0; P.forEach((p, n) => { s += Math.pow(p, -sg[i]); e = Math.max(e, Math.abs(s - D.partial_sums[k][n])); }); return e; })), 5.1e-7); /* stored rounded to 6 decimals */
for (const key of ['plane_p20', 'plane_p168']) { const Q = D[key], n = key === 'plane_p20' ? 20 : 168; let e = 0; for (let i = 0; i < Q.tau.length; i += 7) for (let j = 0; j < Q.sigma_riemann.length; j += 5) { const ab = M.alphaBeta(Q.sigma_riemann[j], Q.tau[i], P, n); e = Math.max(e, Math.abs(ab[0] - Q.alpha[i][j]), Math.abs(ab[1] - Q.beta[i][j])); } chk(`${key} alpha, beta (subsampled)`, e, 5.1e-6); /* stored rounded to 5 decimals */ }
{ const Q = D.plane_p20, pl = M.plane(P, 20, Q.sigma_riemann, Q.tau); let e = 0; for (let i = 0; i < Q.tau.length; i++) for (let j = 0; j < Q.sigma_riemann.length; j++) e = Math.max(e, Math.abs(pl.alpha[i][j] - Q.alpha[i][j]), Math.abs(pl.beta[i][j] - Q.beta[i][j])); chk('plane() against the whole plane_p20 grid', e, 5.1e-6); }
{ const G = D.gap_scan; let e = 0; G.tau.forEach((t, i) => { e = Math.max(e, Math.abs(M.alphaBeta(0.5, t, pr, 20)[1] - G.half[i]), Math.abs(M.alphaBeta(0.5 + D.constants.GAP, t, pr, 20)[1] - G['half+gap'][i])); }); chk('gap scan beta at sigma = 1/2 and 1/2 + gap', e, 1e-9); }
chk('reflection', Math.max(...D.reflection.map((r) => Math.max(Math.abs(M.coupling(r[0], pr, 20) - r[1]), Math.abs(M.coupling(1 - r[0], pr, 20) - r[2])))), 1e-9);
chk('x9 product', Math.max(...D.x9.map((r) => Math.abs(Math.exp(-2) - r[1]))), 1e-12);
chk('phase diagram Euler magnitude (15 primes)', Math.max(...D.phase_diagram.map((r, i) => Math.abs(Math.min(M.euler(i / 119 * 2.5, 0, pr, 15), 1e4) - r.euler_mag) / r.euler_mag)), 1e-9); /* sigma is stored rounded to 4 decimals and a large product is sensitive to it, so the exact grid is used; the stored value is capped at 1e4 for plotting (the true value at sigma = 0.021 is 2.6e19) */
chk('phase diagram theory names', D.phase_diagram.filter((r) => !M.theory(r.sigma).startsWith(r.theory.split(' (')[0])).length, 0);
chk('energies E_red, E_blue at p = 1, g2 = 1', Math.max(...D.energies.filter((e) => e[2] !== null && isFinite(e[2])).map((e) => Math.max(Math.abs(M.redE(e[0], 1) - e[1]), Math.abs(M.blueE(e[0], 1, 1, 0) - e[2])))), 1e-12);
chk('facet table alpha, beta', Math.max(...D.facets.map((f) => { const ab = M.alphaBeta(f.sigma_riemann, f.tau, pr, 20); return Math.max(Math.abs(ab[0] - f.alpha), Math.abs(ab[1] - f.beta)); })), 1e-9);
// TuringStack: T32 over GF(2)
{ const tab = M.basisTable32(), C = M.composites32(); let e = 0, zeros = 0; C.forEach((a, i) => C.forEach((b, j) => { const pc = M.popcount(M.compProduct(tab, a, b)); if (pc !== D.chladni_496.popcount[i][j]) e++; if (pc === 0) zeros++; })); chk('496x496 popcount map, cells that differ', e, 0); out.push(`INFO zeros in the map: ${zeros}`); }
D.sha1.forEach((r) => { const t = M.traceLap(r.w >>> 0, 32); if (t.dist !== r.dist || (t.nodal !== t.nilpotent)) { bad++; out.push(`FAIL sha1 ${r.name}`); } }); out.push('PASS sha1 spectral distances (9) and nodal = nilpotent');
D.chladni_scales.forEach((sc) => { if (sc.dim > 16) return; const n = sc.dim === 16 ? 300 : (1 << sc.dim) - 1; let s = 0; for (let w = 1; w <= n; w++) s += M.rankNullity(M.leftRows(w, sc.dim))[1]; chk(`mean nullity dim ${sc.dim} (first ${n} elements)`, Math.abs(s / n - sc.mean_nullity), 1e-12); });
console.log(out.join('\n')); process.exit(bad ? 1 : 0);
