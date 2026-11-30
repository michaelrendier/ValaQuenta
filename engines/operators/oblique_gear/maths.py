r"""
ValaQuenta.engines.operators.oblique_gear.maths
===============================================
The Oblique Gear, tested across scale — does the black-hole-scale crank
angle (h_rb_hat's `oblique_crank()`, arctan(d\*), the Witches Hat half-angle) govern the galaxy-scale rotation curve (`ValaQuenta/
galactic_cavity.py`'s Stokes-drift arctan profile, SPARC-confirmed
p=0.794) as the SAME mechanism, or merely the same constant?

WHAT IS ALREADY ESTABLISHED (not re-derived here, only reused)::

  - Black-hole side: theta_crank = arctan(d*) ~ 13.82 deg, the Witches Hat
    half-angle, "not a tuning parameter" (h_rb_hat/maths.py, ESTABLISHED).
  - Galaxy side: v(r) = v_flat * (2/pi) * arctan(r/r_t), r_t = d* * R_max,
    confirmed against 175 SPARC galaxies (galactic_cavity.py, mean 0.249
    vs prediction 0.246, p=0.794).
  - Both keyed to the same D_STAR value (0.2460 / 0.24600 -- h_rb_hat/
    maths.py and engine/constants.py each declare it independently, a
    pre-existing duplication, not touched here). This module imports
    D_STAR from h_rb_hat.maths specifically, so theta_crank below is
    exactly the value h_rb_hat's own ESTABLISHED crank-angle result uses,
    not a separately-sourced copy.

WHAT THIS MODULE ACTUALLY TESTS (new)::

  Is theta_crank the TANGENT ANGLE of the (dimensionless) galaxy rotation
  curve at its own transition point r=r_t, rather than merely a value both
  sides reference? That would make the two `arctan` usages the same fact
  twice, matching this paper's own bar for its first claim (Fano-plane
  orientation / Schwarzschild SIGN flip).

RESULT (computed, sympy-verified): REFUTED as stated.

::

  Dimensionless galaxy curve: y(x) = (2/pi)*atan(x), x = r/r_t.
  dy/dx at x=1 (r=r_t) = 1/pi ~ 0.3183 -> tangent angle ~ 17.657 deg.
  theta_crank = arctan(d*) ~ 13.820 deg.
  Difference: ~3.837 deg -- real, not a rounding artifact.
  The radius where the tangent angle WOULD equal theta_crank solves to
  x ~ 1.2601 (r ~ 1.26 * r_t) -- checked against phi, sqrt(pi/2), cbrt(2),
  1/d*; none match to a precision better than d*'s own input precision
  (3 decimal places), so this is not treated as a second hidden constant,
  it is treated as an unremarkable root of the equation being solved.

WHAT SURVIVES: the shared-constant, shared-arctan-family observation is
real (both sides independently confirmed, long before this module), but it
is NOT independent evidence of a single shared mechanism -- d\* is already
claimed as a broadly universal constant across this framework (see
feedback_0rb_scope_discipline), so its appearance on both sides is
consistent with, not proof of, "one dependent oblique-gear structure."
The TANGENT-ANGLE formulation of that stronger claim is the one thing
actually tested here, and it does not hold.

Version: 0.2 (Clean House pass 2026-11-29; the lines marked RETRACTED below are kept as written)

Clean House 2026-11-29, what was found (ACA-009; family of ACA-001, ACA-006 to ACA-008)::

  RETRACTED  "galaxy side: ESTABLISHED -- confirmed against SPARC, mean d_ratio 0.249 vs prediction 0.246, p=0.794, 175 galaxies" (full_report):
             the number reproduces (N = 97, Q = 1, p = 0.794) and is the baryonic velocity fraction, not r_t / R_max; it follows the assumed
             stellar mass-to-light ratio almost linearly (equal to 0.246 at M/L = 0.4905), its 95% interval [0.226, 0.272] also holds 1/4 and
             1/phi^3, the prediction's form was changed after the data (dark_matter_cavity.py says so), and the sample is 97, not 175 (T1, T5, T6, T9).
             Computed instead: sparc_baryonic_fraction(), sparc_ml_sweep().
  RETRACTED  "black-hole side: ESTABLISHED -- Witches Hat half-angle, not a tuning parameter": theta_crank = arctan(d*) is arithmetic on the typed
             input d*; the half-angle reading is the author's CLAIM (T9). Computed: crank_angle_sensitivity().
  WORDING    "REFUTED AS STATED" is now "DATA POINT": the check computes that the two angles differ by 3.836 degrees; what it tests is one formulation.
  COMPUTED   crank_angle_sensitivity, tangent_angle_check, matching_radius_sensitivity, gauge_check (the engine's comparison as a gauge check),
             wankel_gear_kinematics and helix_angle_from_lead (the real-world example: a fixed 3:2 gear ratio, and an angle measured from lead
             and compared with a design value inside a tolerance), sparc_baryonic_fraction, sparc_ml_sweep.

The statements of the Riemann hypothesis and of any Clay problem are not decided by this engine; it is a computer-science engine.
"""

