r"""
ValaQuenta.engines.riemann_and_primes.two_trees.maths
=====================================================
The Two Trees: Telperion (the primes) and Laurelin (the factors), the Mingling of {0, 1}, and where each tree meets the Riemann zeros and the sedenions.

Sources (the author's code, read 2026-11-30 and re-measured here, not copied): ``AbrikosovTree/engine/two_trees.py`` (0.300), ``AbrikosovTree/engine/telperion_engine.py``,
``RiemannHypothesisProof/rhp/twotrees_zeta.py``, ``VAPMIP/engines/e06_two_trees.py``, ``ValaQuenta/telperion.py`` and ``zero_lattice.py``, and the author's two file-tree
listings ``riemann.txt`` (the primes) and ``fermat.txt`` (the factors).

Labels on every result: ``DEFINITIONAL`` (an identity of the definitions, not a finding), ``CALCULATED`` (computed here from a definition fixed in advance), ``ASSIGNED`` (an input),
``OPEN``. Prime Directive #5: the three Mingling crossings are measured by counting, with no target given to the count.

Mathematics reused from other engines (imported, not re-derived): the Cayley-Dickson norm test (``nightmare_group``), the box-kite and zero-divisor counts (``box_kite``), the Niemeier gap
residues (``nightmare_group.gap_and_fill``).
"""
from __future__ import annotations

import math
from fractions import Fraction
from typing import Any, Dict, List

THE_ANGLE_DEG = 22.5      # ASSIGNED: pi/8 = 2 pi / 16, the angular quantum of dimension 16 (author's definition; an input, not a measurement)
WINDING = {"telperion": +1, "laurelin": -1}   # ASSIGNED: the sense of each tree's twist
CD_NAMES = {0: "R", 1: "C", 2: "H", 3: "O", 4: "S", 5: "T_32", 6: "T_64", 7: "T_128", 8: "T_256"}


def prime_sieve(limit: int) -> List[int]:
    """Sieve of Eratosthenes.

    :param limit: largest integer considered
    :returns: the primes p with 2 <= p <= limit
    """
    if limit < 2:
        return []
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i, v in enumerate(s) if v]


def classify_tree(n: int) -> str:
    """Which tree the integer n belongs to, by trial division (independent of the sieve).

    :param n: a non-negative integer
    :returns: 'mingling' for 0 and 1, 'laurelin' for a composite, 'telperion' for a prime
    """
    if n in (0, 1):
        return "mingling"
    f = 2
    while f * f <= n:
        if n % f == 0:
            return "laurelin"
        f += 1
    return "telperion"


def partition(limit: int = 20000) -> Dict[str, Any]:
    """The partition of 0..limit into the two trees and the Mingling, counted two independent ways (sieve and trial division).

    :param limit: largest integer
    :returns: the three counts from each method, whether they agree, and whether they sum to limit + 1 (DEFINITIONAL: every integer is a prime, a composite, 0 or 1)
    """
    primes = prime_sieve(limit)
    by_trial = {"telperion": 0, "laurelin": 0, "mingling": 0}
    for n in range(limit + 1):
        by_trial[classify_tree(n)] += 1
    by_sieve = {"telperion": len(primes), "mingling": 2, "laurelin": limit + 1 - len(primes) - 2}
    return {"limit": limit, "sieve": by_sieve, "trial_division": by_trial, "methods_agree": by_sieve == by_trial,
            "sums_to_limit_plus_1": sum(by_trial.values()) == limit + 1, "label": "DEFINITIONAL (the partition is the definition); the two counts agreeing is CALCULATED"}


