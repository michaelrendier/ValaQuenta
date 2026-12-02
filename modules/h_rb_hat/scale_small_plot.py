"""scale_small_plot.py -- SVG of the scalar output of H_hat_RB for sigma = 1e-7 ... 1 (data: Ainulindale/wiki/images/h_rb_hat_scale_1e-7_to_1.csv from scale_small.py)."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
IM = Path(__file__).resolve().parents[3] / "Ainulindale" / "wiki" / "images"
rows = list(csv.DictReader(open(IM / "h_rb_hat_scale_1e-7_to_1.csv")))
s = np.array([float(r["sigma"]) for r in rows]); NS = (20, 1000, 100000); cols = {20: "#4aa3ff", 1000: "#9fd0ff", 100000: "#ffffff"}
fig, ax = plt.subplots(1, 3, figsize=(30, 9), facecolor="#00093a")
for a in ax:
    a.set_facecolor("#00093a"); a.tick_params(colors="#cfd8ff"); a.grid(alpha=.15, color="#4aa3ff")
    for sp in a.spines.values(): sp.set_color("#4aa3ff")
    a.xaxis.label.set_color("#cfd8ff"); a.yaxis.label.set_color("#cfd8ff"); a.title.set_color("#ffffff")
for N in NS:
    out = np.array([float(r[f"out_N={N}"]) for r in rows]); d = np.array([float(r[f"deficit_N={N}"]) for r in rows]); sl = np.array([float(r[f"slope_N={N}"]) for r in rows])
    ax[0].plot(s, out, "-o", ms=3, color=cols[N], label=f"N = {N:,} primes" + (" (module default 20)" if N == 20 else ""))
    ax[1].plot(s, d, "-o", ms=3, color=cols[N], label=f"N = {N:,}")
    ax[2].plot(s, sl, "-o", ms=3, color=cols[N], label=f"N = {N:,}")
    ax[1].plot(s, sl[0] * s * out[0] / (1.0) * 0 + (d[0] / s[0]) * s, "--", color="#ff4a4a", lw=1) if N == 20 else None
ax[0].set_xscale("log"); ax[0].set_yscale("log"); ax[0].set_xlabel("σ (log, 1e-7 ... 1)"); ax[0].set_ylabel("output  (E_red + E_blue) Σ p^(−σ)")
ax[0].set_title("output: flat at (3061/1200)·N until σ ~ 1/ln p_N, then falls"); ax[0].legend(facecolor="#00093a", labelcolor="#fff")
ax[1].set_xscale("log"); ax[1].set_yscale("log"); ax[1].set_xlabel("σ (log)"); ax[1].set_ylabel("deficit  Out(0) − Out(σ)")
ax[1].set_title("deficit is a straight line of slope +1 (red dashed: σ · Σ ln p · 3061/1200)"); ax[1].legend(facecolor="#00093a", labelcolor="#fff")
ax[2].set_xscale("log"); ax[2].set_xlabel("σ (log)"); ax[2].set_ylabel("deficit / (σ · output(0)) = mean ln p, weighted")
ax[2].set_title("σ → 0: the slope tends to ⟨ln p⟩ over the first N primes"); ax[2].legend(facecolor="#00093a", labelcolor="#fff")
fig.suptitle("The scalar output of Ĥ_RB, σ from 1e-7 to 1  (maths.sigma_rb_evaluate at x = p = 1, g2 = 1, g3 = 0; deficit computed without cancellation)", color="#fff", fontsize=24)
fig.tight_layout(rect=(0, 0, 1, .95)); out = IM / "h_rb_hat_scale_1e-7_to_1.svg"; fig.savefig(out, facecolor=fig.get_facecolor()); fig.savefig(IM / "h_rb_hat_scale_1e-7_to_1.png", dpi=80, facecolor=fig.get_facecolor()); print(out)
