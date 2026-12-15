"""ACA-024: the retracted beta coefficients, and the computed ones that follow the Standard Model content."""
import importlib.util
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-024_tier6_physics_running_couplings", "tier6_physics_maths_as_found.py")


def _old():
    spec = importlib.util.spec_from_file_location("aca024_tier6_old", ARCH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_the_old_table_ran_alpha3_upward_and_printed_no_unification():
    g = _old().gauge_unification()
    rows = g["running_couplings"]
    a3 = [r["alpha_3"] for r in rows if isinstance(r["alpha_3"], float)]
    assert a3[1] > a3[0]                         # alpha_3 rose from M_Z to 1 TeV: asymptotic freedom run backwards
    assert not any(r["unified"] for r in rows)   # every printed row says not unified ...
    assert "approximate unification" in g["gut_scale"]   # ... beside a literal that says it is
    assert "('+', '-')" in g["fano_octonion"]["triples"][0]["result"]


def test_the_coefficients_are_computed_from_the_content():
    from ValaQuenta.engines.physics.tier6_physics import maths as M
    b = M.sm_beta_coefficients()
    assert (Fraction(b["b1"]), Fraction(b["b2"]), Fraction(b["b3"])) == (Fraction(41, 10), Fraction(-19, 6), Fraction(-7))
    # the output follows the content: a fourth generation shifts every b by 4/3 (a complete multiplet), a second Higgs doublet shifts b1 and b2 only
    b4 = M.sm_beta_coefficients(n_generations=4)
    assert Fraction(b4["b3"]) - Fraction(b["b3"]) == Fraction(4, 3) and Fraction(b4["b2"]) - Fraction(b["b2"]) == Fraction(4, 3)
    assert Fraction(b4["b1"]) - Fraction(b["b1"]) == Fraction(4, 3)       # (3/5) (2/3) (10/3): the same 4/3 as for b2 and b3
    h2 = M.sm_beta_coefficients(n_higgs=2)
    assert Fraction(h2["b3"]) == Fraction(b["b3"]) and Fraction(h2["b2"]) != Fraction(b["b2"]) and Fraction(h2["b1"]) != Fraction(b["b1"])


def test_the_running_goes_the_right_way_and_the_couplings_do_not_meet():
    from ValaQuenta.engines.physics.tier6_physics import maths as M
    r = M.running_couplings_one_loop()
    a = lambda i, n: r["rows"][i][n]
    assert a(1, "alpha_3") < a(0, "alpha_3") and a(1, "alpha_1") > a(0, "alpha_1") and a(1, "alpha_2") < a(0, "alpha_2")
    assert r["closest_approach"]["relative_spread"] > 0.05      # no point where they meet to better than 5 %
    assert r["log10_spread_of_crossings"] > 3                   # the pairwise crossings are more than three decades apart
    assert not any(row["unified"] for row in r["rows"])


def test_the_output_follows_the_inputs():
    from ValaQuenta.engines.physics.tier6_physics import maths as M
    base = M.running_couplings_one_loop()["crossings"]
    moved = M.running_couplings_one_loop(alpha_mz={"alpha_1": 0.0170, "alpha_2": 0.0338, "alpha_3": 0.100})["crossings"]
    assert moved["alpha_2=alpha_3"] != base["alpha_2=alpha_3"]
    assert abs(M.running_couplings_one_loop(n_generations=4)["crossings"]["alpha_1=alpha_2"] / base["alpha_1=alpha_2"] - 1) < 1e-9   # generations do not move crossings
    assert M.running_couplings_one_loop(n_higgs=2)["crossings"]["alpha_1=alpha_2"] != base["alpha_1=alpha_2"]