def conservation_identity(limit: int = 5000) -> Dict[str, Any]:
    """B(n) + R(n) + M(n) = 1 in exact rational arithmetic for every n up to the limit, with B = pi(n)/(n+1), R = composites(n)/(n+1), M = 2/(n+1).

    This is an identity of the definitions (the three counts add to n + 1); it is recorded as DEFINITIONAL and is not evidence of a conservation law.

    :param limit: largest n
    :returns: whether the identity held at every n and the number of n checked
    """
    pi = 0
    ok = True
    sieve = set(prime_sieve(limit))
    comp = 0
    for n in range(limit + 1):
        if n >= 2:
            if n in sieve:
                pi += 1
            else:
                comp += 1
        m = min(n + 1, 2)
        ok &= Fraction(pi, n + 1) + Fraction(comp, n + 1) + Fraction(m, n + 1) == 1
    return {"limit": limit, "held_for_all_n": ok, "label": "DEFINITIONAL"}


def mingling_crossings(limit: int = 1000000) -> Dict[str, Any]:
    """The n at which the running prime count equals the running composite count, found by counting up to the limit with nothing given to the count.

    :param limit: largest n
    :returns: the n with pi(n) = composites(n), the last n at which primes >= composites, and whether composites strictly exceed primes at every n after it up to the limit; the ratio of each crossing to e squared is reported, not interpreted
    """
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    pi = comp = 0
    zeros, last_ge, first_n_ge = [], 0, None
    for n in range(2, limit + 1):
        if sieve[n]:
            pi += 1
        else:
            comp += 1
        if pi == comp:
            zeros.append(n)
        if pi >= comp:
            last_ge = n
    e2 = math.e ** 2
    return {"limit": limit, "crossings": zeros, "last_n_with_primes_ge_composites": last_ge, "composites_exceed_primes_after": last_ge < limit,
            "ratio_to_e_squared": [round(z / e2, 3) for z in zeros], "e_squared": e2,
            "label": "CALCULATED for n <= limit; beyond the limit this is a statement about pi(n) that needs a bound (not computed here)", "closeness_to_e_squared": "reported, not a claim: no count of what else was tried"}


def cd_tower() -> List[Dict[str, Any]]:
    """The Cayley-Dickson tower k = 0..8 with sigma(k) = 1 - k/4, the dimension, and the twist of each tree. The twist angle and the windings are ASSIGNED inputs.

    :returns: one row per level with name, dimension, sigma, the twist of Telperion and Laurelin in degrees and the label of each column
    """
    rows = []
    for k in range(9):
        th = k * THE_ANGLE_DEG
        rows.append({"k": k, "name": CD_NAMES[k], "dim": 2 ** k, "sigma": 1.0 - k / 4.0, "telperion_twist_deg": WINDING["telperion"] * th,
                     "laurelin_twist_deg": WINDING["laurelin"] * th, "separation_deg": 2 * th, "label": "sigma and the twists ASSIGNED (definitions of the author)"})
    return rows


def first_failure_of_norm(trials: int = 400, seed: int = 11) -> Dict[str, Any]:
    """The first Cayley-Dickson dimension at which the norm stops being multiplicative, measured on seeded random pairs (imports the nightmare_group test).

    :param trials: pairs per dimension
    :param seed: the seed
    :returns: the largest deviation per dimension (2, 4, 8, 16) and the first dimension whose deviation exceeds rounding
    """
    from ...number_theory_and_crypto.nightmare_group.maths import cd_norm_failures
    r = cd_norm_failures(trials, seed)
    first = next((int(d) for d in sorted(r, key=int) if isinstance(r[d], dict) and r[d].get("fraction_failing", 0) > 0), None)
    return {"per_dimension": r, "first_failing_dimension": first, "label": "CALCULATED"}


def zero_divisor_locus() -> Dict[str, Any]:
    """The zero-divisor census of the sedenions where Laurelin's leaves are said to fall: assessors, box-kites, diagonals, ordered zero-product pairs, counted by the box_kite engine from the multiplication itself.

    :returns: the counts and whether each equals the published value
    """
    from ...sedenion_algebra.box_kite.maths import verify_counts
    v = verify_counts()
    return {"assessors": v["assessors"], "box_kites": v["box_kites"], "diagonals": v["diagonals"], "ordered_zd_pairs": v["ordered_zd_pairs"],
            "kills_per_diagonal": v["kills_per_diagonal"], "all_match_published": all(val for k, val in v.items() if k.endswith(("expect_42", "expect_84", "expect_168", "expect_336", "expect_7")) or k == "sizes_all_6"),
            "label": "CALCULATED; the identification of this locus with G2 = Aut(O) is Moreno (1998), CITED, not computed here"}


