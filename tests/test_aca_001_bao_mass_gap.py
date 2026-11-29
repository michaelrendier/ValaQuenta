"""Specimen tests for ACA-001 (the retired `bao_mass_gap` engine), written 2026-11-28.

These tests load the ARCHIVED code (archive/ACA-001_bao_mass_gap/original/, byte-for-byte as it stood at commit c09f4ee^) and demonstrate how its result was
constructed.  They pin the artefact, not a physical result.  Master document: ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md.
"""
import ast
import importlib.util
import math
import os
import sys
import types

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.join(HERE, "..", "archive", "ACA-001_bao_mass_gap", "original", "modules", "bao_mass_gap")
PKG = "ValaQuenta.modules._aca001_bao_mass_gap"


@pytest.fixture(scope="module")
def old():
    """The archived module, loaded under a private package name so its relative imports (...engine, ..h_rb_hat) resolve as they did."""
    import ValaQuenta.modules  # noqa: F401
    pkg = types.ModuleType(PKG); pkg.__path__ = [ARCH]; sys.modules[PKG] = pkg
    spec = importlib.util.spec_from_file_location(PKG + ".maths", os.path.join(ARCH, "maths.py"))
    m = importlib.util.module_from_spec(spec); sys.modules[PKG + ".maths"] = m; spec.loader.exec_module(m)
    yield m
    sys.modules.pop(PKG + ".maths", None); sys.modules.pop(PKG, None)


def _names_in_assignment(path, target):
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == target for t in node.targets):
            return {n.id for n in ast.walk(node.value) if isinstance(n, ast.Name)}
    raise AssertionError(target + " not found")


def test_the_gap_is_built_from_two_constants_and_no_bao_quantity(old):
    """GAP = BAO_CEILING - BAO_FLOOR, BAO_FLOOR = D_STAR*LN10, BAO_CEILING = OMEGA_ZS: the names the 'BAO' labels sit on are the project's own constants.
    The three assignments mention no sound horizon, redshift, spectrum or correlation function (T1: the target is in the input)."""
    path = os.path.join(ARCH, "maths.py")
    assert _names_in_assignment(path, "GAP") == {"BAO_CEILING", "BAO_FLOOR"}
    assert _names_in_assignment(path, "BAO_FLOOR") == {"D_STAR", "LN10"}
    assert _names_in_assignment(path, "BAO_CEILING") == {"OMEGA_ZS"}
    assert abs(old.GAP - (old.OMEGA_ZS - old.D_STAR * old.LN10)) < 1e-18 and abs(old.GAP - 0.000707357533) < 1e-12


def test_the_residue_does_not_depend_on_the_number_of_zeros(old):
    """spectral_residue(n) returns the same residue for 1, 5 and 20 zeros: the loop assigns the constant difference (the source comment says 'no _partial, no _n')."""
    r = {n: old.spectral_residue(n) for n in (1, 5, 20)}
    vals = [v["residue"] for v in r.values()]
    assert all(v["residue_is_n_independent"] and v["residue_equals_gap"] for v in r.values())
    assert max(vals) - min(vals) == 0.0 and abs(vals[0] - old.GAP) < 1e-15


def test_bao_consistency_uses_the_sound_horizon_only_as_a_divisor(old):
    """gap_over_err = GAP / (0.26/147.09): r_s enters only through its fractional error, and 'resolvable' is ratio > 0.1.  Doubling Delta doubles the 'consistency'; no BAO observable is computed (T2)."""
    r = old.bao_consistency()
    assert abs(r["gap_over_err"] - old.GAP / (0.26 / 147.09)) < 1e-12 and r["resolvable"] is True
    assert abs(r["gap_over_err"] - 0.3999) < 1e-3


def test_the_mtheory_scale_is_the_same_constant_assigned(old):
    """mtheory_compactification returns compactification_scale = GAP after checking 11 - 4 = 7: the 'computed, not tuned' scale is the same assigned difference."""
    r = old.mtheory_compactification()
    assert r["compactification_scale"] == old.GAP and r["compact_dims"] == 7


def test_the_gap_is_the_rounding_of_d_star():
    """Delta = ln 10 * (d*_induced - 0.246) with d*_induced = W(1)/ln 10 = 0.2463072015...: the 'gap' is d* written to three digits (0.246 is the Higgs VEV in TeV)."""
    from ValaQuenta.engine import constants as C
    w1 = C.OMEGA_ZS; d_induced = w1 / math.log(10)
    assert abs(math.log(10) * (d_induced - 0.246) - (w1 - 0.246 * math.log(10))) < 1e-15
    assert abs(d_induced - 0.2463072015) < 1e-9


def _load_with_d_star(d_star):
    """Execute the archived module with the engine constant D_STAR replaced, then restore it."""
    from ValaQuenta.engine import constants as C
    keep = C.D_STAR; C.D_STAR = d_star
    pkg = types.ModuleType(PKG + "_perturbed"); pkg.__path__ = [ARCH]; sys.modules[PKG + "_perturbed"] = pkg
    try:
        spec = importlib.util.spec_from_file_location(PKG + "_perturbed.maths", os.path.join(ARCH, "maths.py"))
        m = importlib.util.module_from_spec(spec); sys.modules[PKG + "_perturbed.maths"] = m; spec.loader.exec_module(m)
        return m
    finally:
        C.D_STAR = keep; sys.modules.pop(PKG + "_perturbed.maths", None); sys.modules.pop(PKG + "_perturbed", None)


def test_the_target_follows_the_input():
    """Directive #5 item 8, run on the artefact: re-execute the archived module with d* = 0.2455, 0.246, 0.2465 and the 'BAO gap' it reports moves one for one with ln 10 times
    the change in d*.  A computed result would not track the constant it is built from; and with d* = Omega/ln 10 the 'gap' is exactly zero."""
    from ValaQuenta.engine import constants as C
    gaps = {d: _load_with_d_star(d).GAP for d in (0.2455, 0.246, 0.2465)}
    assert abs((gaps[0.2455] - gaps[0.246]) - 0.0005 * math.log(10)) < 1e-15 and abs((gaps[0.246] - gaps[0.2465]) - 0.0005 * math.log(10)) < 1e-15
    assert abs(_load_with_d_star(C.OMEGA_ZS / math.log(10)).GAP) < 1e-15
