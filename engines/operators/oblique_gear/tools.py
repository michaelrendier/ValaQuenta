r"""
ValaQuenta.engines.operators.oblique_gear.tools
===============================================
The Oblique Gear, tested across scale -- Module Tools.

Implements the EquationModule registry contract.
Provides: formulary, run(), viewer_data(), shell_commands()

Tests whether the black-hole-scale crank angle (h_rb_hat's theta_crank =
arctan(d\*), the Witches Hat half-angle) is the same fact as the
galaxy-scale rotation curve's own tangent angle at its transition radius,
or merely the same constant appearing twice. See maths.py for the full
account, including the negative result this module reports honestly.

Version: 0.2 (Clean House 2026-11-29, ACA-009)
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation, CONFIDENCE
from .maths import (
    crank_angle_deg, stokes_dimensionless, stokes_tangent_angle_deg,
    crank_vs_galaxy_tangent_check, find_matching_radius, full_report,
    crank_angle_sensitivity, tangent_angle_check, matching_radius_sensitivity, engine_gauge_check,
    wankel_gear_kinematics, sparc_baryonic_fraction, sparc_ml_sweep, wankel_swept_area,
)


class ObliqueGearModule(EquationModule):
    """The Oblique Gear, tested across scale -- black hole crank angle vs
    galaxy rotation-curve tangent angle."""

    @property
    def name(self):
        return "oblique_gear"

    @property
    def display_name(self):
        return "The Oblique Gear Across Scale (Black Hole / Galaxy)"

    @property
    def version(self):
        return "0.2"

    @property
    def description(self):
        return (
            "Tests FourthAgePapers/ChiralityBlackHole's second claim: is the black-hole-scale crank angle theta_crank = arctan(d*) "
            "(arithmetic on the typed d*; the Witches Hat half-angle reading is the author's claim) the same fact as the galaxy-scale "
            "Stokes-drift rotation curve's tangent angle at its transition radius r=r_t? Computed: 13.820 deg against 17.657 deg, a DATA POINT "
            "3.836 deg apart (142 times the angle that the rounding of d* gives). Computed 2026-11-29: the sensitivity of both angles to d*, "
            "the gauge-check form of the comparison (a measured angle against a design angle inside a tolerance, with a Wankel gear ratio and a "
            "helix angle from lead as the real-world example), and a re-measurement of the SPARC baryonic fraction (N = 97, mean 0.249, p = 0.794) "
            "whose mean follows the assumed stellar M/L and equals 0.246 at M/L = 0.4905 (ACA-009)."
        )

    @property
    def confidence_floor(self):
        return "OPEN"

    # -- Formulary ---------------------------------------------------------

    def formulary(self) -> List[Equation]:
        return [
            Equation(
                name='crank_angle_deg',
                display='Black-hole side: theta_crank = arctan(d*)  [arithmetic on the typed d*]',
                latex=r'\theta_{\rm crank} = \arctan(d^*) \approx 13.82^\circ',
                radian_form='arctan of the typed d* (h_rb_hat.maths.oblique_crank()); the Witches Hat half-angle reading is a claim',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: crank_angle_deg(),
                display_options=['text'],
                process='Black-hole side: theta_crank = arctan(d*)',
            ),
            Equation(
                name='stokes_dimensionless',
                display='Galaxy side: y(x) = (2/pi)*atan(x), x = r/r_t',
                latex=r'y(x) = \frac{2}{\pi}\arctan(x)',
                radian_form='dimensionless form of galactic_cavity.py stokes_velocity()',
                confidence='ESTABLISHED',
                code_verified=True,
                params=['x'],
                compute=lambda x: stokes_dimensionless(x),
                display_options=['text'],
                process='Galaxy side: y(x) = (2/pi)*atan(x), x = r/r_t',
            ),
            Equation(
                name='stokes_tangent_angle_deg',
                display='Tangent angle of the galaxy curve at any x = r/r_t',
                latex=r'\arctan\!\left(\frac{dy}{dx}\right),\ \ \frac{dy}{dx}=\frac{2/\pi}{1+x^2}',
                radian_form='sympy-differentiated, evaluated numerically',
                confidence='ESTABLISHED',
                code_verified=True,
                params=['x'],
                compute=lambda x: stokes_tangent_angle_deg(x),
                display_options=['text'],
                process='Tangent angle of the galaxy curve at any x = r/r_t',
            ),
            Equation(
                name='crank_vs_galaxy_tangent_check',
                display='THE CHECK: does the galaxy tangent angle at r=r_t equal theta_crank?',
                latex=r'\left.\arctan\!\frac{dy}{dx}\right|_{x=1} \overset{?}{=} \arctan(d^*)',
                radian_form='17.657 deg vs 13.820 deg — DATA POINT, 3.84 deg apart (was worded REFUTED)',
                confidence='OPEN',
                code_verified=True,
                params=[],
                compute=lambda: crank_vs_galaxy_tangent_check(),
                display_options=['text'],
                process='does the galaxy tangent angle at r=r_t equal theta_crank?',
            ),
            Equation(
                name='find_matching_radius',
                display='Where WOULD the tangent angle equal theta_crank?',
                latex=r'x = \sqrt{\frac{2}{\pi d^*} - 1} \approx 1.2601',
                radian_form='checked against phi, sqrt(pi/2), cbrt(2), 1/d* — no significant match',
                confidence='OPEN',
                code_verified=True,
                params=[],
                compute=lambda: find_matching_radius(),
                display_options=['text'],
                process='Where WOULD the tangent angle equal theta_crank?',
            ),
            Equation(
                name='full_report',
                display='Everything this module knows, in one call',
                latex=r'\text{black hole} \Vert \text{galaxy} \Vert \text{check} \Vert \text{probe}',
                radian_form='the complete, honest state of the cross-scale claim',
                confidence='OPEN',
                code_verified=True,
                params=[],
                compute=lambda: full_report(),
                display_options=['text'],
                process='Everything this module knows, in one call',
            ),
            Equation(
                name='crank_angle_sensitivity',
                display='theta_crank against the typed d*  [computed]',
                latex=r'\partial\theta/\partial d^*=1/(1+d^{*2})',
                radian_form='13.8203 deg at 0.246, 13.8369 at Ω/ln10; half a unit of the last digit moves it 0.027 deg.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: crank_angle_sensitivity(),
                display_options=['text'],
                process='13.8203 deg at 0.246, 13.8369 at Ω/ln10; half a unit of the last digit moves it 0.027 deg.',
            ),
            Equation(
                name='tangent_angle_check',
                display='Tangent of (2/π) atan x at x = 1, three routes  [computed]',
                latex=r'\arctan(1/\pi)=17.657^\circ',
                radian_form='closed form, sympy, central difference.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: tangent_angle_check(),
                display_options=['text'],
                process='closed form, sympy, central difference.',
            ),
            Equation(
                name='matching_radius_sensitivity',
                display='Matching radius and its sensitivity to d*  [computed]',
                latex=r'x=\sqrt{2/(\pi d^*)-1},\ dx/dd^*=-1/(\pi x d^{*2})',
                radian_form='the cbrt(2) near match is smaller than the movement of x under the rounding of d*.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: matching_radius_sensitivity(),
                display_options=['text'],
                process='the cbrt(2) near match is smaller than the movement of x under the rounding of d*.',
            ),
            Equation(
                name='engine_gauge_check',
                display='The comparison as a gauge check  [computed]',
                latex=r'|\theta_{\rm meas}-\theta_{\rm design}|\le{\rm tol}',
                radian_form='3.836 deg deviation against a 0.027 deg tolerance: ratio 142, reject.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: engine_gauge_check(),
                display_options=['text'],
                process='3.836 deg deviation against a 0.027 deg tolerance: ratio 142, reject.',
            ),
            Equation(
                name='wankel_gear_kinematics',
                display='Wankel gear: rotor turns per shaft turn  [computed]',
                latex=r'\Delta\theta/\Delta\varphi=(R-r)/R=1/3',
                radian_form='from equal arcs; checked by moving the mechanism (contact speed 1e-10 at 1/3, 0.5 at 1/2).',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: wankel_gear_kinematics(),
                display_options=['text'],
                process='from equal arcs; checked by moving the mechanism (contact speed 1e-10 at 1/3, 0.5 at 1/2).',
            ),
            Equation(
                name='sparc_baryonic_fraction',
                display='SPARC baryonic fraction at the flat regime  [computed from data]',
                latex=r'v_{\rm bar}^2/v^2',
                radian_form='N = 97, mean 0.249, 95% interval [0.226, 0.272], p = 0.794 against 0.246.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: sparc_baryonic_fraction(),
                display_options=['text'],
                process='N = 97, mean 0.249, 95% interval [0.226, 0.272], p = 0.794 against 0.246.',
            ),
            Equation(
                name='sparc_ml_sweep',
                display='The fraction against the assumed stellar M/L  [computed from data]',
                latex=r'\langle v_{\rm bar}^2/v^2\rangle(M/L)',
                radian_form='near linear; equals 0.246 at M/L = 0.4905.',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: sparc_ml_sweep(),
                display_options=['text'],
                process='near linear; equals 0.246 at M/L = 0.4905.',
            ),
            Equation(
                name='wankel_swept_area',
                display='Wankel chamber: swept area against 3·sqrt(3)·R·E, three chambers sum to a constant  [computed]',
                latex=r'A_{\max}-A_{\min}=3\sqrt3\,R\,E',
                radian_form='flat-flank rotor on the epitrochoid housing; extrema every 270 deg (four strokes in 1080 deg); pressure waveforms are a model with assumed inputs',
                confidence='ESTABLISHED',
                code_verified=True,
                params=[],
                compute=lambda: wankel_swept_area(),
                display_options=['text'],
                process='Wankel chamber volume from the geometry; the waveform at a fixed port is in the gallery.',
            ),
        ]

    # -- Run / viewer --------------------------------------------------------

    def run(self, equation_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        eq = next((e for e in self.formulary() if e.name == equation_name), None)
        if eq is None:
            raise KeyError(f"Equation '{equation_name}' not found in {self.name} module")
        result = eq.compute(**params) if params else eq.compute()
        return {'equation': eq, 'params': params, 'result': result, 'module': self.name}

    def viewer_data(self, equation_name: str, params: Dict[str, Any],
                    display_mode: str) -> Dict[str, Any]:
        return {'text': self._format_text(equation_name, self.run(equation_name, params))}

    def _format_text(self, equation_name: str, result: Dict) -> str:
        eq = result['equation']
        r = result['result']
        if isinstance(r, dict):
            body = '\n'.join(f"      {k:<28} {v}" for k, v in r.items()
                             if not isinstance(v, (list, dict)))
            summary = '\n' + body
        elif isinstance(r, list):
            summary = f"{r[:10]}{' ...' if len(r) > 10 else ''}  (n={len(r)})"
        else:
            summary = r
        return (
            f"  {eq.display}\n"
            f"  Status: {eq.confidence}  |  Code-verified: {eq.code_verified}\n"
            f"  Radian form: {eq.radian_form}\n"
            f"  Result: {summary}"
        )

    # -- Shell commands ------------------------------------------------------

    def shell_commands(self) -> Dict[str, Any]:
        return {
            'crank':      lambda: crank_angle_deg(),
            'stokes':     lambda x: stokes_dimensionless(x),
            'tangent':    lambda x: stokes_tangent_angle_deg(x),
            'check':      lambda: crank_vs_galaxy_tangent_check(),
            'probe':      lambda: find_matching_radius(),
            'report':     lambda: full_report(),
        }
