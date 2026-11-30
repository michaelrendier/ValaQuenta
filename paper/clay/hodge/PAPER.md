# The Hodge conjecture in ValaQuenta: Hodge numbers, Hodge classes of Fermat varieties and of E × E, computed

**Draft 1 (2026-11-29).** Fifth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`hodge_conjecture` and the `hodge_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `hodge_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.

## Abstract

The engine's Hodge record gives the Clay statement, a label on each of seven steps, and computations of the objects the conjecture is about: the Hodge numbers of smooth hypersurfaces from Griffiths' Jacobian ring, checked against the Euler characteristic from Chern classes (35 cases in the gallery, 50 in the tests); the rational Hodge classes of Fermat varieties by counting Galois orbits of characters (Shioda's criterion), which shows how many of the dimensions of type (k, k) are rational classes; and the Hodge classes of the surface E × E by an integer-relation search, which finds the jump from rank 3 to rank 4 at the points where E has complex multiplication. The conjecture in codimension 2 ≤ k ≤ dim X − 2 is `OPEN` and nothing here decides it. The earlier derivation from "one algebraic cycle per prime" is retracted and kept (ACA-016).

## 1. The problem

On a non-singular complex projective variety X, H²ᵏ(X, ℚ) ∩ Hᵏ,ᵏ(X) is the group of Hodge classes. The class of an algebraic subvariety of codimension k is a Hodge class. Is every Hodge class a rational linear combination of such classes? (Hodge, 1950; Deligne, Clay Mathematics Institute, Millennium Prize Problem.) The integral version is false (Atiyah–Hirzebruch), Lefschetz proved the (1,1) case in 1924, and with the hard Lefschetz theorem the conjecture holds when dim X ≤ 3.

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.HODGE_STEPS:
    print(k, '|', label)
1 | ESTABLISHED; checked on hypersurfaces :CALCULATED (hodge_hypersurface)
2 | ESTABLISHED (definition)
3 | ESTABLISHED
4 | ESTABLISHED (Lefschetz 1924; cited)
5 | ESTABLISHED (the Galois-orbit criterion); counted :CALCULATED (hodge_fermat_classes)
6 | ESTABLISHED (Atiyah-Hirzebruch; Grothendieck; cited)
7 | OPEN
```

The Lefschetz, Atiyah–Hirzebruch, Grothendieck and Zucker statements were checked by a literature search and are cited, not re-read; Deligne's absolute Hodge classes and Shioda's work on Fermat varieties are named in `HODGE_KNOWN` and were not verified. Step 7 is `OPEN`.

## 3. What the code computes

### 3.1 Hodge numbers from the Jacobian ring `ESTABLISHED:CALCULATED`

**Listing 1 — the graded dimensions of the Jacobian ring of the Fermat polynomial** (`engines/riemann_and_primes/clay_millennium/maths.py: _jacobian_ring_dims`; extracted, 12 lines, executed cold)

```python
from typing import List

def _jacobian_ring_dims(n, d):
    poly = [1]
    base = [1] * (d - 1)
    for _ in range(n + 2):
        new = [0] * (len(poly) + len(base) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(base):
                new[i + j] += a * b
        poly = new
    return poly

print(_jacobian_ring_dims(2, 4))
print(_jacobian_ring_dims(3, 5))
```

```
[1, 4, 10, 16, 19, 16, 10, 4, 1]
[1, 5, 15, 35, 65, 101, 135, 155, 155, 135, 101, 65, 35, 15, 5, 1]
```

**the Hodge numbers of the K3 surface, the quintic threefold and the cubic fourfold, and the two checks**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for n, d in ((2, 4), (3, 5), (4, 3)):
    r = CM.hodge_hypersurface(n, d)
    print(n, d, r['hodge'], r['euler_from_hodge_numbers'], r['euler_from_chern_classes'], r['agree'], r['symmetric'])
2 4 {'0,0': 1, '0,2': 1, '1,1': 20, '2,0': 1, '2,2': 1} 24 24 True True
3 5 {'0,0': 1, '0,3': 1, '1,1': 1, '1,2': 101, '2,1': 101, '2,2': 1, '3,0': 1, '3,3': 1} -200 -200 True True
4 3 {'0,0': 1, '1,1': 1, '1,3': 1, '2,2': 21, '3,1': 1, '3,3': 1, '4,4': 1} 27 27 True True
```

For a smooth hypersurface of dimension n and degree d, the primitive part of Hⁿ has h^{n−q,q} equal to the dimension of the Jacobian ring in grade (q + 1)d − (n + 2) (Griffiths' residues), and every other even degree is spanned by a power of the hyperplane class. The checks do not share the computation: the alternating sum of the Hodge numbers equals the Euler characteristic ((1 − d)ⁿ⁺² − 1)/d + n + 2 from the Chern classes of the hypersurface, and the numbers are symmetric under complex conjugation and under Serre duality, for every n from 1 to 5 and d from 2 to 6 (`test_hodge_numbers_of_hypersurfaces_agree_with_the_euler_characteristic_…`). The K3 surface has h^{1,1} = 20, the quintic threefold h^{1,2} = 101, the cubic fourfold h^{2,2} = 21.

### 3.2 Hodge classes of Fermat varieties `ESTABLISHED:CALCULATED`

**Listing 2 — the rational Hodge classes of the Fermat hypersurface by counting characters** (`engines/riemann_and_primes/clay_millennium/maths.py: hodge_fermat_classes`; extracted, 22 lines, executed cold)

```python
from typing import Any, Dict
from ValaQuenta.engines.riemann_and_primes.clay_millennium.maths import hodge_hypersurface

def hodge_fermat_classes(n=2, d=4):
    import itertools
    from math import gcd
    if n % 2:
        raise ValueError('Hodge classes of type (k, k) need an even dimension')
    k = n // 2
    units = [t for t in range(1, d) if gcd(t, d) == 1]
    chars, kk, hodge = (0, 0, 0)
    for a in itertools.product(range(1, d), repeat=n + 2):
        if sum(a) % d:
            continue
        chars += 1
        if sum(a) // d != k + 1:
            continue
        kk += 1
        if all((sum((t * x % d for x in a)) == (k + 1) * d for t in units)):
            hodge += 1
    hn = hodge_hypersurface(n, d)['hodge']
    return {'n': n, 'd': d, 'characters': chars, 'type_kk': kk, 'rational_hodge_primitive': hodge, 'hodge_rank_total': hodge + 1, 'h_kk': hn.get(f'{k},{k}'), 'transcendental_kk': kk - hodge, 'label': 'ESTABLISHED (Shioda, Fermat varieties; the Galois-orbit criterion); counted here :CALCULATED'}

print({k: v for k, v in hodge_fermat_classes(2, 5).items() if k != 'label'})
```

```
{'n': 2, 'd': 5, 'characters': 52, 'type_kk': 44, 'rational_hodge_primitive': 36, 'hodge_rank_total': 37, 'h_kk': 45, 'transcendental_kk': 8}
```

**rational Hodge classes against h^{k,k}**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for n, d in ((2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (4, 3), (4, 5)):
    r = CM.hodge_fermat_classes(n, d)
    print(n, d, 'rank', r['hodge_rank_total'], 'h^{k,k}', r['h_kk'], 'not rational', r['transcendental_kk'])
2 3 rank 7 h^{k,k} 7 not rational 0
2 4 rank 20 h^{k,k} 20 not rational 0
2 5 rank 37 h^{k,k} 45 not rational 8
2 6 rank 86 h^{k,k} 86 not rational 0
2 7 rank 91 h^{k,k} 147 not rational 56
4 3 rank 21 h^{k,k} 21 not rational 0
4 5 rank 401 h^{k,k} 581 not rational 180
```

The primitive cohomology of the Fermat hypersurface is a sum of one-dimensional pieces, one for each character a = (a₀, …, aₙ₊₁) with 0 < aᵢ < d and Σaᵢ ≡ 0 mod d; the piece has type (n − q, q) with q + 1 = Σaᵢ/d. The Galois group (ℤ/d)* permutes the characters, and an orbit spans a rational sub-Hodge structure that is made of Hodge classes exactly when every character in it has type (k, k). The count gives the cubic surface rank 7 (the 27 lines), the quartic K3 rank 20 = h^{1,1}, the cubic fourfold rank 21 = h^{2,2}, and for the quintic surface rank 37 of h^{1,1} = 45: eight dimensions of type (1,1) are in no rational class. A dimension of type (1,1) that is not rational is not a counterexample; the conjecture concerns rational classes only.

### 3.3 The surface E × E `ESTABLISHED:CALCULATED`

**Listing 3 — the Hodge classes of E × E by an integer-relation search** (`engines/riemann_and_primes/clay_millennium/maths.py: hodge_exe`; extracted, 20 lines, executed cold)

```python
from typing import Any, Dict

def hodge_exe(tau, bound=60, tol=1e-09):
    import numpy as np
    if tau.imag <= 0:
        raise ValueError('Im(tau) must be positive')
    rng = np.arange(-bound, bound + 1)
    c0, c1 = np.meshgrid(rng, rng, indexing='ij')
    best = None
    for c2 in range(0, bound + 1):
        v = c0 + c1 * tau + c2 * tau * tau
        mask = (np.abs(v) < tol) & ~((c0 == 0) & (c1 == 0) & (c2 == 0))
        for i, j in zip(*np.nonzero(mask)):
            size = abs(int(rng[i])) + abs(int(rng[j])) + c2
            if best is None or size < best[0]:
                best = (size, int(rng[i]), int(rng[j]), c2)
    if best is None:
        return {'cm': False, 'relation': None, 'discriminant': None, 'picard_number': 3, 'label': 'ESTABLISHED (Lefschetz (1,1); Shioda-Mitani for E x E); computed here :CALCULATED'}
    _, a0, a1, a2 = best
    return {'cm': True, 'relation': (a0, a1, a2), 'discriminant': a1 * a1 - 4 * a0 * a2, 'picard_number': 4, 'label': 'ESTABLISHED (Lefschetz (1,1)); computed here :CALCULATED'}

import math
print(hodge_exe(1j)['picard_number'], hodge_exe(1j)['relation'])
print(hodge_exe(1j * math.pi / 3)['picard_number'])
```

```
4 (1, 0, 1)
3
```

**seven period ratios**

```
>>> import math, cmath
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for name, t in (('i', 1j), ('e^(2 pi i/3)', complex(-.5, math.sqrt(3) / 2)), ('i sqrt 2', 1j * math.sqrt(2)), ('(1+i sqrt 7)/2', complex(.5, math.sqrt(7) / 2)), ('0.3+1.1i', complex(.3, 1.1)), ('pi i/3', 1j * math.pi / 3), ('e^(2i)', cmath.exp(2j))):
    r = CM.hodge_exe(t)
    print(name, r['cm'], r['relation'], r['discriminant'], r['picard_number'])
i True (1, 0, 1) -4 4
e^(2 pi i/3) True (1, 1, 1) -3 4
i sqrt 2 True (2, 0, 1) -8 4
(1+i sqrt 7)/2 True (2, -1, 1) -7 4
0.3+1.1i True (13, -6, 10) -484 4
pi i/3 False None None 3
e^(2i) False None None 3
```

H²(E × E, ℤ) has rank 6. The two fibre classes and the antisymmetric class (the graph of the identity) are always of type (1,1). The three symmetric classes (M₁₁, M₁₂ + M₂₁, M₂₂) are of type (1,1) exactly when M₁₁ + (M₁₂ + M₂₁)τ + M₂₂τ² = 0, an integer relation among 1, τ and τ², which exists when τ is a quadratic irrational: then E has complex multiplication and the rank is 4 (the extra class is the graph of multiplication by the CM number), otherwise 3. By Lefschetz's theorem all of these classes are algebraic. The value τ = 0.3 + 1.1i, which I first took for a generic example, has a relation (13, −6, 10) because it lies in ℚ(i); the search found it. The landscape of the smallest value |c₀ + c₁τ + c₂τ²| over the plane of τ (`hodge_cm_depth`) is the gallery's last page.

## 4. What was retracted (ACA-016)

The earlier engine derived the conjecture from the inductive structure: each prime p generates one algebraic cycle ("the hypersurface at prime p"), the coupling G_p(1) = 1/p is rational, so the Hodge classes are rational, and every Hodge class is a facet of Σ_RB on X, with H^{p,q} the Red channel and H^{q,p} the Blue. The function returned the fractions 1/p for eight primes; there is no variety, cohomology class or cycle, the rationality of a coupling is not the rationality of a cohomology class, and the Red/Blue split is the complex-conjugation symmetry h^{p,q} = h^{q,p} that the decomposition already has. The validation lines also misplaced the literature: the Hodge decomposition predates the 1950 conjecture, absolute Hodge classes are Deligne's, and Grothendieck's 1969 paper corrects Hodge's generalized conjecture. The function is kept as `hodge_conjecture_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the Hodge functions](hodge_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Hodge part and arrows are calls found in the code.

## 6. What is open

The conjecture for every Hodge class of degree 2k with 2 ≤ k ≤ dim X − 2 (step 7). Not built: a proof or counterexample outside the known families, explicit algebraic cycles on the Fermat varieties, Mumford–Tate groups, Deligne's absolute Hodge classes on abelian varieties.

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-016).
