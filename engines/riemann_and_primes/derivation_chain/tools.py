"""
ValaQuenta.engines.riemann_and_primes.derivation_chain.tools
============================================================
DerivationChainModule — registry contract.

Version: 0.2
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation, CONFIDENCE
from .maths import (
    riemann_equals_fermat,
    yang_mills_dropout,
    berry_keating_dropout,
    noether_dropout,
    navier_stokes_dropout,
    langlands_dropout,
    bsd_dropout,
    h_rb_emergence,
    geometry_definition,
    geometric_observer,
    ln_natural_unit,
    d_star_tower_ln10,
    planck_ln_connection,
    full_derivation_chain,
    functional_equation_census, d_star_rounding, scale_invariant_candidates, noether_by_construction,
    phase_wave_has_no_node, bsd_curve_table, explicit_formula_check, decade_in_hubble_times,
    tower_weight_null, planck_checks, observer_spectrum,
)


class DerivationChainModule(EquationModule):
    r"""
    Derivation Chain — Tiers 1–5

    The author's derivation chain Tiers 1–5, kept as written with retraction labels (ACA-008), and the checks computed on 2026-11-29. The interpretive statements
    are CLAIMS DC-1 … DC-14 in :data:`ValaQuenta.engines.riemann_and_primes.derivation_chain.maths.CLAIMS`; the outcome of each function is in ``OUTCOMES``.

    Registry module for ``derivation_chain``: :meth:`formulary` lists the equations, :meth:`run` executes one, and :meth:`viewer_data` formats a result for a viewer. The mathematics lives in :mod:`ValaQuenta.engines.riemann_and_primes.derivation_chain.maths`.
    """
    @property
    def name(self): return 'derivation_chain'

    @property
    def display_name(self): return 'Derivation Chain — Tiers 1–5'

    @property
    def version(self): return '0.2'

    @property
    def description(self):
        return (
            "The author's derivation chain, Tiers 1–5, as a chain of claims (DC-1 … DC-14) with computed checks. "
            'T1: Riemann=Fermat (R̂†=B̂, a CLAIM; ξ(s)=ξ(1−s) computed). T2: Yang-Mills, BK, Noether, NS, Langlands, BSD "drop-outs": retracted or NO-MACHINERY, each labelled. '
            'T3: H_RB assembly (a definition). T4: geometries, Geometric Observer (CLAIMS). T5: ln unit, d* tower → ln(10) [OPEN], ħ↔ln. '
            'Computed 2026-11-29: functional equations, rounding of d*, scale invariants, PARI ranks, explicit formula, Planck constants, look-elsewhere count.'
        )

    @property
    def confidence_floor(self): return 'OPEN'

    def formulary(self) -> List[Equation]:
        return [
            Equation(
                name='full_derivation_chain',
                display="Full chain T1→T5: the author's chain of claims, with the outcome of each tier (2026-11-29)",
                latex=r'\alpha_F+\Omega_{\zeta\Sigma}\to d^*\to\hat{R}^\dagger=\hat{B}\to\Sigma_{RB}\to\hat{H}_{\rm obs}',
                radian_form='All tiers in sequence. The complete derivation.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=full_derivation_chain, display_options=[],
                process='Run all tiers in order.',
            ),
            Equation(
                name='riemann_equals_fermat',
                display='T1 — Riemann = Fermat: R̂†=B̂, both Euler products',
                latex=r'\hat{R}_p^\dagger=\hat{B}_p\Leftrightarrow\xi(s)=\xi(1-s)',
                radian_form='Wiles bridge: same prime distribution from opposite sides.',
                confidence='ESTABLISHED (Wiles 1995) + CONJECTURE (DC-1: operator identity)',
                code_verified=False, params=[], compute=riemann_equals_fermat, display_options=[],
                process='TIER 1 — Riemann = Fermat.',
            ),
            Equation(
                name='yang_mills_dropout',
                display='T2 — "Yang-Mills gap" δ = A_PI − d*·ln10: RETRACTED (ACA-008), the rounding of d*',
                latex=r'\delta=\Omega_{\zeta\Sigma}-d^*\ln10=0.000707>0',
                radian_form='Mass gap drops out constructively from two root constants.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=yang_mills_dropout, display_options=[],
                process='TIER 2 — onset residual drops out.',
            ),
            Equation(
                name='berry_keating_dropout',
                display='T2 — Berry-Keating "unique H=xp": RETRACTED (ACA-008), any f(xp) is scale invariant',
                latex=r'H_{BK}=xp,\;H(\lambda x,p/\lambda)=xp',
                radian_form='Scale invariance + self-adjointness + BK domain → unique H=xp.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=berry_keating_dropout, display_options=[],
                process='TIER 2 — Berry-Keating Hamiltonian drops out.',
            ),
            Equation(
                name='noether_dropout',
                display='T2 — Noether balance: RETRACTED (ACA-008), zero by the definition of J_G',
                latex=r'J_R+J_G+J_B=0,\;J_G=-(J_R+J_B)\;\text{(forced)}',
                radian_form='Conservation falls from self-adjointness. J_G not computed — forced.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=noether_dropout, display_options=[],
                process='TIER 2 — Noether current drops out.',
            ),
            Equation(
                name='navier_stokes_dropout',
                display='T2 — NS: H_RB|_{Im=0}, missing i causes apparent singularity',
                latex=r'\text{NS}=\Sigma_{RB}\big|_{\mathrm{Im}=0},\;i\notin\text{NS}',
                radian_form='Yang-Mills at σ=1, real projection. Singularity = complex node in ℝ.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=navier_stokes_dropout, display_options=[],
                process='TIER 2 — Navier-Stokes drops out as H_RB with Im=0 forced.',
            ),
            Equation(
                name='langlands_dropout',
                display='T2 — Langlands: J^μ at σ=1 = sedenion decomposition',
                latex=r'J^\mu\big|_{\sigma=1}=\bigoplus_{k=0}^{15}J_k',
                radian_form='Gauge current at σ=1 decomposed over 16 sedenion components = Langlands.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=langlands_dropout, display_options=[],
                process='TIER 2 — Langlands Programme drops out.',
            ),
            Equation(
                name='bsd_dropout',
                display='T2 — BSD: rank(E) = Blue eigenspace dim at s=1',
                latex=r'\mathrm{rank}(E)=\mathrm{ord}_{s=1}L(E,s)',
                radian_form='L(E,s) = Blue Euler product. Rank = spectral count.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=bsd_dropout, display_options=[],
                process='TIER 2 — Birch and Swinnerton-Dyer drops out.',
            ),
            Equation(
                name='h_rb_emergence',
                display='T3 — H_RB emergence: what remains after all drop-outs',
                latex=r'\Sigma_{RB}=\sum_p p^{-\sigma}[\hat{R}_p\otimes\hat{\partial}_{\partial M}+\hat{\partial}^\dagger_{\partial M}\otimes\hat{B}_p]',
                radian_form='Not postulated. Falls out after BK+Fermat+2ceilings simplify everything else.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=h_rb_emergence, display_options=[],
                process='TIER 3 — The RedBlue Hamiltonian is what remains.',
            ),
            Equation(
                name='geometry_definition',
                display='T4 — σ=½ is the equatorial node, not a convention',
                latex=r'|s-0|=|s-1|\Leftrightarrow\mathrm{Re}(s)=\tfrac{1}{2}',
                radian_form='Radial complex spherical polar coords. ½ is equatorial great circle (Chladni).',
                confidence='ESTABLISHED (equidistance, computed) + CONJECTURE (DC-9)',
                code_verified=False, params=[], compute=geometry_definition, display_options=[],
                process='TIER 4 — The correct coordinate system reveals σ=½ as the equatorial circle.',
            ),
            Equation(
                name='geometric_observer',
                display='T4 — Geometric Observer (CLAIM DC-10, DC-11); "spec = {γ_n}" RETRACTED (ACA-008)',
                latex=r'\hat{H}_{\mathrm{obs}}=\hat{\partial}_{\partial M},\;\mathrm{spec}=\{\gamma_n\}',
                radian_form='"There is another Hamiltonian sitting here!" H_obs governs observation itself.',
                confidence='CONJECTURE',
                code_verified=False, params=[], compute=geometric_observer, display_options=[],
                process='TIER 4 — The Geometric Observer: ∂̂_{∂M} is another Hamiltonian.',
            ),
            Equation(
                name='ln_natural_unit',
                display='T5 — ln = Hubble constant of ℕ = BK time coordinate',
                latex=r't=\ln x,\quad d\ln x/dt=1=H_{\rm BK}=H_{\rm deSitter}',
                radian_form='BK flow: t=ln(x). Constant rate = de Sitter Hubble constant.',
                confidence='ESTABLISHED (d ln x/dt = 1, computed) + CONJECTURE (DC-12)',
                code_verified=False, params=[], compute=ln_natural_unit, display_options=[],
                process='TIER 5 — ln(x) is the natural unit of the BK flow = Hubble constant of ℕ.',
            ),
            Equation(
                name='d_star_tower_ln10',
                display='T5 — d* tower → ln(10)  [OPEN — highest priority]',
                latex=r'd^*_\mathbb{R}+d^*_\mathbb{C}+d^*_\mathbb{H}+d^*_\mathbb{O}=\ln10',
                radian_form='Full CD radial measure of d* = ln(10). Exact weight function open.',
                confidence='OPEN',
                code_verified=True, params=[], compute=d_star_tower_ln10, display_options=[],
                process='TIER 5 — The d* tower: full CD radial measure → ln(10).',
            ),
            Equation(
                name='planck_ln_connection',
                display='T5 — ħ ↔ ln: quantum of action vs quantum of information',
                latex=r'E_{\min}=k_BT\ln2,\quad\hbar_{\rm NN}=d^*',
                radian_form='Landauer + BK: ħ·ω·ln(2) = Planck erasure. ħ_NN = d* in natural units.',
                confidence='ESTABLISHED (Landauer; E_Planck computed) + CONJECTURE (DC-14)',
                code_verified=False, params=[], compute=planck_ln_connection, display_options=[],
                process="TIER 5 — Planck's constant ↔ ln: quantum of action vs quantum of information.",
            ),
            Equation(
                name='functional_equation_census',
                display='Functional equations: ξ(s) = ξ(1−s), conjugate symmetry, PARI centres  [computed]',
                latex=r'\xi(s)=\xi(1-s),\;\Lambda_E(s)=\Lambda_E(2-s)',
                radian_form='ξ from mpmath; the conjugate check holds for any real series; ζ has centre ½, y²=x³−x has centre 1.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=functional_equation_census, display_options=[],
                process='ξ from mpmath; the conjugate check holds for any real series; ζ has centre ½, y²=x³−x has centre 1.',
            ),
            Equation(
                name='d_star_rounding',
                display='The "gap" is the rounding of d*  [computed]',
                latex=r'A_\pi-d^*\ln10=\ln10\,(\Omega/\ln10-d^*)',
                radian_form='GAP follows the typed d* one for one; zero at d* = Ω/ln10.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=d_star_rounding, display_options=[],
                process='GAP follows the typed d* one for one; zero at d* = Ω/ln10.',
            ),
            Equation(
                name='scale_invariant_candidates',
                display='Scale-invariant functions of (x, p)  [computed]',
                latex=r'H(\lambda x,p/\lambda)=H(x,p)\;\forall f(xp)',
                radian_form='Every function of xp passes; xp is not unique.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=scale_invariant_candidates, display_options=[],
                process='Every function of xp passes; xp is not unique.',
            ),
            Equation(
                name='noether_by_construction',
                display='Noether balance by construction, σ scan unrounded  [computed]',
                latex=r'J_R+J_B+J_G=0,\;J_G:=-(J_R+J_B)',
                radian_form='Zero for any J_R, J_B; the scan has no extremum at ½.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=noether_by_construction, display_options=[],
                process='Zero for any J_R, J_B; the scan has no extremum at ½.',
            ),
            Equation(
                name='phase_wave_has_no_node',
                display='The "standing wave" has no node  [computed]',
                latex=r'|Ae^{i(kx-\omega t)}|=A',
                radian_form='Modulus is A everywhere; a real standing wave has nodes.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=phase_wave_has_no_node, display_options=[],
                process='Modulus is A everywhere; a real standing wave has nodes.',
            ),
            Equation(
                name='bsd_curve_table',
                display='Ranks of four curves from PARI  [computed]',
                latex=r'\mathrm{rank}\,E,\;\mathrm{ord}_{s=1}L(E,s)',
                radian_form='Rank equals analytic rank on these instances; one typed rank was wrong.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=bsd_curve_table, display_options=[],
                process='Rank equals analytic rank on these instances; one typed rank was wrong.',
            ),
            Equation(
                name='explicit_formula_check',
                display='Explicit formula for ψ(x) with the bundled zeros  [computed]',
                latex=r'\psi(x)=x-\sum_\rho x^\rho/\rho-\ln2\pi-\tfrac12\ln(1-x^{-2})',
                radian_form='Agrees with Σ ln p to about 0.07 at x ≤ 300 with 3,066 zeros.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=explicit_formula_check, display_options=[],
                process='Agrees with Σ ln p to about 0.07 at x ≤ 300 with 3,066 zeros.',
            ),
            Equation(
                name='decade_in_hubble_times',
                display='A decade in BK time units  [computed]',
                latex=r't=\ln10',
                radian_form='A decade is ln 10 = 2.3026 time units, not one.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=decade_in_hubble_times, display_options=[],
                process='A decade is ln 10 = 2.3026 time units, not one.',
            ),
            Equation(
                name='tower_weight_null',
                display='d* tower: look-elsewhere count  [computed]',
                latex=r'd^*\sum_k w(\dim_k)\ \text{against}\ \ln10',
                radian_form='Thirteen weights; the closest is 0.157 from ln 10 and 59% of random targets are as close.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=tower_weight_null, display_options=[],
                process='Thirteen weights; the closest is 0.157 from ln 10 and 59% of random targets are as close.',
            ),
            Equation(
                name='planck_checks',
                display='Planck energy, temperature, Landauer ratio  [computed]',
                latex=r'E_P=\sqrt{\hbar c^5/G},\;k_BT_P\ln2/E_P=\ln2',
                radian_form='Typed constants agree with scipy.constants; the ratio is ln 2 by construction.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=planck_checks, display_options=[],
                process='Typed constants agree with scipy.constants; the ratio is ln 2 by construction.',
            ),
            Equation(
                name='observer_spectrum',
                display='"Spectrum of H_obs" is the list given  [computed]',
                latex=r'\mathrm{spec}=\text{input list}',
                radian_form='Shift the zeros and the spectrum shifts.',
                confidence='ESTABLISHED',
                code_verified=True, params=[], compute=observer_spectrum, display_options=[],
                process='Shift the zeros and the spectrum shifts.',
            ),
        ]

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError(f"Equation '{equation_name}' not in derivation_chain module")
        result = eq.compute()
        return {'equation': eq, 'params': params, 'result': result, 'module': self.name}

    def viewer_data(self, equation_name: str,
                    params: Dict[str, Any], display_mode: str) -> Dict[str, Any]:
        result = self.run(equation_name, params)['result']
        return {'text': self._fmt(equation_name, result)}

    def _fmt(self, name: str, result: Any) -> str:
        if isinstance(result, dict):
            lines = [f'  [{name}]']
            for k, v in result.items():
                if isinstance(v, list) and v and isinstance(v[0], str):
                    lines.append(f'  {k}:')
                    for item in v:
                        lines.append(f'    • {item}')
                elif isinstance(v, float):
                    lines.append(f'  {k:38s} = {v:.10f}')
                elif isinstance(v, bool):
                    lines.append(f'  {k:38s} = {v}')
                elif not isinstance(v, (list, dict)):
                    lines.append(f'  {k:38s} = {v}')
            return '\n'.join(lines)
        return f'  {name}: {result}'
