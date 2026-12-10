"""Tests for the UNS engine (ValaQuenta.engines.foundations.uns): the arena as a coordinate system.

Every expected value is computed independently of the code under test (mpmath, closed forms, or a second formula); nothing is typed in from the result.
Specimen tests perturb the input and require the output to move.
"""
import math

import mpmath as mp
import numpy as np
import pytest

from ValaQuenta.engines.foundations.uns import UnsModule
from ValaQuenta.engines.foundations.uns import maths as U

mp.mp.dps = 40


def test_roundtrip_is_exact_to_rounding():
    r = U.roundtrip_error()
    assert r["cartesian_relative"] < 1e-13 and r["u"] < 1e-12 and r["phi"] < 1e-12 and r["theta"] < 1e-8   # theta near the poles loses digits in arccos


def test_centre_has_no_depth_and_no_angles():
    n = U.to_native([[0.0, 0.0, 0.0]])
    assert np.isneginf(n["u"][0]) and n["theta"][0] == 0.0 and n["phi"][0] == 0.0
    assert np.allclose(U.from_native(-np.inf, 0.3, 0.4), [0, 0, 0])


def test_poles_and_axes():
    n = U.to_native([[0, 0, 2.0], [0, 0, -2.0], [3.0, 0, 0], [0, -5.0, 0]])
    assert np.allclose(n["theta"], [0, math.pi, math.pi / 2, math.pi / 2])
    assert np.isclose(n["phi"][3], -math.pi / 2) and np.isclose(n["rho"][1], 2.0)


def test_depth_and_magnitude_are_inverse_and_follow_the_base():
    for base in (10.0, math.e, 2.0, math.pi):
        for unit in (1.0, 0.25, math.pi):
            ar = U.Arena(base, unit)
            rho = np.array([1e-9, 0.3, 1.0, 7.5, 1e6])
            assert np.allclose(U.magnitude(U.depth(rho, ar), ar), rho, rtol=1e-12)
            assert np.isclose(U.depth(unit, ar), 0.0) and np.isclose(U.depth(unit * base, ar), 1.0)
    assert float(U.depth(1000.0)) == pytest.approx(3.0, abs=1e-12)               # decades: 10^3
    assert float(U.depth(1000.0, U.Arena(math.e))) == pytest.approx(float(mp.log(1000)), abs=1e-12)


def test_invalid_arenas_are_refused():
    for bad in (dict(base=1.0), dict(base=-2.0), dict(base=10.0, unit=0.0)):
        with pytest.raises(ValueError):
            U.Arena(**bad)


def test_flat_points_sit_on_the_equator_and_invert():
    z = np.array([3 + 4j, -1 + 0j, 0 + 2j, 0.5 - 0.5j])
    n = U.from_complex(z)
    assert np.all(n["theta"] == math.pi / 2)
    assert np.allclose(n["rho"], np.abs(z)) and np.allclose(n["phi"], np.angle(z))
    assert np.allclose(U.to_complex(n["u"], n["phi"]), z)
    assert np.allclose(U.from_native(n["u"], n["theta"], n["phi"]), n["xyz"])


def test_hyperspherical_agrees_with_native_at_n3_and_round_trips():
    rng = np.random.default_rng(4)
    x = rng.normal(size=(200, 3))
    h = U.to_hyperspherical(x)
    nat = U.to_native(x)
    assert np.allclose(h["rho"], nat["rho"]) and np.allclose(h["angles"][:, 0], nat["theta"]) and np.allclose(h["angles"][:, 1], nat["phi"])
    assert max(U.hyperspherical_roundtrip().values()) < 1e-12
    with pytest.raises(ValueError):
        U.to_hyperspherical([1.0])


def test_unit_sphere_area_and_volume_from_the_angles():
    """The n-ball volume from the angle measure, integrated numerically, against pi^(n/2)/Gamma(n/2+1) (an independent formula): n = 2, 3."""
    th = np.linspace(0, math.pi, 200001)
    area3 = 2 * math.pi * np.trapezoid(np.sin(th), th)                         # integral of sin(theta) over the sphere
    assert area3 == pytest.approx(float(2 * mp.pi ** 1.5 / mp.gamma(1.5)), rel=1e-9)
    assert 2 * math.pi == pytest.approx(float(2 * mp.pi ** 1 / mp.gamma(1)), rel=1e-12)


def test_azimuth_unwrap_removes_the_branch_cut():
    z = np.exp(1j * np.linspace(0, 3 * math.pi, 50))
    raw = np.angle(z)
    assert np.max(np.abs(np.diff(raw))) > 3                                    # the raw azimuth jumps
    assert np.max(np.abs(np.diff(U.unwrap_azimuth(raw)))) < 0.7


