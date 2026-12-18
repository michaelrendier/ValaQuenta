addEventListener("error", e => document.body.prepend(Object.assign(document.createElement("pre"), {textContent: "SCRIPT ERROR: " + e.message + " (line " + e.lineno + ")", style: "color:#fff;background:#b00;padding:8px"})));
// Shared helpers. All numbers come from dm_data.js (exported by the engine) or are recomputed here from the doubling rule.
const $ = q => document.querySelector(q);
const el = (t, a = {}, ...kids) => { const e = document.createElement(t); for (const k in a) k.startsWith('on') ? e[k] = a[k] : e.setAttribute(k, a[k]); kids.forEach(c => e.append(c)); return e; };
const KC = ['', '#e6550d', '#d62728', '#2ca02c', '#1f77b4', '#9467bd', '#b8860b', '#17a2b8'];   // one colour per strut constant
const SAILC = {ABC: '#ff8c00', ADE: '#d62728', FDB: '#e0b400', FCE: '#2f9bd8'};                  // math/0603281 p.11: zigzag, trefoils
const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const Q = new URLSearchParams(location.search);
if (Q.get('theme')) document.documentElement.dataset.theme = Q.get('theme');
const dname = d => d[0] + (d[2] > 0 ? '+' : '−') + d[1];
const PAGES = [['index.html', 'Gallery'], ['octahedron.html', 'Box-kite'], ['zoom.html', 'Zoom'], ['lanyards.html', 'Lanyards'], ['space16.html', '16-D space'],
  ['probe.html', 'Probe'], ['slices.html', 'Slices'], ['tetrahedron.html', 'Tetrahedron'], ['psl27.html', 'PSL(2,7)'], ['links.html', 'Twists'], ['tables.html', 'Tables']];
