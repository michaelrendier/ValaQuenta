/* SPDX-License-Identifier: GPL-3.0-only. Shared helpers of the nightmare_group and two_trees galleries: raw Canvas 2D, no libraries, no network.
   Each page recomputes its numbers in the browser and V.check()s them against the data baked from the Python engine by build_data.py. */
window.VQ = (function () {
  'use strict';
  const V = {PI: Math.PI, checks: []};
  V.css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  V.$ = id => document.getElementById(id);
  V.fit = (cv, w, h) => { const d = window.devicePixelRatio || 1; cv.width = w * d; cv.height = h * d; cv.style.width = w + 'px'; cv.style.height = h + 'px'; const g = cv.getContext('2d'); g.setTransform(d, 0, 0, d, 0, 0); return g; };
  V.PAL = ['#3b6fd8', '#d9622b', '#2e9b5a', '#9b59b6', '#c9a227', '#17a2b8', '#d6336c', '#6c757d'];
  V.txt = (g, s, x, y, o) => { o = o || {}; g.save(); g.fillStyle = o.c || V.css('--fg'); g.font = (o.f || '12px system-ui,sans-serif'); g.textAlign = o.a || 'left'; g.textBaseline = o.b || 'alphabetic'; g.fillText(s, x, y); g.restore(); };
  V.line = (g, x0, y0, x1, y1, c, w, dash) => { g.save(); g.strokeStyle = c || V.css('--line'); g.lineWidth = w || 1; if (dash) g.setLineDash(dash); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.restore(); };
  V.dot = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fill(); };
  V.sieve = n => { const s = new Uint8Array(n + 1).fill(1); s[0] = s[1] = 0; for (let i = 2; i * i <= n; i++) if (s[i]) for (let j = i * i; j <= n; j += i) s[j] = 0; const p = []; for (let i = 2; i <= n; i++) if (s[i]) p.push(i); return p; };
  V.gcd = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };
  V.check = (name, ok, detail) => { V.checks.push([name, !!ok, detail || '']); };
  V.close = (a, b, tol) => Math.abs(a - b) <= (tol || 1e-9) * Math.max(1, Math.abs(b));
  V.report = () => { const el = V.$('selfcheck'); if (!el) return; const bad = V.checks.filter(c => !c[1]);
    el.innerHTML = (bad.length ? '<span class="bad">SELF-CHECK FAILED</span> ' : '<span class="ok">self-check passed</span> ') + V.checks.length + ' comparisons of the browser computation with the Python engine' +
      (bad.length ? ': ' + bad.map(c => c[0] + ' ' + c[2]).join('; ') : '') + '.'; };
  V.fmtBig = s => String(s).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  V.tip = (cv, hit) => { const t = document.createElement('div'); t.style.cssText = 'position:fixed;pointer-events:none;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:4px 8px;font-size:12px;display:none;z-index:9;max-width:340px'; document.body.appendChild(t);
    cv.addEventListener('mousemove', e => { const r = cv.getBoundingClientRect(), h = hit(e.clientX - r.left, e.clientY - r.top); if (h) { t.innerHTML = h; t.style.display = 'block'; t.style.left = (e.clientX + 12) + 'px'; t.style.top = (e.clientY + 12) + 'px'; } else t.style.display = 'none'; });
    cv.addEventListener('mouseleave', () => t.style.display = 'none'); };
  return V;
})();
