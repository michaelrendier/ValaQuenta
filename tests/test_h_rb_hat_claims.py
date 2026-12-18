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
