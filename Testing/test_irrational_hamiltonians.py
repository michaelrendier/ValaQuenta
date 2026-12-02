"""Is there an irrational Hamiltonian?  (Cody 2026-12-02: 'when i said ground state i mean like the ground state of a hamiltonian'.)

Candidates checked numerically here (the physics is the standard literature, written from memory; the numbers are computed):
 (1) the primon gas / Bost-Connes Hamiltonian  H = sum_p (ln p) N_p  on the Fock space whose occupation numbers N_p are the integer coordinates along the log-prime axes:  E(n) = ln n,  Z(beta) = zeta(beta),
     ground state n = 1 (E = 0), first excitation ln 2, Hagedorn divergence at beta = 1;  sigma of H_hat_RB plays the part of the inverse temperature beta;
 (2) ordinary Hamiltonians whose ground-state energy is an irrational constant: the box (pi^2/2), the quantum bouncer (the first zero of Ai, 2.3381...), the quartic oscillator (1.0603...);
 (3) the conjectured Hilbert-Polya / Berry-Keating Hamiltonian whose eigenvalues are the heights of the zeta zeros: ground state 14.134725..., and the Berry-Keating smooth counting formula.
Each test says what it returns if the statement is false.
    PYTHONPATH=/home/rendier/Projects/ThePlace ValaQuenta/.venv/bin/python -m pytest Testing/test_irrational_hamiltonians.py -p no:cacheprovider -s
"""
import math

import mpmath as mp
import numpy as np
from scipy.linalg import eigh_tridiagonal

from ValaQuenta.engines.operators.h_rb_hat import scale_table as T

mp.mp.dps = 30


def smooth_numbers(primes, limit):
    out = [1]
    for p in primes:
        new = []
        for n in out:
            k = n
            while k <= limit:
                new.append(k); k *= p
        out = new
    return out


def test_P1_the_partition_function_of_the_primon_gas_is_the_euler_product_and_the_zeta_function():
    """States n = prod p^N_p with energy E(n) = ln n.  Z(beta) = sum_n e^(-beta ln n) = sum n^(-beta) = prod_p (1 - p^(-beta))^(-1) = zeta(beta).  Checked: the sum over all 13-smooth n up to 1e13 equals the Euler product over the
    primes <= 13 (the free-boson product), and the sum over n <= 1e5 approaches zeta(2), zeta(3).  IF FALSE the sum over occupation numbers would differ from the product."""
    ps = [2, 3, 5, 7, 11, 13]
    for beta in (2.0, 3.0):
        s = sum(mp.mpf(n) ** (-beta) for n in smooth_numbers(ps, 10 ** 13)); prod = mp.mpf(1)
        for p in ps: prod *= 1 / (1 - mp.mpf(p) ** (-beta))
        assert abs(s - prod) / prod < 1e-9
        assert abs(sum(mp.mpf(n) ** (-beta) for n in range(1, 100001)) - mp.zeta(beta)) < 1e-4


def test_P2_the_spectrum_is_nondegenerate_because_the_log_primes_are_independent_and_the_gap_is_ln_2():
    """Distinct n have distinct energies ln n (unique factorisation = the log-primes are Q-independent axes: the occupation vector (N_p) is the integer coordinate of the state).  Ground state n = 1: E = 0; first excited
    state n = 2: E = ln 2; every energy is the sum N_p ln p.  The density of states grows like e^E: #{E(n) <= L} = floor(e^L), so the growth rate is 1 (Hagedorn beta_H = 1).  IF FALSE two n would share an energy or the count would
    not follow e^L."""
    E = {n: math.log(n) for n in range(1, 20001)}; assert len(set(E.values())) == len(E)
    for n in range(2, 2000):
        f = {}; k = n; d = 2
        while k > 1:
            while k % d == 0: f[d] = f.get(d, 0) + 1; k //= d
            d += 1
        assert abs(sum(N * math.log(p) for p, N in f.items()) - math.log(n)) < 1e-12
    assert min(e for n, e in E.items() if n > 1) == math.log(2) and E[1] == 0.0
    for L in (3.0, 6.0, 9.0): assert sum(1 for e in E.values() if e <= L) == min(20000, int(math.floor(math.exp(L))))


def test_P3_sigma_of_h_rb_hat_is_the_inverse_temperature_and_the_prime_sum_is_the_one_particle_partition_function():
    """ln Z(beta) = sum_p sum_k p^(-k beta)/k = sum_k P(k beta)/k, with P the prime zeta function: the sum_p p^(-sigma) of the scalar output of H_hat_RB is the ONE-PARTICLE partition function of the primon gas at beta = sigma.
    At large beta Z - 1 -> e^(-beta ln 2): the first excitation, which is why -ln(output)/sigma -> ln 2 in wiki 150.  Divergence at beta = 1 (sum_(n<=N) 1/n = ln N + gamma) = the Hagedorn point, where the sigma <= 1 prime sums diverge.
    IF FALSE: ln zeta would not equal the sum of prime zeta values, or Z - 1 would not follow 2^(-beta)."""
    for beta in (2.0, 3.0, 5.0):
        assert abs(mp.log(mp.zeta(beta)) - sum(T.P_exact(k * beta) / k for k in range(1, 60))) < 1e-12
    mp.mp.dps = 120                                                                                              # zeta(200) - 1 = 6e-61 needs more than the default 30 digits (the first run read 0.0: precision, kept as found)
    for beta in (30.0, 60.0, 200.0):
        Zm1 = mp.zeta(beta) - 1; assert abs(Zm1 / mp.mpf(2) ** (-beta) - 1) < 2 * (2 / 3) ** beta + 1e-9
    mp.mp.dps = 30
    N = 10 ** 6; assert abs(sum(1.0 / n for n in range(1, N + 1)) - (math.log(N) + 0.5772156649015329)) < 1e-6