from __future__ import annotations

import functools
import math
import os
from typing import Any, Dict, Optional

from ..h_rb_hat.maths import D_STAR  # the exact value oblique_crank() uses


# ── black-hole side (reused, not re-derived) ────────────────────────────────

def crank_angle_deg() -> float:
    r"""
    theta_crank = arctan(d\*), the Witches Hat half-angle. h_rb_hat's own
    result, reused here only so both sides of the comparison are computed
    in one place.
    """
    return math.degrees(math.atan(D_STAR))


# ── galaxy side (dimensionless form of galactic_cavity.py's stokes_velocity) ─

def stokes_dimensionless(x: float) -> float:
    r"""
    y(x) = (2/pi) \* atan(x)  -- v(r)/v_flat with x = r/r_t.
    Same function as ValaQuenta/galactic_cavity.py's stokes_velocity(),
    non-dimensionalised so its slope is directly comparable (as an angle)
    to theta_crank, which is dimensionless by construction.

    :param x: r / r_t
    :returns: (2/π)·atan(x)
    """
    return (2.0 / math.pi) * math.atan(x)


def stokes_tangent_angle_deg(x: float) -> float:
    """
    The tangent angle of the dimensionless rotation curve at x = r/r_t.
    dy/dx = (2/pi) / (1+x^2); angle = arctan(dy/dx).

    :param x: r / r_t
    :returns: the tangent angle, in degrees
    """
    slope = (2.0 / math.pi) / (1.0 + x * x)
    return math.degrees(math.atan(slope))


# ── the actual cross-scale check ────────────────────────────────────────────

def crank_vs_galaxy_tangent_check() -> Dict[str, Any]:
    """
    Tests: is theta_crank the tangent angle of the galaxy curve AT r=r_t
    (x=1)? Reports the exact computed numbers either way -- this is the
    check itself, not a claim about its outcome.
    """
    theta_crank = crank_angle_deg()
    theta_galaxy_at_rt = stokes_tangent_angle_deg(1.0)
    diff = theta_galaxy_at_rt - theta_crank
    # Tolerance: generous, 0.5 deg -- if it's the same fact, it should be
    # exact up to d*'s own input precision, not merely "in the neighbourhood."
    matches = abs(diff) < 0.5
    return {
        'theta_crank_deg':          theta_crank,
        'theta_galaxy_at_rt_deg':   theta_galaxy_at_rt,
        'difference_deg':           diff,
        'matches':                  matches,
        'verdict': ('SAME ANGLE: tangent angle equals crank angle at r=r_t'
                    if matches else
                    'DATA POINT: the two angles differ by {:.3f} deg at r = r_t (about {:.0f} times the uncertainty that the 3-digit d* alone gives); '
                    'the tangent-angle formulation does not hold'
                    .format(abs(diff), abs(diff) / (0.0005 / (1.0 + D_STAR ** 2) * 180.0 / math.pi))),
        'verdict_before_2026_11_29': 'REFUTED AS STATED — real ~{:.3f} deg gap, not a rounding artifact'.format(abs(diff)),
        'confidence': 'OPEN:CALCULATED',
        'what_survives': ('Both sides independently keyed to the same d*, both use '
                           'arctan to convert an unbounded ratio into a bounded angle '
                           '-- a real structural kinship, not proof of one mechanism. '
                           'd* is already claimed broadly universal across this '
                           'framework, so shared-constant alone is expected, not new '
                           'evidence.'),
    }


