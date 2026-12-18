"""Clean House 2026-12-17: what h_rb_hat computes where its text claimed otherwise. These pin the failures."""
from ValaQuenta.engines.operators.h_rb_hat import maths as M


def test_three_phase_balance_does_not_close():
    d = M.facet_noether_current()
    assert d["balance_zero"] is False and abs(d["three_phase_balance"] + 0.82625) < 1e-9


def test_scalar_balance_does_not_depend_on_sigma():
    values = {M.sigma_rb_term(5, s, 1.0, 1.0)["balance"] for s in (0.25, 0.5, 1.0, 2.0)}
    assert len(values) == 1 and values.pop() != 0.0


def test_red_and_blue_totals_differ_at_one_half():
    assert M.sigma_rb_evaluate(0.5, 1.0, 1.0)["on_critical_line"] is False


def test_kappa_is_not_used():
    assert M.facet_general_relativity(1.0) == M.facet_general_relativity(99.0)


def test_the_weierstrass_series_has_one_pole():
    # the docstring said "poles at x = 0 and lattice points"; the four-term series is finite everywhere but 0
    for x in (0.5, 1.0, 1.31, 2.62, 5.24):
        assert M.blue_energy_weierstrass(x) < float("inf")
    assert M.blue_energy_weierstrass(0.0) == float("inf")


def test_gear_flow_volume_change_and_the_balanced_state_is_a_source():
    """The explicit gear step changes phase volume by det = prod_k (1 + g·d2_k); the balanced state has all eight pairs repelling (d2_k > 0)."""
    import random

    import numpy as np

    from ValaQuenta.engines.operators.h_rb_hat import oblique_sigma_rb as O

    r = random.Random(7)
    base = [complex(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(16)]
    b = O.balanced(base)
    d2 = [abs(b[k]) ** 2 - abs(b[k ^ 4]) ** 2 for k in O.REP]
    assert all(x > 0 for x in d2) and max(abs(t) for t in O.tilt_axis(b)[0]) < 1e-12

    g = 0.0125
    to_x = lambda p: np.array([z.real for z in p] + [z.imag for z in p])
    to_c = lambda x: [complex(x[k], x[16 + k]) for k in range(16)]
    x0, h, J = to_x(b), 1e-6, np.zeros((32, 32))
    for i in range(32):
        e = np.zeros(32)
        e[i] = h
        J[:, i] = (to_x(O.run_train(to_c(x0 + e), g, 1)) - to_x(O.run_train(to_c(x0 - e), g, 1))) / (2 * h)
    assert abs(np.linalg.det(J) - np.prod([1 + g * x for x in d2])) < 1e-6