def fano_lines_check() -> Dict[str, Any]:
    """The seven Fano lines the author lists (the cyclic labelling i, i+1, i+3 mod 7), checked as a projective plane of order 2 and against the Cayley-Dickson labelling the box_kite engine uses.

    :returns: whether the list is a Fano plane (every pair of points on exactly one line), whether e_i e_j = +-e_k along each listed line in the Cayley-Dickson labelling (it does not: that labelling puts the lines at {a, b, a xor b}), and whether the xor lines do close
    """
    from itertools import combinations
    from ...sedenion_algebra.box_kite.maths import basis_mul

    def plane(lines):
        pc = {p: 0 for p in combinations(range(1, 8), 2)}
        for ln in lines:
            for a, b in combinations(sorted(ln), 2):
                pc[(a, b)] += 1
        return all(v == 1 for v in pc.values())

    def closes(lines):
        return all(basis_mul(x, y)[1] == z for (a, b, c) in lines for x, y, z in ((a, b, c), (b, c, a), (c, a, b)))

    cyc = [(1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 7), (5, 6, 1), (6, 7, 2), (7, 1, 3)]
    xor = sorted({tuple(sorted((a, b, a ^ b))) for a in range(1, 8) for b in range(a + 1, 8)})
    return {"author_lines": cyc, "author_lines_are_a_fano_plane": plane(cyc), "author_lines_close_in_cd_labelling": closes(cyc),
            "xor_lines": xor, "xor_lines_are_a_fano_plane": plane(xor), "xor_lines_close_in_cd_labelling": closes(xor),
            "reading": "the author's list is a Fano plane in a different labelling of the seven points; the engine's Cayley-Dickson basis uses the xor lines", "label": "CALCULATED"}


def the_angle_and_lindblad() -> Dict[str, Any]:
    """THE ANGLE (pi/8 = 22.5 degrees, the author's definition 2 pi / 16) and the two Lindblad conditions it is said to appear in, computed.
    For a flat rotation curve the epicyclic frequency is kappa = sqrt(2) Omega, so the pattern speeds are Omega_p / Omega = 1 -+ sqrt(2)/m: the m = 1 outer Lindblad resonance gives 1 + sqrt(2)
    and the m = 2 inner Lindblad resonance gives 1 - sqrt(2)/2.

    :returns: tan(pi/8) against sqrt(2) - 1, 16 x pi/8 against 2 pi, the two Lindblad ratios against 1/tan(pi/8) and tan(pi/8)/sqrt(2), and the reading: both come from kappa/Omega = sqrt(2) and tan(pi/8) = sqrt(2) - 1, so any relation built from sqrt(2) matches; the angle is not an independent appearance
    """
    ang = math.pi / 8
    bar = 1 + math.sqrt(2)
    arm = 1 - math.sqrt(2) / 2
    return {"angle_deg": math.degrees(ang), "tan_angle_minus_sqrt2_minus_1": math.tan(ang) - (math.sqrt(2) - 1), "sixteen_angles_minus_2pi": 16 * ang - 2 * math.pi,
            "bar_ratio": bar, "bar_minus_1_over_tan": bar - 1 / math.tan(ang), "two_arm_ratio": arm, "two_arm_minus_tan_over_sqrt2": arm - math.tan(ang) / math.sqrt(2),
            "reading": "both Lindblad ratios follow from kappa/Omega = sqrt(2) (flat curve) and tan(pi/8) = sqrt(2) - 1; the identities hold to rounding and carry no information beyond sqrt(2)",
            "label": "the identities are CALCULATED; the angle is a DEFINITION (ASSIGNED)"}