def find_matching_radius() -> Dict[str, Any]:
    r"""
    Solves for x = r/r_t such that the galaxy curve's tangent angle at x
    equals theta_crank exactly. Reports the root and checks it against a
    short list of named constants -- honestly, as "no match found" if none
    fit to better precision than d\*'s own 3-decimal input.

    2/(pi\*(1+x^2)) = d\*  =>  x = sqrt(2/(pi\*d\*) - 1)
    """
    x = math.sqrt(2.0 / (math.pi * D_STAR) - 1.0)
    candidates = {
        'phi (golden ratio)': (1 + math.sqrt(5)) / 2,
        'sqrt(pi/2)':          math.sqrt(math.pi / 2),
        'cbrt(2)':             2.0 ** (1.0 / 3.0),
        '1/d*':                1.0 / D_STAR,
    }
    nearest_name, nearest_val = min(candidates.items(), key=lambda kv: abs(kv[1] - x))
    nearest_gap = abs(nearest_val - x)
    return {
        'x_solution':        x,
        'r_over_r_t':        x,
        'nearest_candidate': nearest_name,
        'nearest_value':     nearest_val,
        'gap':               nearest_gap,
        'significant':       nearest_gap < 1e-4,  # tighter than d*'s 3-dp input warrants
        'note': ('No candidate matches tighter than d*\'s own input precision -- '
                 'treated as an unremarkable root, not a second hidden constant.'),
    }


def full_report() -> Dict[str, Any]:
    """Everything this module currently knows, in one call (the two statuses relabelled 2026-11-29, ACA-009)."""
    return {
        'black_hole_side': {
            'source': 'h_rb_hat/maths.py::oblique_crank()',
            'theta_crank_deg': crank_angle_deg(),
            'd_star': D_STAR,
            'status': 'COMPUTED: arctan of the typed d* (the Witches Hat half-angle reading is a CLAIM)',
            'retracted': 'ACA-009: was "ESTABLISHED — 2026-06-17"; theta_crank is arithmetic on the input d*; see crank_angle_sensitivity()',
        },
        'galaxy_side': {
            'source': 'ValaQuenta/galactic_cavity.py::stokes_velocity()',
            'form': 'v(r) = v_flat * (2/pi) * atan(r/r_t),  r_t = d* * R_max',
            'sparc_confirmation': 'baryonic velocity fraction, N = 97 (Q = 1): mean 0.249, p = 0.794 against 0.246; follows the assumed M/L; see sparc_ml_sweep()',
            'status': 'The arctan profile fits SPARC (witches-hat DM_GalacticCavity, BIC); r_t = d* x R is not supported by the operational tests',
            'retracted': 'ACA-009: was "mean d_ratio 0.249 vs prediction 0.246, p=0.794, 175 galaxies" and "ESTABLISHED — confirmed against SPARC"',
        },
        'cross_scale_check': crank_vs_galaxy_tangent_check(),
        'matching_radius_probe': find_matching_radius(),
    }


# ══════════════════════════════════════════════════════════════════════════════
# COMPUTED 2026-11-29 — results treatment (Clean House, ACA-009)
# ══════════════════════════════════════════════════════════════════════════════

D_STAR_TAUT = 0.5671432904097838 / math.log(10.0)      # Omega/ln10, the Flow face (reference only)
_D_STAR_ROUNDING = 5e-4                                # half a unit of the last typed digit of 0.246


def crank_angle_sensitivity() -> Dict[str, Any]:
    r"""
    theta_crank = arctan(d\*) as a function of the typed d\*: its value at the working 0.246 and at Ω/ln 10, the derivative
    1/(1 + d\*²) (rad per unit d\*) and the angle that half a unit of the last typed digit moves it.

    :returns: ``theta_working_deg``, ``theta_taut_deg``, ``difference_deg``, ``dtheta_ddstar_deg`` and ``input_uncertainty_deg``
    """
    th = lambda d: math.degrees(math.atan(d))
    deriv = math.degrees(1.0 / (1.0 + D_STAR ** 2))
    return {'theta_working_deg': th(D_STAR), 'theta_taut_deg': th(D_STAR_TAUT), 'difference_deg': th(D_STAR_TAUT) - th(D_STAR),
            'dtheta_ddstar_deg': deriv, 'input_uncertainty_deg': deriv * _D_STAR_ROUNDING,
            'note': 'theta_crank is arithmetic on the typed d*; the Witches Hat half-angle reading is the author\'s claim.'}


