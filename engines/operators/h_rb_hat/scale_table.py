"""scale_table.py -- the scalar output of H_hat_RB from sigma = 0 to 1,000,000, in order-of-magnitude steps  (Cody 2026-12-02).

"OUTPUT" is what maths.sigma_rb_evaluate returns, nothing else:  total_red + total_blue at (x, p_momentum, g2, g3) = (1, 1, 1, 0), summed over the first N primes::

    Out_N(sigma) = (E_red + E_blue) * sum_{p <= p_N} p^(-sigma),     E_red + E_blue = x p + p^2/2 + wp(x; g2, g3) = 3061/1200  at those inputs.

So with the module's own definitions the sigma-dependence of the scalar output is ENTIRELY the prime sum P_N(sigma) = sum p^(-sigma): the energies do not depend on the prime.  For sigma > 1 the N -> infinity
limit exists and is the prime zeta function  P(sigma) = sum_k mu(k)/k ln zeta(k sigma);  for sigma <= 1 the sum diverges (the value depends on N).  The table gives N = 20 (the module default), 1,000, 100,000, and the exact limit.
Steps: 0, 0.25, ..., 10 (41 values); then 10 steps per decade (10..100 by 10, 100..1000 by 100, ..., 100,000..1,000,000 by 100,000).
"""
import csv
import math
import sys
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy

mp.mp.dps = 40
E_TOTAL = Fraction(3061, 1200)                      # 1 + 1/2 + (1 + 1/20 + 1/1200): x p + p^2/2 + wp(1; 1, 0)


def first_primes(n):
    """First primes.

    :param n: how many (sieve limit 1,400,000).
    :returns: array of the first ``n`` primes.
    """
    limit = 1_400_000 if n > 1000 else 10_000
    s = np.ones(limit + 1, bool); s[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0][:n]


PR = first_primes(100_000)


def P_N(sigma, N):
    """partial prime sum, in mpmath (exact enough for display): sigma <= 700 uses all N primes in float64 with mp rounding of the result; larger sigma uses mp on the first 20 primes (the rest is below 1e-120 of the p=2 term)

    :param sigma: exponent.
    :param N: number of primes.
    :returns: mpmath number.
    """
    if sigma <= 700:
        return mp.mpf(float(np.sum(PR[:N].astype(float) ** (-float(sigma))))) if sigma > 0 else mp.mpf(N)
    return sum(mp.mpf(int(p)) ** (-mp.mpf(sigma)) for p in PR[:20])


def P_exact(sigma):
    """prime zeta function, sigma > 1

    :param sigma: exponent, greater than 1.
    :returns: mpmath number.
    """
    s = mp.mpf(sigma)
    if s > 60:                                                       # P(sigma) ~ 2^(-sigma): below the working precision of the log-zeta series; the sum over the first 2000 primes is exact to relative (2/17389)^sigma
        return sum(mp.mpf(int(p)) ** (-s) for p in PR[:2000])
    tot = mp.mpf(0)
    for k in range(1, 400):
        mu = int(sympy.mobius(k))
        if mu == 0: continue
        z = mp.zeta(k * s)
        term = mu * mp.log(z) / k
        tot += term
        if k > 8 and abs(term) < mp.mpf(10) ** (-35): break
    return tot


def grid():
    """The sigma values of the table: quarters from 0 to 10, then j·10^d up to 10^6."""
    g = [mp.mpf(i) / 4 for i in range(0, 41)]
    for d in range(1, 6):
        g += [mp.mpf(10) ** d * j for j in range(2, 11)]                     # 20..100, 200..1000, ... (10 itself is in the first block)
    return g


def row(sigma):
    """Row.

    :param sigma: exponent.
    :returns: dict of the output at each N and the N → ∞ value (None for sigma <= 1).
    """
    s = float(sigma); out = {"sigma": s}
    for N in (20, 1000, 100_000):
        out[f"N={N}"] = E_TOTAL.numerator / mp.mpf(E_TOTAL.denominator) * P_N(s, N)
    out["exact"] = (E_TOTAL.numerator / mp.mpf(E_TOTAL.denominator) * P_exact(s)) if s > 1 else None
    return out


def build():
    """The table rows over ``grid()``."""
    rows = [row(s) for s in grid()]
    # also the powers of ten the author asked for: 1, 10, 100, ..., 1e6 are all in the grid; 
    return rows


def fmt(x, nd=9):
    """Fmt.

    :param x: mpmath number, or None.
    :param nd: significant digits.
    :returns: text, "diverges" for None.
    """
    return "diverges" if x is None else mp.nstr(x, nd)


if __name__ == "__main__":
    rows = build()
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    with open(out / "h_rb_hat_scale_table_0_to_1e6.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["sigma", "out_N20", "out_N1000", "out_N100000", "out_exact_N_to_infinity(sigma>1)"])
        for r in rows: w.writerow([r["sigma"], fmt(r["N=20"]), fmt(r["N=1000"]), fmt(r["N=100000"]), fmt(r["exact"])])
    print("rows", len(rows))
