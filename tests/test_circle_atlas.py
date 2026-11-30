"""The Circle Atlas: viewports close on the circle (or fail as recorded), FROM carries its fibre, the sign test, the census, the import probe."""
import math
import pytest

from ValaQuenta.engines.foundations.circle_atlas import maths as M


def test_verify_all_checks_pass():
    bad = [k for k, v in M.verify().items() if v is not True]
    assert bad == []


def test_berry_keating_raw_is_not_a_circle_but_wick_is():
    e = M.entry("berry_keating")
    assert e["to"]["ok"] is False and e["to"]["residual"] > 0.1
    assert e["to"]["ok_transformed"] is True and e["to"]["residual_transformed"] < 1e-12


def test_sedenion_has_fifteen_exact_circles_and_336_annihilating_pairs():
    e = M.entry("sedenion")
    assert e["to"]["axes"] == 15 and e["to"]["residual"] < 1e-12
    assert e["from"]["annihilating_ordered_pairs"] == 336


def test_sign_is_carried_by_the_second_octonion():
    assert M.sign_carriers()["carriers"] == list(range(8, 16))


def test_lagrangian_fibre_is_not_a_single_inverse():
    f = M.entry("lagrangian")["from"]
    assert f["ok"] and "L + d/dt" in f["fibre"]


def test_cardioid_multiplier_lies_on_the_circle_and_has_two_epicycles():
    assert M.entry("cardioid")["to"]["residual"] < 1e-12
    assert M.entry("epicycles")["from"]["nonzero_coefficients_cardioid"] == 2


def test_inversion_fixes_the_unit_circle():
    assert M.entry("inversion")["to"]["fixed_set_residual"] < 1e-12


def test_every_viewport_pi_route_is_a_real_route():
    from ValaQuenta.engines.foundations.pi_derivations import maths as PI
    for k, v in M.VIEWPORTS.items():
        assert v["pi"] is None or v["pi"] in PI.ROUTES, k


def test_gaps_are_reported_not_hidden():
    g = M.gaps()
    assert set(g["no_pi_route"]) == {"apollonian", "bao_ring", "retraction"} and g["named_gaps"]
    assert all(g["no_pi_route_reasons"][k] for k in ("apollonian", "bao_ring", "retraction"))
    assert "photon_sphere" in g["from_stated_not_computed"]


def test_census_counts_this_repository():
    c = M.census(["ValaQuenta"])
    assert c["ValaQuenta"]["files"] > 100 and c["ValaQuenta"]["tokens"]["pi"] > 0


def test_import_probe_records_without_raising():
    r = M.import_probe()
    assert len(r["ok"]) > 40 and isinstance(r["failed"], list)


def test_second_pass_viewports_close():
    for k in ("sphere", "hypersphere", "field_axis", "native_units", "kite_spectrum"):
        e = M.entry(k)
        assert e["to"]["ok"] and (e["from"]["ok"] or (e["from"]["ok"] is None and e["from"]["checked"] is False)), k


def test_n_ball_peaks_and_recursion():
    t = M.ball_table()
    assert t["peak_volume_dim"] == 5 and t["peak_area_dim"] == 7 and t["recursion_residual"] < 1e-12


def test_sedenion_sphere_is_not_closed_under_product():
    d = M.entry("hypersphere")["to"]["norm_defect_of_unit_products"]
    assert d[8] < 1e-12 and d[16] > 0.1


def test_kite_spectrum_lines_and_read_back():
    k = M.kite_spectrum()
    assert k["kites"] == 7 and k["single_signature_for_all_zd"] and k["nullspace_round_trip"] == "84/84"
    assert k["skew_residual_LT_plus_L"] == 0.0 and k["flow_is_periodic_zd"] is False


def test_real_component_law():
    assert M.real_component_effect()["all_laws_hold"]


