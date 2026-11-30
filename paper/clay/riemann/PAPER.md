# The Riemann Hypothesis in ValaQuenta: what the code computes and where it stops

**Draft 1 (2026-11-29).** One of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (the `rh_*` functions and `riemann_hypothesis`); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); gallery: `gallery/clay_millennium/` (the Riemann box); code flow chart: `riemann_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository and from the author's `RiemannHypothesisProof` paper and code. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS` (this project's construction), `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.

## Abstract

The engine holds the Riemann Hypothesis as a record with a label on each step of the argument and seven computed blocks taken from the author's `RiemannHypothesisProof`: π as the factor that centres the functional equation, the Hardy phase at the zeros, the Gram points, the flow of ξ′/ξ, the zero circles of the Heartbeat, the Cayley chart that puts the critical line on a circle, and an executable ledger of 14 identities. The step that would give the hypothesis, a self-adjoint operator whose spectrum is the zeros, is `OPEN` and nothing in the engine supplies it. The engine's earlier "two independent proofs" are retracted and kept (ACA-012). Five pictures in the gallery are computed from the same functions.

## 1. The problem

The Riemann zeta function ζ(s) = Σ n^(−s) (Re s > 1) continues analytically to the plane except s = 1; its non-trivial zeros lie in the strip 0 < Re s < 1; the hypothesis is that all have Re s = ½ (Clay Mathematics Institute, Millennium Prize Problem). The completed function ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) satisfies ξ(s) = ξ(1−s) (`ESTABLISHED`, Riemann 1859).

## 2. The record

**the steps of the argument and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.RH_STEPS:
    print(k, '|', label)
1 | ESTABLISHED (Riemann 1859); the role of pi :CALCULATED (rh_pi_factor_symmetry)
2 | exact change of variable :CALCULATED
3 | DEFINITIONAL: L is symmetric by construction (the AM-GM equality case)
4 | OPEN
4prime | OPEN
5 | follows from 1-4; not established because 4 is not
```

Step 3 is definitional: the amplitude Lagrangian L = e^(−σE) + e^(−(1−σ)E) is symmetric by construction, so its minimum at σ = ½ is the AM–GM equality case. Step 4, a self-adjoint operator whose spectrum is the imaginary parts of the zeros with a boundary condition that selects them (the Berry–Keating / Hilbert–Pólya step), is `OPEN`; so is its geometric form, the identification of ζ with the l = 1, m = 0 harmonic under J_N. The pathways of the RHP plan that are not built are listed in `RH_NOT_BUILT`.

## 3. What the code computes

### 3.1 π centres the functional equation `ESTABLISHED:CALCULATED`

**Ξ(s) = π^(−s/2)Γ(s/2)ζ(s) against Γ(s/2)ζ(s), at 30 digits**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.rh_pi_factor_symmetry()
>>> for x in r['rows']:
    print(x['s'], '%.2e' % x['with_pi'], '%.2e' % x['without_pi'])
>>> print(r['pi_centres_the_symmetry'])
(0.3, 7.1) 2.50e-33 1.24e-02
(0.8, 2.5) 3.08e-32 3.50e-01
(0.25, 14.0) 3.10e-36 1.15e-05
(0.62, 0.4) 0.00e+00 1.54e+00
True
```

With the factor the symmetry holds to 1e-32; without it the residual is 1e-5 to 1.5. The coordinate θ = πσ then maps the strip to the polar range of a sphere with the critical line on the equator; that map is an exact change of variable and holds for any function symmetric about ½.

### 3.2 The Hardy phase and the Gram points `ESTABLISHED:CALCULATED`

**the phase offset at the zeros, and the first failures of Gram's law**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> z = CM.rh_zero_phase(30)
>>> print(round(z['rows'][0]['offset'], 6), round(z['mean_offset'], 4), round(z['sd_offset'], 3), round(z['spacing_over_rvm_mean'], 4))
>>> g = CM.rh_gram_points(300.0)
>>> print(g['n_points'], [(f['n'], round(f['g'], 4)) for f in g['failures']])
-0.550253 -0.501 0.18 0.981
137 [(126, 282.4547), (134, 295.5839)]
```

θ(γₙ)/π − (n − 1) fluctuates about −½ (the midpoint convention of S(T) at a jump), not about 0; the earlier statement "θ(tₙ) ≈ nπ" is not what this gives. The number of Gram points up to t = 300 equals ⌊θ(300)/π⌋ + 1 = 137 (an independent count) and Gram's law fails first at n = 126, t = 282.4547.

### 3.3 The zero circles and the Cayley chart `ESTABLISHED:CALCULATED`

**Listing 1 — the critical line as the unit circle, and the zeros it needs** (`engines/riemann_and_primes/clay_millennium/maths.py: _zeros, rh_cayley_equator`; extracted, 16 lines, executed cold)

```python
import math

_ZERO_CACHE = []

def _zeros(n):
    import mpmath as mp
    mp.mp.dps = 20
    while len(_ZERO_CACHE) < n:
        _ZERO_CACHE.append(float(mp.zetazero(len(_ZERO_CACHE) + 1).imag))
    return _ZERO_CACHE[:n]

