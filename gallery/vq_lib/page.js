/* SPDX-License-Identifier: GPL-3.0-only. The standard page behaviour of every ValaQuenta gallery page: theme toggle (remembered), and embedded mode when the page is shown inside the gallery lightbox
   (the contact bar, navigation and footer are the gallery's own then). */
(function () {
  var r = document.documentElement, K = 'vq-theme';
  try { if (window.self !== window.top) r.classList.add('embed'); } catch (e) { r.classList.add('embed'); }
  try { var t = localStorage.getItem(K); if (t) r.dataset.theme = t; } catch (e) {}
  window.hrbTheme = window.hrbTheme || function (t) { r.dataset.theme = t; };
  document.addEventListener('DOMContentLoaded', function () {
    var b = document.getElementById('th'); if (!b) return;
    b.onclick = function () { var d = getComputedStyle(r).getPropertyValue('--bg').trim() === '#0d1020'; r.dataset.theme = d ? 'light' : 'dark'; try { localStorage.setItem(K, r.dataset.theme); } catch (e) {} };
  });
})();
