r"""
ValaQuenta.engines.number_theory_and_crypto.nightmare_group.tools
=================================================================
The Nightmare Group -- Module Tools: the registry contract (formulary, run, viewer_data, shell_commands).

The Monster and its 70 siblings: the 71 weight-one structures of the holomorphic vertex operator algebras of central charge 24, the Niemeier and Leech lattices, j and the Monster's degrees,
the supersingular primes, and the Fermat side (the Fermat curves over finite fields, the Fermat cubic, the Niemeier gap and its fill). See maths.py for the account and data.py for the sources.

Version: 0.1 (2026-11-30, Full Engine Protocol)
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation
from .maths import (
    cd_norm_failures,
    e8_cubed_is_j,
    fermat_cubic_ap_check,
    fermat_curve_counts,
    fermat_exceptional_primes,
    fermat_near_misses,
    fermat_sedenion_locality,
    frey_discriminant_check,
    gap_and_fill,
    heegner_j_values,
    j_coefficients,
    j_mod16_theorem_check,
    lattice_entries_against_niemeier,
    leech_and_monster_arithmetic,
    leech_kissing_number,
    mckay_thompson_check,
    monster_order_from_degrees,
    nightmare_group,
    primes_mod16_control,
    pythagorean_and_survival,
    schellekens_census,
    slot_map,
    slot_scan,
    supersingular_primes_by_genus,
    universal_weight_two,
)


class NightmareGroupModule(EquationModule):
    """The Nightmare Group: the Monster and its 70 siblings, the 71 holomorphic c = 24 vertex operator algebras, and the Fermat side."""

    @property
    def name(self):
        return "nightmare_group"

    @property
    def display_name(self):
        return "The Nightmare Group: the Monster and its 70 siblings (Fermat's Monster)"

    @property
    def version(self):
        return "0.1"

    @property
    def description(self):
        return (
            "The 71 weight-one structures of the holomorphic vertex operator algebras of central charge 24 (Schellekens): the moonshine module V-natural (automorphism group the Monster, V_1 = 0) and its "
            "70 siblings. Cited tables (Schellekens 1993, the 194 degrees of the Monster from OEIS A001379) checked by computations that do not use them: dim V_1 = N and the very strange formula for "
            "all 69 non-abelian entries, the 24 lattice entries against the Niemeier root systems, the Leech kissing number 196560 and the universal dim V_2 = 196884 from the theta function, the "
            "Monster order and its 15 primes from the sum of the squared degrees, the supersingular primes from the genus of X_0^+(p), the Thompson decompositions of j, the Heegner values of j, "
            "and the Fermat side: Fermat curves over F_p, the Fermat cubic as the conductor-27 curve, the Niemeier gap and its fill with an exact control, and a slot map r = (N-24)/24 that assigns "
            "every one of the 71 entries a slot modulo 16. The claims that the 71 are a complete map of the generalised Fermat equation and that the Monster's existence is forced stay OPEN."
        )

    @property
    def confidence_floor(self):
        return "OPEN"

    def formulary(self) -> List[Equation]:
        return [
            Equation(
                name='nightmare_group',
                display='The Nightmare Group: the Monster and its 70 siblings, a label on every step and the computed checks',
                latex=r'71=1+70\\ \\text{holomorphic VOAs at }c=24',
                radian_form='Statement, nine labelled steps, and every computed check in one record; step 9 (the Fermat map and a forced Monster) is OPEN.',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: nightmare_group(),
                display_options=['text'],
                process='The Nightmare Group: the Monster and its 70 siblings, a label on every step and the computed checks',
            ),
            Equation(
                name='schellekens_census',
                display='The 71 weight-one structures against two computed identities: dim V_1 = N and h^v/k = (N-24)/24',
                latex=r'\\dim V_1=N,\\ \\ h^\\vee_i/k_i=\\frac{N-24}{24}',
                radian_form='69 of 69 non-abelian entries pass both; 24 lattice entries, 47 non-lattice.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: schellekens_census(),
                display_options=['text'],
                process='The 71 weight-one structures against two computed identities: dim V_1 = N and h^v/k = (N-24)/24',
            ),
            Equation(
                name='lattice_entries_against_niemeier',
                display='The lattice entries of the table against the 23 Niemeier root systems enumerated from their defining condition',
                latex=r'\\text{lattice entries}=\\text{Niemeier root systems}',
                radian_form='All 23 root systems are lattice entries; the 24th lattice entry is the Leech lattice.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: lattice_entries_against_niemeier(),
                display_options=['text'],
                process='The lattice entries of the table against the 23 Niemeier root systems enumerated from their defining condition',
            ),
            Equation(
                name='slot_map',
                display='Slot of every entry modulo m by r = (N-24)/24: lattice, siblings, Leech (r=0), moonshine module (r=-1)',
                latex=r'r=\\frac{N-24}{24}\\ \\bmod 16',
                radian_form='The siblings sit on the Niemeier-gap residues 1, 11, 15; with V-natural at r = -1 = 15 all 16 residues are reached.',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=['modulus'],
                compute=lambda modulus=16: slot_map(modulus),
                display_options=['text'],
                process='Slot of every entry modulo m by r = (N-24)/24: lattice, siblings, Leech (r=0), moonshine module (r=-1)',
            ),
            Equation(
                name='slot_scan',
                display='Look-elsewhere count for the slot map over the moduli 2 to 48',
                latex=r'm=2,\\dots,48',
                radian_form='Complete for every modulus up to 18: 16 is not special.',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: slot_scan(),
                display_options=['text'],
                process='Look-elsewhere count for the slot map over the moduli 2 to 48',
            ),
            Equation(
                name='universal_weight_two',
                display='Character of the 24 lattice entries from theta and eta against J + N: dim V_2 = 196884 for all',
                latex=r'\\chi_V=\\theta_L/\\eta^{24}=J+N',
                radian_form='196884, 21493760, ... equal for every lattice entry; the Leech kissing number 196560 from theta.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: universal_weight_two(),
                display_options=['text'],
                process='Character of the 24 lattice entries from theta and eta against J + N: dim V_2 = 196884 for all',
            ),
            Equation(
                name='e8_cubed_is_j',
                display='The E8^3 lattice VOA has character j(tau) itself; the moonshine module has j - 744',
                latex=r'744=3\\cdot248',
                radian_form='Constant term 744 = 3 dim E8; entries 68 and 69 have N = 744.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: e8_cubed_is_j(),
                display_options=['text'],
                process='The E8^3 lattice VOA has character j(tau) itself; the moonshine module has j - 744',
            ),
            Equation(
                name='leech_kissing_number',
                display='Leech kissing number from E4^3 - 720 Delta',
                latex=r'[q^2]\\,(E_4^3-720\\Delta)=196560',
                radian_form='196560.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: leech_kissing_number(),
                display_options=['text'],
                process='Leech kissing number from E4^3 - 720 Delta',
            ),
            Equation(
                name='monster_order_from_degrees',
                display='Monster order and primes as the sum of the squares of its 194 cited degrees',
                latex=r'|M|=\\sum\\chi(1)^2',
                radian_form='808017424794512875886459904961710757005754368000000000 = 2^46 3^20 5^9 7^6 11^2 13^3 17 19 23 29 31 41 47 59 71.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: monster_order_from_degrees(),
                display_options=['text'],
                process='Monster order and primes as the sum of the squares of its 194 cited degrees',
            ),
            Equation(
                name='supersingular_primes_by_genus',
                display='The 15 supersingular primes as the primes with X_0^+(p) of genus 0 (class numbers and Riemann-Hurwitz)',
                latex=r'g(X_0^+(p))=0',
                radian_form='Equals the Monster primes from the degrees and the typed list of hypergon_constructibility.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: supersingular_primes_by_genus(),
                display_options=['text'],
                process='The 15 supersingular primes as the primes with X_0^+(p) of genus 0 (class numbers and Riemann-Hurwitz)',
            ),
            Equation(
                name='mckay_thompson_check',
                display='First five coefficients of J beyond 1/q against Thompson decompositions into Monster degrees',
                latex=r'196884=1+196883',
                radian_form='All five equal.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: mckay_thompson_check(),
                display_options=['text'],
                process='First five coefficients of J beyond 1/q against Thompson decompositions into Monster degrees',
            ),
            Equation(
                name='leech_and_monster_arithmetic',
                display='196560 and 196883 factorised; the difference 323 = 17 x 19',
                latex=r'196883-196560=323',
                radian_form='Leech number uses only primes with (p-1) | 24; the Monster degree none of them.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: leech_and_monster_arithmetic(),
                display_options=['text'],
                process='196560 and 196883 factorised; the difference 323 = 17 x 19',
            ),
            Equation(
                name='gap_and_fill',
                display='The Niemeier gap, the supersingular primes, overlap and union, and the exact control (15 of the 20 primes up to 71)',
                latex=r'\\{1,11,15\\}\\subset\\{p\\bmod16\\}',
                radian_form='Union is all 16 residues; the primes land in 9 residues (not only on the gap); 69.8 % of random 15-subsets of the primes up to 71 also cover the gap.',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: gap_and_fill(),
                display_options=['text'],
                process='The Niemeier gap, the supersingular primes, overlap and union, and the exact control (15 of the 20 primes up to 71)',
            ),
            Equation(
                name='j_mod16_theorem_check',
                display='j = 1/Delta mod 16 because E4 = 1 mod 16; tau(n) odd iff n is an odd square; c(7) = 15 mod 16',
                latex=r'j\\equiv 1/\\Delta\\pmod{16}',
                radian_form="The earlier engine's theorem holds on the computed coefficients.",
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: j_mod16_theorem_check(),
                display_options=['text'],
                process='j = 1/Delta mod 16 because E4 = 1 mod 16; tau(n) odd iff n is an odd square; c(7) = 15 mod 16',
            ),
            Equation(
                name='heegner_j_values',
                display='The nine Heegner numbers and j(tau_D) integer values from the q-series; e^(pi sqrt 163) = 640320^3 + 744 - 7.5e-13',
                latex=r'j\\!\\left(\\tfrac{1+\\sqrt{-163}}2\\right)=-640320^3',
                radian_form='Integers to 1e-43 or better; all nine are perfect cubes.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: heegner_j_values(),
                display_options=['text'],
                process='The nine Heegner numbers and j(tau_D) integer values from the q-series; e^(pi sqrt 163) = 640320^3 + 744 - 7.5e-13',
            ),
            Equation(
                name='fermat_curve_counts',
                display='Fermat curves over F_p: brute-force count = Jacobi-sum formula; Weil bound ratio below 1',
                latex=r'|N-(p+1)|\\le 2g\\sqrt p',
                radian_form='n = 3, 4, 5, 7: max ratios 0.98, 0.94, 0.74, 0.38.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fermat_curve_counts(),
                display_options=['text'],
                process='Fermat curves over F_p: brute-force count = Jacobi-sum formula; Weil bound ratio below 1',
            ),
            Equation(
                name='fermat_exceptional_primes',
                display='Primes with no solution of x^n + y^n = z^n mod p (xyz != 0), certified complete to the Weil threshold',
                latex=r'p>(g+\\sqrt{g^2+3n-1})^2',
                radian_form='n = 3: 2, 7, 13.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fermat_exceptional_primes(5),
                display_options=['text'],
                process='Primes with no solution of x^n + y^n = z^n mod p (xyz != 0), certified complete to the Weil threshold',
            ),
            Equation(
                name='fermat_cubic_ap_check',
                display='The Fermat cubic as the conductor-27 curve: a_p three ways (brute force, Gauss 4p = L^2 + 27M^2, Weierstrass count)',
                latex=r'4p=L^2+27M^2,\\ a_p=-L',
                radian_form='Agree for all 77 primes below 400 (p != 3); root number +1.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fermat_cubic_ap_check(),
                display_options=['text'],
                process='The Fermat cubic as the conductor-27 curve: a_p three ways (brute force, Gauss 4p = L^2 + 27M^2, Weierstrass count)',
            ),
            Equation(
                name='fermat_near_misses',
                display='The Simpsons near-misses of x^12 + y^12 = z^12 with the exact integer residual',
                latex=r'3987^{12}+4365^{12}-4472^{12}\\ne0',
                radian_form='Agree to 9.56 and 10.72 digits.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fermat_near_misses(),
                display_options=['text'],
                process='The Simpsons near-misses of x^12 + y^12 = z^12 with the exact integer residual',
            ),
            Equation(
                name='frey_discriminant_check',
                display='Discriminant of the Frey curve y^2 = x(x-A)(x+B) is 16 A^2 B^2 (A+B)^2',
                latex=r'\\Delta=16(AB(A+B))^2',
                radian_form='200 random pairs.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: frey_discriminant_check(),
                display_options=['text'],
                process='Discriminant of the Frey curve y^2 = x(x-A)(x+B) is 16 A^2 B^2 (A+B)^2',
            ),
            Equation(
                name='cd_norm_failures',
                display='Cayley-Dickson norm multiplicativity at dimensions 2, 4, 8 and 16',
                latex=r'|ab|=|a||b|',
                radian_form='Holds to 3e-16 through dimension 8; fails for every random pair at 16.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: cd_norm_failures(),
                display_options=['text'],
                process='Cayley-Dickson norm multiplicativity at dimensions 2, 4, 8 and 16',
            ),
            Equation(
                name='pythagorean_and_survival',
                display='Fermat solution counts, the partition primes + composites + {0, 1} = N + 1, and primes as sums of two perfect powers',
                latex=r'\\pi(N)+\\#\\text{comp}+2=N+1',
                radian_form='127 triples (n = 2, c <= 200), none for n = 3, 4; 26 primes up to 200 are sums of two perfect powers.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: pythagorean_and_survival(),
                display_options=['text'],
                process='Fermat solution counts, the partition primes + composites + {0, 1} = N + 1, and primes as sums of two perfect powers',
            ),
            Equation(
                name='primes_mod16_control',
                display='Primes by residue modulo 16 against Dirichlet equidistribution',
                latex=r'\\pi(N;16,a)\\sim\\pi(N)/8',
                radian_form='Largest deviation 0.9 % at 100,000.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: primes_mod16_control(),
                display_options=['text'],
                process='Primes by residue modulo 16 against Dirichlet equidistribution',
            ),
            Equation(
                name='fermat_sedenion_locality',
                display='The Fermat-sedenion factoring locality test re-measured: 1 hit of 97 against a 0.17 % random rate, 10 tests',
                latex=r'a^2-b^2=pq',
                radian_form='Tail 0.15 (times 10 tests: 1.0): no signal.',
                confidence='OPEN:CALCULATED',
                code_verified=True,
                params=[],
                compute=lambda: fermat_sedenion_locality(trials=3000),
                display_options=['text'],
                process='The Fermat-sedenion factoring locality test re-measured: 1 hit of 97 against a 0.17 % random rate, 10 tests',
            ),
            Equation(
                name='j_coefficients',
                display='Coefficients of J = j - 744 from E4^3/Delta, q^-1 upward',
                latex=r'J=q^{-1}+196884q+\\cdots',
                radian_form='[1, 0, 196884, 21493760, 864299970, ...]',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=['n'],
                compute=lambda n=8: j_coefficients(n),
                display_options=['text'],
                process='Coefficients of J = j - 744 from E4^3/Delta, q^-1 upward',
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
            'record': lambda: nightmare_group(),
            'census': lambda: schellekens_census(),
            'slots': lambda m=16: slot_map(m),
            'monster': lambda: monster_order_from_degrees(),
            'supersingular': lambda: supersingular_primes_by_genus(),
            'gap': lambda: gap_and_fill(),
            'j': lambda n=8: j_coefficients(n),
        }
