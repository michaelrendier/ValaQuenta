"""sigma_blind_b6.py -- B6 of sigma_blind_map.py (the import fix: the package must be imported as ValaQuenta.engines.operators.h_rb_hat).
Sedenion lift B: C(sigma, tau, u) = sum_{p<=71} p^-(sigma + tau u) = alpha + beta u;  L_C = left multiplication by C on the 16 sedenion components.  Raw numbers over the (sigma, tau) plane and over directions u."""
import itertools, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from ValaQuenta.engines.operators.h_rb_hat import sigma16 as S16
out = []
def say(*a):
    """Print a line and keep it in ``out``.

    :param a: values, joined by spaces.
    """
    s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
say("B6 sedenion lift B, u = e1.  C = sum p^-(sigma+tau u), N = 20 primes.  columns: |C| (=sqrt(alpha^2+beta^2)), singular values of L_C (min, max), rank, |L_C - R_C|_F")
u = np.zeros(15); u[0] = 1.0
say("  sigma   tau        alpha       beta        |C|    min sv    max sv   rank   |L-R|_F")
for sg, ta in itertools.product((0.25, 0.5, 1.0, 1.5, 2.0), (0.0, 5.0, 14.134725, 21.02204)):
    v = S16.sigma_rb_vector(sg, u=u, tau=ta); C = S16.coupling(v, 20); Lm = S16.L(C); Rm = S16.R(C)
    sv = np.linalg.svd(Lm, compute_uv=False); ba = S16.beta_alpha(sg, ta)
    say(f"  {sg:4.2f}  {ta:7.3f}  {ba['alpha']:+10.4f}  {ba['beta']:+10.4f}  {np.linalg.norm(C):9.4f}  {sv.min():8.4f}  {sv.max():8.4f}   {int(np.sum(sv>1e-9)):3d}   {np.linalg.norm(Lm-Rm):8.4f}")
say("\nzeros of C in the (sigma, tau) plane for N = 20 are the zeros of the finite prime sum (B4); at those points L_C has rank 0.  Check the rank at the B4 zero 1.1327+23.723i:")
v = S16.sigma_rb_vector(1.1327, u=u, tau=23.723); C = S16.coupling(v, 20); say("  |C| =", f"{np.linalg.norm(C):.5f}")
import mpmath as mp
z = mp.findroot(lambda s: sum(mp.mpf(int(p)) ** -s for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]), mp.mpc(1.1327, 23.723))
v = S16.sigma_rb_vector(float(z.real), u=u, tau=float(z.imag)); C = S16.coupling(v, 20); sv = np.linalg.svd(S16.L(C), compute_uv=False)
say(f"  refined zero {complex(z):.6f}: |C| = {np.linalg.norm(C):.2e}, singular values of L_C max = {sv.max():.2e}")
say("\ndirection dependence: same (sigma, tau) = (0.5, 14.134725), 8 directions u (unit vectors of different sedenion types): |L_C - R_C|_F and zero-divisor partners of u")
rng = np.random.default_rng(1)
for name, uu in (("e1", np.eye(15)[0]), ("e3", np.eye(15)[2]), ("e7", np.eye(15)[6]), ("e8", np.eye(15)[7]), ("e15", np.eye(15)[14]), ("(e1+e10)/sqrt2", (np.eye(15)[0]+np.eye(15)[9])/np.sqrt(2)), ("(e3+e12)/sqrt2", (np.eye(15)[2]+np.eye(15)[11])/np.sqrt(2)), ("random", (lambda r: r/np.linalg.norm(r))(rng.normal(size=15)))):
    v = S16.sigma_rb_vector(0.5, u=uu, tau=14.134725); C = S16.coupling(v, 20)
    sv = np.linalg.svd(S16.L(C), compute_uv=False)
    say(f"  u = {name:16s} |L-R|_F = {np.linalg.norm(S16.L(C)-S16.R(C)):8.4f}   sv(L_C) = {sv.min():.4f}..{sv.max():.4f}   zero-divisor partners of u: {S16.zero_divisor_partners(uu)}")
Path(__file__).with_name("results_sigma_blind_b6_2026-12-02.txt").write_text("\n".join(out) + "\n")
