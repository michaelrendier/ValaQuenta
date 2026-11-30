# Yang–Mills in ValaQuenta: gauge theory computed, and where the mass gap stays open

**Draft 1 (2026-11-29).** Second of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`yang_mills_mass_gap` and the `ym_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `yangmills_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run (Monte Carlo runs are seeded); `make_clay_papers.py --check` fails if it drifts.

## Abstract

The engine's Yang–Mills record gives the Clay statement, a label on each of five steps, and five computations of gauge theory with checks that do not share their answer: the BPST instanton (the field strength computed from the potential equals the closed form, the field is self-dual, the action is 8π²/g² and the topological charge is 1), the one-loop running of the coupling with its invariant scale Λ, the 2D U(1) Wilson loops against the exact Bessel-ratio area law, an SU(2) lattice Monte Carlo checked against the exact 2D plaquette I₂/I₁ and run in 4D, and the leading strong-coupling string tension. Existence of the continuum quantum theory on R⁴ and the mass gap are `OPEN` and nothing here constructs them. The earlier derivation of a gap from G_p(1) = p⁻¹ > 0 is retracted and kept (ACA-013).

## 1. The problem

For any compact simple gauge group G, a non-trivial quantum Yang–Mills theory exists on R⁴ and has a mass gap Δ > 0 (Jaffe and Witten, Clay Mathematics Institute, Millennium Prize Problem). The classical theory has the action S = ¼ ∫ F^a_{μν} F^a_{μν}, F = ∂A − ∂A + [A, A].

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.YM_STEPS:
    print(k, '|', label)
1 | ESTABLISHED; the BPST instanton checked here :CALCULATED (ym_instanton)
2 | ESTABLISHED (Gross-Wilczek, Politzer); one-loop :CALCULATED (ym_running_coupling)
3 | ESTABLISHED; 2D exact and Monte Carlo agree, 4D SU(2) Monte Carlo :CALCULATED (ym_u1_2d, ym_su2_lattice)
4 | OPEN
5 | OPEN; no glueball mass is computed here
```

## 3. What the code computes

### 3.1 The BPST instanton `ESTABLISHED:CALCULATED`

**the instanton of size 1.3: three checks**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ym_instanton(1.3)
>>> print('%.1e %.1e' % (r['field_strength_residual'], r['self_duality_residual']))
>>> print(round(r['action'], 6), round(r['eight_pi_squared'], 6), round(r['charge'], 12))
2.2e-11 0.0e+00
78.956835 78.956835 1.0
```

In regular gauge A^a_μ = 2 η^a_{μν} x_ν/(x² + ρ²). The field strength computed from this potential by central differences (F = ∂A − ∂A + ε A A) equals the closed form −4 η^a_{μν} ρ²/(x² + ρ²)² to 1e-10, the dual F̃ = ½ ε F equals F, and the radial integral of ¼ F² over R⁴ is 8π², the charge 1.

### 3.2 The running coupling `ESTABLISHED:CALCULATED`

**one loop, SU(2) and SU(3)**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for N in (2, 3):
    r = CM.ym_running_coupling(N)
    print(N, round(r['b0'], 6), [round(g, 4) for m, g in r['flow']], '%.0e' % r['lambda_invariance_residual'])
2 0.046439 [1.0, 0.9395, 0.87, 0.8238, 0.7004, 0.539] 2e-20
3 0.069658 [1.0, 0.9119, 0.8168, 0.7571, 0.6092, 0.438] 2e-18
```

The coupling falls with the scale (asymptotic freedom), and the single scale Λ = μ exp(−1/(2 b₀ g²(μ))) does not change along the flow: a dimensionless coupling generates the only mass scale of the pure theory.

### 3.3 Area law, exactly and by Monte Carlo `ESTABLISHED:CALCULATED`

**Listing 1 — the exact 2D plaquette of U(1) and the string tension** (`engines/riemann_and_primes/clay_millennium/maths.py: _bessel_ratio`; extracted, 6 lines, executed cold)

```python
import math
from scipy.special import iv

def _bessel_ratio(beta):
    from scipy.special import iv
    return float(iv(1, beta) / iv(0, beta))