def addition_equals_subtraction() -> Dict[str, Any]:
    """The zero-lattice claim 'an addition equals a subtraction': for each ordered zero-divisor pair of diagonals (e_a + s e_{b+8})(e_c + t e_{d+8}) = 0 of the sedenions, the four basis products
    cancel. Counts, from the multiplication table, how the four terms cancel (two pairs of opposite signs on two basis elements, or all four on one), and runs the same test for the octonions (none).

    :returns: the number of ordered pairs, how many cancel as two pairs of opposite terms, how many on a single basis element, and the number of zero-product pairs among all two-term sums e_i +- e_j of the eight octonion basis elements, counted the same way
    """
    from ...sedenion_algebra.box_kite.maths import basis_mul, zero_divisor_pairs
    pairs = zero_divisor_pairs()
    two_pairs = one_elem = other = 0
    for (a, b, s), (c, d, t) in pairs:
        terms = [(1.0, basis_mul(a, c)), (float(t), basis_mul(a, d + 8)), (float(s), basis_mul(b + 8, c)), (float(s * t), basis_mul(b + 8, d + 8))]
        acc: Dict[int, float] = {}
        for coef, (sign, idx) in terms:
            acc[idx] = acc.get(idx, 0.0) + coef * sign
        assert all(abs(v) < 1e-12 for v in acc.values())
        if len(acc) == 2:
            two_pairs += 1
        elif len(acc) == 1:
            one_elem += 1
        else:
            other += 1
    oct_zero = 0
    for i in range(8):
        for j in range(i + 1, 8):
            for si in (1, -1):
                for k in range(8):
                    for m in range(k + 1, 8):
                        for sk in (1, -1):
                            acc: Dict[int, float] = {}
                            for ci, ai in ((1.0, i), (float(si), j)):
                                for ck, bk in ((1.0, k), (float(sk), m)):
                                    sg, ix = basis_mul(ai, bk)
                                    acc[ix] = acc.get(ix, 0.0) + ci * ck * sg
                            oct_zero += all(abs(v) < 1e-12 for v in acc.values())
    return {"ordered_zero_pairs": len(pairs), "cancel_as_two_opposite_pairs": two_pairs, "cancel_on_one_basis_element": one_elem, "other": other, "octonion_zero_pairs": oct_zero,
            "octonion_note": "the octonions are a division algebra (the norm is multiplicative, first_failure_of_norm), so a count other than zero would be a bug",
            "label": "CALCULATED"}


def _von_mangoldt(limit: int) -> List[float]:
    lam = [0.0] * (limit + 1)
    for p in prime_sieve(limit):
        q = p
        while q <= limit:
            lam[q] = math.log(p)
            q *= p
    return lam


def dirichlet_split(s: complex = complex(2.0, 3.0), terms: int = 20000) -> Dict[str, Any]:
    """The Dirichlet-series bookkeeping of the two trees: with Lambda the von Mangoldt function, T(s) = sum Lambda(n) n^-s = -zeta'/zeta (Telperion) and L(s) = sum_{n>=2} (1 - Lambda(n)) n^-s (Laurelin).
    Checks T + L = zeta - 1 and -zeta' = zeta T from closed forms (mpmath) against the series, and counts which n carry weight in each.

    :param s: the point, with real part well above 1
    :param terms: number of terms of the series
    :returns: the residuals of the identities, and the supports: T is supported on the prime powers, while L has weight 1 - ln p (not zero) on the primes, so L is not 'the composites'
    """
    from mpmath import mp, mpc, zeta
    mp.dps = 20
    z = complex(zeta(mpc(s)))
    dz = complex(zeta(mpc(s), derivative=1))
    T = -dz / z
    L = z - 1 - T
    lam = _von_mangoldt(terms)
    Ts = sum(lam[n] * n ** (-s) for n in range(2, terms + 1))
    Ls = sum((1 - lam[n]) * n ** (-s) for n in range(2, terms + 1))
    prime_pow = sum(1 for n in range(2, terms + 1) if lam[n] > 0)
    primes = len(prime_sieve(terms))
    return {"s": s, "split_residual": abs(T + L - (z - 1)), "convolution_residual": abs(-dz - z * T), "series_T_residual": abs(T - Ts), "series_L_residual": abs(L - Ls),
            "terms": terms, "n_with_T_weight": prime_pow, "n_prime": primes, "L_weight_on_primes_nonzero": all(abs(1 - lam[p]) > 0 for p in prime_sieve(min(terms, 1000))),
            "reading": "T lives on the prime powers (Telperion's primes and their powers); L lives on every n >= 2 including the primes (weight 1 - ln p), so the split of zeta is by weight, not the partition into primes and composites",
            "label": "the two identities are ESTABLISHED (Dirichlet algebra) and CALCULATED here; the reading is CALCULATED"}


