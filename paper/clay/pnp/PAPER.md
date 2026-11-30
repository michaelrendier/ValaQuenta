# P versus NP in ValaQuenta: finding and checking, computed on random 3-SAT

**Draft 1 (2026-11-29).** Fourth of seven papers on the engine `clay_millennium`, one per Clay problem. Code: [`engines/riemann_and_primes/clay_millennium/maths.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/engines/riemann_and_primes/clay_millennium/maths.py) (`p_vs_np` and the `sat_*` functions); tests: [`tests/test_clay_millennium.py`](https://github.com/michaelrendier/ValaQuenta/blob/main/tests/test_clay_millennium.py); code flow chart: `pnp_flow.svg` beside this file.

> **Assistant note.** This paper was written by a transformer model, Claude Sonnet 5.5 (`claude-sonnet-5-5`, Anthropic), working in Claude Code with the `cs-paper-code-conventions` skill, from the code and the measurements in this repository. The author does not tell the assistant the result he hopes for. Labels: `ESTABLISHED` (literature), `OURS`, `THEORETICAL`, `OPEN`, and the suffix `:CALCULATED` for a result this code reproduces. Every number below is a fresh run (the generator is seeded); `make_clay_papers.py --check` fails if it drifts.

## Abstract

The engine's P versus NP record gives the Clay statement, a label on each of six steps, and complexity computations on random 3-SAT: a seeded generator that the gallery reproduces in JavaScript, a deterministic DPLL solver whose search tree is recorded, the cost of verifying a certificate (at most 3m literal evaluations, counted), model counts by two independent routes, the fraction of satisfiable formulas and the solver's effort across clause densities, and WalkSAT on the energy landscape of an instance. Whether P equals NP is `OPEN` and nothing here decides it. The earlier definition of P and NP by a Red and a Blue channel, with the conclusion P ≠ NP, is retracted and kept (ACA-015).

## 1. The problem

A decision problem is in P if an algorithm solves it in time polynomial in the input size, and in NP if a proposed solution can be checked in polynomial time. Is P = NP? (Cook, Clay Mathematics Institute, Millennium Prize Problem.) SAT, deciding whether a Boolean formula in conjunctive normal form has a satisfying assignment, is NP-complete (Cook 1971, Levin 1973), so P = NP if and only if SAT can be solved in polynomial time.

## 2. The record

**the steps and their labels**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for k, claim, label in CM.PNP_STEPS:
    print(k, '|', label)
1 | ESTABLISHED (definitions)
2 | ESTABLISHED (cited, not recomputed)
3 | ESTABLISHED; counted :CALCULATED (sat_verify)
4 | ESTABLISHED (Mitchell, Selman, Levesque 1992); measured :CALCULATED (sat_phase_transition)
5 | OPEN
6 | ESTABLISHED (cited, not recomputed)
```

Cook–Levin, Karp's reductions and the three barriers (relativization, natural proofs, algebrization) are theorems of the literature that the engine cites in `PNP_KNOWN` and does not recompute. Step 5 is `OPEN`.

## 3. What the code computes

### 3.1 The instances `ESTABLISHED:CALCULATED`

**Listing 1 — the seeded generator and a random 3-SAT instance** (`engines/riemann_and_primes/clay_millennium/maths.py: _mulberry32, sat_random_3sat`; extracted, 25 lines, executed cold)

```python
from typing import List

def _mulberry32(seed):
    state = [seed & 4294967295]
    M32 = 4294967295

    def rng() -> float:
        state[0] = state[0] + 1831565813 & M32
        t = state[0]
        t = ((t ^ t >> 15) & M32) * (t | 1) & M32
        t = (t ^ t + (((t ^ t >> 7) & M32) * (t | 61) & M32) & M32) & M32
        return ((t ^ t >> 14) & M32) / 4294967296.0
    return rng

def sat_random_3sat(n, m, seed):
    rng = _mulberry32(seed)
    out = []
    for _ in range(m):
        vs: List[int] = []
        while len(vs) < 3:
            v = int(rng() * n) + 1
            if v not in vs:
                vs.append(v)
        out.append(tuple((-v if rng() < 0.5 else v for v in vs)))
    return out

cl = sat_random_3sat(6, 4, 1)
print(cl)
print(sat_random_3sat(6, 4, 1) == cl)
```

```
[(4, -1, 6), (-5, -3, -6), (-3, -2, -1), (-5, 2, 1)]
True
```

The generator is mulberry32; the gallery ports it to JavaScript, and the JavaScript reproduces the first outputs, the instances, the solver's node counts and the walks of the Python engine on load.

### 3.2 Finding and checking `ESTABLISHED:CALCULATED`

**a 20-variable instance: the search tree and the check**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> cl = CM.sat_random_3sat(20, 80, 3)
>>> d = CM.sat_dpll(cl, 20)
>>> print(d['satisfiable'], d['nodes'], d['literal_evaluations'])
>>> v = CM.sat_verify(cl, d['assignment']) if d['satisfiable'] else None
>>> print(v)
True 11 4406
{'satisfies': True, 'unsatisfied': 0, 'literal_evaluations': 130, 'bound_3m': 240}
```

The solver is deterministic DPLL: unit propagation, then a branch on the smallest unassigned variable of the first unsatisfied clause, False before True; a node is one call of the recursion. The solver's work is counted in the same unit as checking: every literal examined during unit propagation and while looking for the next unsatisfied clause is one literal evaluation, so the two costs can be compared. Checking an assignment is one pass over the clauses and costs at most 3m literal evaluations. Two independent routes to the number of satisfying assignments, enumeration of all 2ⁿ and a counting DPLL, agree:

**model counts by two routes, eight seeds**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> for seed in range(1, 9):
    c = CM.sat_random_3sat(8, 34, seed)
    r = CM.sat_count_models(c, 8)
    print(seed, r['enumerated'], r['counted'], r['agree'], CM.sat_dpll(c, 8)['satisfiable'])
1 3 3 True True
2 2 2 True True
3 0 0 True False
4 5 5 True True
5 12 12 True True
6 11 11 True True
7 0 0 True False
8 2 2 True True
```

### 3.3 The threshold and the effort `ESTABLISHED:CALCULATED`

**n = 20, 30 instances per density**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> r = CM.sat_phase_transition(20, (2.0, 3.0, 4.26, 5.0, 6.0), trials=30)
>>> for row in r['rows']:
    print(row['alpha'], round(row['p_sat'], 2), row['median_nodes'])
2.0 1.0 10
3.0 1.0 10
4.26 0.73 27
5.0 0.27 25
6.0 0.0 25
```

Random 3-SAT formulas with few clauses per variable are almost always satisfiable, with many almost never, and a simple search is easy at both ends and hardest in between (Mitchell, Selman, Levesque 1992). The fraction of satisfiable instances falls through one half at a density of about 4.6 at n = 20 in the run above; in the gallery bake (100 instances per density) the crossing is 4.64, 4.54 and 4.40 for n = 20, 30 and 40, shrinking with n toward the limiting value. The literature value of the limiting threshold (about 4.27) is known to this paper only through search summaries and is not used by any computation. In the gallery runs (n = 20, 30, 40, 100 instances per density) the satisfiable fraction at density 2 is at least 0.95 and at density 7 at most 0.25, the median effort peaks between 3.5 and 5.5, and on the scaling sweep (n = 10 to 100, density 4.26, 40 instances each) the median work of the search, counted in literal evaluations, exceeds the work of checking at every size and grows faster with n (the gallery's scaling page tabulates it); that trend over a small range does not establish an exponential law and it is one solver without clause learning on one random ensemble.

### 3.4 The landscape `ESTABLISHED:CALCULATED`

**the energy landscape of a 10-variable formula, and a local search**

```
>>> from ValaQuenta.engines.riemann_and_primes.clay_millennium import maths as CM
>>> cl = CM.sat_random_3sat(10, 42, 5)
>>> L = CM.sat_landscape(cl, 10)
>>> print(len(L['heights']), L['minimum'], L['global_minima'], L['local_minima'])
>>> w = CM.sat_walksat(cl, 10, seed=3, max_flips=400)
>>> print(w['solved'], w['flips'], w['unsatisfied'][0], w['unsatisfied'][-1])
1024 0 2 44
True 53 7 0
```

The number of unsatisfied clauses at each of the 2ⁿ assignments is an energy on the hypercube whose global minima are the certificates; the landscape has many local minima from which no single flip lowers the count. WalkSAT, a local search that flips a variable of a random unsatisfied clause, walks over it.

## 4. What was retracted (ACA-015)

The earlier engine defined P as the problems the analytic trajectory x(t) = x₀eᵗ solves "in O(1) per step" and NP as those that need the numerically integrated elliptic orbit ("no closed form"), argued that "1 = 1 is adjoint to 1! = 1" and that the factorial is exponential, and ended its derivation "Adjointness preserves truth, not cost. P ≠ NP." while the status said OPEN; it also credited the algebrization barrier to Aaronson alone (it is Aaronson and Wigderson, 2009). Neither definition defines P or NP, which are classes of decision problems by running time; one arithmetic operation is not bit complexity; the absence of a closed form is not a lower bound; and the record contradicted itself. The function is kept as `p_vs_np_before_2026_11_29` with a `retracted` key, its old confidence and a banner; the original wording is in `ContextPlease/INFRACTIONS.md`.

## 5. Code flow

![code flow chart of the P versus NP functions](pnp_flow.svg)

Derived from the source by `ast` (`tools/clay_flowchart.py`): rectangles are the public functions of the P versus NP part and arrows are calls found in the code.

## 6. What is open

Whether P = NP (step 5). Not built: a lower bound for an NP-complete problem, a polynomial-time algorithm for one, a clause-learning (CDCL) solver, and the algorithms of the satisfiability-threshold proofs (survey propagation).

## Appendix A — ContextPlease

This paper used: `~/.clauderc_canonical_maths`; `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` (ACA-015).
