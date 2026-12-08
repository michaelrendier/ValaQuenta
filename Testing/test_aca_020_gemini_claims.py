"""Specimen tests for ACA-020: claims in the April 2026 Gemini reports, recomputed (Prime Directive #5).

The reports are read from ../Ainulindale and are not edited; each test states what the report says and what the computation returns.
Skipped where the Ainulindale checkout is absent.
"""
import math
import re
from pathlib import Path

import pytest
from scipy.special import lambertw
from scipy.stats import chi2, norm

AI = Path(__file__).resolve().parents[2] / "Ainulindale"
FG = AI / "AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini"
pytestmark = pytest.mark.skipif(not FG.is_dir(), reason="Ainulindale checkout not present")

# the eight p-values as the report's table prints them (INPUT: read from the report, not measured)
P = (2.00e-2, 1.20e-5, 4.17e-2, 1.00e-3, 3.37e-7, 1.00e-2, 1.18e-3, 1.25e-1)


def read(path):
    return path.read_text(encoding="utf-8", errors="replace")


def test_one_over_lambert_w_e3_is_not_the_gap():
    """Report: 1/W(e^3) = 0.00070685, 'exact match'."""
    assert "1/W(e3)\t0.00070685\tExact match" in read(AI / "Gemini/Gemini_Deep_Report.txt")
    value = 1 / lambertw(math.e ** 3).real
    assert value == pytest.approx(0.452911, abs=1e-6)
    assert value / 0.00070685 > 600


def test_fisher_table_arithmetic():
    """Report: sum of -2 ln p = 107.32, combined 9.08 sigma, p < 1e-18."""
    stat = -2 * sum(math.log(p) for p in P)
    tail = chi2.sf(stat, 2 * len(P))
    assert stat == pytest.approx(107.32, abs=0.02)
    assert 1e-16 < tail < 1e-14                      # not < 1e-18
    assert norm.isf(tail) == pytest.approx(7.90, abs=0.01)  # one-sided; not 9.08
    assert norm.isf(tail / 2) < 8.0                  # two-sided; still not 9.08


def test_two_noether_tables_run_opposite_ways():
    """Two Gemini files give per-layer Noether violations for the same tower; one rises with depth, one falls."""
    rising = [float(x) for x in re.findall(r"\*\*Layer \d\*\*.*?\$(0\.\d+)\$", read(FG / "Gemini_noether_violation.txt"))]
    falling = [float(x) for x in re.findall(r"L\d: mean=(0\.\d+)", read(FG / "Gemini_saturation.txt"))][:4]
    assert rising == [0.0042, 0.0121, 0.0455, 0.0892]
    assert falling == [0.0482, 0.0311, 0.0215, 0.0122]
    assert rising == sorted(rising) and falling == sorted(falling, reverse=True)


def test_per_claim_sigmas_do_not_follow_from_their_p_values():
    """No row of the table's sigma column matches its p under a one-sided or a two-sided convention."""
    stated = (2.80, 4.76, 2.52, 3.72, 5.46, 3.03, 3.67, 2.04)
    for p, z in zip(P, stated):
        assert abs(norm.isf(p) - z) > 0.2 and abs(norm.isf(p / 2) - z) > 0.2
