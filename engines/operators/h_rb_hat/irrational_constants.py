"""irrational_constants.py -- the natural irrational constants as ONE object, and the question 'are they axes?'   (Cody 2026-12-02)

OBJECT.  `CONSTANTS` is an ordered table (name, symbol, value to 50 digits, what is KNOWN about its irrationality).  `IrrationalityOperator` is the diagonal self-adjoint operator K = diag(c_1 ... c_m) on R^m:
its spectrum is the constants and its ground state is the smallest one; that is a definition, not a discovery (any list of reals has a smallest member).  The structural questions are the two relation lattices::

  additive      integer n with  n_0 + sum n_i c_i = 0                    (linear dependence over Q)
  multiplicative integer n with  prod c_i^(n_i) = 1, i.e. sum n_i ln c_i = 0   (the 'unit axes' reading: a free generating set of exponent lattices, as in the SI exponent lattice of wiki 97)

`relation_rank` adds the constants one at a time and, with PSLQ at 60 digits and a coefficient bound, records the first integer relation found: the independent ones are the axes, the others are named with their relation.
A relation found is a theorem only if it is an identity; the ABSENCE of a relation below the bound is evidence, not a proof of independence (stated in every report).
Irrationality status is the standard literature, written from memory and NOT re-verified in this session; OPEN means no proof either way is known to the author of this file.
"""
from dataclasses import dataclass
from typing import List

import mpmath as mp
import numpy as np

mp.mp.dps = 60


@dataclass
class Const:
    """One named constant: how to evaluate it, what is known about it, and to how many digits."""
    name: str
    symbol: str
    fn: object                        # a function of nothing, evaluated at the CURRENT mpmath precision
    status: str                       # what is known about irrationality / transcendence (literature, not re-verified here)
    max_dps: int = 10 ** 6            # digits this file can supply (the Feigenbaum constants are stored to 60)

    @property
    def value(self):
        """The constant at the current mpmath precision."""
        return self.fn()


def _omega(): return mp.lambertw(1).real


def _c():
    return [
        Const("pi", "π", lambda: mp.pi, "transcendental (Lindemann 1882)"),
        Const("e", "e", lambda: mp.e, "transcendental (Hermite 1873)"),
        Const("golden ratio", "φ", lambda: (1 + mp.sqrt(5)) / 2, "algebraic irrational"),
        Const("sqrt 2", "√2", lambda: mp.sqrt(2), "algebraic irrational"),
        Const("sqrt 3", "√3", lambda: mp.sqrt(3), "algebraic irrational"),
        Const("sqrt 5", "√5", lambda: mp.sqrt(5), "algebraic irrational"),
        Const("ln 2", "ln2", lambda: mp.log(2), "transcendental"),
        Const("ln 3", "ln3", lambda: mp.log(3), "transcendental"),
        Const("ln 5", "ln5", lambda: mp.log(5), "transcendental"),
        Const("ln 10", "ln10", lambda: mp.log(10), "transcendental"),
        Const("Euler-Mascheroni", "γ", lambda: mp.euler, "irrationality OPEN"),
        Const("Apery zeta(3)", "ζ(3)", lambda: mp.zeta(3), "irrational (Apery 1978); transcendence OPEN"),
        Const("Catalan", "G", lambda: mp.catalan, "irrationality OPEN"),
        Const("omega, W(1) = A_pi", "Ω", _omega, "transcendental (Lindemann-Weierstrass, since Ω e^Ω = 1)"),
        Const("d*_taut = Omega/ln10 (the Flow)", "d*", lambda: _omega() / mp.log(10), "irrationality not established by the author of this file (a quotient of two transcendentals)"),
        Const("Khinchin", "K", lambda: mp.khinchin, "irrationality OPEN"),
        Const("Glaisher-Kinkelin", "A", lambda: mp.glaisher, "irrationality OPEN"),
        Const("Feigenbaum delta", "δ_F", lambda: mp.mpf("4.669201609102990671853203820466201617258185577475768632745651"), "irrationality OPEN", 55),
        Const("Feigenbaum alpha", "α_F", lambda: mp.mpf("2.502907875095892822283902873218215786381271376727149977336192"), "irrationality OPEN", 55),
        Const("Gelfond e^pi", "e^π", lambda: mp.e ** mp.pi, "transcendental (Gelfond 1934)"),
        Const("Gelfond-Schneider 2^sqrt2", "2^√2", lambda: mp.mpf(2) ** mp.sqrt(2), "transcendental (Gelfond-Schneider 1934)"),
        Const("plastic number", "ρ", lambda: mp.findroot(lambda x: x ** 3 - x - 1, mp.mpf("1.3247")), "algebraic irrational"),
    ]


