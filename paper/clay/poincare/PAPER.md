# The Poincaré conjecture in ValaQuenta: fundamental groups, homology and the Ricci flow, computed around a theorem

**Draft 1 (2026-11-29).** Last of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`poincare_conjecture` and the `pc_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `poincare_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number in a transcript is a fresh run; numbers in the prose come from the gallery bake (`gallery/clay_millennium/build_data.py poincare`); `make_clay_papers.py --check` fails if a transcript drifts.

## Abstract

The Poincaré conjecture is a theorem (Perelman, 2002–2003); the engine does not recompute the proof. Its record gives the statement, a label on each of six steps, and computations of the objects around the theorem: the order of a group from a presentation by Todd–Coxeter coset enumeration, with the abelianisation by Smith normal form, so that the Poincaré homology sphere (H₁ = 0, fundamental group of order 120) is told from the 3-sphere; the Ricci flow of the round 3-sphere in closed form with Hamilton's volume identity; and a finite-difference Ricci flow of a rotationally symmetric metric on S² × S¹ in which a thin neck pinches, with φ² of the neck falling at the rate of the shrinking cylinder. The earlier record, which "validated" the framework by identifying the Ricci flow with a prime coupling flow, is retracted and kept (ACA-018).

## 1. The problem

Every closed simply-connected 3-manifold is homeomorphic to the 3-sphere. (Poincaré, 1904; Milnor, Clay Mathematics Institute.) Poincaré asked it after finding a closed 3-manifold with the homology of the sphere that is not the sphere; Smale (dimension at least 5) and Freedman (dimension 4) proved the analogues; Hamilton introduced the Ricci flow ∂g/∂t = −2 Ric (1982); Perelman proved the conjecture and the geometrisation conjecture with Ricci flow with surgery (2002–2003) and declined the Clay prize in 2010. None of these statements is re-read here.

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.PC_STEPS:
    print(k, '|', label)
1 | ESTABLISHED (definition); the group of a presentation is computed :CALCULATED (pc_todd_coxeter)
2 | ESTABLISHED; computed :CALCULATED (pc_abelianization, pc_todd_coxeter)
3 | ESTABLISHED; orders computed :CALCULATED
4 | ESTABLISHED (Hamilton); computed :CALCULATED (pc_round_sphere)
5 | ESTABLISHED (Angenent-Knopf); computed :CALCULATED (pc_ricci_flow)
6 | ESTABLISHED (theorem; cited, not recomputed)
```

Step 6, the theorem, is cited and not recomputed. The engine has no status `OPEN` for this problem.

## 3. What the code computes

### 3.1 Groups from presentations `ESTABLISHED:CALCULATED`

**Listing 1 — the abelianisation of a presentation by Smith normal form** (`engines/riemann_and_primes/clay_millennium/maths.py: pc_smith_invariants`; extracted, 49 lines, executed cold)

```python
from typing import List

def pc_smith_invariants(matrix):
    A = [list(r) for r in matrix]
    m, n = (len(A), len(A[0]) if A else 0)
    diag = []
    t = 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        A[t], A[piv[0]] = (A[piv[0]], A[t])
        for r in A:
            r[t], r[piv[1]] = (r[piv[1]], r[t])
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[t])]
                if A[i][t]:
                    A[t], A[i] = (A[i], A[t])
                    done = False
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A:
                        r[j] -= q * r[t]
                if A[t][j]:
                    for r in A:
                        r[t], r[j] = (r[j], r[t])
                    done = False
            if done:
                for i in range(t + 1, m):
                    for j in range(t + 1, n):
                        if A[i][j] % A[t][t]:
                            A[t] = [x + y for x, y in zip(A[t], A[i])]
                            done = False
                            break
                    if not done:
                        break
        diag.append(abs(A[t][t]))
        t += 1
    return diag + [0] * (min(m, n) - len(diag))

print(pc_smith_invariants([[2, 4], [6, 8]]))
print(pc_smith_invariants([[0, 0]]))
```

```
[2, 4]
[0]
```

**order and H₁ of seven groups: the 3-sphere, two lens spaces, and the binary groups**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for name, (ng, rels) in CM.PC_GROUPS.items():
    r = CM.pc_todd_coxeter(ng, rels)
    print(name, r['index'], r['cosets_defined'], CM.pc_abelianization(ng, rels)['factors'])
S3 (the 3-sphere) 1 1 []
L(5,1) (lens space) 5 5 [5]
L(12,1) (lens space) 12 12 [12]
quaternion group Q8 (S3/Q8) 8 10 [2, 2]
binary tetrahedral 2T (S3/2T) 24 75 [3]
binary octahedral 2O (S3/2O) 48 192 [2]
binary icosahedral 2I (Poincare homology sphere) 120 735 []
```