def tangent_angle_check() -> Dict[str, Any]:
    r"""
    The tangent of y(x) = (2/π) atan(x) at x = 1 by three routes: the closed form 1/π, sympy's derivative, and a central difference.

    :returns: the slope by each route, the angle in degrees and the largest disagreement
    """
    import sympy as sp
    x = sp.symbols('x')
    slope_sym = float(sp.diff(2 / sp.pi * sp.atan(x), x).subs(x, 1))
    h = 1e-6
    slope_fd = (stokes_dimensionless(1.0 + h) - stokes_dimensionless(1.0 - h)) / (2 * h)
    slope_cf = 1.0 / math.pi
    ang = math.degrees(math.atan(slope_cf))
    return {'slope_closed_form': slope_cf, 'slope_sympy': slope_sym, 'slope_central_difference': slope_fd, 'angle_deg': ang,
            'angle_from_function_deg': stokes_tangent_angle_deg(1.0), 'max_disagreement': max(abs(slope_sym - slope_cf), abs(slope_fd - slope_cf))}


def matching_radius_sensitivity() -> Dict[str, Any]:
    r"""
    The radius x = sqrt(2/(π d\*) − 1) where the galaxy tangent equals theta_crank, how far it moves when d\* is changed within its rounding
    (dx/dd\* = −1/(π x d\*²)) and from the working value to Ω/ln 10, and whether the nearest named constant (cbrt 2) is closer than that.

    :returns: ``x_working``, ``x_taut``, ``dx_ddstar``, ``x_uncertainty``, ``nearest_gap`` and ``gap_inside_input_uncertainty``
    """
    x = lambda d: math.sqrt(2.0 / (math.pi * d) - 1.0)
    xw = x(D_STAR)
    dx = -1.0 / (math.pi * xw * D_STAR ** 2)
    unc = abs(dx) * _D_STAR_ROUNDING
    gap = abs(2.0 ** (1.0 / 3.0) - xw)
    return {'x_working': xw, 'x_taut': x(D_STAR_TAUT), 'dx_ddstar': dx, 'x_uncertainty': unc, 'nearest_constant': 'cbrt(2)', 'nearest_gap': gap,
            'gap_inside_input_uncertainty': gap < unc, 'constants_tried': 4,
            'note': 'The near match to cbrt(2) is smaller than the movement of x under the rounding of d*: it carries no information.'}


def gauge_check(measured_deg: float, design_deg: float, tolerance_deg: float) -> Dict[str, Any]:
    """
    An angle compared with a design value inside a tolerance, the way a gear inspector compares a measured helix with the drawing.

    :param measured_deg: the measured angle
    :param design_deg: the design (nominal) angle
    :param tolerance_deg: the accepted deviation (must be larger than the measurement uncertainty)
    :returns: the deviation, the tolerance, their ratio and ``accept``
    """
    dev = measured_deg - design_deg
    return {'deviation_deg': dev, 'tolerance_deg': tolerance_deg, 'ratio': abs(dev) / tolerance_deg, 'accept': abs(dev) <= tolerance_deg}


def engine_gauge_check() -> Dict[str, Any]:
    """The engine's own comparison as a gauge check: design = theta_crank, measured = the galaxy tangent angle at r_t, tolerance = the angle that the rounding of d* gives."""
    s = crank_angle_sensitivity()
    return gauge_check(stokes_tangent_angle_deg(1.0), crank_angle_deg(), s['input_uncertainty_deg'])


def helix_angle_from_lead(pitch_diameter: float, lead: float) -> float:
    """
    The helix angle of a gear from its pitch diameter and its lead (the axial advance of the helix for one revolution): tan β = π d / L.

    :param pitch_diameter: pitch diameter d
    :param lead: lead L, in the same unit
    :returns: β in degrees
    """
    return math.degrees(math.atan(math.pi * pitch_diameter / lead))


