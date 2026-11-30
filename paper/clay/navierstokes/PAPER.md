# Navier–Stokes in ValaQuenta: fluid computations, and where regularity stays open

**Draft 1 (2026-11-29).** Third of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`navier_stokes_existence` and the `ns_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `navierstokes_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run; `make_clay_papers.py --check` fails if it drifts.

## Abstract

The engine's Navier–Stokes record gives the Clay statement, a label on each of six steps, and fluid computations with checks that do not share their answer: the 2D Taylor–Green vortex as an exact solution, viscous Burgers by the exact Cole–Hopf (Bessel-series) solution against a spectral solver, a 3D pseudo-spectral Taylor–Green simulation with the energy identity dE/dt = −2νZ and a vanishing nonlinear energy transfer, a 2D decaying-turbulence run whose enstrophy never grows, and the scaling table (the energy is supercritical, L³ is critical). Three-dimensional global regularity or finite-time blow-up is `OPEN` and nothing here decides it. The earlier derivation of blow-up from "Yang–Mills minus i" is retracted and kept (ACA-014).

## 1. The problem

For smooth, divergence-free initial data on R³ with suitable decay, does u_t + (u·∇)u + ∇p = νΔu, ∇·u = 0 have a smooth solution for all time, or can a singularity form in finite time? (Fefferman, Clay Mathematics Institute, Millennium Prize Problem.)

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.NS_STEPS:
    print(k, '|', label)
1 | ESTABLISHED; scaling :CALCULATED (ns_scaling)
2 | ESTABLISHED (Leray 1934; cited, not recomputed)
3 | ESTABLISHED (Caffarelli, Kohn, Nirenberg 1982; cited)
4 | ESTABLISHED; the 2D runs, the Taylor-Green solution and Burgers :CALCULATED
5 | OPEN
6 | ESTABLISHED (Tao 2016; cited, not recomputed)
```

Leray's weak solutions, the Caffarelli–Kohn–Nirenberg partial regularity and Tao's averaged blow-up are theorems of the literature that the engine cites and does not recompute. Step 5 is `OPEN`.

## 3. What the code computes

### 3.1 An exact solution `ESTABLISHED:CALCULATED`

**the 2D Taylor–Green vortex (ν = 0.1)**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ns_taylor_green_2d(0.1, 0.7)
>>> print('%.1e %.1e' % (r['residual'], r['divergence']), round(r['energy_decay_rate_measured'], 9), r['energy_decay_rate_exact'])
5.2e-09 1.5e-12 0.4 0.4
```

u = (cos x sin y, −sin x cos y) e^(−2νt) with p = −¼(cos 2x + cos 2y) e^(−4νt) solves the 2D equations; the residual of u_t + (u·∇)u + ∇p − νΔu, from central differences of the closed form, is 5e-9, and the kinetic energy decays at the rate 4ν.

### 3.2 Burgers: the picture of a shock, and viscosity `ESTABLISHED:CALCULATED`

**Listing 1 — the exact viscous Burgers solution from u(x, 0) = −sin x (the Hopf–Cole integral)** (`engines/riemann_and_primes/clay_millennium/maths.py: ns_burgers_exact`; extracted, 15 lines, executed cold)

```python
import numpy as np

def ns_burgers_exact(x, t, nu, ny=8000):
    import numpy as np
    x = np.atleast_1d(np.asarray(x, dtype=float))
    if t <= 1e-12:
        return -np.sin(x)
    y = np.linspace(-12.0, 12.0, ny)
    out = np.empty_like(x)
    for k, xv in enumerate(x):
        yy = xv + y
        G = np.cos(yy) - 1.0 + y ** 2 / (2.0 * t)
        w = np.exp(-(G - G.min()) / (2.0 * nu))
        out[k] = float((-y / t * w).sum() / w.sum())
    return out

x = np.array([0.5, 1.0, 2.0])
print(np.round(ns_burgers_exact(x, 0.0, 0.05), 6), np.round(-np.sin(x), 6))
print(np.round(ns_burgers_exact(np.array([0.0, 3.0]), 1.5, 0.02), 5))
```

```
[-0.479426 -0.841471 -0.909297] [-0.479426 -0.841471 -0.909297]
[-0.      -0.05635]
```

