r"""
ValaQuenta.engines.riemann_and_primes.two_trees.tools
=====================================================
The Two Trees -- Module Tools: the registry contract (formulary, run, viewer_data, shell_commands).

Telperion (the primes) and Laurelin (the factors), the Mingling of {0, 1}, the Dirichlet split of zeta, the sedenion zero-divisor locus and the zeros. Maths in maths.py.

Version: 0.1 (2026-11-30, Full Engine Protocol)
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation
from .maths import (
    addition_equals_subtraction,
    the_angle_and_lindblad,
    two_trees,
    cd_tower,
    conservation_identity,
    dirichlet_split,
    fano_lines_check,
    first_failure_of_norm,
    laurelin_factor_census,
    mingling_crossings,
    partition,
    silver_leaves,
    zero_divisor_locus,
    zero_unfold_residual,
    prime_sieve,
)


class TwoTreesModule(EquationModule):
    """The Two Trees: Telperion (primes) and Laurelin (factors) with the Mingling of 0 and 1."""

    @property
    def name(self):
        return "two_trees"

    @property
    def display_name(self):
        return "The Two Trees: Telperion (the primes) and Laurelin (the factors)"

    @property
    def version(self):
        return "0.1"

    @property
    def description(self):
        return (
            "Telperion (the primes) and Laurelin (the factors) partition the integers with the Mingling {0, 1}. Counted two ways, the three Mingling crossings (n = 9, 11, 13) found by counting, "
            "the Dirichlet split of zeta into the prime-power part T = -zeta'/zeta and the rest L (L is not the composites), the first failure of the Cayley-Dickson norm at dimension 16 and the "
            "zero-divisor counts of the sedenions, the author's Fano lines against the engine's labelling, the unfolding of computed zeros, the share of primes on the Niemeier-gap residues mod 16, "
            "and the composites by number of prime factors. The twist angle and windings are assigned inputs. The map from an integer to a zero-divisor pair is OPEN."
        )

    @property
    def confidence_floor(self):
        return "OPEN"

    def formulary(self) -> List[Equation]:
        return [
            Equation(
                name='two_trees',
                display='The Two Trees: the record, nine labelled steps and every computed check',
                latex='two_trees',
                radian_form='The Two Trees: the record, nine labelled steps and every computed check',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: two_trees(),
                display_options=['text'],
                process='The Two Trees: the record, nine labelled steps and every computed check',
            ),
            Equation(
                name='partition',
                display='Primes, composites and {0,1} counted by the sieve and by trial division',
                latex='partition',
                radian_form='Primes, composites and {0,1} counted by the sieve and by trial division',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['limit'],
                compute=lambda limit=20000: partition(limit),
                display_options=['text'],
                process='Primes, composites and {0,1} counted by the sieve and by trial division',
            ),
            Equation(
                name='conservation_identity',
                display='B(n)+R(n)+M(n)=1 in exact rationals (an identity of the definitions)',
                latex='conservation_identity',
                radian_form='B(n)+R(n)+M(n)=1 in exact rationals (an identity of the definitions)',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['limit'],
                compute=lambda limit=5000: conservation_identity(limit),
                display_options=['text'],
                process='B(n)+R(n)+M(n)=1 in exact rationals (an identity of the definitions)',
            ),
            Equation(
                name='mingling_crossings',
                display='The n where running primes equal running composites, by counting',
                latex='mingling_crossings',
                radian_form='The n where running primes equal running composites, by counting',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['limit'],
                compute=lambda limit=1000000: mingling_crossings(limit),
                display_options=['text'],
                process='The n where running primes equal running composites, by counting',
            ),
            Equation(
                name='cd_tower',
                display='The Cayley-Dickson tower with the assigned twist of each tree',
                latex='cd_tower',
                radian_form='The Cayley-Dickson tower with the assigned twist of each tree',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=lambda: cd_tower(),
                display_options=['text'],
                process='The Cayley-Dickson tower with the assigned twist of each tree',
            ),
            Equation(
                name='first_failure_of_norm',
                display='The first Cayley-Dickson dimension where the norm stops being multiplicative',
                latex='first_failure_of_norm',
                radian_form='The first Cayley-Dickson dimension where the norm stops being multiplicative',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['trials', 'seed'],
                compute=lambda trials=400, seed=11: first_failure_of_norm(trials, seed),
                display_options=['text'],
                process='The first Cayley-Dickson dimension where the norm stops being multiplicative',
            ),
            Equation(
                name='zero_divisor_locus',
                display='Assessors, box-kites, diagonals and zero-product pairs of the sedenions',
                latex='zero_divisor_locus',
                radian_form='Assessors, box-kites, diagonals and zero-product pairs of the sedenions',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: zero_divisor_locus(),
                display_options=['text'],
                process='Assessors, box-kites, diagonals and zero-product pairs of the sedenions',
            ),
            Equation(
                name='fano_lines_check',
                display="The author's seven Fano lines against the Cayley-Dickson labelling",
                latex='fano_lines_check',
                radian_form="The author's seven Fano lines against the Cayley-Dickson labelling",
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fano_lines_check(),
                display_options=['text'],
                process="The author's seven Fano lines against the Cayley-Dickson labelling",
            ),
            Equation(
                name='dirichlet_split',
                display="T + L = zeta - 1 and -zeta' = zeta T, with the supports of T and L",
                latex='dirichlet_split',
                radian_form="T + L = zeta - 1 and -zeta' = zeta T, with the supports of T and L",
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['terms'],
                compute=lambda terms=20000: dirichlet_split(terms=terms),
                display_options=['text'],
                process="T + L = zeta - 1 and -zeta' = zeta T, with the supports of T and L",
            ),
            Equation(
                name='zero_unfold_residual',
                display='The unfolding of the first zeros (computed) against the index',
                latex='zero_unfold_residual',
                radian_form='The unfolding of the first zeros (computed) against the index',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['count'],
                compute=lambda count=30: zero_unfold_residual(count),
                display_options=['text'],
                process='The unfolding of the first zeros (computed) against the index',
            ),
            Equation(
                name='silver_leaves',
                display='Primes by residue mod 16 and the share on the Niemeier-gap residues',
                latex='silver_leaves',
                radian_form='Primes by residue mod 16 and the share on the Niemeier-gap residues',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['limit'],
                compute=lambda limit=200000: silver_leaves(limit),
                display_options=['text'],
                process='Primes by residue mod 16 and the share on the Niemeier-gap residues',
            ),
            Equation(
                name='laurelin_factor_census',
                display='Composites by number of prime factors; semiprimes',
                latex='laurelin_factor_census',
                radian_form='Composites by number of prime factors; semiprimes',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['limit'],
                compute=lambda limit=100000: laurelin_factor_census(limit),
                display_options=['text'],
                process='Composites by number of prime factors; semiprimes',
            ),
            Equation(
                name='the_angle_and_lindblad',
                display='THE ANGLE (pi/8) and the two Lindblad ratios: identities of sqrt(2), computed',
                latex='the_angle_and_lindblad',
                radian_form='tan(pi/8) = sqrt(2) - 1 and kappa/Omega = sqrt(2) give both Lindblad ratios; no information beyond sqrt(2).',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: the_angle_and_lindblad(),
                display_options=['text'],
                process='THE ANGLE (pi/8) and the two Lindblad ratios: identities of sqrt(2), computed',
            ),
            Equation(
                name='addition_equals_subtraction',
                display='Zero-divisor products of the sedenions: the four basis terms cancel in pairs (octonions: none)',
                latex='addition_equals_subtraction',
                radian_form='All 336 ordered zero-product pairs cancel as two pairs of opposite terms; the octonions have none.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: addition_equals_subtraction(),
                display_options=['text'],
                process='Zero-divisor products of the sedenions: the four basis terms cancel in pairs (octonions: none)',
            ),
        ]

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError(f"Equation '{equation_name}' not found in {self.name} module")
        result = eq.compute(**params) if params else eq.compute()
        return {'equation': eq, 'params': params, 'result': result, 'module': self.name}

    def viewer_data(self, equation_name: str, params: Dict[str, Any], display_mode: str) -> Dict[str, Any]:
        return {'text': self._format_text(equation_name, self.run(equation_name, params))}

    def _format_text(self, equation_name: str, result: Dict) -> str:
        eq = result['equation']
        r = result['result']
        if isinstance(r, dict):
            body = '\n'.join(f"      {k:<30} {v}" for k, v in r.items() if not isinstance(v, (list, dict)))
            summary = '\n' + body
        elif isinstance(r, list):
            summary = f"{r[:10]}{' ...' if len(r) > 10 else ''}  (n={len(r)})"
        else:
            summary = r
        return f"{eq.display}\n  [{eq.confidence}]  {summary}"

    def shell_commands(self) -> Dict[str, Any]:
        return {
            'record': lambda: two_trees(),
            'crossings': lambda n=100000: mingling_crossings(n),
            'zeta': lambda: dirichlet_split(),
            'silver': lambda n=50000: silver_leaves(n),
            'primes': lambda n=100: prime_sieve(n),
        }