The coset enumeration (Todd–Coxeter, HLT strategy with coincidence processing) returns the index of the trivial subgroup, the order. The groups are the fundamental groups of the 3-sphere (trivial), of the lens spaces L(5,1) and L(12,1) (ℤ/5, ℤ/12), and of the spherical space forms S³/G for G the quaternion group of order 8 and the binary tetrahedral, octahedral and icosahedral groups of orders 24, 48 and 120; the presentations are ⟨s, t | (st)² = s³ = tⁿ⟩ for n = 3, 4, 5. The last has trivial H₁: it is perfect, and the manifold is the Poincaré homology sphere, which has the homology of the 3-sphere and a fundamental group of order 120. Homology does not decide the conjecture; the group does. The tests check the enumeration against A₅ (60), A₄ (12) and the dihedral group of order 12, and that the Euclidean (3,3,3) triangle group and the free group do not close. The coset table is a permutation representation: every generator acts as a permutation and every relator acts as the identity at every coset (checked in the tests and again in the browser).

### 3.2 The Ricci flow `ESTABLISHED:CALCULATED`

**the round 3-sphere in closed form, and the volume identity**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.pc_round_sphere(1.0, 0.1)
>>> print(round(r['radius'], 6), round(r['singular_time'], 4), round(r['scalar_curvature'], 6))
>>> print(round(r['dV_dt'], 6), round(r['minus_R_V'], 6))
0.774597 0.25 10.0
-91.739552 -91.739552
```

For the round sphere Ric = (2/r²) g gives d(r²)/dt = −4, so the sphere shrinks to a point at T = r₀²/4, with scalar curvature 6/r² and volume 2π²r³; Hamilton's identity dV/dt = −∫R dV holds (the two sides are computed by differentiating V(t) and from R V).

**Listing 2 — the right-hand sides of the Ricci flow of a rotationally symmetric metric (the Angenent–Knopf equations, periodic grid)** (`engines/riemann_and_primes/clay_millennium/maths.py: _rf_rhs`; extracted, 17 lines, executed cold)

```python
from typing import List

def _rf_rhs(phi, psi, h, n=2):
    N = len(phi)
    flux = []
    for i in range(N):
        i1 = (i + 1) % N
        flux.append((phi[i1] - phi[i]) / h / (0.5 * (psi[i] + psi[i1])))
    ps, pss, pt, qt = ([], [], [], [])
    for i in range(N):
        s_ = (phi[(i + 1) % N] - phi[i - 1]) / (2 * h * psi[i])
        ss = (flux[i] - flux[i - 1]) / h / psi[i]
        ps.append(s_)
        pss.append(ss)
        pt.append(ss + (n - 1) * (s_ * s_ - 1) / phi[i])
        qt.append(n * psi[i] * ss / phi[i])
    return (pt, qt, ps, pss)

N = 8
h = 6.283185307179586 / N
phi, psi = [1.0] * N, [1.0] * N
print(_rf_rhs(phi, psi, h, 2)[0][:3])
```

```
[-1.0, -1.0, -1.0]
```

**the neck pinches: a bulb of radius 1.1, a neck of radius 0.2, 64 points**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.pc_ricci_flow('neck', 64, 0.03, 20, stop_phi_min=0.1)
>>> print(round(r['t_final'], 5), r['steps'])
>>> print([round(v, 4) for v in r['phi_min'][::6]])
>>> print([round(v, 1) for v in r['R_max'][::6]])
>>> print('%.1e' % r['volume_identity_max_relative_error'])
0.01712 18
[0.2, 0.1718, 0.1381, 0.093]
[41.0, 55.9, 87.5, 196.6]
1.9e-05
```

The metric g = ψ² dx² + φ² g(S²) on a circle gives φ_t = φ_ss + (n − 1)(φ_s² − 1)/φ and ψ_t = nψ φ_ss/φ with ds = ψ dx and n = 2; the scalar curvature is R = −2n φ_ss/φ + n(n − 1)(1 − φ_s²)/φ². A cylinder φ = r₀ satisfies φ² = r₀² − 2t exactly, and the solver reproduces it to 2e-14 (test). In the neck the late rate dφ²/dt is about −1.83 on 64 points (the last frame of the transcript's run reaches φ = 0.1) and −1.88 on 128 points at φ = 0.029 (the gallery bake), moving towards the cylinder value −2 as the neck thins; the maximal curvature rises from 41 to 2,064 as φ_min falls from 0.2 to 0.029 at t = 0.0213, and Hamilton's identity holds to 8e-5 (the volume change and the curvature integral are computed independently). The poles of the 3-sphere need a different discretisation: a first version with ghost cells at the poles was unstable there (ψ grew to 1.7 within 20 steps), which is why the neck is computed on S² × S¹, a manifold that is not simply connected.

## 4. What was retracted (ACA-018)

The earlier engine stated that simple connectivity means "no nontrivial distinction", that the Ricci flow is the Σ_RB coupling flow with G_p(σ) = p⁻σ → 0, and that the problem's solution "validates the framework" because the framework "predicted the structure before Perelman's proof". The function tabulated p⁻σ for four primes; no manifold, metric, curvature, group or flow appears, the Ricci flow has no relation to the prime couplings, and "VALIDATED by Perelman's proof" turns a theorem about 3-manifolds into a confirmation of an unrelated construction. The function is kept as `poincare_conjecture_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the Poincaré functions](poincare_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Poincaré part and arrows are calls found in the code.

## 6. What is not built

Ricci flow with surgery on a general 3-manifold (the Perelman proof: entropy functionals, non-collapsing, canonical neighbourhoods, finite extinction); the discretisation at the poles of S³; geometrisation; fundamental groups of arbitrary triangulated 3-manifolds.

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-018).
