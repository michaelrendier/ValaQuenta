"""scale_plot.py -- the graph of the scalar H_hat_RB output from sigma = 0 to 1,000,000.
Run from the repository root:  ValaQuenta/.venv/bin/python -m ValaQuenta.engines.operators.h_rb_hat.scale_plot <output dir>"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

from . import scale_table as T

BG, FG, RED, BLUE, GOLD = "#00093a", "#e8ecff", "#ff4b4b", "#4aa3ff", "#ffd24a"


def main(out):
    """Draw the three-panel plot of the scalar output.

    :param out: directory that receives ``h_rb_hat_scale_0_to_1e6.png``.
    """
    out = Path(out); rows = T.build()
    s = np.array([r["sigma"] for r in rows])
    lg = lambda x: float(mp.log10(x)) if x is not None and x > 0 else np.nan
    fig, ax = plt.subplots(1, 3, figsize=(24, 8)); fig.patch.set_facecolor(BG)
    for a in ax:
        a.set_facecolor(BG); a.tick_params(colors=FG); [sp.set_color(FG) for sp in a.spines.values()]; a.xaxis.label.set_color(FG); a.yaxis.label.set_color(FG); a.title.set_color(FG)
        a.grid(True, color="#2a3f9a", alpha=0.5, lw=0.6)
    a = ax[0]; m = s <= 10
    for key, col, lab in (("N=20", BLUE, "N = 20 primes (module default)"), ("N=1000", "#9fd0ff", "N = 1,000"), ("N=100000", "#ffffff", "N = 100,000")):
        a.semilogy(s[m], [float(r[key]) for r, k in zip(rows, m) if k], color=col, lw=2, label=lab)
    a.semilogy([x for x, r in zip(s[m], [r for r, k in zip(rows, m) if k]) if r["exact"] is not None], [float(r["exact"]) for r, k in zip(rows, m) if k and r["exact"] is not None], color=RED, lw=2.5, ls="--", label="exact, N → ∞ (σ > 1)")
    for x, lab, y in ((0.5, "σ = ½  QM / Riemann", 2e5), (1, "σ = 1  YM (diverges)", 2e4), (2, "σ = 2  GR", 2e3)):
        a.axvline(x, color=GOLD, lw=1, ls=":"); a.text(x + 0.08, y, lab, color=GOLD, fontsize=11, va="center")
    from . import irrational_constants as IC
    mp.mp.dps = 30
    for cst in IC.CONSTANTS:
        v = float(cst.value)
        if 0 < v <= 10:
            val = float(mp.mpf(3061) / 1200 * (T.P_exact(v) if v > 1 else T.P_N(v, 20)))
            a.plot([v], [val], marker="D", color=GOLD, ms=7, zorder=5); a.annotate(cst.symbol, (v, val), textcoords="offset points", xytext=(5, 6), color=GOLD, fontsize=10)
    a.set_xlabel("σ"); a.set_ylabel("output  (E_red + E_blue) Σ p^(−σ)"); a.set_title("σ = 0 … 10: the prime sum diverges at σ ≤ 1 (curves split with N); ◆ = the irrational constants as σ"); a.legend(facecolor=BG, labelcolor=FG, edgecolor=FG)
    b = ax[1]; mm = s >= 1.25
    rate = [float(-mp.log(r["N=20"]) / r["sigma"]) for r, k in zip(rows, mm) if k]; rx = s[mm]
    b.semilogx(rx, rate, color=BLUE, lw=2.5, marker="o", ms=4); b.axhline(float(mp.log(2)), color=RED, lw=1.5, ls="--"); b.text(1.4, float(mp.log(2)) + 0.012, "ln 2 = 0.693147 (the first prime)", color=RED, fontsize=11)
    b.set_xlabel("σ (log scale, 1.25 … 10⁶)"); b.set_ylabel("−ln(output) / σ"); b.set_title("the decay rate tends to ln 2: p = 2 is the ground state of the sum")
    c = ax[2]; ys = [lg(r["N=20"]) for r in rows]
    c.plot(s, ys, color=BLUE, lw=2.5, marker="o", ms=3)
    c.plot(s, [lg(mp.mpf(3061) / 1200) - float(mp.log10(2)) * x for x in s], color=RED, lw=1.2, ls="--", label="log10(3061/1200) − σ log10 2")
    c.set_xlabel("σ (linear, 0 … 10⁶)"); c.set_ylabel("log10(output)"); c.set_title("σ = 0 … 1,000,000: a straight line of slope −log10 2 = −0.30103")
    c.legend(facecolor=BG, labelcolor=FG, edgecolor=FG)
    fig.suptitle("The scalar output of Ĥ_RB, σ from 0 to 1,000,000  (maths.sigma_rb_evaluate at x = p = 1, g2 = 1, g3 = 0)", color=FG, fontsize=18)
    fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(out / "h_rb_hat_scale_0_to_1e6.png", dpi=110, facecolor=BG)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
