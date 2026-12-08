"""sigma_blind_map.py -- measure where the structure of the Dirichlet-prime object changes as sigma changes (Cody 2026-12-02: "start blind ... change sigma_rb ... raw data ... no assumptions").
Nothing in here is told which theory lives at which sigma: every table is a measurement of the object (prime sums, Euler products, their zeros, the primes themselves), and each says which quantity it measures.
 B1  growth of the partial prime sum P_N(sigma) with N          (where does the sum stop growing?)
 B2  growth of the partial Euler product with N                  (where does the product stop converging?)
 B3  where does the first prime stop dominating                  (roots of 2^-s = sum_{p>2} p^-s,   P(s) = 1,  etc.)
 B4  zeros of the finite prime sum S_N(s) = sum_{p<=p_N} p^-s in the (sigma, t) plane, N = 20   (where the output vanishes)
 B5  the primes themselves: psi(x) reconstructed from zeros placed at Re = sigma0 (t_n computed), error vs sigma0  (at which sigma0 do the primes sit?)
 B6  the sedenion lift (sigma16.lift_b): C(sigma_zeta, tau) = sum p^-sigma_RB = alpha + beta u;  rank and singular values of L_C over the (sigma, tau) plane
All outputs to results_sigma_blind_map_2026-12-02.txt"""
import math, sys, itertools
from pathlib import Path
import numpy as np, mpmath as mp
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
from scale_table import PR
mp.mp.dps = 30
P = PR.astype(float); LN = np.log(P)
out = []
def say(*a):
    """Print a line and keep it in ``out``.

    :param a: values, joined by spaces.
    """
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)

say("B1 growth exponent of P_N(sigma) with N  (slope of ln P_N against ln N between N = 1,000 and 100,000; the sum has stopped growing when the slope is ~0)")
say("  sigma   slope   P_1000   P_100000")
for s in (0.0, 0.25, 0.5, 0.75, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0):
    a = np.sum(P[:1000] ** -s); b = np.sum(P[:100000] ** -s); say(f"  {s:5.2f}  {math.log(b/a)/math.log(100):+.4f}  {a:12.5f} {b:12.5f}")

say("\nB2 partial Euler product Pi_N(sigma) = prod (1 - p^-sigma)^-1: ln Pi at N = 1e3,1e4,1e5 and its slope against ln ln p_N (a convergent product has slope 0)")
for s in (0.5, 0.75, 0.9, 1.0, 1.1, 1.5, 2.0):
    v = [float(np.sum(-np.log1p(-P[:N] ** -s))) for N in (1000, 10000, 100000)]
    ll = [math.log(P[N - 1]) for N in (1000, 10000, 100000)]
    say(f"  sigma {s:4.2f}: ln Pi = {v[0]:.5f} {v[1]:.5f} {v[2]:.5f}   d lnPi / d ln(ln p_N) = {(v[2]-v[0])/(math.log(ll[2])-math.log(ll[0])):+.4f}")

say("\nB3 roots (where the first prime stops dominating, etc.), all computed by root-finding on the exact prime zeta function P(s) = sum_k mu(k)/k ln zeta(k s)")
import sympy
def Pz(s):
    """Pz.

    :param s: exponent, greater than 1.
    :returns: the prime zeta function, by the Möbius series of log zeta.
    """
    s = mp.mpf(s); t = mp.mpf(0)
    for k in range(1, 200):
        m = int(sympy.mobius(k))
        if m: t += m * mp.log(mp.zeta(k * s)) / k
        if k > 6 and abs(m * mp.log(mp.zeta(k * s)) / k) < mp.mpf(10) ** -28: break
    return t
r1 = mp.findroot(lambda s: Pz(s) - 1, 1.7); say("  P(s) = 1 at sigma =", mp.nstr(r1, 15))
r2 = mp.findroot(lambda s: Pz(s) - 2 * mp.mpf(2) ** -s, 1.3); say("  2^-s = sum over p>2 of p^-s (the prime 2 carries half the sum) at sigma =", mp.nstr(r2, 15))
r3 = mp.findroot(lambda s: mp.mpf(2) ** -s - (mp.mpf(3) ** -s + mp.mpf(5) ** -s), 1.0); say("  2^-s = 3^-s + 5^-s at sigma =", mp.nstr(r3, 15), " (the first non-dominance for a three-prime sum)")
say("  P(2) =", mp.nstr(Pz(2), 15), "  P(3) =", mp.nstr(Pz(3), 15), "  P(1/2): diverges")

say("\nB4 zeros of S_N(s) = sum_{p<=p_N} p^-s, N = 20 (the module default): scan |S| on sigma in [-3, 3], t in [0, 80], refine minima by Newton")
def S(s, N=20):
    """S.

    :param s: exponent.
    :param N: number of primes.
    :returns: the partial prime sum.
    """
    return sum(mp.mpf(int(p)) ** -s for p in PR[:N])