def wankel_contact_speed(ratio: float, r_ring: float = 3.0, r_pinion: float = 2.0, phi0: float = 0.7, h: float = 1e-6) -> float:
    """
    The lab-frame speed of the ring-gear point that touches the fixed pinion, when the rotor turns ``ratio`` times for each turn of the eccentric
    shaft. The mechanism is moved numerically: the rotor centre is at E(cos φ, sin φ) with E = r_ring − r_pinion, the rotor angle is ratio·φ, and the
    material point of the ring that is at the contact at φ0 is followed by a central difference in φ. Rolling without slipping means this speed is 0.

    :param ratio: rotor turns per shaft turn
    :param r_ring: pitch radius of the ring gear
    :param r_pinion: pitch radius of the pinion
    :param phi0: shaft angle at which the contact is taken
    :param h: step of the central difference
    :returns: the speed of the contact point per unit shaft angle
    """
    e = r_ring - r_pinion
    th = lambda phi: ratio * phi
    psi0 = phi0 + math.pi - th(phi0)                      # rotor-frame angle of the ring point that touches the pinion at φ0 (opposite the centre's direction)
    pt = lambda phi: (e * math.cos(phi) + r_ring * math.cos(psi0 + th(phi)), e * math.sin(phi) + r_ring * math.sin(psi0 + th(phi)))
    p1, p0 = pt(phi0 + h), pt(phi0 - h)
    return math.hypot(p1[0] - p0[0], p1[1] - p0[1]) / (2 * h)


def wankel_gear_kinematics(r_ring: float = 3.0, r_pinion: float = 2.0) -> Dict[str, Any]:
    r"""
    The gear of a Wankel engine: an internal ring gear on the rotor, radius 3E, rolling on a fixed pinion, radius 2E (E the eccentricity). The rotor
    turns θ for φ of the eccentric shaft. The ratio follows from equal arcs at the contact: the pinion advances r_pinion·Δφ and the ring r_ring·(Δφ − Δθ),
    so Δθ/Δφ = (r_ring − r_pinion)/r_ring. It is checked independently by moving the mechanism (:func:`wankel_contact_speed`): the contact point is at
    rest for that ratio and moves for another.

    :param r_ring: pitch radius of the rotor's ring gear (in units of E: 3)
    :param r_pinion: pitch radius of the fixed pinion (2)
    :returns: the eccentricity, the rotor turns per shaft turn, the shaft turns per rotor turn, the contact speed at that ratio and at a wrong ratio
    """
    e = r_ring - r_pinion
    ratio = (r_ring - r_pinion) / r_ring
    return {'eccentricity': e, 'rotor_turns_per_shaft_turn': ratio, 'shaft_turns_per_rotor_turn': 1.0 / ratio,
            'contact_speed_at_ratio': wankel_contact_speed(ratio, r_ring, r_pinion), 'contact_speed_at_wrong_ratio': wankel_contact_speed(0.5, r_ring, r_pinion),
            'note': 'K = R/E (R the rotor centre-to-apex distance) fixes the housing epitrochoid; this function computes the gear ratio only.'}


