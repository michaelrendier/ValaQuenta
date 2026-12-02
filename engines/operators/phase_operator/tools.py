r"""
ValaQuenta.engines.operators.phase_operator.tools
=================================================
The Phase Operator -- Module Tools: the registry contract (formulary, run, viewer_data, shell_commands).

One object G(phi) = exp(phi J), two depictions (the offset phi and the gate e^(i phi)); the n-ball volume as offset; the triangle's angle sum; the scalar phase scaling function; the lineage of the
gate and the arena change; the tower of Cayley-Dickson algebras where the gate stops being an isometry. Maths in maths.py.

Version: 0.1 (2026-12-02, Full Engine Protocol)
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation
from .maths import (
    phase_operator,
    offset_gate,
    unwrap_path,
    gate_characters,
    ball_phase_table,
    step_ratios,
    triangle_phase,
    arena_lineage,
    quarter_turn_lineage,
    phase_scaling,
    critical_line_offset,
    critical_line_zero_count,
    tower_gate,
    tower_scan,
)


def _eq(name, display, confidence, params, compute, radian_form=None):
    return Equation(name=name, display=display, latex=name, radian_form=radian_form or display, confidence=confidence, code_verified=True,
                    params=params, compute=compute, display_options=['text'], process=display)


class PhaseOperatorModule(EquationModule):
    """The Phase Operator: offset and gate as two depictions of one object, and where the pair stops being orthogonal."""

    @property
    def name(self):
        return "phase_operator"

    @property
    def display_name(self):
        return "The Phase Operator: the offset and the gate of one object"

    @property
    def version(self):
        return "0.1"

    @property
    def description(self):
        return (
            "G(phi) = exp(phi J), J^2 = -1: the offset phi (additive) and the gate e^(i phi) (multiplicative) are two coordinates on one object. The gate is the offset mod 2 pi (the winding is lost); "
            "powers of the gate and the gates a quarter turn apart are orthogonal; the unit n-ball volume read as an offset gives the disk the SIGN gate -1 and the 3-ball a cube root of unity, with the "
            "strata ratios V_2/V_1 = V_4/V_2 = pi/2 exactly; a triangle's offset is its angle sum; the n-ball volume at complex dimension has the scalar phase scaling function t ln(lambda), and on the "
            "critical line the offset -theta(t) - arctan(2t). In log-polar coordinates the gate, the arena change and the circle inversion are tier-0 maps, the gate being the arena change turned by the "
            "quarter turn. In the Cayley-Dickson tower the gate is an isometry in R, C, H, O and not in the sedenions: the defect is sin^2(phi)(L_u^T L_u - I), with the 4-dimensional annihilator of a zero "
            "divisor contracted by |cos phi|; the SIGN gate and the Hilbert-Schmidt product do not see it. Reading the volume as an angle is an assigned reading from the records."
        )

    @property
    def confidence_floor(self):
        return "THEORETICAL"

    def formulary(self) -> List[Equation]:
        return [
            _eq('phase_operator', 'The Phase Operator: the record, nine labelled steps and every computed check', 'THEORETICAL:CALCULATED', [], lambda: phase_operator()),
            _eq('offset_gate', 'Offset, gate, principal offset and integer winding; the gate keeps the offset mod 2 pi', 'ESTABLISHED:CALCULATED', ['phi'], lambda phi=5.0: offset_gate(phi),
                'gate = exp(i phi); winding = round(phi / 2 pi); principal offset = phi - 2 pi winding'),
            _eq('unwrap_path', 'A sampled path recovered from its gates: exact while each step is below pi, aliased above', 'ESTABLISHED:CALCULATED', ['step', 'n'], lambda step=0.5, n=400: unwrap_path(step, n)),
            _eq('gate_characters', 'The powers of the gate are orthogonal on the circle; cos and sin are orthogonal', 'ESTABLISHED:CALCULATED', ['nmax', 'samples'], lambda nmax=5, samples=4000: gate_characters(nmax, samples)),
            _eq('ball_phase_table', 'Reading A: the unit n-ball volume as offset and its gate, for point, line, disk, balls and spheres', 'THEORETICAL:CALCULATED', [], lambda: ball_phase_table(),
                'offset(n) = pi^(n/2) / Gamma(n/2 + 1); gate = exp(i offset); the reading is ASSIGNED'),
            _eq('step_ratios', 'The ratios between strata: V_2/V_1 = V_4/V_2 = pi/2, V_8/V_4 = pi^2/12, V_n/V_(n-2) = 2 pi / n', 'ESTABLISHED:CALCULATED', ['max_n'], lambda max_n=24: step_ratios(max_n)),
            _eq('triangle_phase', 'Reading B: the angle sum of a triangle (flat pi, spherical pi + area; hyperbolic CITED)', 'ESTABLISHED:CALCULATED', ['seed'], lambda seed=3: triangle_phase(seed)),
            _eq('arena_lineage', 'Gate, arena change and circle inversion as tier-0 ASS maps in log-polar coordinates, with their relations', 'THEORETICAL:CALCULATED',
                ['points', 'seed', 'phi', 'lam', 'radius'], lambda points=2000, seed=5, phi=0.7, lam=3.0, radius=0.7071067811865476: arena_lineage(points, seed, phi, lam, radius)),
            _eq('quarter_turn_lineage', 'In the log plane the gate is the arena change turned by the quarter turn J (J A J^-1 = G_(ln lambda), J^2 = -1)', 'ESTABLISHED:CALCULATED',
                ['lam', 'points', 'seed'], lambda lam=2.5, points=1000, seed=7: quarter_turn_lineage(lam, points, seed)),
            _eq('phase_scaling', 'The scalar phase scaling function: V(lambda r)/V(r) at s = sigma + it has modulus lambda^sigma and phase t ln(lambda)', 'ESTABLISHED:CALCULATED',
                ['sigma', 't', 'lam', 'r'], lambda sigma=0.5, t=14.134725141734693, lam=2.5, r=3.0: phase_scaling(sigma, t, lam, r)),
            _eq('critical_line_offset', 'The n-ball volume on the critical line: arg V_(1/2+it) = -theta(t) - arctan(2t)', 'ESTABLISHED:CALCULATED', ['t'], lambda t=14.134725141734693: critical_line_offset(t)),
            _eq('critical_line_zero_count', 'arg zeta(1/2 + it_n) = -theta(t_n) + (n+1) pi at the midpoints between zeros: the gate sees the zero count', 'ESTABLISHED:CALCULATED', ['n_max'],
                lambda n_max=8: critical_line_zero_count(n_max)),
            _eq('tower_gate', 'The gate in the sedenions: orthogonality defect, singular values, the defect law, Hilbert-Schmidt product, group laws', 'ESTABLISHED:CALCULATED',
                ['kind', 'phi', 'psi', 'seed'], lambda kind='zero_divisor', phi=0.7, psi=0.5, seed=5: tower_gate(kind, phi, psi, seed)),
            _eq('tower_scan', 'The three directions (e1, random, zero divisor) over several offsets: law error, defect, HS error', 'ESTABLISHED:CALCULATED', ['phis'],
                lambda phis=(0.3, 0.7, 1.2, 2.0): tower_scan(phis)),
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
            body = '\n'.join(f"      {k:<34} {v}" for k, v in r.items() if not isinstance(v, (list, dict)))
            summary = '\n' + body
        elif isinstance(r, list):
            summary = f"{r[:10]}{' ...' if len(r) > 10 else ''}  (n={len(r)})"
        else:
            summary = r
        return f"{eq.display}\n  [{eq.confidence}]  {summary}"

    def shell_commands(self) -> Dict[str, Any]:
        return {
            'record': lambda: phase_operator(),
            'gate': lambda phi=1.0: offset_gate(phi),
            'balls': lambda: ball_phase_table(),
            'scaling': lambda: phase_scaling(),
            'tower': lambda kind='zero_divisor': tower_gate(kind),
        }