def test_native_units_homomorphism():
    import cmath
    z, w = 1.7 - 0.3j, -0.4 + 2.2j
    a, b = M.native_coords(z * w); (a1, b1), (a2, b2) = M.native_coords(z), M.native_coords(w)
    assert abs(a - a1 - a2) < 1e-13 and abs(abs(b - b1 - b2) % 2) < 1e-12 or abs(abs(b - b1 - b2) - 2) < 1e-12
    assert abs(M.from_native(a1, b1) - z) < 1e-12


def test_anchor_splits_the_one_bare_spectrum():
    r = M.anchored_readings()
    assert r["same_for_every_anchor"] and r["class_sizes"] == [(2, 2, 4, 4, 8, 32, 32)] and len(r["constructs"]) == 3


def test_photon_sphere_is_an_unstable_circle():
    import math
    e = M.entry("photon_sphere")["to"]
    assert e["ok"] and abs(e["critical_impact_parameter"] - 3 * math.sqrt(3)) < 1e-12
    assert all(abs(v - 1) < 1e-4 for v in e["growth_over_cosh_phi"].values())      # the instability against the linearisation, at φ = 0.5, 1, 2 (no turn of 2π)
    assert abs(e["photon_sphere_over_shell"] - 1.5) < 0.01


# ───────── 2026-11-28 (version 0.2): independent checks, negative controls, measured fibres, no hard-coded success ─────────

def test_no_from_says_ok_without_being_computed():
    for e in M.atlas():
        f = e["from"]
        assert f["ok"] is None and f.get("checked") is False and f["fibre"].startswith("STATED") or f["ok"] is not None, e["id"]
        if f["ok"] is True or f["ok"] is False:
            assert f.get("checked", True) is True, e["id"]


def test_every_to_has_the_residual_it_reports():
    for e in M.atlas():
        assert e["to"]["residual"] is not None and not math.isnan(float(e["to"]["residual"])), e["id"]


def test_apollonian_geometry_agrees_with_descartes_and_the_cited_board():
    t = M.entry("apollonian")["to"]
    assert t["ok"] and t["geometry_vs_boyd_relative"] < 1e-9 and t["cited_board_residual"] < 1e-12 and t["all_bends_integers"]
    assert t["minkowski_norm_residual"] < 1e-9 and t["minkowski_tangent_pair_residual"] < 1e-6      # circles are unit spacelike vectors of R^{3,1}, tangent pairs at −1
    assert t["negative_control_not_tangent_residual"] > 0.05


def test_gasket_count_reproduces_the_cited_caption():
    c = M.gasket_count(1499)
    assert c["with_outer"] == M.CITED_PHYSMAGIC["circles"] == 5629 and c["all_bends_integers"]
    assert c["root_children"] == 4 and max(c["children_per_step_seen"]) == 3


def test_gasket_bends_match_pure_geometry():
    import collections
    cur = [(0j, -1.0), (-0.5 + 0j, 0.5), (0.5 + 0j, 0.5), (-2j / 3, 1 / 3)]
    key = lambda c: (round(c[0].real, 5), round(c[0].imag, 5), round(1 / c[1], 4)); seen = {key(c) for c in cur}; st = [(cur, -1, 0)]
    while st:
        q, last, d = st.pop()
        if d >= 60: continue
        for i in range(4):
            if i == last: continue
            n = M._reflect_in_dual(q, i)
            if abs(1 / n[1]) > 27.5 or n[1] < 0: continue
            seen.add(key(n)); nq = list(q); nq[i] = n; st.append((nq, i, d + 1))
    geo = collections.Counter(k[2] for k in seen if 0 < k[2] <= 27)
    walk = collections.Counter(); stack = [((-1, 2, 2, 3), -1)]; walk.update([2, 2, 3])
    while stack:
        q, last = stack.pop()
        for i in range(4):
            if i == last: continue
            e = 2 * (sum(q) - q[i]) - q[i]
            if e > 27: continue
            walk[e] += 1; nq = list(q); nq[i] = e; stack.append((tuple(nq), i))
    assert dict(geo) == dict(walk)


def test_gasket_area_closes_and_pi_cancels():
    a = M.apollonian_area_identity()
    g = a["one_minus_sum_r2"]
    assert g[500] > g[2000] > g[8000] > 0 and g[8000] < 0.002 and 0.5 < a["measured_exponent_2_minus_D"] < 0.9