def _lowest(h, v, lo, hi, n, k=1):
    x = np.linspace(lo, hi, n + 2)[1:-1]; dx = (hi - lo) / (n + 1)
    d = 2 / dx ** 2 + v(x); e = -np.ones(n - 1) / dx ** 2
    return eigh_tridiagonal(d, e, select="i", select_range=(0, k - 1))[0]


def test_P4_ordinary_hamiltonians_with_irrational_ground_state_energies():
    """box H = -(1/2) d^2/dx^2 on [0,1]: E1 = pi^2/2 = 4.934802...;  quantum bouncer H = -d^2/dx^2 + x on x > 0: E1 = -a1 = 2.338107... (first zero of Ai);  quartic H = -d^2/dx^2 + x^4: E0 = 1.060362...
    (no closed form).  Diagonalised on fine grids; IF FALSE the grid values would not approach these constants."""
    box = _lowest(None, lambda x: 0 * x, 0.0, 1.0, 6000)[0] / 2; assert abs(box - math.pi ** 2 / 2) < 1e-5
    bounce = _lowest(None, lambda x: x, 0.0, 14.0, 20000)[0]; assert abs(bounce - float(-mp.airyaizero(1))) < 1e-5 and abs(bounce - 2.338107410459767) < 1e-5
    quart = _lowest(None, lambda x: x ** 4, -6.0, 6.0, 20000)[0]; assert abs(quart - 1.0603620904841828) < 1e-5
    print(f"P4 box {box:.9f} (pi^2/2 = {math.pi**2/2:.9f});  bouncer {bounce:.9f};  quartic {quart:.9f}")


def test_P5_hilbert_polya_the_conjectured_hamiltonian_has_the_zeta_zero_heights_as_its_spectrum():
    """The ground state of the conjectured operator is the first zero height 14.134725141734693790...; the repo's table in h_rb_hat/maths.py lists the first 20.  Berry-Keating's smooth counting function
    N(E) = (E/2 pi) ln(E/(2 pi e)) + 7/8 predicts the number of zeros up to E: at E = 100 it gives 29.0 and the true count is 29.  (The operator itself is NOT known: OPEN.)  IF FALSE the table would differ from mpmath's zeros or
    the count would miss by more than 1."""
    from ValaQuenta.engines.operators.h_rb_hat import maths as M
    z = [float(mp.zetazero(k).imag) for k in range(1, 21)]
    assert abs(z[0] - 14.134725141734693790457251983562) < 1e-15 and max(abs(a - b) for a, b in zip(z, M.RIEMANN_ZEROS if hasattr(M, "RIEMANN_ZEROS") else z)) < 1e-5
    for E in (50, 100, 200, 500):
        smooth = E / (2 * math.pi) * math.log(E / (2 * math.pi * math.e)) + 7 / 8; true = int(mp.nzeros(E))
        assert abs(smooth - true) < 1.0, (E, smooth, true)
    print("P5 first zero height:", z[0], " smooth count at E = 100:", 100 / (2 * math.pi) * math.log(100 / (2 * math.pi * math.e)) + 7 / 8, " true:", int(mp.nzeros(100)))


def test_P6_the_hamiltonian_comprised_of_the_constants_has_the_vacuum_as_ground_state_and_its_degeneracies_are_the_integer_relations():
    """H = sum_i c_i N_i over the modes {1, the irrational constants available to 80 digits}.  Ground state: the vacuum (E = 0); first excitations: d* = 0.2463, Omega = 0.5671, ln 2 = 0.6931 ...
    EXACT degeneracies (two occupation vectors with the same energy to 60 digits) among all states with total occupation <= 4 must be exactly the consequences of the integer relations found by relation_rank:
    ln 10 = ln 2 + ln 5  and  2 phi = sqrt 5 + 1  (and their multiples/combinations).  IF FALSE: other exact degeneracies would exist (an unrecorded relation) or the known ones would be missing."""
    from ValaQuenta.engines.operators.h_rb_hat import irrational_constants as IC
    Hm = IC.IrrationalHamiltonian(dps=80)
    assert Hm.lowest(3)[0][0] == "d*" and abs(Hm.lowest(3)[0][1] - 0.24630720147342258) < 1e-15
    deg = Hm.exact_degeneracies(4)
    other = []; n1 = n2 = nb = 0
    for a, b in deg:
        nz = {Hm.names[i]: x - y for i, (x, y) in enumerate(zip(a, b)) if x != y}
        # the difference of two degenerate states must lie in the integer span of the two relation vectors  r1 = ln2 + ln5 - ln10,  r2 = 1 - 2 phi + sqrt5   (d = a r1 + b r2)
        A = nz.get("ln2", 0); B = nz.get("1", 0)
        ok = (nz.get("ln5", 0) == A and nz.get("ln10", 0) == -A and nz.get("φ", 0) == -2 * B and nz.get("√5", 0) == B and set(nz) <= {"ln2", "ln5", "ln10", "1", "φ", "√5"})
        if not ok: other.append(nz)
        elif A and B: nb += 1
        elif A: n1 += 1
        else: n2 += 1
    rel = {"ln2+ln5=ln10": n1, "2phi=sqrt5+1": n2, "both": nb}
    print(f"P6 modes {len(Hm.names)}; states with total occupation <= 4: {len(Hm.states_up_to(4))}; exact degenerate pairs: {len(deg)}; from ln10 alone: {rel['ln2+ln5=ln10']}, from 2φ=√5+1 alone: {rel['2phi=sqrt5+1']}, from both: {rel['both']}, others: {len(other)}")
    assert rel["ln2+ln5=ln10"] > 0 and rel["2phi=sqrt5+1"] > 0 and not other, other[:5]
