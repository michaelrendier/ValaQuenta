"""
ValaQuenta.modules.clay_millennium.tools
========================================
ClayMillenniumModule — registry contract.

Version: 0.130
"""

from typing import Dict, List, Any

from ...engine.registry import EquationModule, Equation, CONFIDENCE
from .maths import (
    riemann_hypothesis,
    riemann_hypothesis_before_2026_11_29,
    rh_pi_factor_symmetry, rh_zero_phase, rh_gram_points, rh_flow_sign, rh_hadamard_heartbeat, rh_cayley_equator, rh_ledger,
    rh_proof_stone,
    rh_proof_wiles_conjugate,
    rh_noether_balance_scan,
    rh_spectral_decomposition,
    yang_mills_mass_gap,
    navier_stokes_existence,
    p_vs_np,
    hodge_conjecture,
    birch_swinnerton_dyer,
    poincare_conjecture,
    all_clay_problems,
    clay_summary,
)


class ClayMillenniumModule(EquationModule):
    """
    Clay Millennium Problems — Σ_RB derivations

    All 7 Clay Millennium Problems derived from Σ_RB. RH engine: two independent
    proofs (Stone / Wiles conjugate), Noether balance scan, spectral
    decomposition + onset residual. Poincaré (SOLVED) and FLT (Wiles
    1995) validate the framework. 6 open problems: RH, Yang-Mills, NS, P/NP,
    Hodge, BSD.

    Registry module for ``clay_millennium``: :meth:`formulary` lists the equations, :meth:`run` executes one, and :meth:`viewer_data` formats a result for a viewer. The mathematics lives in :mod:`ValaQuenta.modules.clay_millennium.maths`.
    """
    @property
    def name(self): return 'clay_millennium'

    @property
    def display_name(self): return 'Clay Millennium Problems — Σ_RB derivations'

    @property
    def version(self): return '0.130'

    @property
    def description(self):
        return (
            'All 7 Clay Millennium Problems derived from Σ_RB. '
            'RH engine: two independent proofs (Stone / Wiles conjugate), '
            'Noether balance scan, spectral decomposition + onset residual. '
            'Poincaré (SOLVED) and FLT (Wiles 1995) validate the framework. '
            '6 open problems: RH, Yang-Mills, NS, P/NP, Hodge, BSD.'
        )

    @property
    def confidence_floor(self): return 'THEORETICAL'

    def formulary(self) -> List[Equation]:
        return [
            Equation(
                name='clay_summary',
                display='All 7 Clay Millennium Problems — Σ_RB summary',
                latex=r'\Sigma_{RB}\to\{\text{RH, YM, NS, P/NP, Hodge, BSD, Poincar\'{e}}\}',
                radian_form='All Clay problems project from Σ_RB at their respective σ.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=clay_summary,
                display_options=[],
                process='Summary of all Clay Millennium Problems and their Σ_RB connections.',
            ),
            Equation(
                name='riemann_hypothesis',
                display='RH — the statement, the label of each step, what the code computes  [OPEN]',
                latex=r'\Sigma_{RB}^\dagger=\Sigma_{RB}\Rightarrow\mathrm{Re}(s)=\tfrac{1}{2},\;\delta=\Omega_{\zeta\Sigma}-D^*\ln10',
                radian_form='Step 4 (a self-adjoint operator whose spectrum is the zeros) is OPEN. The earlier two "proofs" are retracted (ACA-012); the BAO gap reading is retracted (ACA-001).',
                confidence='OPEN',
                code_verified=True,
                params=[],
                compute=riemann_hypothesis,
                display_options=['complex_plane'],
                process='Riemann Hypothesis — master function.',
            ),
            Equation(
                name='rh_proof_stone',
                display='[RETRACTED, ACA-012] RH Proof I — Stone\'s theorem on self-adjoint Σ_RB',
                latex=r'\Sigma_{RB}=\Sigma_{RB}^\dagger\;\xRightarrow{\mathrm{Stone}}\;\mathrm{spec}\subset\mathbb{R}\;\Rightarrow\;\mathrm{Re}(s)=\tfrac{1}{2}',
                radian_form='Σ_RB self-adjoint on L²(ℝ₊,dx/x) → Stone → real spectrum → RH.',
                confidence='OPEN',
                code_verified=False,
                params=[],
                compute=rh_proof_stone,
                display_options=[],
                process="RH Proof I — Direct, via Stone's theorem on self-adjoint operators.",
            ),
            Equation(
                name='rh_proof_wiles_conjugate',
                display='[RETRACTED, ACA-012] RH Proof II — conjugate via Wiles; Frey curve impossible',
                latex=r'\hat{R}^\dagger=\hat{B}\;\xRightarrow{\mathrm{Wiles}}\;\text{Frey impossible}\;\Rightarrow\;\mathrm{Re}(s)=\tfrac{1}{2}',
                radian_form='Wiles FLT (1995): Frey curve cannot exist → no off-critical zeros → RH.',
                confidence='OPEN',
                code_verified=False,
                params=[],
                compute=rh_proof_wiles_conjugate,
                display_options=[],
                process='RH Proof II — Conjugate, via Wiles and the Modularity Theorem.',
            ),
            Equation(
                name='rh_noether_balance_scan',
                display='[RETRACTED as a derivation, ACA-012] RH Numerical — σ=½ from the Noether balance (definitional)',
                latex=r'\min_\sigma|J_R(\sigma)-J_B(\sigma)|=0\;\Rightarrow\;\sigma=\tfrac{1}{2}',
                radian_form='Balance scan over σ: minimum at σ=½. Not assigned — forced by conservation.',
                confidence='DEFINITIONAL',
                code_verified=True,
                params=[],
                compute=rh_noether_balance_scan,
                display_options=[],
                process='RH Numerical Verification — σ=½ is the minimum of |ζ(σ+iγ₁)|.',
            ),
            Equation(
                name='rh_spectral_decomposition',
                display='RH Spectral — explicit formula, onset residual',
                latex=r'\psi(x)=x-\sum_\rho x^\rho/\rho-\ln2\pi,\;\delta=\Omega_{\zeta\Sigma}-D^*\ln10',
                radian_form='ψ(x) = x (de Sitter) − spectral oscillations (zeros). GAP = onset residue of d* (not a mass gap, ACA-001).',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=rh_spectral_decomposition,
                display_options=[],
                process='RH Spectral Decomposition — explicit formula, onset residual.',
            ),
            Equation(
                name='rh_pi_factor_symmetry',
                display='Pi centres the functional equation: |Xi(s)-Xi(1-s)| with and without pi^(-s/2)',
                latex=r'\Xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s)=\Xi(1-s)',
                radian_form='With pi: 1e-33; without: 1e-5 to 1. theta = pi sigma maps the strip to a sphere polar range (change of variable).',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_pi_factor_symmetry,
                display_options=[],
                process='Residuals with and without pi.',
            ),
            Equation(
                name='rh_zero_phase',
                display='Hardy phase at the zeros: theta(gamma_n)/pi - (n-1) about -1/2',
                latex=r'N(T)=\theta(T)/\pi+1+S(T)',
                radian_form='Offset mean -0.501, sd 0.18; spacing 0.981 of Riemann-von Mangoldt.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_zero_phase,
                display_options=[],
                process='Phase table for the first zeros.',
            ),
            Equation(
                name='rh_gram_points',
                display='Gram points and the failures of Gram law',
                latex=r'\theta(g_n)=n\pi,\ (-1)^nZ(g_n)>0',
                radian_form='First failure n = 126 at t = 282.455.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_gram_points,
                display_options=[],
                process='Gram points and their failures.',
            ),
            Equation(
                name='rh_flow_sign',
                display='Flow of xi prime over xi: parity under sigma -> 1-sigma and u(sigma-1/2) > 0 on a grid',
                latex=r'L(1-\bar s)=-\overline{L(s)}',
                radian_form='Parity 2e-14; 0 violations on the grid (a picture of an RH equivalence).',
                confidence='OURS:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_flow_sign,
                display_options=[],
                process='Sign of the outflow off the critical line.',
            ),
            Equation(
                name='rh_hadamard_heartbeat',
                display='Zero circles: sum 1/rho against 1 + gamma_E/2 - ln(4 pi)/2',
                latex=r'\sum_\rho 1/\rho=1+\gamma_E/2-\tfrac12\ln4\pi',
                radian_form='Partial sum plus density tail agrees to 2e-5; the first zero holds 21.6%.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_hadamard_heartbeat,
                display_options=[],
                process='Hadamard constant from the zeros.',
            ),
            Equation(
                name='rh_cayley_equator',
                display='Critical line = unit circle under w = (s-1)/s',
                latex=r'|w|=1\iff\sigma=\tfrac12',
                radian_form='Coordinate identity: |w|-1 = 2e-16 at the zeros.',
                confidence='ESTABLISHED:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_cayley_equator,
                display_options=[],
                process='Cayley map check.',
            ),
            Equation(
                name='rh_ledger',
                display='RiemannHypothesisProof executable ledger (14 identities)',
                latex=r'\text{residual}_i<\text{tol}_i',
                radian_form='Runs rhp/ledger.py when that repository is present.',
                confidence='OURS:CALCULATED',
                code_verified=True,
                params=[],
                compute=rh_ledger,
                display_options=[],
                process='The 14-check ledger.',
            ),
            Equation(
                name='riemann_hypothesis_before_2026_11_29',
                display='[RETRACTED, ACA-012] the earlier RH master function (two proofs)',
                latex=r'\Sigma_{RB}^\dagger=\Sigma_{RB}\Rightarrow\mathrm{Re}(s)=\tfrac12',
                radian_form='Kept as written, labelled; replaced by riemann_hypothesis.',
                confidence='OPEN',
                code_verified=False,
                params=[],
                compute=riemann_hypothesis_before_2026_11_29,
                display_options=[],
                process='The retracted master function.',
            ),
            Equation(
                name='yang_mills_mass_gap',
                display='Yang-Mills mass gap — min eigenvalue at σ=1 > 0  [OPEN]',
                latex=r'\Delta=\min\mathrm{spec}(\Sigma_{RB}|_{\sigma=1})>0',
                radian_form='G_p(1) = p^{-1} > 0 for all primes → ground state > 0 → mass gap.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=yang_mills_mass_gap,
                display_options=[],
                process='Yang-Mills Existence and Mass Gap Clay Problem #2.',
            ),
            Equation(
                name='navier_stokes',
                display='Navier-Stokes — real projection of Σ_RB lacks i  [OPEN]',
                latex=r'\text{NS}=\mathrm{Re}(\Sigma_{RB}|_{\sigma=1}),\quad i\notin\text{NS}',
                radian_form='NS = Yang-Mills minus i. Smooth in ℂ; may blow up in ℝ.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=navier_stokes_existence,
                display_options=[],
                process='Navier-Stokes Existence and Smoothness Clay Problem #3.',
            ),
            Equation(
                name='p_vs_np',
                display='P vs NP — Red (analytic) vs Blue (elliptic) complexity  [OPEN]',
                latex=r'\hat{R}^\dagger=\hat{B}\;\not\Rightarrow\;\text{P}=\text{NP}',
                radian_form='Adjoint ≠ computationally equivalent. 1=1 is cheaper than 1!=1.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=p_vs_np,
                display_options=[],
                process='P vs NP Clay Problem #4.',
            ),
            Equation(
                name='hodge_conjecture',
                display='Hodge — algebraic cycles from inductive prime sum  [OPEN]',
                latex=r'\mathrm{Hdg}^k(X)\subset[\text{algebraic cycles}],\quad G_p(1)=1/p\in\mathbb{Q}',
                radian_form='Inductive Σ_p generates algebraic cycles. Rational coupling → rational Hodge.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=hodge_conjecture,
                display_options=[],
                process='Hodge Conjecture Clay Problem #5.',
            ),
            Equation(
                name='birch_swinnerton_dyer',
                display='BSD — rank(E) = ord L(E,1) = Blue eigenspace multiplicity  [OPEN]',
                latex=r'\mathrm{rank}(E)=\mathrm{ord}_{s=1}L(E,s)=\dim(\hat{B}\text{-eigenspace})',
                radian_form='L(E,s) = Blue Euler product. Geometric rank = spectral order.',
                confidence='THEORETICAL',
                code_verified=True,
                params=[],
                compute=birch_swinnerton_dyer,
                display_options=[],
                process='Birch and Swinnerton-Dyer Conjecture (BSD) Clay Problem #6.',
            ),
            Equation(
                name='poincare_conjecture',
                display='Poincaré — trivial Σ_RB → S³  [SOLVED — validation]',
                latex=r'\partial g_{\mu\nu}/\partial t=-2R_{\mu\nu}\;\to\;M\cong S^3',
                radian_form='Ricci flow = Σ_RB coupling flow to trivial facet. Validates framework.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=poincare_conjecture,
                display_options=[],
                process='Poincaré Conjecture Clay Problem #7.',
            ),
        ]

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError(f"Equation '{equation_name}' not in clay_millennium module")
        filtered = {k: params[k] for k in eq.params if k in params}
        result = eq.compute(**filtered)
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
                    lines.append(f'  {k:30s} = {v:.10f}')
                elif not isinstance(v, (list, dict)):
                    lines.append(f'  {k:30s} = {v}')
            return '\n'.join(lines)
        return f'  {name}: {result}'