def test_gasket_smith_chart():
    g = M.gasket_smith_chart()
    assert g["ok"] and g["chain_bends"][:4] == [255, 195, 143, 99] and g["tangencies_on_r1_circle_residual"] < 1e-12


def test_inversion_swaps_inside_outside_and_has_a_failing_control():
    t = M.entry("inversion")
    assert t["to"]["inside_outside_swapped_fraction"] == 1.0 and t["to"]["negative_control_z_to_1_over_z_fixed_set_residual"] > 0.5
    assert t["from"]["family_dimension"] == 3


def test_hopf_control_and_fibre_dimension():
    h = M.entry("hopf")
    assert h["to"]["negative_control_non_fibre_image_motion"] > 0.1 and h["from"]["fibre_dimension"] == 1


def test_grassmannian_dimensions_are_measured():
    assert M._rank_grassmannian(3) == 2 and M._rank_grassmannian(8) == 12 and M._rank_grassmannian(16) == 28


def test_hypersphere_slices_reproduce_the_ball_volumes():
    t = M.entry("hypersphere")["to"]
    assert t["slice_volumes_vs_formula_residual"] < 1e-10


def test_bao_ring_is_measured_with_camb_not_constructed():
    t = M.entry("bao_ring")["to"]
    assert t["camb_version"] and abs(t["r_drag_Mpc"] - 147.05) < 0.1 and 1.0 < t["peak_over_rdrag"] < 1.05


def test_photon_sphere_measured_critical_orbit_and_control():
    import math
    t = M.entry("photon_sphere")["to"]
    assert abs(t["critical_impact_parameter_measured"] - 3 * math.sqrt(3)) < 1e-6 and abs(t["turning_radius_over_M_measured"] - 3) < 0.01
    assert t["negative_control_r4M_orbit_drift"] > 0.1 and all(abs(v - 1) < 1e-4 for v in t["growth_over_cosh_phi"].values())


def test_every_viewport_pi_route_exists_and_says_why():
    from ValaQuenta.engines.foundations.pi_derivations import maths as PI
    for k, v in M.VIEWPORTS.items():
        assert v["pi"] is None or v["pi"] in PI.ROUTES, k
        assert v["pi_why"], k
    own = [v["pi"] for v in M.VIEWPORTS.values() if v["pi"]]
    assert own.count("cos_zero") == 1             # the generic route is no longer the default for four viewports


def test_no_viewport_reads_math_pi(monkeypatch):
    """Perturbation (Prime Directive 5): make math.pi and numpy.pi WRONG; a viewport that read either would change its TO result. The module's header says none does."""
    import numpy as np
    base = {k: M.entry(k) for k in M.VIEWPORTS if k not in ("bao_ring",)}
    monkeypatch.setattr(math, "pi", 3.0); monkeypatch.setattr(np, "pi", 3.0)
    for k, b in base.items():
        e = M.entry(k)
        assert e["to"]["ok"] == b["to"]["ok"] and abs(float(e["to"]["residual"]) - float(b["to"]["residual"])) < 1e-9, k


def test_computed_from_results_of_the_clean_house_pass():
    c = M.entry("cardioid")["from"]
    assert c["ok"] and c["preimages_per_point"] == 2 and c["exactly_one_on_the_circle"] and c["fourier_terms"] == 2
    assert M.entry("ring")["from"]["residual"] < 1e-8
    p = M.entry("polygon")["from"]
    assert p["agree_with_is_constructible"] and p["rotation_family_rank"] == 1 and p["constructible_n_le_200"] == 31
    assert all(v > 0.2 for v in M.entry("winding")["from"]["min_abs_along_homotopy"].values())
    assert M.entry("field_axis")["from"]["jacobian_rank"] == 14
    n = M.entry("native_units")["from"]
    assert n["round_trip_residual"] < 1e-12 and n["period_2_residual"] < 1e-12
    assert set(M.gaps()["from_stated_not_computed"]) == {"berry_keating", "photon_sphere"}