zs = []
for sg in np.arange(-2.0, 2.01, 0.2):
    for t in np.arange(0.5, 80.0, 1.0):
        try:
            z = mp.findroot(lambda s: S(s), mp.mpc(sg, t), tol=1e-18, maxsteps=40)
            z = complex(z)
            if abs(z.imag) > 0.01 and -6 < z.real < 6 and abs(complex(S(z))) < 1e-12 and not any(abs(z - w) < 1e-6 for w in zs): zs.append(z)
        except Exception: pass
zs.sort(key=lambda z: z.real)
say(f"  {len(zs)} distinct zeros with t > 0.  sigma range: [{min(z.real for z in zs):.4f}, {max(z.real for z in zs):.4f}]  (rightmost zero sets the zero-free half plane)" if zs else "  none found")
say("  sigma histogram (bin 0.25):", np.histogram([z.real for z in zs], bins=np.arange(-3, 3.01, .25))[0].tolist() if zs else "")
say("  the 6 right-most zeros:", [f"{z.real:.4f}+{z.imag:.3f}i" for z in zs[-6:]])

say("\nB5 the primes: psi(x) = sum_{p^k <= x} ln p against the explicit formula x - 2 Re sum_n x^{rho_n}/rho_n - ln 2pi - 1/2 ln(1 - x^-2) with rho_n = sigma0 + i t_n; t_n are the computed imaginary parts of the first K zeros of zeta (mpmath.zetazero), sigma0 scanned")
K = 150; ts = [float(mp.zetazero(n).imag) for n in range(1, K + 1)]
lim = 20000; psi = np.zeros(lim + 2)
for p in PR[PR <= lim]:
    q = int(p)
    while q <= lim: psi[q] += math.log(p); q *= int(p)
psi = np.cumsum(psi)
xs = np.arange(60.5, 6000.5, 7.0); true = psi[np.floor(xs).astype(int)]
tn = np.array(ts)
def formula(x, s0, K_):
    """Formula.

    :param x: point, greater than 1.
    :param s0: real part given to the zeros.
    :param K_: number of zero ordinates used.
    :returns: the explicit-formula value of psi(x) with those zeros.
    """
    rho = s0 + 1j * tn[:K_]; return x - 2 * np.real(np.sum(np.exp(rho * math.log(x)) / rho)) - math.log(2 * math.pi) - 0.5 * math.log(1 - x ** -2)
say("  sigma0   rms error K=50    K=150   (rms of psi_true - psi_formula over %d x values in [60, 6000])" % len(xs))
for s0 in (0.30, 0.35, 0.40, 0.45, 0.48, 0.50, 0.52, 0.55, 0.60, 0.65, 0.70):
    e = [math.sqrt(np.mean([(tr - formula(x, s0, K_)) ** 2 for x, tr in zip(xs, true)])) for K_ in (50, 150)]
    say(f"  {s0:5.2f}    {e[0]:10.3f}  {e[1]:10.3f}")
say("  fluctuation exponent of the primes: max |psi(x) - x| in dyadic windows [x, 2x]: slope of ln(max) against ln x")
mx = []; xx = []
for k in range(5, 14):
    a, b = 2 ** k, 2 ** (k + 1); idx = np.arange(a, b); mx.append(np.max(np.abs(psi[idx] - idx))); xx.append(a)
sl = np.polyfit(np.log(xx), np.log(mx), 1)[0]; say(f"  slope = {sl:.3f} over x = 32 ... 16384 (an exponent of 1/2 means the error grows as x^(1/2))")

say("\nB6 the sedenion lift B: C = sum_{p<=71} p^-(sigma + tau u) = alpha + beta u;  L_C is C-multiplication on the sedenions.  singular values of L_C (16x16) over (sigma, tau)")
try:
    from ValaQuenta.engines.operators.h_rb_hat import sigma16 as S16
    u = np.zeros(15); u[0] = 1.0
    say("  sigma   tau    alpha       beta       |C|        min singular value of L_C   rank   |L_C - R_C|_F")
    for sg, ta in itertools.product((0.25, 0.5, 1.0, 2.0), (0.0, 5.0, 14.134725, 21.022040)):
        sv = S16.sigma_rb_vector(sg, u=u, tau=ta); C = S16.coupling(sv, 20); Lm = S16.L(C); Rm = S16.R(C)
        sg_ = np.linalg.svd(Lm, compute_uv=False); ba = S16.beta_alpha(sg, ta)
        say(f"  {sg:4.2f}  {ta:7.3f}  {ba['alpha']:+9.4f}  {ba['beta']:+9.4f}  {np.linalg.norm(C):9.4f}  {sg_.min():12.6f}      {int(np.sum(sg_>1e-9))}     {np.linalg.norm(Lm-Rm):9.4f}")
except Exception as ex:
    say("  B6 failed:", type(ex).__name__, ex)
(HERE.parents[1] / "Testing").mkdir(exist_ok=True)
Path(HERE / "results_sigma_blind_map_2026-12-02.txt").write_text("\n".join(out) + "\n")