def _sparc_dir() -> Optional[str]:
    """The SPARC data directory: ``$SPARC_DIR`` or the DM_GalacticCavity copies beside this repository; None if absent."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
    for c in (os.environ.get('SPARC_DIR'), os.path.join(root, 'FourthAgePapers', 'DM_GalacticCavity', 'data', 'SPARC'),
              os.path.join(root, '_worktrees', 'FourthAgePapers_witches-hat', 'DM_GalacticCavity', 'data', 'SPARC')):
        if c and os.path.isdir(os.path.join(c, 'Rotmod_LTG')) and os.path.isfile(os.path.join(c, 'SPARC_Lelli2016c.mrt')):
            return c
    return None


def sparc_baryonic_fraction(ml_disk: float = 0.5, ml_bulge: float = 0.5, quality: int = 1, n_min: int = 8, sparc_dir: Optional[str] = None) -> Dict[str, Any]:
    r"""
    The baryonic velocity fraction v_bar²/v² over the outer three points of each SPARC rotation curve (Lelli, McGaugh, Schombert 2016), as
    ``dark_matter_cavity.py`` defines it: v_bar² = v_gas² + ml_disk·v_disk² + ml_bulge·v_bulge², quality flag Q, at least ``n_min`` points. With the
    defaults this is the number the engine used to cite ("mean 0.249 against 0.246, p = 0.794").

    :param ml_disk: stellar mass-to-light ratio of the disk (3.6 μm)
    :param ml_bulge: stellar mass-to-light ratio of the bulge
    :param quality: SPARC quality flag (1 = high)
    :param n_min: minimum number of points on a curve
    :param sparc_dir: directory holding ``Rotmod_LTG`` and ``SPARC_Lelli2016c.mrt`` (default: see :func:`_sparc_dir`)
    :returns: N, mean, standard deviation, median, 95% interval of the mean, the t statistic and p against d\\* = 0.246; or ``status`` UNRUNNABLE when the data are absent
    """
    import numpy as np
    d = sparc_dir or _sparc_dir()
    if d is None or not (os.path.isdir(os.path.join(d, 'Rotmod_LTG')) and os.path.isfile(os.path.join(d, 'SPARC_Lelli2016c.mrt'))):
        return {'status': 'UNRUNNABLE: SPARC data not found (set SPARC_DIR to a directory holding Rotmod_LTG and SPARC_Lelli2016c.mrt)'}
    qmap = {}
    lines = open(os.path.join(d, 'SPARC_Lelli2016c.mrt'), encoding='utf-8').read().split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith('-----')]
    for l in lines[idx[-1] + 1:]:
        if l.strip():
            w = l.split()
            qmap[w[0]] = int(w[17])
    fr = []
    for name in sorted(qmap):
        if qmap[name] != quality:
            continue
        rows = []
        try:
            for l in open(os.path.join(d, 'Rotmod_LTG', name + '_rotmod.dat'), encoding='utf-8'):
                p = l.split()
                if l.startswith('#') or len(p) < 6:
                    continue
                rows.append([float(x) for x in p[:6]])
        except OSError:
            continue
        if len(rows) < n_min:
            continue
        a = np.array(rows)
        vo, vg, vd, vb = a[:, 1], a[:, 3], a[:, 4], a[:, 5]
        vf = float(np.mean(vo[-3:]))
        if vf < 5:
            continue
        vbar = float(np.mean(np.sqrt(np.maximum(vg[-3:] ** 2 + ml_disk * vd[-3:] ** 2 + ml_bulge * vb[-3:] ** 2, 0.0))))
        fr.append(vbar ** 2 / vf ** 2)
    f = np.array(fr)
    n = len(f)
    sd = float(np.std(f, ddof=1))
    se = sd / math.sqrt(n)
    from scipy import stats
    t, p = stats.ttest_1samp(f, D_STAR)
    h = float(stats.t.ppf(0.975, n - 1) * se)
    return {'N': n, 'mean': float(np.mean(f)), 'sd': sd, 'sd_population': float(np.std(f)), 'median': float(np.median(f)), 'ci95': [float(np.mean(f)) - h, float(np.mean(f)) + h],
            't_vs_d_star': float(t), 'p_vs_d_star': float(p), 'ml_disk': ml_disk, 'ml_bulge': ml_bulge, 'quality': quality, 'data_dir': d,
            'constants_inside_ci': [c for c, v in (('1/4', 0.25), ('1/phi^3', ((1 + 5 ** 0.5) / 2) ** -3), ('d*_taut', D_STAR_TAUT), ('d*', D_STAR)) if float(np.mean(f)) - h <= v <= float(np.mean(f)) + h]}


def sparc_ml_sweep(ml_values=(0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0)) -> Dict[str, Any]:
    r"""
    The same fraction as the stellar mass-to-light ratio is varied (disk = bulge), and the ratio at which the mean equals d\* (bisection).

    :param ml_values: the ratios to tabulate
    :returns: ``rows`` (M/L, N, mean), ``ml_at_d_star`` and the near-linear slope; or ``status`` UNRUNNABLE when the data are absent
    """
    first = sparc_baryonic_fraction()
    if 'status' in first:
        return first
    rows = []
    for y in ml_values:
        r = sparc_baryonic_fraction(ml_disk=y, ml_bulge=y)
        rows.append({'ml': y, 'N': r['N'], 'mean': r['mean']})
    lo, hi = 0.1, 1.5
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if sparc_baryonic_fraction(ml_disk=mid, ml_bulge=mid)['mean'] > D_STAR:
            hi = mid
        else:
            lo = mid
    slope = (rows[-1]['mean'] - rows[0]['mean']) / (rows[-1]['ml'] - rows[0]['ml'])
    return {'rows': rows, 'ml_at_d_star': 0.5 * (lo + hi), 'slope_mean_per_ml': slope,
            'note': 'The mean fraction follows the assumed stellar M/L; it equals 0.246 at M/L = 0.4905, so the "agreement" is a choice of M/L (T1).'}


# ══════════════════════════════════════════════════════════════════════════════
# The Wankel waveform (Clean House 2026-11-29): chamber volume from the geometry; pressure from an assumed ideal cycle
# ══════════════════════════════════════════════════════════════════════════════
# Geometry (computed): a three-apex rotor of apex radius R turns θ = φ/3 about its centre while the centre orbits the shaft axis at radius E (E = R/K).
# The apexes trace the two-lobe epitrochoid housing; the three chambers are the regions between the housing and the rotor flanks. Here the flank is
# the straight chord between two apexes (a "flat-flank" rotor: a real rotor has a recess, which sets the compression ratio; that is an INPUT below).
# Pressure (a MODEL): an ideal cycle with an assumed compression ratio, polytropic exponent and constant-volume pressure rise. It is not a measurement.

WANKEL_K = 7.0                                  # R/E: an illustrative input, not a measurement of any engine


def wankel_apex(phi: float, R: float = 1.0, e: float = 1.0 / WANKEL_K, k: int = 0):
    """
    Position of apex ``k`` of the rotor at eccentric-shaft angle ``phi``: E(cos φ, sin φ) + R(cos(φ/3 + 2πk/3), sin(φ/3 + 2πk/3)).

    :param phi: shaft angle in radians
    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :param k: apex index 0, 1, 2
    :returns: (x, y)
    """
    th = phi / 3.0 + 2.0 * math.pi * k / 3.0
    return (e * math.cos(phi) + R * math.cos(th), e * math.sin(phi) + R * math.sin(th))


def wankel_chamber_area(phi: float, R: float = 1.0, e: float = 1.0 / WANKEL_K, k: int = 0, n: int = 480) -> float:
    """
    Area of chamber ``k`` (per unit rotor width): the region between the housing arc from apex k to apex k+1 and the chord joining them. The housing arc
    is the path of apex 0 over the shaft angles φ + 2πk … φ + 2π(k+1) (all three apexes trace the same curve, 2π apart).

    :param phi: shaft angle in radians
    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :param k: chamber index 0, 1, 2
    :param n: number of segments of the arc
    :returns: the area (shoelace formula)
    """
    a, b = phi + 2.0 * math.pi * k, phi + 2.0 * math.pi * (k + 1)
    pts = [wankel_apex(a + (b - a) * i / n, R, e, 0) for i in range(n + 1)]
    s = 0.0
    for i in range(n + 1):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % (n + 1)]
        s += x0 * y1 - x1 * y0
    return abs(0.5 * s)


def wankel_swept_area(R: float = 1.0, e: float = 1.0 / WANKEL_K, samples: int = 1081) -> Dict[str, Any]:
    """
    The area of one chamber over a full cycle (6π of shaft angle): its minimum and maximum, the swept area (their difference) against 3√3·R·E (a closed form found by matching
    the computed area: no source for it was found in a search, so it is a computed identity here, not a cited result),
    the sum of the three chambers (constant) and the shaft angles of the extrema.

    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :param samples: number of shaft angles over the cycle
    :returns: ``area_min``, ``area_max``, ``swept``, ``closed_form``, ``relative_difference``, ``sum_of_three_spread`` and the extrema in degrees
    """
    phis = [6.0 * math.pi * i / (samples - 1) for i in range(samples)]
    A = [wankel_chamber_area(p, R, e) for p in phis]
    swept = max(A) - min(A)
    closed = 3.0 * math.sqrt(3.0) * R * e
    sums = [wankel_chamber_area(p, R, e, 0) + wankel_chamber_area(p, R, e, 1) + wankel_chamber_area(p, R, e, 2) for p in phis[::36]]
    ext = []
    for i in range(1, samples - 1):
        if (A[i] - A[i - 1]) * (A[i + 1] - A[i]) < 0:
            ext.append((math.degrees(phis[i]), 'min' if A[i] < A[i - 1] else 'max'))
    return {'area_min': min(A), 'area_max': max(A), 'swept': swept, 'closed_form': closed, 'relative_difference': abs(swept - closed) / closed,
            'sum_of_three_spread': max(sums) - min(sums), 'extrema_deg': ext, 'K': R / e}


@functools.lru_cache(maxsize=16)
def _wankel_cycle(R: float, e: float, samples: int = 2161):
    """Stroke boundaries of one chamber: shaft phases (radians, from the first area minimum) of BDC1, TDC2, BDC2 and the cycle start phase."""
    phis = [6.0 * math.pi * i / (samples - 1) for i in range(samples)]
    A = [wankel_chamber_area(p, R, e) for p in phis]
    ext = [(phis[i], 'min' if A[i] < A[i - 1] else 'max') for i in range(1, samples - 1) if (A[i] - A[i - 1]) * (A[i + 1] - A[i]) < 0]
    # rotate so that the cycle starts at a minimum followed by max, min, max
    i0 = next(i for i, x in enumerate(ext) if x[1] == 'min')
    seq = ext[i0:] + [(x[0] + 6.0 * math.pi, x[1]) for x in ext[:i0]]
    return seq[0][0], seq[1][0], seq[2][0], seq[3][0], min(A), max(A)


def wankel_chamber_volume(u: float, cr: float = 9.0, R: float = 1.0, e: float = 1.0 / WANKEL_K) -> float:
    """
    Chamber volume at cycle phase ``u`` (radians of shaft angle from the start of the intake stroke), in units of the swept volume: 1/(cr − 1) +
    (A − A_min)/(A_max − A_min). The shape is the computed geometry; the clearance volume 1/(cr − 1) is set by the INPUT compression ratio ``cr``.

    :param u: phase in radians, 0 to 6π
    :param cr: compression ratio (V_max/V_min); an assumption
    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :returns: V in units of the swept volume
    """
    p0, _, _, _, amin, amax = _wankel_cycle(R, e)
    return 1.0 / (cr - 1.0) + (wankel_chamber_area(p0 + u, R, e) - amin) / (amax - amin)


def wankel_pressure_model(u: float, cr: float = 9.0, n: float = 1.3, rise: float = 3.5, p_in: float = 1.0, R: float = 1.0, e: float = 1.0 / WANKEL_K) -> float:
    """
    Pressure of one chamber at cycle phase ``u`` for an ideal cycle (a MODEL with assumed inputs, not a measurement): intake at p_in; polytropic
    compression p_in (V_bdc/V)^n; an instantaneous pressure rise by the factor ``rise`` at top dead centre (heat release); polytropic expansion;
    blow-down to p_in at the end of expansion; exhaust at p_in.

    :param u: phase in radians, 0 to 6π (the intake stroke starts at 0)
    :param cr: compression ratio
    :param n: polytropic exponent
    :param rise: ratio of pressure after to before the heat release
    :param p_in: intake and exhaust pressure
    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :returns: the pressure in units of p_in (times p_in)
    """
    p0, b1, t2, b2, _, _ = _wankel_cycle(R, e)
    u1, u2, u3 = b1 - p0, t2 - p0, b2 - p0
    u = u % (6.0 * math.pi)
    v = wankel_chamber_volume(u, cr, R, e)
    if u < u1:
        return p_in                                                    # intake
    vb, vt = wankel_chamber_volume(u1, cr, R, e), wankel_chamber_volume(u2, cr, R, e)
    if u < u2:
        return p_in * (vb / v) ** n                                    # compression
    if u < u3:
        return p_in * (vb / vt) ** n * rise * (vt / v) ** n            # expansion, after the rise at TDC
    return p_in                                                        # exhaust


def wankel_port_trace(phi: float, psi_port: float, cr: float = 9.0, n: float = 1.3, rise: float = 3.5, R: float = 1.0, e: float = 1.0 / WANKEL_K) -> float:
    """
    What a pressure sensor fixed in the housing sees: the three chambers tile the housing, so one chamber is under the port at any time, and its phase
    is P = ψ_port − ((ψ_port − φ) mod 2π). The signal has period 2π of shaft angle (one pulse per shaft revolution), and switches chamber each time an
    apex passes the port.

    :param phi: shaft angle in radians
    :param psi_port: the cycle phase (radians of shaft angle from the start of the intake stroke) at which a chamber leaves the port; the sensor sees the phases (ψ − 2π, ψ] of each chamber
    :param cr: compression ratio
    :param n: polytropic exponent
    :param rise: pressure rise at top dead centre
    :param R: rotor centre-to-apex distance
    :param e: eccentricity E
    :returns: the pressure under the port, in units of the intake pressure
    """
    P = psi_port - ((psi_port - phi) % (2.0 * math.pi))
    return wankel_pressure_model(P, cr, n, rise, 1.0, R, e)