def zero_unfold_residual(count: int = 30) -> Dict[str, Any]:
    """The Riemann-von Mangoldt unfolding w_n = (g/2pi) ln(g/2pi) - g/2pi of the first zeros g_n (computed by mpmath, not typed in), against the index n.

    :param count: number of zeros
    :returns: the zeros, the mean and spread of n - w_n, and the prediction 3/2 + mean(theta(g_n)/pi - w_n) from the computed Riemann-Siegel theta
    """
    from mpmath import mp, zetazero, siegeltheta
    mp.dps = 15
    gam = [float(zetazero(n).imag) for n in range(1, count + 1)]
    w = [(g / (2 * math.pi)) * math.log(g / (2 * math.pi)) - g / (2 * math.pi) for g in gam]
    d = [(n + 1) - wn for n, wn in enumerate(w)]
    pred = 1.5 + sum(float(siegeltheta(g)) / math.pi - wn for g, wn in zip(gam, w)) / len(w)
    mean = sum(d) / len(d)
    sd = (sum((x - mean) ** 2 for x in d) / len(d)) ** 0.5
    return {"count": count, "first_zeros": gam[:5], "mean_n_minus_w": mean, "spread": sd, "predicted_mean": pred, "label": "CALCULATED; the prediction is 1 + 1/2 + mean(theta(g_n)/pi - w_n) with the Riemann-Siegel theta computed by mpmath (N(T) = theta(T)/pi + 1 + S(T), averaged across the jump at a zero); no constant typed in"}


def silver_leaves(limit: int = 200000) -> Dict[str, Any]:
    """Primes by residue mod 16 and the share on the Niemeier-gap residues (the author's 'silver leaves', Telperion's primes at p mod 16 in {1, 11, 15}). The gap residues are taken from the
    Coxeter numbers of the Niemeier lattices (nightmare_group.gap_and_fill), not typed.

    :param limit: largest prime considered
    :returns: counts per odd residue, the gap residues, the share of primes on them, and the share expected if the odd residues were equally likely (3/8)
    """
    from ...number_theory_and_crypto.nightmare_group.maths import gap_and_fill
    gap = gap_and_fill()["gap"]
    ps = [p for p in prime_sieve(limit) if p > 2]
    counts = {r: 0 for r in range(1, 16, 2)}
    for p in ps:
        counts[p % 16] += 1
    on_gap = sum(counts[r] for r in gap if r in counts)
    return {"limit": limit, "gap_residues": list(gap), "counts": counts, "share_on_gap": on_gap / len(ps), "expected_if_equidistributed": len(gap) / 8,
            "label": "CALCULATED; Dirichlet's theorem makes the odd residues equally likely, so the share is a property of mod 16, not of the Monster"}


def laurelin_factor_census(limit: int = 100000) -> Dict[str, Any]:
    """The factor side (Laurelin): how the composites up to the limit split by the number of prime factors with multiplicity, and the count of semiprimes (the shape of an RSA modulus).

    :param limit: largest n
    :returns: counts by Omega(n), the number of semiprimes, and how many of them are squares of a prime
    """
    omega = [0] * (limit + 1)
    rem = list(range(limit + 1))
    for p in prime_sieve(limit):
        for m in range(p, limit + 1, p):
            while rem[m] % p == 0:
                rem[m] //= p
                omega[m] += 1
    counts: Dict[int, int] = {}
    for n in range(2, limit + 1):
        counts[omega[n]] = counts.get(omega[n], 0) + 1
    sq = sum(1 for p in prime_sieve(int(limit ** 0.5)) if p * p <= limit)
    return {"limit": limit, "by_omega": dict(sorted(counts.items())), "primes": counts.get(1, 0), "semiprimes": counts.get(2, 0), "prime_squares": sq, "label": "CALCULATED"}