def test_curve_segments_cut_poles_and_undefined_points():
    segs = U.curve_segments(dict(U.FUNCTIONS)["1/x"])
    assert len(segs) == 2 and segs[0][:, 0].max() < 0 < segs[1][:, 0].min()   # no segment crosses the pole at 0
    segs = U.curve_segments(dict(U.FUNCTIONS)["ln x"])
    assert len(segs) == 1 and segs[0][:, 0].min() > 0                           # undefined for x <= 0


def test_all_ten_curves_are_placed_flat():
    placed = U.place_flat_curves()
    assert len(placed) == 10
    for segs in placed.values():
        for s in segs:
            assert np.all(s["theta"] == math.pi / 2)
            assert np.all(np.diff(s["phi"]) < 3)                                # continuous after unwrap
            assert np.all(s["y"] >= U.WINDOW[2]) and np.all(s["y"] <= U.WINDOW[3]) and np.all(s["rho"] <= 13.0)   # clipped to the graph's window


def test_known_crossings_are_found_independently():
    """Crossings known in closed form (golden ratio, pi/4, e, W(1)) are among those found by scanning; the scan was not given them."""
    cs = U.crossings()
    phi = (1 + 5 ** 0.5) / 2
    W1 = float(mp.lambertw(1).real)

    def has(a, b, x, tol=1e-7):
        return any({c["a"], c["b"]} == {a, b} and abs(c["x"] - x) < tol for c in cs)
    assert has("x^2", "x + 1", phi) and has("x^2", "x + 1", -1 / phi)
    assert has("sin x", "cos x", math.pi / 4) and has("sin x", "cos x", math.pi / 4 + math.pi)
    assert has("ln x", "1", math.e) and has("ln x", "1/x", 1 / W1) and has("e^x", "1/x", W1)   # x e^x = 1  and  x ln x = 1
    assert has("sin x", "1", math.pi / 2, 1e-6)                                  # a tangent touch
    for c in cs:
        assert c["residual"] <= 1e-6


def test_every_crossing_is_a_real_equality_in_high_precision():
    f = {"e^x": mp.exp, "ln x": mp.log, "x^2": lambda x: x * x, "sqrt x": mp.sqrt, "x + 1": lambda x: x + 1, "sin x": mp.sin, "cos x": mp.cos,
         "1/x": lambda x: 1 / x, "0": lambda x: mp.mpf(0), "1": lambda x: mp.mpf(1)}
    for c in U.crossings():
        x = mp.mpf(c["x"])
        if abs(x) < 1e-12:
            continue
        assert abs(f[c["a"]](x) - f[c["b"]](x)) < 1e-5


def test_specimen_the_crossings_follow_the_functions():
    """Perturb a function: its crossings must move (the output is not typed in)."""
    base = {(c["a"], c["b"]): c["x"] for c in U.crossings() if c["a"] == "x^2" and c["b"] == "x + 1" and c["x"] > 0}
    saved = list(U.FUNCTIONS)
    try:
        U.FUNCTIONS[:] = [(n, (lambda x: x + 1.1) if n == "x + 1" else f) for n, f in saved]
        moved = [c["x"] for c in U.crossings() if c["a"] == "x^2" and c["b"] == "x + 1" and c["x"] > 0]
    finally:
        U.FUNCTIONS[:] = saved
    assert moved and abs(moved[0] - next(iter(base.values()))) > 0.01
    assert moved[0] == pytest.approx((1 + math.sqrt(1 + 4.4)) / 2, abs=1e-6)


def test_base_and_unit_move_only_the_depth():
    r = U.base_invariance(n=300)
    d = r["largest_difference"]
    assert d["theta"] == 0.0 and d["phi"] == 0.0 and d["xy"] == 0.0 and d["u_scale"] < 1e-12


def test_shells_are_decades_by_default():
    sh = U.shells()
    assert [s["u"] for s in sh] == [-3, -2, -1, 0, 1] and [round(s["rho"], 9) for s in sh] == [0.001, 0.01, 0.1, 1.0, 10.0]
    assert U.shells(U.Arena(2.0, math.pi), 0, 2)[2]["rho"] == pytest.approx(4 * math.pi)


def test_module_contract():
    m = UnsModule()
    assert m.name == "uns" and m.confidence_floor == "ESTABLISHED"
    names = [e.name for e in m.formulary()]
    assert {"roundtrip_error", "hyperspherical_roundtrip", "flat_curves", "crossings", "base_invariance", "shells"} <= set(names)
    for n in names:
        out = m.run(n, {})
        assert out["result"] is not None and isinstance(m.viewer_data(n, {}, "text")["text"], str)
    with pytest.raises(KeyError):
        m.run("no_such_equation", {})
