"""Specimen tests for ACA-027 (spherical): the retracted RH chain, and what is actually computed."""
import importlib.util
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-027_spherical_rh_chain", "spherical_maths_as_found.py")


def _old():
    spec = importlib.util.spec_from_file_location("aca027_spherical_old", ARCH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_the_old_chain_ended_in_qed_with_no_zeta_zero_computed():
    r = _old().full_chain_report()
    assert "QED" in r["step_5"]["claim"] and r["wiles_connection"]["status"].startswith("ESTABLISHED")
    import inspect
    src = inspect.getsource(_old())
    assert "zetazero" not in src and "mpmath" not in src          # no zero of zeta enters the module


def test_what_is_computed_is_the_sign_change_and_the_cavity_deviation():
    from ValaQuenta.engines.physics.spherical import maths as S
    r = S.full_chain_report()
    d = r["step_4"]["data"]
    assert d["sign_change"] is True and abs(d["Y_above_equator"] + d["Y_below_equator"]) < 1e-12
    assert 20 < r["step_3"]["data"]["deviation_pct"] < 30          # the ideal cavity is 25 % from 7.83 Hz; the code says so
    assert r["step_5"]["status"] == "RETRACTED (ACA-027)" and "QED" in r["step_5"]["claim_retracted"]
    assert "OPEN" in S.j_n_mode_identification()["conclusion"]


def test_every_l_has_two_pi_periodic_harmonics_so_the_period_does_not_select_l():
    from ValaQuenta.engines.physics.spherical import maths as S
    for l in (1, 2, 3, 5):
        for phi in (0.3, 1.1):
            assert abs(S.Y_lm(l, 1, 0.7, phi) - S.Y_lm(l, 1, 0.7, phi + 2 * math.pi)) < 1e-12