TT_STEPS = [
    ("1", "The integers split exactly into primes (Telperion), composites (Laurelin) and {0, 1} (Mingling)", "DEFINITIONAL; counted two ways", "partition, conservation_identity"),
    ("2", "The running prime count equals the running composite count at exactly three n, after which composites exceed primes", "ESTABLISHED:CALCULATED to the limit; closeness to e^2 not a claim", "mingling_crossings"),
    ("3", "The two trees wind oppositely through the Cayley-Dickson tower by k x 22.5 degrees", "ASSIGNED (angle and windings are inputs)", "cd_tower"),
    ("4", "The norm first fails at dimension 16, where the zero divisors appear", "ESTABLISHED:CALCULATED", "first_failure_of_norm, zero_divisor_locus, fano_lines_check"),
    ("5", "zeta contains both trees: T + L = zeta - 1 and -zeta' = zeta T", "ESTABLISHED:CALCULATED; the split is by weight and L is not the composites", "dirichlet_split"),
    ("6", "The zeros are the vortices; their unfolding runs on the index", "CALCULATED", "zero_unfold_residual"),
    ("7", "Telperion's silver leaves are the primes at the Niemeier-gap residues mod 16", "CALCULATED; a property of mod 16", "silver_leaves"),
    ("8", "The factor side: composites by number of prime factors; semiprimes", "CALCULATED", "laurelin_factor_census"),
    ("9", "THE ANGLE pi/8 appears in both Lindblad resonance conditions; an addition equals a subtraction in the zero-divisor products","CALCULATED; the angle appearance is the sqrt(2) identity, not independent","the_angle_and_lindblad, addition_equals_subtraction"),
    ("10", "A prime passes through the sedenions with no zero-divisor pair, a composite a.b becomes one", "OPEN: no map from an integer to a zero-divisor pair is defined", ""),
]
TT_KNOWN = ["partition, conservation (identity), crossings 9, 11, 13", "Dirichlet split of zeta and its support", "norm failure at 16 and the 84/336/42/7 zero-divisor counts", "silver-leaf share"]
TT_NOT_BUILT = ["integer -> zero-divisor pair map (Fermat's Nightmare shaking the composites loose)", "the shakeable-leaf conjecture (RSA semiprime as a marginally bound leaf)", "Abrikosov-vortex reading of the zeros (zero_lattice, telperion not yet ported)",
                "the Blender, SCAD and SVG renders of AbrikosovTree/render", "line heights of the t-Fourier transform of T and L (rhp/twotrees_zeta.line_heights)"]


def two_trees() -> Dict[str, Any]:
    """The whole record: statement, nine labelled steps, and the computed checks with their labels.

    :returns: the statement, the steps, the checks and the lists of what is known and what is not built
    """
    return {"statement": "Telperion (the primes) and Laurelin (the factors) partition the integers with the Mingling {0, 1}; each meets the zeta zeros and the sedenion zero divisors",
            "steps": [dict(zip(("n", "claim", "label", "code"), s)) for s in TT_STEPS], "partition": partition(5000), "conservation": conservation_identity(2000),
            "crossings": mingling_crossings(100000), "norm": first_failure_of_norm(100), "zero_divisors": zero_divisor_locus(), "fano": fano_lines_check(),
            "angle": the_angle_and_lindblad(), "cancellation": addition_equals_subtraction(), "dirichlet": dirichlet_split(), "zero_unfold": zero_unfold_residual(20), "silver": silver_leaves(50000), "factors": laurelin_factor_census(20000),
            "known": TT_KNOWN, "not_built": TT_NOT_BUILT}