CONSTANTS: List[Const] = _c()


def vector() -> np.ndarray:
    """The constants of ``CONSTANTS`` as a float array, in list order (sets ``mp.mp.dps`` to 30)."""
    mp.mp.dps = 30; return np.array([float(c.value) for c in CONSTANTS])


class IrrationalityOperator:
    """K = diag(c_1 ... c_m): self-adjoint, spectrum = the constants, ground state = the smallest.  (Definition, not a discovery.)"""

    def __init__(self, consts=None):
        self.c = list(consts if consts is not None else CONSTANTS)
        mp.mp.dps = 30; self.K = np.diag([float(x.value) for x in self.c])

    def ground_state(self):
        """The smallest diagonal entry of ``K``.

        (symbol, value) of that constant.
        """
        i = int(np.argmin(np.diag(self.K))); return self.c[i].symbol, float(self.c[i].value)

    def expectation(self, f):
        """<f(K)> for a function f applied to the spectrum (e.g. the H_hat_RB scalar output as a function of sigma = the constant)

        :param f: function applied to each constant as a float.
        :returns: list of ``f(value)``, in list order.
        """
        return [f(float(x.value)) for x in self.c]


def _vec(vals, additive):
    return ([mp.mpf(1)] + list(vals)) if additive else [mp.log(v) for v in vals]


def relation_rank(consts=None, maxcoeff=1000, additive=True, dps=100):
    """Add the constants one at a time.  PSLQ at `dps` digits on [1, v_1 .. v_k] (additive) or [ln v_1 .. ln v_k] (multiplicative) with coefficients bounded by maxcoeff.  A relation found is ACCEPTED only if it also
    holds to dps*2 digits (a spurious relation of k numbers at d digits is expected once the coefficients reach about 10^(d/k) and disappears at higher precision: found and rejected in the first run of this file).
    Returns (independent symbols, [(symbol, accepted relation), ...], [(symbol, rejected relation)]).

    :param consts: constants to test (default ``CONSTANTS``).
    :param maxcoeff: PSLQ coefficient bound.
    :param additive: relations over [1, v_i] if true, over ln v_i if false.
    :param dps: working digits.
    :returns: (independent symbols, accepted relations, rejected relations).
    """
    consts = consts if consts is not None else CONSTANTS
    consts = [c for c in consts if c.max_dps >= dps]
    cur, cursym, accepted, rejected = [], [], [], []
    for c in consts:
        mp.mp.dps = dps; vals = [x.value for x in cur] + [c.value]
        vec = _vec(vals, additive)
        rel = mp.pslq(vec, maxcoeff=maxcoeff, maxsteps=200000) if len(vec) >= 2 else None
        if rel is None or rel[-1] == 0:
            cur.append(c); cursym.append(c.symbol); continue
        names = (["1"] if additive else []) + cursym + [c.symbol]
        mp.mp.dps = 2 * dps; resid = abs(sum(int(r) * v for r, v in zip(rel, _vec([x.value for x in cur] + [c.value], additive))))
        entry = (c.symbol, {n: int(r) for n, r in zip(names, rel) if r})
        (accepted if resid < mp.mpf(10) ** (-dps) else rejected).append(entry)
        if resid >= mp.mpf(10) ** (-dps):
            cur.append(c); cursym.append(c.symbol)                  # a rejected relation does not make it dependent
    mp.mp.dps = 60
    return cursym, accepted, rejected


