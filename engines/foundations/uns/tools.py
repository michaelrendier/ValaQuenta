r"""
ValaQuenta.engines.foundations.uns.tools
========================================
Universal Native Space -- Module Tools: the registry contract (formulary, run, viewer_data, shell_commands).

The arena as a coordinate system: native coordinates (depth, polar angle, azimuth), their exact inverse, the n-dimensional form, the ten curves of the author's graph
placed as flat curves on the equatorial plane, their crossings with native coordinates, and the test that the choice of base and unit moves only the depth.
Maths in maths.py.

Version: 0.1 (2026-12-10, Full Engine Protocol)
"""

from typing import Dict, List, Any

from ....engine.registry import EquationModule, Equation
from .maths import (
    roundtrip_error,
    hyperspherical_roundtrip,
    place_flat_curves,
    crossing_native,
    base_invariance,
    shells,
    Arena,
)


def _eq(name, display, confidence, params, compute, radian_form=None):
    return Equation(name=name, display=display, latex=name, radian_form=radian_form or display, confidence=confidence, code_verified=True,
                    params=params, compute=compute, display_options=['text'], process=display)


def _flat_summary(base=10.0, unit=1.0, n=2400):
    placed = place_flat_curves(Arena(base, unit), n)
    out = {}
    for name, segs in placed.items():
        out[name] = {"segments": len(segs), "points": int(sum(len(s["x"]) for s in segs)),
                     "equatorial": bool(all((s["theta"] == s["theta"][0]).all() for s in segs))}
    return out


def _shell_table(base=10.0, unit=1.0, u_min=-3, u_max=1):
    return shells(Arena(base, unit), int(u_min), int(u_max))


class UnsModule(EquationModule):
    """Universal Native Space: the arena as a coordinate system, with flat curves placed on its equator."""

    @property
    def name(self):
        return "uns"

    @property
    def display_name(self):
        return "Universal Native Space: the arena"

    @property
    def version(self):
        return "0.1"

    @property
    def description(self):
        return (
            "A point of the arena is a depth u = log_base(rho/unit) and two angles (polar from +z, azimuth). The maps to and from Cartesian coordinates are exact; the "
            "n-dimensional form (a distance and n-1 angles) agrees with it at n = 3. A flat curve is placed on the equatorial plane (theta = pi/2, phi = arg z) and is not lifted "
            "into a third axis. The base and the unit are parameters: changing them multiplies the depth by a constant and moves no angle (tested, not assumed). The ten curves "
            "of the author's graph (eight functions and y = 0, y = 1) are placed this way and their crossings are given with native coordinates. The engine does not classify "
            "equations and does not decide what an equation means."
        )

    @property
    def confidence_floor(self):
        return "ESTABLISHED"

    def formulary(self) -> List[Equation]:
        return [
            _eq('roundtrip_error', 'Cartesian to native and back: the largest errors, including the centre, the poles and the axes', 'ESTABLISHED:CALCULATED',
                ['n_points', 'seed'], lambda n_points=2000, seed=1: roundtrip_error(n_points, seed),
                'x = rho sin(theta) cos(phi), y = rho sin(theta) sin(phi), z = rho cos(theta), rho = unit * base^u'),
            _eq('hyperspherical_roundtrip', 'The n-dimensional construction (a distance and n-1 angles): round-trip error for n = 2 .. max_n', 'ESTABLISHED:CALCULATED',
                ['max_n', 'n_points', 'seed'], lambda max_n=8, n_points=500, seed=2: hyperspherical_roundtrip(max_n, n_points, seed)),
            _eq('flat_curves', 'The ten curves of the author\'s graph as flat curves on the equatorial plane of the arena', 'ESTABLISHED:CALCULATED',
                ['base', 'unit', 'n'], lambda base=10.0, unit=1.0, n=2400: _flat_summary(base, unit, n),
                'z = x + i f(x): theta = pi/2, phi = arg z, u = log_base(|z|/unit)'),
            _eq('crossings', 'Every crossing and tangent touch of two curves inside the window, with native coordinates', 'ESTABLISHED:CALCULATED',
                ['base', 'unit'], lambda base=10.0, unit=1.0: crossing_native(arena=Arena(base, unit))),
            _eq('base_invariance', 'Change the base and the unit: the angles and the placement do not move, the depth scales by ln(10)/ln(base)', 'ESTABLISHED:CALCULATED',
                ['n'], lambda n=600: base_invariance(n=n)),
            _eq('shells', 'The radial shells at integer depths', 'ESTABLISHED:CALCULATED', ['base', 'unit', 'u_min', 'u_max'],
                lambda base=10.0, unit=1.0, u_min=-3, u_max=1: _shell_table(base, unit, u_min, u_max)),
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
            'roundtrip': lambda: roundtrip_error(),
            'crossings': lambda: crossing_native(),
            'invariance': lambda: base_invariance(),
        }