**the spectral solver against the exact solution, and the largest slope for three viscosities**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> b = CM.ns_burgers(0.05, N=256, T=1.5, dt=5e-4)
>>> print('%.1e' % b['max_error_vs_exact'], b['inviscid_shock_time'])
>>> for nu in (0.1, 0.05, 0.02):
    s = CM.ns_burgers_slope(nu, tmax=3.0, nt=60)
    print(nu, round(s['max_slope'], 3), round(s['time_of_max_slope'], 2))
2.2e-07 1.0
0.1 3.723 1.6
0.05 8.327 1.7
0.02 23.285 1.65
```

The exact solution is the Hopf–Cole integral u = ∫ (x − y)/t e^(−G/2ν) dy / ∫ e^(−G/2ν) dy with G = ∫₀^y u₀ + (x − y)²/(2t), computed with the exponent's minimum subtracted so nothing cancels. A second exact route, a Bessel series from the Cole–Hopf transform, agrees with it to 1e-10 at ν = 0.1 and 4e-9 at ν = 0.05 but loses about 2a/ln 10 digits near the shock (a = 1/(2ν)) and is useless at ν = 0.02; it is kept as `ns_burgers_series`. With u₀ = −sin x the inviscid solution forms a shock at t* = 1/max(−u₀′) = 1. The viscous solution is smooth for every ν > 0: its largest slope is finite, peaks after t*, and grows as the viscosity falls. This is the picture of what a finite-time singularity is and how viscosity bounds one in a model with no vortex stretching and no pressure.

### 3.3 Three dimensions: the Taylor–Green vortex `ESTABLISHED:CALCULATED`

**a 16³ run: the energy identity, the nonlinear transfer and the divergence**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ns_tg3d(0.02, N=16, T=2.0, dt=0.02)
>>> print(r['E'][0], round(r['E'][-1], 5))
>>> print('%.1e %.1e %.1e' % (r['energy_identity_residual'], r['nonlinear_energy_transfer'], r['divergence']))
>>> print(round(max(r['max_vorticity']), 3))
0.125 0.09557
3.1e-04 3.0e-18 4.6e-17
2.0
```

The simulation is dealiased (2/3 rule) pseudo-spectral with RK4, in the rotational form u × ω projected onto divergence-free fields. The energy changes only through the viscosity: dE/dt = −2νZ with Z the enstrophy ½⟨|ω|²⟩ (checked against the simulated E and Z), and the nonlinear term transfers no net energy (6e-18). In the gallery runs (ν = 0.02, 0.01 on 32³ and 0.005 on 48³, t ≤ 10) the energy identity holds to 2e-4 to 3e-4 and the spectrum at the cut-off is at most 2e-5 of its peak at t = 10, so the runs are resolved; they are not turbulent (no scale separation, no inertial range). The largest vorticity grows as the viscosity falls (2.0, 4.4 and 10.4 for ν = 0.02, 0.01, 0.005) and the question whether it stays bounded as ν → 0 is not addressed by three viscosities.

### 3.4 Scaling `ESTABLISHED:CALCULATED`

**the exponent of the L^p norm under u → λ u(λx, λ²t)**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.ns_scaling()
>>> print(r['L_p_exponents'], r['critical_L_p'], r['energy_exponent'], r['energy_is_supercritical'])
{2: '-1/2', 3: '0', 4: '1/4', 6: '1/2', 12: '3/4'} [3] -1/2 True
```

‖u_λ‖_{L^p} = λ^(1 − 3/p) ‖u‖_{L^p}. The energy (p = 2) has exponent −1/2: it is supercritical, so a bound on the energy says less and less about smaller scales; L³ is critical. A bound on a critical or subcritical norm would give regularity; the controlled quantities are on the other side of the gap.

## 4. What was retracted (ACA-014)

The earlier engine derived blow-up from the statement that Navier–Stokes is the real projection of Yang–Mills minus i, with complex nodes of ψ projecting to real singularities, and gave an eddy "standing-wave period" 2L/c from the speed of sound together with a galaxy/eddy "scale ratio". There is no equation, solution or computation behind the six steps; the sound speed does not enter incompressible flow, and the ratio is that of two arbitrary lengths. The function is kept as `navier_stokes_existence_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the Navier–Stokes functions](navierstokes_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the Navier–Stokes part and arrows are calls found in the code.

## 6. What is open

Three-dimensional global regularity or finite-time blow-up (step 5). Not built: a search for a 3D singularity, a high-resolution Beale–Kato–Majda study, a turbulent inertial-range spectrum, and Tao's averaged equation.

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-014).
