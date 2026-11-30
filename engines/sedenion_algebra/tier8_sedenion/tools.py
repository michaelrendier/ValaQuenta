"""
ValaQuenta.engines.sedenion_algebra.tier8_sedenion.tools
Version: 0.2
"""
from typing import Dict, List, Any
from ....engine.registry import EquationModule, Equation, CONFIDENCE
from .maths import (
    sedenion_self_organisation, gnarl_validation, omega_zs_6_family,
    hermite_timing_wheel, orbit_trap_address, leech_divergence_inversion,
    causality_lattice_packing, full_sedenion, gnarl_exact, claim_census,
)


class Tier8SedenionModule(EquationModule):
    r"""
    Tier 8 — D-CS: Sedenion Self-Organisation Paper

    D-CS first paper: sedenion engine as zero-free-parameter prime-hash
    architecture. 5 engines: self-organisation (16 ops → d\*/σ½/D\*=1), gnarl
    validation, A_PI 6-family, Hermite timing wheel, orbit trap Hyperwebster
    address.

    Registry module for ``tier8_sedenion``: :meth:`formulary` lists the equations, :meth:`run` executes one, and :meth:`viewer_data` formats a result for a viewer. The mathematics lives in :mod:`ValaQuenta.engines.sedenion_algebra.tier8_sedenion.maths`.
    """
    @property
    def name(self): return 'tier8_sedenion'
    @property
    def display_name(self): return 'Tier 8 — D-CS: Sedenion Self-Organisation Paper'
    @property
    def version(self): return '0.2'
    @property
    def description(self):
        return (
            'D-CS first paper: sedenion engine as zero-free-parameter prime-hash architecture. '
            '5 engines: self-organisation (16 ops → d*/σ½/D*=1), gnarl validation, '
            'A_PI 6-family, Hermite timing wheel, orbit trap Hyperwebster address.'
        )
    @property
    def confidence_floor(self): return 'THEORETICAL'

    def formulary(self) -> List[Equation]:
        return [
            Equation('full_sedenion',
                     'Tier 8 — all 5 D-CS engines',
                     r'd^*/\bar\sigma\cdot D^*=1,\;\langle g\rangle=\Omega_{\zeta\Sigma},\;\text{orbit trap}',
                     'Complete Tier 8: sedenion self-organisation paper.',
                     'THEORETICAL', True, [], full_sedenion, [],
                     process='Run all 7 Tier 8 D-CS engines.'),
            Equation('sedenion_self_organisation',
                     '16 operator names → d*/σ½/D*=1 via prime hash. Zero free parameters.',
                     r'd^*/\bar\sigma\cdot D^*=1,\;\bar\sigma=(1/16)\sum\sigma_{\rm hash}({\rm name}_k)',
                     'The operators named themselves correctly. The universe named its own algebra.',
                     'ESTABLISHED+THEORETICAL', True, [], sedenion_self_organisation, [],
                     process='16 operator names → d*/σ½/D*=1 via prime hash. Zero free parameters.'),
            Equation('gnarl_validation',
                     'Gnarl = sedenion zero-divisor boundary. Mean g = A_PI.',
                     r'g(a)=\max_{|b|=1}|ab|,\;\langle g\rangle=\Omega_{\zeta\Sigma},\;\dim_H=14+d^*',
                     'Fractal boundary between octonion (g=1) and upper sedenion (g<1).',
                     'ESTABLISHED+THEORETICAL', True, [], gnarl_validation, [],
                     process='Gnarl = sedenion zero-divisor boundary. Mean g = A_PI.'),
            Equation('omega_zs_6_family',
                     'A_PI = W(1) appears in 6 independent domains simultaneously.',
                     r'\Omega_{\zeta\Sigma}=W(1)=e^{-\Omega_{\zeta\Sigma}},\;\Omega_{\zeta\Sigma}^2\approx\Omega_M',
                     '6 domains: math, primes, cosmology, Yang-Mills, sedenion, information.',
                     'ESTABLISHED+THEORETICAL', True, [], omega_zs_6_family, [],
                     process='A_PI = W(1) appears in 6 independent domains simultaneously.'),
            Equation('hermite_timing_wheel',
                     'H_n has n zeros = n BAO timing marks. Riemann zeros = BK levels.',
                     r'H_n\text{ zeros}=n\text{ BAO modes},\;x_0(n)=\gamma_n/2\pi',
                     'CMB peaks = Hermite levels. Fourier analysis falls from the timing wheel.',
                     'ESTABLISHED+THEORETICAL', True, [], hermite_timing_wheel, [],
                     process='H_n has n zeros = n BAO timing marks. Riemann zeros = BK levels.'),
            Equation('orbit_trap_address',
                     'Mandelbrot orbit trap = Hyperwebster sedenion address. c=-3/4 ↔ σ=½.',
                     r'z\to z^2+c,\;c=-3/4\leftrightarrow\sigma=1/2,\;\mathrm{HD}=1+d^*',
                     'Interior M = octonion. Boundary = gnarl. Exterior = upper sedenion.',
                     'ESTABLISHED+THEORETICAL', True, [], orbit_trap_address, [],
                     process='Mandelbrot orbit trap = Hyperwebster sedenion address. c=-3/4 ↔ σ=½.'),
            Equation('leech_divergence_inversion',
                     'Zero-divisors are divergence-inverted sources. φ_ZD = V₂₄ - V₁₆.',
                     r'\phi_{\rm ZD}=V_{24}-V_{16}=\frac{\pi^{12}}{12!}-\frac{\pi^8}{8!},\;196560=1104+97152+98304',
                     'ZD fires: path acquires phase φ_ZD. 196,560 backward x-affinities.',
                     'ESTABLISHED+THEORETICAL', True, [], leech_divergence_inversion, [],
                     process='Zero-divisors are divergence-inverted sources. φ_ZD = V₂₄ - V₁₆.'),
            Equation('causality_lattice_packing',
                     'Causal/total = 23/4095. Golay d=8 = octonion dim = time.',
                     r'\text{causal}/\text{total}=23/4095=23/(2^{12}-1),\;d_{\rm Golay}=8=\dim(\mathbb{O})',
                     'Lattice packing is atemporal. Causality = H_BK trajectory through 23/4095.',
                     'ESTABLISHED+THEORETICAL', True, [], causality_lattice_packing, [],
                     process='Causal/total = 23/4095. Golay d=8 = octonion dim = time.'),
            Equation('gnarl_exact',
                     'The gnarl function measured exactly (largest and smallest gain of a unit sedenion)',
                     r'g_{\max}(a)=\sigma_{\max}(L_a),\;g_{\min}(a)=\sigma_{\min}(L_a)',
                     'Exact singular values of the left-multiplication matrix; octonions give 1, sedenions do not.',
                     'ESTABLISHED', True, [], gnarl_exact, [],
                     process='SVD of L_a over random unit a, n = 16 (and 8 for comparison).'),
            Equation('claim_census',
                     'Each headline claim of the Tier 8 paper against an independent measurement',
                     r'\text{HOLDS}\mid\text{FAILS}\mid\text{DEFINITIONAL}\mid\text{UNRUNNABLE}',
                     'The Clean House census of the claude.ai-era claims, computed on each call.',
                     'ESTABLISHED', True, [], claim_census, [],
                     process='Runs every measurement (exact gnarl, zeta mean square, de Sitter attractor, acoustic scale) and records the outcome.'),
        ]

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError(f"'{equation_name}' not in tier8_sedenion")
        raw = eq.compute(**params) if params else eq.compute()
        return {'equation': eq, 'params': params, 'result': raw, 'module': self.name}

    def viewer_data(self, equation_name: str, params: Dict[str, Any],
                    display_mode: str) -> Dict[str, Any]:
        import json
        result = self.run(equation_name, params)['result']
        return {'mode': display_mode, 'module': self.name,
                'equation': equation_name, 'data': result,
                'text': json.dumps(result, indent=2, default=str)[:4000]}
