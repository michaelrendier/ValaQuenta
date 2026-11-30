# Birch and Swinnerton-Dyer in ValaQuenta: L-functions, ranks and the BSD quotient of four curves, computed

**Draft 1 (2026-11-29).** Sixth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`birch_swinnerton_dyer` and the `ec_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `bsd_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number in a transcript is a fresh run; numbers in the prose come from the gallery bake (`gallery/clay_millennium/build_data.py bsd`); `make_clay_papers.py --check` fails if a transcript drifts.

## Abstract

The engine's Birch and Swinnerton-Dyer record gives the Clay statement, a label on each of seven steps, and the computation of both sides of the conjecture for four elliptic curves of rank 0, 1, 2 and 3 (11a3, 37a1, 389a1, 5077a1), in pure Python and mpmath with no PARI: the traces aₚ by counting points, the L-function by the approximate functional equation with the root number found from the independence of the cut-off, the order of vanishing at s = 1 and the leading coefficient from a Cauchy-formula Taylor expansion, the rational points by search, the canonical heights by repeated doubling in exact rational arithmetic, the regulator, the real period by quadrature, the Tamagawa numbers and the torsion. The quotient L⁽ʳ⁾(1)/r! · |tors|² / (Ω · Reg · ∏cₚ), which BSD says is the order of the Tate–Shafarevich group, comes out 1.000000000, 1.000000002, 1.0000052 and 1.0000004. The rank equals the order of vanishing in each case. The conjecture for every curve is `OPEN`; nothing here decides it. The earlier derivation from a "Blue Euler product" is retracted and kept (ACA-017).

## 1. The problem

For an elliptic curve E over ℚ, the group E(ℚ) of rational points is finitely generated (Mordell): a torsion group and ℤʳ. The L-function L(E, s) = ∏ₚ Lₚ(E, p⁻ˢ)⁻¹ is built from the numbers aₚ = p + 1 − Nₚ of points modulo each prime, and is entire with a functional equation by the modularity theorem. BSD: ord_{s=1} L(E, s) = r, and the leading coefficient is Ω · Reg · ∏cₚ · |Ш| / |E(ℚ)_tors|². (Birch, Swinnerton-Dyer, 1965; Wiles, Clay Mathematics Institute, Millennium Prize Problem.) Gross–Zagier and Kolyvagin proved the rank part when the analytic rank is at most 1.

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.BSD_STEPS:
    print(k, '|', label)
1 | ESTABLISHED (cited)
2 | ESTABLISHED (cited); the continuation is computed here :CALCULATED (ec_completed_l, ec_root_number)
3 | ESTABLISHED (definition); found for four curves :CALCULATED (ec_analytic_rank): 0, 1, 2, 3
4 | ESTABLISHED (definition); points searched for the four curves :CALCULATED (ec_regulator)
5 | ESTABLISHED (cited)
6 | the quotient is computed :CALCULATED (ec_bsd); the formula is the refined BSD conjecture (OPEN in general)
7 | OPEN
```

Mordell's theorem, modularity, Gross–Zagier and Kolyvagin and Coates–Wiles are theorems of the literature that the engine cites in `BSD_KNOWN` and does not recompute; the average-rank theorems of Bhargava and Shankar are named and not verified. Step 7 is `OPEN`.

## 3. What the code computes

### 3.1 Traces and the coefficients of L `ESTABLISHED:CALCULATED`

**Listing 1 — the number of points of a Weierstrass cubic modulo p and the trace** (`engines/riemann_and_primes/clay_millennium/maths.py: _legendre, ec_count_points, ec_ap`; extracted, 22 lines, executed cold)

```python


def _legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def ec_count_points(ainv, p):
    a1, a2, a3, a4, a6 = ainv
    n = 1
    for x in range(p):
        f = (x * x * x + a2 * x * x + a4 * x + a6) % p
        if p == 2:
            n += sum((1 for y in range(2) if (y * y + a1 * x * y + a3 * y - f) % 2 == 0))
        else:
            d = ((a1 * x + a3) ** 2 + 4 * f) % p
            n += 1 + _legendre(d, p)
    return n

def ec_ap(ainv, p):
    return p + 1 - ec_count_points(ainv, p)

a = (0, 0, 1, -1, 0)    # y^2 + y = x^3 - x, the curve 37a1
print([ec_ap(a, p) for p in (2, 3, 5, 7, 11, 13)])
```

```
[-2, -3, -2, -1, -5, -2]
```

The six traces of 37a1 are the classical −2, −3, −2, −1, −5, −2 and those of 11a3 are −2, −1, 1, −2, 1, 4. For a bad prime the same count on a minimal model gives 1 (split), −1 (non-split) or 0 (additive). The coefficients aₙ of L follow by multiplicativity and the prime-power recursion a_{pᵏ} = aₚ a_{pᵏ⁻¹} − p a_{pᵏ⁻²} (`ec_an`; the tests check multiplicativity and the recursion).

### 3.2 The L-function and its order of vanishing at s = 1 `ESTABLISHED:CALCULATED`

**the root number of 37a1, found from the cut-off independence, and its analytic rank**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ec_root_number(CM.EC_CURVES['37a1'], 37)
>>> print(r['w'], '%.1e' % r['mismatch_plus'], '%.1e' % r['mismatch_minus'])
>>> a = CM.ec_analytic_rank(CM.EC_CURVES['37a1'], 37)
>>> print(a['order'], round(a['leading'], 9), [round(c, 6) for c in a['taylor'][:3]])
-1 2.2e-02 0.0e+00
1 0.305999774 [-0.0, 0.306, 0.186548]
```

