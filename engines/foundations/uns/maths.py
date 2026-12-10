r"""
ValaQuenta.engines.foundations.uns.maths
========================================
Universal Native Space (UNS): the arena, as a coordinate system.

A point of the arena is a distance and two angles.  This module defines the coordinates and the maps between them; it does not classify equations and
it does not decide what an equation "means".  What it gives a graphing calculator is a place to put points and curves, a grid, and exact conversions.

Native coordinates of a point in three dimensions::

    u      the depth: ``u = log_base(rho / unit)``, a signed number (negative inside the unit sphere); ``rho = unit * base**u`` is the radial
           magnitude and is never negative.  The centre ``rho = 0`` is the one point with no ``u`` (``u = -inf``).
    theta  the polar angle from the +z axis, ``0 <= theta <= pi``.
    phi    the azimuth, ``-pi < phi <= pi``, turning from +x towards +y.

Cartesian display coordinates are a projection out of native space: ``x = rho sin(theta) cos(phi)``, ``y = rho sin(theta) sin(phi)``, ``z = rho cos(theta)``.

The base and the unit are parameters (:class:`Arena`), not constants of the maths.  Changing the base multiplies ``u`` by a constant and changes no angle: that is
tested in :func:`base_invariance`, not assumed.

A curve that lies in a plane is *flat*.  The arena shows a flat curve as it is: :func:`from_complex` places the point ``z = x + i y`` on the equatorial plane
(``theta = pi/2``, ``phi = arg z``).  Nothing here lifts a flat curve into a third axis.

Higher dimensions: :func:`to_hyperspherical` and :func:`from_hyperspherical` give the same construction in n dimensions (a distance and n-1 angles); the
n = 3 case is the polar angle and azimuth above (tested in ``tests/test_uns.py``).

Labels: ESTABLISHED coordinate geometry; the numbers printed are :CALCULATED here (every function is checked against an independent computation in
``tests/test_uns.py``).

Version: 0.1 (2026-12-10)
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

PI = math.pi
TWO_PI = 2.0 * math.pi


@dataclass(frozen=True)
class Arena:
    """The two conventions of the radial coordinate: the base of the logarithm and the unit length.

    :param base: base of the logarithm that turns the radial magnitude into the depth ``u`` (the record's UNS uses 10: decades)
    :param unit: the radial magnitude at which ``u = 0``
    """
    base: float = 10.0
    unit: float = 1.0

    def __post_init__(self):
        if not (self.base > 0 and self.base != 1.0):
            raise ValueError("base must be positive and not 1")
        if not self.unit > 0:
            raise ValueError("unit must be positive")


DEFAULT = Arena()


def depth(rho, arena: Arena = DEFAULT):
    """The depth ``u = log_base(rho / unit)`` of a radial magnitude; ``-inf`` at the centre.

    :param rho: radial magnitude, ``>= 0`` (scalar or array)
    :param arena: base and unit
    :returns: ``u``, same shape as ``rho``
    """
    rho = np.asarray(rho, float)
    with np.errstate(divide="ignore"):
        return np.log(rho / arena.unit) / math.log(arena.base)


def magnitude(u, arena: Arena = DEFAULT):
    """The radial magnitude ``rho = unit * base**u`` of a depth; ``0`` at ``u = -inf``.

    :param u: depth (scalar or array)
    :param arena: base and unit
    :returns: ``rho``, same shape as ``u``
    """
    return arena.unit * np.power(arena.base, np.asarray(u, float))


def to_native(xyz, arena: Arena = DEFAULT) -> Dict[str, np.ndarray]:
    """Cartesian points to native coordinates.

    At the centre the depth is ``-inf`` and both angles are set to 0 (they are undefined there); on the polar axis ``phi`` is set to 0.

    :param xyz: array of shape (..., 3)
    :param arena: base and unit
    :returns: dict with arrays ``u``, ``theta``, ``phi`` and ``rho``
    """
    p = np.asarray(xyz, float)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    rho = np.sqrt(x * x + y * y + z * z)
    with np.errstate(invalid="ignore", divide="ignore"):
        theta = np.where(rho > 0, np.arccos(np.clip(np.where(rho > 0, z / np.where(rho > 0, rho, 1.0), 1.0), -1.0, 1.0)), 0.0)
    phi = np.where((x == 0) & (y == 0), 0.0, np.arctan2(y, x))
    return {"u": depth(rho, arena), "theta": theta, "phi": phi, "rho": rho}


def from_native(u, theta, phi, arena: Arena = DEFAULT) -> np.ndarray:
    """Native coordinates to Cartesian points.

    :param u: depth (``-inf`` gives the centre)
    :param theta: polar angle
    :param phi: azimuth
    :param arena: base and unit
    :returns: array of shape (..., 3)
    """
    rho = magnitude(u, arena)
    theta = np.asarray(theta, float)
    phi = np.asarray(phi, float)
    st = np.sin(theta)
    return np.stack([rho * st * np.cos(phi), rho * st * np.sin(phi), rho * np.cos(theta)], axis=-1)


def from_complex(z, arena: Arena = DEFAULT) -> Dict[str, np.ndarray]:
    """A flat point ``z = x + i y``: the equatorial plane of the arena (``theta = pi/2``, ``phi = arg z``, ``u`` from ``|z|``).

    :param z: complex number or array
    :param arena: base and unit
    :returns: dict with arrays ``u``, ``theta``, ``phi``, ``rho`` and ``xyz``
    """
    z = np.asarray(z, complex)
    rho = np.abs(z)
    phi = np.where(z == 0, 0.0, np.angle(z))
    u = depth(rho, arena)
    theta = np.full(rho.shape, PI / 2)
    return {"u": u, "theta": theta, "phi": phi, "rho": rho, "xyz": np.stack([z.real, z.imag, np.zeros(rho.shape)], axis=-1)}


def to_complex(u, phi, arena: Arena = DEFAULT) -> np.ndarray:
    """The inverse of :func:`from_complex`: the point of the equatorial plane at depth ``u`` and azimuth ``phi``.

    :param u: depth
    :param phi: azimuth
    :param arena: base and unit
    :returns: complex array
    """
    return magnitude(u, arena) * np.exp(1j * np.asarray(phi, float))


def unwrap_azimuth(phi) -> np.ndarray:
    """Make an azimuth sequence continuous along a curve (remove the jumps of 2 pi), so a line is not drawn across the branch cut.

    :param phi: azimuths in order along the curve
    :returns: the continuous azimuth (it may leave ``(-pi, pi]``)
    """
    return np.unwrap(np.asarray(phi, float))


def _chain(n: int) -> List[int]:
    """The order in which the axes are peeled off: x_n first, then x_(n-1) ... x_3, and the pair (x_1, x_2) last (so n = 3 is polar from +z, then azimuth)."""
    return list(range(n - 1, 1, -1)) + [0, 1]


def to_hyperspherical(x) -> Dict[str, np.ndarray]:
    """Cartesian points in n dimensions to a distance and n-1 angles.

    ``x_n = rho cos(a_1)``, ``x_(n-1) = rho sin(a_1) cos(a_2)``, ..., ``x_3 = rho sin(a_1)...sin(a_(n-3)) cos(a_(n-2))`` and the last pair
    ``(x_1, x_2) = rho sin(a_1)...sin(a_(n-2)) (cos(a_(n-1)), sin(a_(n-1)))``.  The first n-2 angles lie in ``[0, pi]`` and the last in ``(-pi, pi]``.
    For n = 3 this is the polar angle from +z and the azimuth of :func:`to_native` (tested); for n = 2 it is the azimuth alone.

    :param x: array of shape (..., n), n >= 2
    :returns: dict with ``rho`` of shape (...) and ``angles`` of shape (..., n-1)
    """
    x = np.asarray(x, float)
    n = x.shape[-1]
    if n < 2:
        raise ValueError("n must be at least 2")
    y = x[..., _chain(n)]
    rho = np.sqrt((y * y).sum(axis=-1))
    ang = np.zeros(y.shape[:-1] + (n - 1,))
    tail = np.sqrt(np.cumsum((y * y)[..., ::-1], axis=-1))[..., ::-1]      # tail[..., k] = |y_k .. y_n|
    for k in range(n - 2):
        ang[..., k] = np.where(tail[..., k] > 0, np.arccos(np.clip(y[..., k] / np.where(tail[..., k] > 0, tail[..., k], 1.0), -1, 1)), 0.0)
    ang[..., n - 2] = np.arctan2(y[..., n - 1], y[..., n - 2])
    return {"rho": rho, "angles": ang}


def from_hyperspherical(rho, angles) -> np.ndarray:
    """The inverse of :func:`to_hyperspherical`.

    :param rho: distances, shape (...)
    :param angles: angles, shape (..., n-1)
    :returns: Cartesian points, shape (..., n)
    """
    rho = np.asarray(rho, float)
    a = np.asarray(angles, float)
    n = a.shape[-1] + 1
    y = np.zeros(a.shape[:-1] + (n,))
    s = np.ones(rho.shape)
    for k in range(n - 1):
        y[..., k] = rho * s * np.cos(a[..., k])
        s = s * np.sin(a[..., k])
    y[..., n - 1] = rho * s
    out = np.zeros_like(y)
    out[..., _chain(n)] = y
    return out


def roundtrip_error(n_points: int = 2000, seed: int = 1, arena: Arena = DEFAULT) -> Dict[str, float]:
    """Cartesian to native and back, and native to Cartesian and back, on random points plus the awkward ones (centre, both poles, the axes).

    :param n_points: number of random points
    :param seed: random seed
    :param arena: base and unit
    :returns: dict of the largest errors found
    """
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(n_points, 3)) * np.power(10.0, rng.uniform(-4, 4, size=(n_points, 1)))
    special = np.array([[0, 0, 0], [0, 0, 1], [0, 0, -2], [3, 0, 0], [0, -5, 0], [-1, 0, 0], [1e-300, 0, 0]], float)
    pts = np.vstack([pts, special])
    n = to_native(pts, arena)
    back = from_native(n["u"], n["theta"], n["phi"], arena)
    err_c = float(np.max(np.linalg.norm(back - pts, axis=1) / np.maximum(np.linalg.norm(pts, axis=1), 1e-300)))
    th = rng.uniform(0, PI, n_points)
    ph = rng.uniform(-PI, PI, n_points)
    uu = rng.uniform(-6, 6, n_points)
    xyz = from_native(uu, th, ph, arena)
    m = to_native(xyz, arena)
    return {"cartesian_relative": err_c, "u": float(np.max(np.abs(m["u"] - uu))), "theta": float(np.max(np.abs(m["theta"] - th))),
            "phi": float(np.max(np.abs(np.angle(np.exp(1j * (m["phi"] - ph)))))), "points": int(len(pts))}


def hyperspherical_roundtrip(max_n: int = 8, n_points: int = 500, seed: int = 2) -> Dict[int, float]:
    """The largest round-trip error of the n-dimensional construction for n = 2 .. max_n.

    :param max_n: largest dimension
    :param n_points: random points per dimension
    :param seed: random seed
    :returns: dict mapping n to the largest relative error
    """
    rng = np.random.default_rng(seed)
    out = {}
    for n in range(2, max_n + 1):
        x = rng.normal(size=(n_points, n)) * np.power(10.0, rng.uniform(-3, 3, size=(n_points, 1)))
        h = to_hyperspherical(x)
        back = from_hyperspherical(h["rho"], h["angles"])
        out[n] = float(np.max(np.linalg.norm(back - x, axis=1) / np.linalg.norm(x, axis=1)))
    return out


# --------------------------------------------------------------------------------------------------------------------------- the functions on one plane
def _exp(x):
    return math.exp(x) if x < 50 else float("nan")


def _log(x):
    return math.log(x) if x > 0 else float("nan")


def _sqrt(x):
    return math.sqrt(x) if x >= 0 else float("nan")


def _recip(x):
    return 1.0 / x if x != 0 else float("nan")


#: the ten curves of the author's graph (eight functions and the lines y = 0 and y = 1): name, function
FUNCTIONS: List[Tuple[str, Callable[[float], float]]] = [
    ("e^x", _exp), ("ln x", _log), ("x^2", lambda x: x * x), ("sqrt x", _sqrt), ("x + 1", lambda x: x + 1.0),
    ("sin x", math.sin), ("cos x", math.cos), ("1/x", _recip), ("0", lambda x: 0.0), ("1", lambda x: 1.0),
]
#: the plotting window of the author's graph
WINDOW = (-3.0, 6.0, -3.0, 11.0)


def curve_segments(f: Callable[[float], float], n: int = 2400, window=WINDOW, jump: float = 40.0) -> List[np.ndarray]:
    """Sample ``y = f(x)`` over the window and cut the curve where it is undefined, leaves the window's height range, or jumps (a pole).

    :param f: function of one real variable (``nan`` where undefined)
    :param n: number of intervals in x
    :param window: ``(xmin, xmax, ymin, ymax)``; points with y outside ``[ymin, ymax]`` are dropped
    :param jump: a step in y larger than this starts a new segment
    :returns: list of arrays of shape (m, 2) holding ``(x, y)``
    """
    xmin, xmax, ymin, ymax = window
    segs, cur = [], []
    for i in range(n + 1):
        x = xmin + (xmax - xmin) * i / n
        v = f(x)
        ok = v == v and ymin <= v <= ymax
        if ok and cur and abs(v - cur[-1][1]) > jump:
            segs.append(np.array(cur)); cur = []
        if ok:
            cur.append((x, v))
        elif cur:
            segs.append(np.array(cur)); cur = []
    if cur:
        segs.append(np.array(cur))
    return [s for s in segs if len(s) > 1]


def place_flat_curves(arena: Arena = DEFAULT, n: int = 2400, window=WINDOW) -> Dict[str, List[Dict[str, np.ndarray]]]:
    """Place every curve of :data:`FUNCTIONS` in the arena as a flat curve: ``z = x + i f(x)`` on the equatorial plane.

    :param arena: base and unit
    :param n: samples per curve
    :param window: plotting window
    :returns: dict name -> list of segments, each a dict of ``x``, ``y``, ``u``, ``theta``, ``phi`` (azimuth made continuous), ``rho``
    """
    out = {}
    for name, f in FUNCTIONS:
        segs = []
        for s in curve_segments(f, n, window):
            nat = from_complex(s[:, 0] + 1j * s[:, 1], arena)
            segs.append({"x": s[:, 0], "y": s[:, 1], "u": nat["u"], "theta": nat["theta"], "phi": unwrap_azimuth(nat["phi"]), "rho": nat["rho"]})
        out[name] = segs
    return out


def crossings(window=WINDOW, n: int = 2400) -> List[Dict[str, object]]:
    """Every crossing and tangent touch of two curves of :data:`FUNCTIONS` inside the window, polished by bisection on ``f_a - f_b``.

    A sign change of ``f_a - f_b`` between neighbouring samples is refined to the root; a pole (a sign change with a huge step) is rejected by checking the
    residual; a tangent touch is a sample where ``|f_a - f_b|`` is a local minimum below 1e-5 with no sign change, refined by ternary search and kept only if
    the minimum is below 1e-12.

    :param window: ``(xmin, xmax, ymin, ymax)``
    :param n: number of intervals in x
    :returns: list of dicts ``a``, ``b``, ``x``, ``y``, ``residual`` sorted by x
    """
    xmin, xmax, ymin, ymax = window
    xs = [xmin + (xmax - xmin) * i / n for i in range(n + 1)]
    found = []
    for (na, fa), (nb, fb) in itertools.combinations(FUNCTIONS, 2):
        d = [fa(x) - fb(x) for x in xs]
        for i in range(n):
            a, b = d[i], d[i + 1]
            if a != a or b != b or abs(a) > 1e3 or abs(b) > 1e3:
                continue
            if a == 0:
                x = xs[i]
                if ymin <= fa(x) <= ymax:
                    found.append({"a": na, "b": nb, "x": x, "y": fa(x), "residual": 0.0})
            elif a * b < 0:
                lo, hi = xs[i], xs[i + 1]
                for _ in range(60):
                    m = (lo + hi) / 2
                    dm = fa(m) - fb(m)
                    if dm != dm:
                        break
                    if (fa(lo) - fb(lo)) * dm <= 0:
                        hi = m
                    else:
                        lo = m
                x = (lo + hi) / 2
                res = abs(fa(x) - fb(x))
                y = fa(x)
                if res <= 1e-6 and ymin <= y <= ymax:
                    found.append({"a": na, "b": nb, "x": x, "y": y, "residual": res})
        for i in range(1, n):
            a, b, c = d[i - 1], d[i], d[i + 1]
            if any(v != v for v in (a, b, c)):
                continue
            if abs(b) < 1e-5 and abs(b) <= abs(a) and abs(b) <= abs(c) and a * c >= 0 and a * b > 0:
                lo, hi = xs[i - 1], xs[i + 1]
                for _ in range(100):                      # ternary search for the minimum of |f_a - f_b| (a tangent touch is a double root)
                    m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
                    if abs(fa(m1) - fb(m1)) <= abs(fa(m2) - fb(m2)):
                        hi = m2
                    else:
                        lo = m1
                x = (lo + hi) / 2
                y = fa(x)
                if abs(fa(x) - fb(x)) < 1e-12 and ymin <= y <= ymax:
                    found.append({"a": na, "b": nb, "x": x, "y": y, "residual": abs(fa(x) - fb(x))})
    found.sort(key=lambda r: (r["x"], r["a"], r["b"]))
    out = []
    for r in found:
        if not any(abs(r["x"] - q["x"]) < 1e-4 and r["a"] == q["a"] and r["b"] == q["b"] for q in out):
            out.append(r)
    return out


def crossing_native(window=WINDOW, arena: Arena = DEFAULT) -> List[Dict[str, object]]:
    """The crossings of :func:`crossings`, each with its native coordinates in the arena.

    :param window: plotting window
    :param arena: base and unit
    :returns: list of dicts with ``a``, ``b``, ``x``, ``y``, ``u``, ``theta``, ``phi``, ``rho``
    """
    out = []
    for c in crossings(window):
        n = from_complex(complex(c["x"], c["y"]), arena)
        out.append(dict(c, u=float(n["u"]), theta=float(n["theta"]), phi=float(n["phi"]), rho=float(n["rho"])))
    return out


def shells(arena: Arena = DEFAULT, u_min: int = -3, u_max: int = 1) -> List[Dict[str, float]]:
    """The radial shells at integer depths: one sphere per ``u`` from ``u_min`` to ``u_max``.

    :param arena: base and unit
    :param u_min: smallest integer depth
    :param u_max: largest integer depth
    :returns: list of dicts ``u`` and ``rho``
    """
    return [{"u": float(k), "rho": float(magnitude(k, arena))} for k in range(u_min, u_max + 1)]


def base_invariance(bases: Sequence[float] = (10.0, math.e, 2.0, math.pi, (1 + 5 ** 0.5) / 2), n: int = 600) -> Dict[str, object]:
    """Change the base (and the unit) and see what moves.

    The angles and the Cartesian placement of every curve must be identical for every base and unit; the depth ``u`` must change by exactly the factor
    ``ln(10)/ln(base)`` (plus the shift from the unit); the number of crossings must be the same.  Nothing is fitted: the comparison is between two
    independently computed placements.

    :param bases: bases to compare against base 10
    :param n: samples per curve
    :returns: dict with the largest differences found and the crossing counts
    """
    ref = place_flat_curves(Arena(10.0, 1.0), n)
    worst = {"theta": 0.0, "phi": 0.0, "xy": 0.0, "u_scale": 0.0}
    for b in bases:
        for unit in (1.0, math.pi):
            ar = Arena(b, unit)
            cur = place_flat_curves(ar, n)
            for name in ref:
                for s0, s1 in zip(ref[name], cur[name]):
                    worst["theta"] = max(worst["theta"], float(np.max(np.abs(s0["theta"] - s1["theta"]))))
                    worst["phi"] = max(worst["phi"], float(np.max(np.abs(s0["phi"] - s1["phi"]))))
                    worst["xy"] = max(worst["xy"], float(np.max(np.abs(s0["x"] - s1["x"]))), float(np.max(np.abs(s0["y"] - s1["y"]))))
                    mask = np.isfinite(s0["u"]) & np.isfinite(s1["u"])
                    pred = (s0["u"][mask] * math.log(10.0) - math.log(unit)) / math.log(b)
                    worst["u_scale"] = max(worst["u_scale"], float(np.max(np.abs(pred - s1["u"][mask]))) if mask.any() else 0.0)
    return {"bases": list(bases), "largest_difference": worst, "crossings": len(crossings())}