function chrome(title, about, sources) {
  document.title = title;
  const h = $('header.pg'), nav = h.querySelector('nav');
  h.querySelector('h1').textContent = title;
  PAGES.forEach(([u, n]) => nav.append(el('a', {href: u}, n)));
  h.append(el('button', {onclick: () => { const r = document.documentElement; r.dataset.theme = css('--bg') === '#0d1020' ? 'light' : 'dark'; window.redraw && redraw(); }}, 'light / dark'));
  h.after(el('p', {class: 'about'}, about));
  const f = el('footer', {}, 'Engine: ValaQuenta/engines/sedenion_algebra/demarrais_boxkite (GPL-3.0-only) · github.com/michaelrendier/ValaQuenta · Sources: R. P. C. de Marrais, ' + sources + ' · A picture shows a chosen projection; it is not evidence. ');
  f.append(el('span', {id: 'check'}, selfCheck()));
  document.body.append(f);
}
// a control that acts only in some mode: say which, and dim it while it does nothing
const only = (text, node) => { const d = el('div', {class: 'row only'}, el('span', {class: 'note'}, text), node); d.on = yes => d.classList.toggle('off', !yes); return d; };
// the doubling rule again, in the browser, against the engine's export
function cdTable() {
  let t = [[[1, 0]]], n = 1;
  while (n < 16) {
    const u = Array.from({length: 2 * n}, () => Array(2 * n)), cj = i => i ? [-1, i] : [1, 0];
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
      const [cs, c] = cj(j);
      u[i][j] = t[i][j]; u[i][j + n] = [t[j][i][0], t[j][i][1] + n];
      u[i + n][j] = [cs * t[i][c][0], t[i][c][1] + n]; u[i + n][j + n] = [-cs * t[c][i][0], t[c][i][1]];
    }
    t = u; n *= 2;
  }
  return t;
}
function selfCheck() {
  const t = cdTable();
  const ok = JSON.stringify(t) === JSON.stringify(DM.table);
  let z = 0; const ds = [];
  for (let i = 1; i < 16; i++) for (let j = i + 1; j < 16; j++) for (const s of [1, -1]) ds.push([i, j, s]);
  for (let a = 0; a < ds.length; a++) for (let b = a + 1; b < ds.length; b++) if (mul(dvec(ds[a]), dvec(ds[b]), t).every(x => !x)) z++;
  return `Self-check: browser table ${ok ? '=' : '≠'} engine table; zero-dividing diagonal pairs found here ${z}, engine ${DM.counts.zero_dividing_diagonal_pairs}.`;
}
function mul(x, y, T = DM.table) {
  const o = Array(16).fill(0);
  for (let i = 0; i < 16; i++) if (x[i]) for (let j = 0; j < 16; j++) if (y[j]) { const [s, k] = T[i][j]; o[k] += s * x[i] * y[j]; }
  return o;
}
const vec = (...t) => { const v = Array(16).fill(0); t.forEach(([c, i]) => v[i] += c); return v; };
const dvec = d => vec([1, d[0]], [d[2], d[1]]);
const len = x => Math.sqrt(x.reduce((a, b) => a + b * b, 0));
const leftM = (x, T) => { const c = [...Array(16)].map((_, j) => mul(x, vec([1, j]), T)); return [...Array(16)].map((_, i) => c.map(col => col[i])); };
function eigSym(M) {                       // cyclic Jacobi, eigenvalues ascending
  const A = M.map(r => r.slice()), n = A.length;
  for (let sw = 0; sw < 40; sw++) {
    let off = 0; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j) off += A[i][j] ** 2;
    if (off < 1e-22) break;
    for (let p = 0; p < n - 1; p++) for (let q = p + 1; q < n; q++) {
      if (Math.abs(A[p][q]) < 1e-13) continue;
      const th = (A[q][q] - A[p][p]) / (2 * A[p][q]), t = (th >= 0 ? 1 : -1) / (Math.abs(th) + Math.hypot(th, 1)), c = 1 / Math.hypot(t, 1), s = t * c;
      for (let k = 0; k < n; k++) { const a = A[k][p], b = A[k][q]; A[k][p] = c * a - s * b; A[k][q] = s * a + c * b; }
      for (let k = 0; k < n; k++) { const a = A[p][k], b = A[q][k]; A[p][k] = c * a - s * b; A[q][k] = s * a + c * b; }
    }
  }
  return A.map((r, i) => r[i]).sort((a, b) => a - b);
}
function gains(x, T) { const L = leftM(x, T), n = len(x) || 1; return eigSym(L.map((_, i) => L.map((__, j) => L.reduce((s, r) => s + r[i] * r[j], 0)))).map(e => Math.sqrt(Math.max(0, e)) / n); }
function fit(c, h) { const r = devicePixelRatio || 1, w = c.clientWidth; h = h || Math.max(380, Math.min(innerHeight * 0.78, w)); c.style.height = h + 'px'; c.width = w * r; c.height = h * r; const g = c.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); return [g, w, h]; }
// 3-D camera: yaw, pitch; drag to turn, wheel to zoom, double-click to reset
function camera(c, draw, yaw = 0.6, pitch = 0.45) {
  const cam = {yaw, pitch, zoom: 1}; let last = null;
  c.onpointerdown = e => { last = [e.clientX, e.clientY]; c.setPointerCapture(e.pointerId); };
  c.onpointermove = e => { if (!last) return; cam.yaw += (e.clientX - last[0]) / 150; cam.pitch += (e.clientY - last[1]) / 150; last = [e.clientX, e.clientY]; draw(); };
  c.onpointerup = () => last = null;
  c.addEventListener('wheel', e => { e.preventDefault(); cam.zoom *= Math.exp(-e.deltaY / 900); draw(); }, {passive: false});
  c.ondblclick = () => { Object.assign(cam, {yaw, pitch, zoom: 1}); draw(); };
  cam.view = ([x, y, z]) => { const a = Math.cos(cam.yaw), b = Math.sin(cam.yaw), u = a * x + b * z, v = -b * x + a * z, cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch); return [u, cp * y - sp * v, sp * y + cp * v]; };
  cam.proj = (p, w, h, R) => { const [x, y, z] = cam.view(p), k = Math.min(w, h) * 0.38 * cam.zoom / R; return [w / 2 + x * k, h / 2 - y * k, z]; };
  return cam;
}
function gizmo(g, cam, labels, w, h) {
  const o = [42, h - 42];
  [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach((a, i) => { const [x, y] = cam.view(a); g.strokeStyle = ['#d62728', '#2ca02c', '#1f77b4'][i]; g.lineWidth = 2; g.beginPath(); g.moveTo(...o); g.lineTo(o[0] + 28 * x, o[1] - 28 * y); g.stroke(); g.fillStyle = css('--fg'); g.fillText(labels[i], o[0] + 34 * x - 6, o[1] - 34 * y + 4); });
}
function line(g, a, b, col, w = 1.5, dash = []) { g.strokeStyle = col; g.lineWidth = w; g.setLineDash(dash); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); g.setLineDash([]); }
function dot(g, p, r, col, label) { g.fillStyle = col; g.beginPath(); g.arc(p[0], p[1], r, 0, 7); g.fill(); if (label) { g.fillStyle = css('--fg'); g.fillText(label, p[0] + r + 2, p[1] - r); } }
function chooser(values, current, onpick, fmt = v => v) { const d = el('div', {class: 'row'}); values.forEach(v => d.append(el('button', {class: v === current ? 'on' : '', onclick: e => { [...d.children].forEach(b => b.className = ''); e.target.className = 'on'; onpick(v); }}, String(fmt(v))))); return d; }
// the octahedron: de Marrais's iconic shorthand (math/0011260 p.27) for six assessors that really span 12 dimensions
const OCT = {A: [-.816, .577, .471], B: [.816, .577, .471], C: [0, .577, -.943], F: [.816, -.577, -.471], E: [-.816, -.577, -.471], D: [0, -.577, .943]};