With θ(y) = Σ aₙ e^{−2πny/√N} and the modular relation θ(1/y) = w y² θ(y), the completed function is Λ(s) = I(s, A) + w I(2 − s, 1/A) for any cut-off A, where I(s, B) = Σ aₙ (√N/2πn)ˢ Γ(s, 2πnB/√N). For the right w the value is independent of A (here to 1e-19 or better) and for the wrong w it is not (mismatch of order 0.02 to 0.4); the root number is therefore found, not supplied. The Taylor coefficients of L(1 + x) come from Cauchy's formula on a circle of radius 0.4 with 16 points at 40 digits. The orders found are 0, 1, 2, 3 with leading coefficients 0.253841861 (L(1) of 11a3), 0.305999774 (L′(1) of 37a1), 0.759316500 (L″(1)/2 of 389a1) and 1.731849901 (L‴(1)/6 of 5077a1); the coefficients below the order are zero to about 1e-8.

### 3.3 Points, heights, the regulator `ESTABLISHED:CALCULATED`

**the canonical height of the generator of 37a1 by successive doublings, and the regulator of 389a1**

```
>>> from fractions import Fraction as F
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> a = CM.EC_CURVES['37a1']
>>> for n in (4, 6, 8, 10):
    print(n, round(CM.ec_canonical_height((F(0), F(0)), a, n), 9))
>>> r = CM.ec_regulator(CM.EC_CURVES['389a1'], 2)
>>> print(r['points'], [round(h, 6) for h in r['heights']], round(r['regulator'], 6))
4 0.051100634
6 0.051101367
8 0.051110649
10 0.051111408
[('0', '0'), ('1', '0')] [0.326999, 0.476712] 0.152459
```

The canonical height is ĥ(P) = lim h(x(2ⁿP))/4ⁿ with h = log max(|numerator|, denominator), the doublings in exact rational arithmetic; the heights in the transcript converge (the last row is the n = 10 value; I first wrote the normalisation from memory of a tabulated regulator, which is not a source read here; the value is the computation's own, and the tests pin it as a regression value) and the points of 389a1 give the regulator 0.152459. Points are found by search over x = a/b² and kept in order of height when the Gram determinant stays positive. The regulator so found is an upper bound for the regulator of E(ℚ): a point that is k times a generator makes the regulator k² times larger.

### 3.4 The BSD quotient `ESTABLISHED:CALCULATED`

**both sides of the formula for 37a1**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ec_bsd('37a1')
>>> for k in ('analytic_rank', 'points_found', 'rank_agrees', 'leading_coefficient', 'real_period', 'regulator', 'tamagawa', 'torsion_order'):
    print(k, r[k])
>>> print('quotient', round(r['quotient'], 8))
analytic_rank 1
points_found 1
rank_agrees True
leading_coefficient 0.3059997738340538
real_period 5.986917292463704
regulator 0.05111140815410822
tamagawa {'37': 1}
torsion_order 1
quotient 1.0
```

The real period is the integral of dx/√(4x³ + b₂x² + 2b₄x + b₆) over E(ℝ); the Tamagawa numbers at the multiplicative primes are the valuation of the discriminant (split) or 1 or 2 (non-split); the torsion is read from the points of finite order found and bounded by the gcd of #E(𝔽ₚ) over good primes. For the four curves (gallery bake) the quotients are 1.000000000 (11a3, torsion of order 5, Ω = 6.3460465), 1.000000002 (37a1), 1.0000052 (389a1) and 1.0000004 (5077a1, regulator 0.417143, Ω = 4.151688), in each case with the analytic rank equal to the number of independent points found. The input to none of these computations is the value 1, the rank, or the regulator; a specimen test replaces the generator of 37a1 by the point (1, 0), twice the generator, and the quotient becomes 0.25.

### 3.5 Growth of the point counts `ESTABLISHED:CALCULATED`

**the experiment of 1965 on 8,000 primes: the slope of log ∏ Nₚ/p against log log x**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k in ('11a3', '37a1', '389a1', '5077a1'):
    g = CM.ec_np_growth(CM.EC_CURVES[k], 8000, 200)
    print(k, g['primes'], round(g['slope'], 2))
11a3 1006 0.06
37a1 1006 1.07
389a1 1006 2.18
5077a1 1006 2.88
```

With 30,000 as the limit (gallery bake) the slopes are 0.10, 1.07, 2.11 and 3.41; with 8,000 (above) they are 0.06, 1.07, 2.18 and 2.88. The rank-3 slope moves from 2.88 below the rank to 3.41 above it as the limit grows: the fit is of a noisy sum against log log x, the convergence is slow and the constant depends on the curve. The slope is not the rank; both values are recorded as measured.

## 4. What was retracted (ACA-017)

The earlier engine derived BSD from the identification of L(E, s) with the Euler product of a "Blue channel" B̂ₚ = ½p² + ℘(x; g₂(p), g₃(p)) and of the rank with the dimension of a Blue eigenspace at s = 1, and called the identification "formally correct". The function evaluated `euler_product(1.0)` (the pole of ζ) and the Blue energy at six primes; no curve, trace, L-value or rational point appears, and the quantity it computes is not the L-function of any curve. The validation lines gave Coates–Wiles as "rank 0, CM case" and Kolyvagin as "rank ≤ 1 for modular curves" without the hypotheses on the analytic rank. The function is kept as `birch_swinnerton_dyer_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the BSD functions](bsd_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the BSD part and arrows are calls found in the code.

## 6. What is open

Rank = analytic rank for every curve (step 7), and in particular for analytic rank at least 2. Not built: descent (a computation of the rank and of Ш independent of the search for points), additive reduction and non-minimal models, curves of composite conductor, Heegner points, the p-adic L-function.

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-017).
