"""Specimen tests for ACA-022 (tier9_chem / DeriveCancerDrugs): what the retracted claims computed, and that the replacements follow their input."""
import importlib.util
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-022_tier9_chem_cancer_claims", "tier9_chem_maths_v0.100_as_found.py")


def _old():
    spec = importlib.util.spec_from_file_location("aca022_tier9_old", ARCH)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_specimen_the_helix_sentence_contradicted_its_own_flag():
    r = _old().cosic_eiip()["dna_resonance"]
    assert r["matches_helix"] is False and "IS its own resonance" in r["reading"]
    from ValaQuenta.engines.chemistry.tier9_chem import maths as M
    new = M.cosic_eiip()["dna_resonance"]
    assert new["matches_helix"] is False and "match = False" in new["reading"] and "IS its own resonance" in new["reading_retracted"]


def test_the_periodogram_follows_its_input():
    from ValaQuenta.engines.chemistry.tier9_chem import maths as M
    assert M.eiip_periodogram("ATGC" * 3)["dominant_period"] == 4.0
    ten = "ATGCCGTAAG"
    r = M.eiip_periodogram(ten * 4)
    assert abs(r["dominant_freq"] * 10 - round(r["dominant_freq"] * 10)) < 1e-9      # a multiple of the 10-base repeat frequency
    assert M.eiip_periodogram("ATGCCGTAAGAT" * 4)["dominant_freq"] != r["dominant_freq"]


def test_specimen_brim_restored_is_true_for_every_vector():
    from ValaQuenta.engines.chemistry.tier9_chem import maths as M
    r = M.conformal_inversion_identity(n_vectors=200, seed=3)
    assert r["fraction_passing"] == 1.0 and r["max_deviation"] < 1e-9
    old = _old().drug_targeting()["inversion"]
    assert old["brim_restored"] is True
    # the same check with a different "cancer": still True, so it carries no information
    assert M.conformal_inversion_identity(n_vectors=50, seed=99)["fraction_passing"] == 1.0


def test_specimen_the_zero_mapping_lands_near_a_zero_for_most_bins():
    """gamma_mapped = 2 pi x (the DFT bin) in the retracted code; the distance to the nearest of the first 30 zeros for bins 3..12 has median about 0.46."""
    import mpmath as mp
    zs = [float(mp.zetazero(n).imag) for n in range(1, 31)]
    d = sorted(min(abs(2 * math.pi * k - z) for z in zs) for k in range(3, 13))
    median = (d[4] + d[5]) / 2
    assert 0.3 < median < 0.6
    assert sum(x < 0.15 for x in d) >= 2          # a distance of 0.12 occurs for several bins: it is not a finding


def test_the_unsupported_status_strings_are_withdrawn_and_kept():
    from ValaQuenta.engines.chemistry.tier9_chem import maths as M
    table = M.drug_targeting()["drug_table"]
    assert all(row["status"].startswith("NOT ESTABLISHED") for row in table)
    assert any("Herceptin works" in row["status_retracted"] for row in table)
    assert "ESTABLISHED" not in M.drug_targeting()["confidence"]
    assert "retracted" in M.hydro_radiolysis_chromatography()
