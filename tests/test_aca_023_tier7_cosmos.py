"""Specimen tests for ACA-023 (tier7_cosmos)."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-023_tier7_cosmos", "tier7_cosmos_maths_as_found.py")


def _old():
    spec = importlib.util.spec_from_file_location("aca023_tier7_old", ARCH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_the_sparc_dictionary_was_typed():
    import inspect
    old = _old()
    r = old.dark_matter_geometry()["sparc"]
    assert r["zero_free_params"] is True and r["n_galaxies"] == 175 and r["observed_mean"] == 0.57
    src = inspect.getsource(old.dark_matter_geometry)
    assert "sparc_obs_ratio  = 0.57   # observed mean" in src          # a typed constant, no data read
    from ValaQuenta.engines.physics.tier7_cosmos import maths as M
    new = M.dark_matter_geometry()
    assert "NOT COMPUTED HERE" in new["sparc"]["status"] and new["sparc_retracted"]["zero_free_params"] is True
    assert new["retracted"]["entry"] == "ACA-023"


def test_specimen_the_degeneracy_is_not_the_algebra_dimension():
    old = _old().hydrogen_spectral_cd()
    n_sq = [d["n_squared"] for d in old["degeneracy"]]
    cd_dim = [s["dim"] for s in old["cd_strata"]]
    assert n_sq == [1, 4, 9, 16, 25] and cd_dim == [1, 2, 4, 8, 16] and n_sq != cd_dim
    # the "bridge" is the ratio that makes the BK ground state equal the Rydberg energy: it follows d* one for one
    r = old["rydberg"]
    assert abs(r["bridge_eV_per_BK"] * r["bk_ground_state"] - 13.6057) < 1e-3


def test_specimen_the_noether_status_was_a_literal():
    old = _old().flt_noether_deepened()
    row = [x for x in old["four_theorems"] if x["theorem"].startswith("Noether")][0]
    assert row["status"] == "ESTABLISHED (in code)" and "4.6M" in row["content"]
    from ValaQuenta.engines.physics.tier7_cosmos import maths as M
    new = [x for x in M.flt_noether_deepened()["four_theorems"] if x["theorem"].startswith("Noether")][0]
    assert new["status"].startswith("NOT ESTABLISHED")


def test_every_report_function_carries_the_label():
    from ValaQuenta.engines.physics.tier7_cosmos import maths as M
    import inspect
    labelled = [n for n, f in vars(M).items() if inspect.isfunction(f) and getattr(f, "aca_kind", None)]
    assert len(labelled) >= 21
    assert M.hydrogen_spectral_cd()["aca_kind"]["kind"] == "REPORT WITH NARRATIVE"
