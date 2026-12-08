"""scale_small.py -- the scalar output of H_hat_RB from sigma = 1e-7 up to 1, the same construction as scale_table.py run downwards (Cody 2026-12-02).
Out_N(sigma) = (3061/1200) * sum_{p<=p_N} p^(-sigma)  (maths.sigma_rb_evaluate at x = p = 1, g2 = 1, g3 = 0).  Out_N(0) = (3061/1200) N.
The deficit below the sigma = 0 value is computed WITHOUT cancellation:  D_N(sigma) = (3061/1200) sum (1 - p^-sigma) = -(3061/1200) sum expm1(-sigma ln p).
Grid: 10 steps per decade, 1e-7 ... 1e-6 by 1e-7, 1e-6 ... 1e-5 by 1e-6, ..., 0.1 ... 1 by 0.1.   Checked against maths.sigma_rb_evaluate itself for N = 20."""
import csv, math, sys
from pathlib import Path
import mpmath as mp
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scale_table import PR, E_TOTAL
mp.mp.dps = 40
E = mp.mpf(E_TOTAL.numerator) / E_TOTAL.denominator
LN = [mp.log(int(p)) for p in PR[:100_000]]
NS = (20, 1000, 100_000)


def grid():
    """The values j·10^d, j = 1..10, d = -7..-1, sorted and without repeats, as floats."""
    g = []
    for d in range(-7, 0):
        g += [mp.mpf(j) * mp.mpf(10) ** d for j in range(1, 11)]
    out = sorted(set(g)); return [float(x) for x in out]


def deficit(sigma, N):
    """Deficit.

    :param sigma: exponent.
    :param N: number of primes.
    :returns: E·N minus the output, summed with ``expm1``.
    """
    s = mp.mpf(sigma); return -E * mp.fsum(mp.expm1(-s * LN[i]) for i in range(N))


def out(sigma, N):
    """Out.

    :param sigma: exponent.
    :param N: number of primes.
    :returns: the output, E·N minus ``deficit``.
    """
    return E * N - deficit(sigma, N)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    rows = []
    for s in grid():
        r = {"sigma": s}
        for N in NS:
            r[f"out_N={N}"] = mp.nstr(out(s, N), 20); r[f"deficit_N={N}"] = mp.nstr(deficit(s, N), 15)
            r[f"slope_N={N}"] = mp.nstr(deficit(s, N) / (s * E * N), 12)      # = mean of ln p over the first N primes, as sigma -> 0
        rows.append(r)
    csv_path = here.parents[2] / "Ainulindale" / "wiki" / "images" / "h_rb_hat_scale_1e-7_to_1.csv"
    with open(csv_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    # check against the module itself (N = 20): the real function
    sys.path.insert(0, str(here.parents[2]))
    from ValaQuenta.engines.operators.h_rb_hat import maths
    worst = 0.0
    for s in (1e-7, 5e-7, 1e-5, 1e-3, 0.1, 0.5, 1.0):
        m = maths.sigma_rb_evaluate(s, 1.0, 1.0, n_primes=20, g2=1.0, g3=0.0)
        mine = float(out(s, 20)); tot = m["total_red"] + m["total_blue"]
        worst = max(worst, abs(tot - mine) / mine)
    print("max relative difference between this table and maths.sigma_rb_evaluate (N=20):", worst)
    for N in NS:
        print(f"N={N}: <ln p> = sum ln p / N = {float(sum(LN[:N])/N):.9f}")
    print("rows:", len(rows), "->", csv_path)