def rh_cayley_equator(n_zeros=50):
    g = _zeros(n_zeros)
    w = lambda s: (s - 1) / s
    r = max((abs(abs(w(complex(0.5, x))) - 1.0) for x in g))
    return {'max_abs_w_minus_1_on_zeros': r, 'abs_w_sigma_0p4': abs(w(complex(0.4, g[0]))), 'abs_w_sigma_0p6': abs(w(complex(0.6, g[0]))), 'label': 'ESTABLISHED (Cayley map); a coordinate identity :CALCULATED'}

r = rh_cayley_equator(10)
print('%.1e' % r['max_abs_w_minus_1_on_zeros'], round(r['abs_w_sigma_0p4'], 6), round(r['abs_w_sigma_0p6'], 6))
```

```
2.2e-16 1.0005 0.9995
```

With w = (s − 1)/s the critical line is |w| = 1; the identity holds at the zeros to 1e-16 and fails at σ = 0.4 and 0.6, as it must. It is a coordinate identity, not a property of the zeros. The sum of 1/ρ over the zeros agrees with the Hadamard constant 1 + γ_E/2 − ½ ln 4π = 0.0230957 to 2e-5 (60 zeros plus the density tail), the first zero holding 21.6%.

### 3.4 The flow of ξ′/ξ and the ledger `OURS:CALCULATED`

**parity and sign of the flow on a 600-point grid, and the RHP ledger**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> f = CM.rh_flow_sign()
>>> print(f['grid_points'], f['violations'], '%.1e' % f['parity_residual'], round(f['min_u_over_sigma_minus_half'], 4))
>>> l = CM.rh_ledger()
>>> print(l['status'], l['passed'], 'of', l['total'])
600 0 1.8e-14 0.0463
ran 14 of 14
```

L = ξ′/ξ has L(1 − s̄) = −conj L(s), so u = Re L is odd and v = Im(−L) even under σ → 1 − σ (residual 2e-14), and u (σ − ½) > 0 at every one of the 600 grid points (minimum 0.046). The sign condition is equivalent to the hypothesis; on a finite grid it is a picture of that equivalence. The ledger of `RiemannHypothesisProof/rhp/ledger.py` runs from the engine when that repository is present and reports 14 of 14.

## 4. What was retracted (ACA-012)

The earlier engine returned status "OPEN — two independent proofs". Proof I (Stone's theorem) took the γₙ from tables of zeros already written ½ + iγₙ, and its operator-identity check compared |ζ(½ + iγ)| with |ζ(½ − iγ)|, which are equal for every Dirichlet series with real coefficients; `gamma_all_real` tests the float type and is true for [1.0, 2.0, 3.0]. Proof II (a Frey curve is impossible) has no computation. The "Noether balance forces σ = ½" is p^(1−2σ) = 1 at σ = ½ for any base, by the symmetrisation. The functions are kept with a `retracted` key, the old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

**the check of Proof I holds for a series that is not zeta**

```
>>> import cmath, math
>>> coef = [(-1) ** n * math.cos(n) for n in range(1, 40)]
>>> f = lambda s: sum(c * cmath.exp(-s * math.log(n)) for n, c in enumerate(coef, start=1))
>>> for t in (3.0, 14.1347, 21.022):
    print(t, '%.1e' % abs(abs(f(complex(0.5, t))) - abs(f(complex(0.5, -t)))))
3.0 0.0e+00
14.1347 0.0e+00
21.022 0.0e+00
```

## 5. Pictures

`gallery/clay_millennium/` (the Riemann box states the problem, then five pages; raw Canvas 2D, no libraries; every page recomputes its numbers in the browser and compares 20 values with the Python engine on load): the zeta spiral drawn as a chain of epicycles (the approximate functional equation); a rotatable landscape of log |ζ(σ + it)| in which the zeros are pits on σ = ½; the prime staircase rebuilt zero by zero by the explicit formula; the Hardy trace Z(t) with its zeros and Gram points and the zero count N(T); and the spacings of the zeros against the GUE surmise (mean 0.9953, variance 0.134 for the first 299 spacings; GUE surmise 0.178, Poisson 1).

## 6. Code flow

![code flow chart of the Riemann functions](riemann_flow.svg)

The chart is derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Riemann part, arrows are calls found in the code, the right-hand lane is the other engine they call.

## 7. What is open

Step 4 (the operator); the geometric form 4′; the pathways P1–P5 of the RHP plan (linear-recurrence rank, the second coordinate, the de Bruijn–Newman flow, violation detectors, the standing-wave module), the Zipper, the limaçon fit and the orthogonality test, none of which is built; and the exact UNS form of ζ(s).

## Appendix A — ContextPlease

ContextPlease is the author's archive of working context for the assistant. This paper used: `~/.clauderc_canonical_maths`; the RHP paper `RiemannHypothesisProof/paper/PAPER.md` (sections 3, 6, 7, 9, 11, 13) and primer `PRIMER_2026-11-12_ENGINE_PAUSE_ALL_FINDINGS.md`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-012).