# ------------------------------------------------------------------------------------------------- the Hamiltonian comprised of the constants
class IrrationalHamiltonian:
    """H = sum_i c_i N_i : a free Fock-space Hamiltonian whose single-particle energies are the constants (modes: the rational unit 1 and the irrational constants).  A state is an occupation vector n in N^m, E(n) = sum n_i c_i.
    This generalises the primon gas (modes ln p, E = ln n, Z = zeta) to Beurling-type generalised primes g_i = e^(c_i):  Z(beta) = prod_i (1 - e^(-beta c_i))^(-1).
    Ground state: the vacuum n = 0, E = 0 (all c_i > 0).  First excitations: the smallest constants.  DEGENERACY: two states share an energy exactly when their difference is an integer relation among the modes, so the
    degenerate levels ARE the relation lattice found by `relation_rank`.   (A construction of this file; the repository has no such operator.)"""

    def __init__(self, consts=None, with_unit=True, dps=80):
        mp.mp.dps = dps; self.dps = dps
        self.c = [c for c in (consts if consts is not None else CONSTANTS) if c.max_dps >= dps]
        self.names = (["1"] if with_unit else []) + [c.symbol for c in self.c]
        self.vals = ([mp.mpf(1)] if with_unit else []) + [c.value for c in self.c]
        self.f = np.array([float(v) for v in self.vals])

    def states_up_to(self, K):
        """all occupation vectors with total occupation <= K, as an integer array

        :param K: largest total occupation.
        :returns: int16 array, one occupation vector per row.
        """
        m = len(self.vals); out = []
        def rec(i, left, cur):
            if i == m: out.append(tuple(cur)); return
            for k in range(left + 1):
                cur.append(k); rec(i + 1, left - k, cur); cur.pop()
        rec(0, K, []); return np.array(out, dtype=np.int16)

    def energies(self, S):
        """Energies.

        :param S: occupation vectors, one per row.
        :returns: float energies ``S @ f``.
        """
        return S.astype(float) @ self.f

    def exact_degeneracies(self, K, tol_float=1e-9, tol_exact=None):
        """pairs of distinct states whose energies agree to tol_exact (default 10^(-dps+20)) at dps digits.  Returns the list of (state_a, state_b).

        :param K: largest total occupation.
        :param tol_float: float gap below which a pair is rechecked.
        :param tol_exact: gap accepted at ``dps`` digits.
        :returns: list of (state_a, state_b).
        """
        S = self.states_up_to(K); E = self.energies(S); order = np.argsort(E); Es = E[order]
        cand = np.nonzero(np.diff(Es) < tol_float)[0]; tol_exact = tol_exact or mp.mpf(10) ** (-(self.dps - 20)); out = []
        for i in cand:
            a, b = order[i], order[i + 1]; ea = sum(int(n) * v for n, v in zip(S[a], self.vals)); eb = sum(int(n) * v for n, v in zip(S[b], self.vals))
            if abs(ea - eb) < tol_exact: out.append((tuple(int(x) for x in S[a]), tuple(int(x) for x in S[b])))
        return out

    def describe(self, state):
        """Describe.

        :param state: occupation vector.
        :returns: the occupied names as a sum, or "vacuum".
        """
        return " + ".join(f"{n}×{nm}" if n > 1 else nm for n, nm in zip(state, self.names) if n) or "vacuum"

    def lowest(self, k=10):
        """Lowest.

        :param k: how many.
        :returns: the ``k`` smallest (name, energy) pairs of ``f``.
        """
        i = np.argsort(self.f)[:k]; return [(self.names[j], float(self.f[j])) for j in i]