r = _bessel_ratio(1.5)
print(round(r, 7), round(-math.log(r), 7), round(r ** 4, 5))
```

```
0.5961332 0.5172911 0.12629
```

**2D U(1), β = 1.5: exact against Monte Carlo**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> u = CM.ym_u1_2d(1.5, L=8, sweeps=900, therm=200)
>>> for k in ((1, 1), (1, 2), (2, 2), (2, 3)):
    v = u['loops'][k]
    print(k, round(v['exact'], 4), round(v['measured'], 4), round(v['error'], 4))
(1, 1) 0.5961 0.5985 0.0039
(1, 2) 0.3554 0.3612 0.0063
(2, 2) 0.1263 0.1327 0.0065
(2, 3) 0.0449 0.0508 0.0063
```

In two dimensions the plaquettes are independent, so ⟨W(R, T)⟩ = (I₁/I₀)^(RT) exactly: an area law with string tension −ln(I₁/I₀) = 0.5173 at β = 1.5. The Monte Carlo is an independent computation of the same loops. The first version of this Monte Carlo read 0.504 for the plaquette against the exact 0.596: the proposal had been applied to every link while the local action was evaluated, so neighbouring links of the other parity changed in the same plaquette. It was caught only because an exact answer existed, and a specimen test reproduces the bug.

### 3.4 SU(2) on the lattice `ESTABLISHED:CALCULATED`

**the exact 2D check (β = 1) and the 4D run (β = 1.5, 4⁴ sites)**

```
>>> from scipy.special import iv
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r2 = CM.ym_su2_lattice(1.0, L=8, sweeps=400, therm=80, d=2)
>>> print(round(r2['plaquette'][0], 4), round(r2['plaquette'][1], 4), round(iv(2, 1.0) / iv(1, 1.0), 4))
>>> r4 = CM.ym_su2_lattice(1.5, L=4, sweeps=120, therm=30, d=4)
>>> print(round(r4['plaquette'][0], 4), round(CM.ym_strong_coupling(1.5)['plaquette'], 4), {k: round(v[0], 4) for k, v in r4['loops'].items()})
>>> r1 = CM.ym_su2_lattice(1.0, L=4, sweeps=60, therm=20, d=4)
>>> print(round(r1['plaquette'][0], 4), round(r1['plaquette'][1], 4), CM.ym_strong_coupling(1.0)['plaquette'])
0.2383 0.0021 0.2402
0.3589 0.375 {(1, 1): 0.3589, (1, 2): 0.13, (2, 1): 0.1276, (2, 2): 0.0149}
0.2447 0.004 0.25
```

The links are unit quaternions updated by Metropolis in checkerboard blocks. In two dimensions the plaquette ⟨½ Tr U⟩ equals I₂(β)/I₁(β) exactly (from the Bessel recurrence I₁′ = I₂ + I₁/β) and the code agrees; in four dimensions the Wilson loops fall with area, the plaquette lies below the leading strong-coupling term β/4 (higher orders are not included), and at β = 1 it is 0.2447 ± 0.004 against 0.25. The Creutz ratio χ(2,2) estimates the string tension a²σ; at these lattice sizes it is a rough number and no continuum extrapolation is attempted.

## 4. What was retracted (ACA-013)

The earlier engine derived a mass gap from the coupling G_p(1) = p⁻¹ being positive for every prime: a ground state above zero, hence Δ > 0, with "Δ = 0 requires G_p(1) = 0" as the reason a massless vacuum cannot occur, and a line "lattice QCD: mass gap confirmed numerically, ESTABLISHED". The function returned the ten values p⁻¹ and their minimum (1/29); there is no operator, spectrum or eigenvalue, and the lattice line has no number or source in the engine. The function is kept as `yang_mills_mass_gap_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the Yang–Mills functions](yangmills_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Yang–Mills part and arrows are calls found in the code.

## 6. What is open

Existence of the continuum quantum theory on R⁴ (step 4) and the mass gap (step 5). Not built: a glueball mass from correlators of lattice operators, a continuum extrapolation of the string tension, SU(3), a Hamiltonian spectrum.

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-013).
