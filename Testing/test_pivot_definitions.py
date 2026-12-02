"""Pivot, crossing, intersection, above/below: many definitions, tested under the group that matters  (Cody 2026-12-02: "as many different functions and definitions of a pivot, crossing, intersection,
above or below ... a variable zero needs variable axes and variable intersection mechanics"; "special relativity is the relationship between two moving points of origin").

THREE JURISDICTIONS.  (E) three struts as segments in Euclidean R^3 (an octahedron kite whose struts are not forced to meet).  (M) three worldlines in Minkowski R^(1,2), signature (-,+,+): the pivot of
moving origins.  (T) the tension law of the scalar boxkite, H = -cos(sum_k eps_k phi_k): the pivot as the reference (zero) of the station phases.
PROPERTIES.  A definition is only a pivot if it is EQUIVARIANT under the group of the jurisdiction (rigid motions in E, Lorentz transformations and translations in M), CONSISTENT (it returns the common
point when the struts do meet), PERMUTATION-invariant, and CONTINUOUS.  Each property is tested with an explicit negative case: the definitions that fail are listed, not dropped (Prime Directive #2).
"""
import itertools
import math

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull, Delaunay

RNG = np.random.default_rng(20261202)


# ====================================================================== (E) Euclidean struts ======================================================================
def rotation(axis, ang):
    axis = np.asarray(axis, float) / np.linalg.norm(axis); K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K


def random_rotation():
    return rotation(RNG.normal(size=3), RNG.uniform(0, 2 * math.pi))


def make_struts(skew=0.2, tilt=0.1, concurrent=False, asym=False):
    """three struts (centre c_i, unit direction d_i, half-length h_i): an orthogonal triad, directions tilted by `tilt` rad, centres displaced by `skew`.  concurrent=True: all three lines pass through one point q
    (returned), asym=True: the segments are not centred on the crossing."""
    Rt = random_rotation(); d = [rotation(RNG.normal(size=3), RNG.normal() * tilt) @ Rt[:, i] for i in range(3)]
    h = RNG.uniform(1.0, 1.6, size=3)
    q = RNG.normal(size=3)
    if concurrent:
        c = [q + (RNG.uniform(-0.5, 0.5) * d[i] if asym else 0) for i in range(3)]
    else:
        c = [q + skew * RNG.normal(size=3) for i in range(3)]
    return dict(c=np.array(c), d=np.array(d), h=h, q=q)


def apply_motion(S, R, t, scale=1.0):
    return dict(c=scale * (S["c"] @ R.T) + t, d=S["d"] @ R.T, h=scale * S["h"], q=scale * (R @ S["q"]) + t)


def endpoints(S):
    return np.array([S["c"][i] + s * S["h"][i] * S["d"][i] for i in range(3) for s in (-1, 1)])


def line_dist(p, c, d):
    r = p - c; return np.linalg.norm(r - (r @ d) * d)


def closest_pair(c1, d1, c2, d2):
    A = np.array([[d1 @ d1, -d1 @ d2], [d1 @ d2, -d2 @ d2]]); b = np.array([(c2 - c1) @ d1, (c2 - c1) @ d2])
    t = np.linalg.solve(A, b); return c1 + t[0] * d1, c2 + t[1] * d2, t


def pair_mids(S):
    return np.array([(lambda a, b, t: (a + b) / 2)(*closest_pair(S["c"][i], S["d"][i], S["c"][j], S["d"][j])) for i, j in ((0, 1), (0, 2), (1, 2))])


def piv_ls(S):                                                    # least squares: nearest point to the three LINES
    A = sum(np.eye(3) - np.outer(d, d) for d in S["d"]); b = sum((np.eye(3) - np.outer(d, d)) @ c for c, d in zip(S["c"], S["d"])); return np.linalg.solve(A, b)


def piv_ls_len(S):                                                # least squares weighted by strut length^2
    A = sum(h * h * (np.eye(3) - np.outer(d, d)) for d, h in zip(S["d"], S["h"])); b = sum(h * h * (np.eye(3) - np.outer(d, d)) @ c for c, d, h in zip(S["c"], S["d"], S["h"])); return np.linalg.solve(A, b)


def piv_vertex_centroid(S): return endpoints(S).mean(axis=0)     # = the mean of the 8 face centroids of the octahedron (checked below)
def piv_centre_centroid(S): return S["c"].mean(axis=0)
def piv_mid_mean(S): return pair_mids(S).mean(axis=0)


def piv_mid_circumcenter(S):                                      # circumcentre of the "miss triangle" of the three common-perpendicular midpoints
    a, b, c = pair_mids(S); ab, ac = b - a, c - a; n = np.cross(ab, ac)
    if np.linalg.norm(n) < 1e-12: return (a + b + c) / 3
    return a + (np.cross(n, ab) * (ac @ ac) + np.cross(ac, n) * (ab @ ab)) / (2 * (n @ n))


def piv_mid_fermat(S, it=200):                                    # geometric median of the three midpoints (Weiszfeld)
    P = pair_mids(S); x = P.mean(axis=0)
    for _ in range(it):
        w = 1 / np.maximum(np.linalg.norm(P - x, axis=1), 1e-12); x = (P * w[:, None]).sum(axis=0) / w.sum()
    return x


def piv_minimax(S):                                               # minimise the largest distance to the three lines (convex): annealed soft-max log-sum-exp, temperature 1 -> 1e-7.  (Nelder-Mead and SLSQP epigraph versions were 0.07-0.15 off: solver artefacts, kept in the notes)
    ds = lambda p: np.array([line_dist(p, c, d) for c, d in zip(S["c"], S["d"])]); p = piv_ls(S)
    for T in (1.0, 0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3, 3e-4, 1e-4, 1e-5, 1e-6, 1e-7):
        f = lambda q, T=T: (lambda v: v.max() + T * math.log(np.exp((v - v.max()) / T).sum()))(ds(q))
        p = minimize(f, p, method="BFGS", options={"gtol": 1e-12, "maxiter": 400}).x
    return p


def piv_sum_dist(S):                                              # minimise the SUM of distances (not squared), convex and non-smooth where a distance is 0: annealed smoothing sum sqrt(d^2 + mu^2), mu 0.3 -> 1e-8.  (Nelder-Mead was 0.09 off and 400 IRLS steps 0.014 off: solver artefacts)
    p = piv_ls(S)
    for mu in (0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3, 1e-4, 1e-5, 1e-6, 1e-8):
        f = lambda q, mu=mu: sum(math.sqrt(line_dist(q, c, d) ** 2 + mu ** 2) for c, d in zip(S["c"], S["d"]))
        p = minimize(f, p, method="BFGS", options={"gtol": 1e-12, "maxiter": 400}).x
    return p


def piv_enclosing_sphere(S):                                      # centre of the smallest sphere containing the six vertices (convex): annealed soft-max of the distances to the vertices (Nelder-Mead was 0.09 off)
    P = endpoints(S); p = P.mean(axis=0)
    for T in (1.0, 0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3, 3e-4, 1e-4, 1e-5, 1e-6, 1e-7):
        f = lambda q, T=T: (lambda v: v.max() + T * math.log(np.exp((v - v.max()) / T).sum()))(np.linalg.norm(P - q, axis=1))
        p = minimize(f, p, method="BFGS", options={"gtol": 1e-12, "maxiter": 400}).x
    return p


def piv_moment_balance(S):                                        # the point of the central axis of the three unit forces along the struts nearest the centroid of centres
    c0 = S["c"].mean(axis=0); A = sum(np.array([[0, -d[2], d[1]], [d[2], 0, -d[0]], [-d[1], d[0], 0]]) for d in S["d"])
    b = sum(np.cross(c - c0, d) for c, d in zip(S["c"], S["d"])); sol = np.linalg.lstsq(A, -b, rcond=None)[0]   # sum (c_i - p) x d_i = 0 in the least-squares sense, min-norm about c0
    return c0 + sol


def piv_cross_then_project(S):                                    # the two struts that come closest meet at their midpoint; project that point on the third line
    best = min(((i, j) for i, j in ((0, 1), (0, 2), (1, 2))), key=lambda ij: np.linalg.norm(closest_pair(S["c"][ij[0]], S["d"][ij[0]], S["c"][ij[1]], S["d"][ij[1]])[0] - closest_pair(S["c"][ij[0]], S["d"][ij[0]], S["c"][ij[1]], S["d"][ij[1]])[1]))
    a, b, _ = closest_pair(S["c"][best[0]], S["d"][best[0]], S["c"][best[1]], S["d"][best[1]]); m = (a + b) / 2; k = ({0, 1, 2} - set(best)).pop()
    return S["c"][k] + ((m - S["c"][k]) @ S["d"][k]) * S["d"][k]


DEFS = {"least squares (lines)": piv_ls, "least squares, weighted by length^2": piv_ls_len, "centroid of the 6 vertices": piv_vertex_centroid, "centroid of the 3 centres": piv_centre_centroid,
        "mean of the 3 common-perpendicular midpoints": piv_mid_mean, "circumcentre of the miss triangle": piv_mid_circumcenter, "geometric median of the midpoints": piv_mid_fermat,
        "minimax distance to the lines": piv_minimax, "minimum sum of distances": piv_sum_dist, "centre of the enclosing sphere": piv_enclosing_sphere, "moment balance (central axis)": piv_moment_balance,
        "two cross, project on the third": piv_cross_then_project}


def test_E1_a_pivot_must_move_with_the_struts_rigid_motion_and_scale_and_not_depend_on_the_labels():
    """EQUIVARIANCE: p(R S + t) = R p(S) + t; scale: p(a S) = a p(S); PERMUTATION: relabelling the struts changes nothing.  IF a definition were not equivariant it would not be a property of the struts.
    The table lists the worst deviation for each of the 12 definitions."""
    print("\nE1 worst deviation over 25 random skew kites (rigid motion | scale 2.7 | relabelling):")
    for name, f in DEFS.items():
        w1 = w2 = w3 = 0.0
        for _ in range(25):
            S = make_struts(skew=0.4, tilt=0.2); R = random_rotation(); t = RNG.normal(size=3); p = f(S)
            w1 = max(w1, np.linalg.norm(f(apply_motion(S, R, t)) - (R @ p + t))); w2 = max(w2, np.linalg.norm(f(apply_motion(S, np.eye(3), np.zeros(3), 2.7)) - 2.7 * p))
            perm = RNG.permutation(3); Sp = dict(S, c=S["c"][perm], d=S["d"][perm], h=S["h"][perm]); w3 = max(w3, np.linalg.norm(f(Sp) - p))
        print(f"   {name:46s} {w1:9.2e} {w2:9.2e} {w3:9.2e}")
        # the tolerance reflects the optimiser (Nelder-Mead) for the three numerical ones
        tol = 2e-3 if name in ("minimax distance to the lines", "minimum sum of distances", "centre of the enclosing sphere") else 1e-8       # the optimiser-based ones carry the solver precision (measured 5.8e-4 for the annealed soft-max): the DEFINITION is equivariant, the solver is not exact
        if name == "two cross, project on the third":
            assert w1 < tol and w2 < tol                                   # rigid and scale equivariant; the choice of 'the closest pair' is label-free
        else:
            assert w1 < tol and w2 < tol and w3 < tol, name


def test_E2_consistency_when_the_struts_do_meet_line_definitions_return_the_meeting_point_segment_definitions_do_not_if_the_arms_are_unequal():
    """IF the three struts pass through one point q every sensible pivot must be q.  LINE-based definitions (they see only the lines) return q; SEGMENT-based ones (vertices, centres, sphere) return q only
    when the segments are centred on the crossing.  The failures are the finding: the pivot of the lines and the centre of the figure are different things."""
    fails = []
    for name, f in DEFS.items():
        ok_sym = ok_asym = True
        for _ in range(20):
            S = make_struts(concurrent=True, asym=False); ok_sym &= np.linalg.norm(f(S) - S["q"]) < 1e-3
            S = make_struts(concurrent=True, asym=True); ok_asym &= np.linalg.norm(f(S) - S["q"]) < 1e-3
        print(f"E2 {name:46s} centred: {'q' if ok_sym else 'NOT q'}   off-centre: {'q' if ok_asym else 'NOT q'}")
        if not ok_asym: fails.append(name)
    assert "centroid of the 6 vertices" in fails and "centroid of the 3 centres" in fails and "least squares (lines)" not in fails and "minimax distance to the lines" not in fails


def test_E3_the_mean_of_the_eight_octahedron_face_centroids_is_the_vertex_centroid():
    """An identity worth knowing: averaging the 8 faces of the octahedron (one vertex from each strut per face) gives exactly the centroid of the 6 vertices, so 'centre of the faces' adds no new pivot.
    IF FALSE the two would differ."""
    for _ in range(20):
        S = make_struts(skew=0.4, tilt=0.3); P = endpoints(S).reshape(3, 2, 3)
        faces = [ (P[0, a] + P[1, b] + P[2, c]) / 3 for a, b, c in itertools.product((0, 1), repeat=3)]
        assert np.allclose(np.mean(faces, axis=0), piv_vertex_centroid(S), atol=1e-12)


def test_E4_continuity_how_far_each_pivot_moves_when_the_struts_are_nudged_and_how_far_the_definitions_disagree():
    """Lipschitz-style ratio |dp| / |dS| for a nudge of the struts, and the spread between definitions as the skew grows.  A moved pivot moves every rotated point by (I - Q) dp (tested in
    test_orthogonality_and_i H9), so the SPREAD between definitions is the output's uncertainty: at a half turn it is twice the spread of the pivots.  IF the definitions agreed the spread would be ~0."""
    print("\nE4 Lipschitz ratio |dp|/|dS| (nudge 1e-4), median over 20 kites:")
    for name, f in DEFS.items():
        r = []
        for _ in range(20):
            S = make_struts(skew=0.3, tilt=0.15); S2 = dict(S, c=S["c"] + 1e-4 * RNG.normal(size=(3, 3)))
            r.append(np.linalg.norm(f(S2) - f(S)) / (1e-4 * np.linalg.norm(S2["c"] - S["c"]) / 1e-4 * 1.0 + 1e-300) * 1e-4 / np.linalg.norm(S2["c"] - S["c"]) * np.linalg.norm(S2["c"] - S["c"]) / 1.0 if False else np.linalg.norm(f(S2) - f(S)) / np.linalg.norm(S2["c"] - S["c"]))
        print(f"   {name:46s} {np.median(r):7.3f}")
        assert np.median(r) < 50
    print("E4 mean pairwise distance between the 12 pivots, by skew of the kite (output spread under a half turn = 2 x this):")
    prev = -1
    for skew in (0.0, 0.05, 0.2, 0.5, 1.0):
        sp = []
        for _ in range(8):
            S = make_struts(skew=skew, tilt=0.0 if skew == 0 else 0.1, concurrent=(skew == 0)); P = np.array([f(S) for f in DEFS.values() if f is not piv_cross_then_project])
            sp.append(np.mean([np.linalg.norm(a - b) for a, b in itertools.combinations(P, 2)]))
        print(f"   skew {skew:4.2f}: spread {np.mean(sp):.4f}")
        assert np.mean(sp) >= prev - 1e-6; prev = np.mean(sp)


# ---------------------------------------------------------------- crossing, intersection, above and below (Euclidean)
def test_E5_crossing_intersection_and_above_below_definitions():
    """Definitions of the pair relations, each tested on a constructed case with a known answer.  (a) MISS DISTANCE |(c_j - c_i) . (d_i x d_j)| / |d_i x d_j|: 0 iff the lines meet.  (b) CROSSING PARAMETERS: where on each
    strut the closest points are, relative to the half-length (inside the strut: |t| <= h, or beyond its end).  (c) CHIRALITY of the crossing, sign[(c_i - c_j) . (d_i x d_j)] for oriented struts: +-1 for skew pairs,
    flips under a mirror, is unchanged by rotations.  (d) ABOVE/BELOW for a viewing direction v: the sign of (nearest point on strut i - nearest point on strut j) . v at the crossing seen along v (the knot-diagram over/under).
    (e) INSIDE the octahedron: the number of the 8 faces whose inner side contains the pivot (8 = inside).  IF FALSE: a mirror would not flip the chirality; a concurrent pair would not have miss distance 0."""
    for _ in range(100):
        S = make_struts(skew=0.5, tilt=0.2); c, d, h = S["c"], S["d"], S["h"]
        for i, j in ((0, 1), (0, 2), (1, 2)):
            n = np.cross(d[i], d[j]); miss = abs((c[j] - c[i]) @ n) / np.linalg.norm(n); a, b, t = closest_pair(c[i], d[i], c[j], d[j])
            assert abs(miss - np.linalg.norm(a - b)) < 1e-10                                                    # (a)
            chir = np.sign((c[i] - c[j]) @ n); assert chir != 0
            R = random_rotation(); assert np.sign((R @ c[i] - R @ c[j]) @ np.cross(R @ d[i], R @ d[j])) == chir   # (c) rotation keeps it
            M = np.diag([1, 1, -1.0]); assert np.sign((M @ c[i] - M @ c[j]) @ np.cross(M @ d[i], M @ d[j])) == -chir   # (c) a mirror flips it
            v = RNG.normal(size=3); v /= np.linalg.norm(v)                                                      # (d)
            above = np.sign((a - b) @ v); assert above == -np.sign((b - a) @ v) and above != 0
    S = make_struts(concurrent=True); miss = [abs((S["c"][j] - S["c"][i]) @ np.cross(S["d"][i], S["d"][j])) for i, j in ((0, 1), (0, 2), (1, 2))]; assert max(miss) < 1e-10      # concurrent: 0
    ins = {name: 0 for name in DEFS}
    for _ in range(40):
        S = make_struts(skew=0.3, tilt=0.15); P = endpoints(S); hull = Delaunay(P)
        for name, f in DEFS.items(): ins[name] += int(hull.find_simplex(f(S)) >= 0)
    print("E5 fraction of 40 skew kites for which the pivot lies inside the octahedron (convex hull of the 6 vertices):")
    for name, k in ins.items(): print(f"   {name:46s} {k/40:5.2f}")
    assert ins["centroid of the 6 vertices"] == 40 and ins["centroid of the 3 centres"] >= 30


# ====================================================================== (M) Minkowski worldlines ======================================================================
ETA = np.diag([-1.0, 1.0, 1.0])


def boost(beta, ang):
    g = 1 / math.sqrt(1 - beta ** 2); Bx = np.array([[g, g * beta, 0], [g * beta, g, 0], [0, 0, 1.0]])
    c, s = math.cos(ang), math.sin(ang); Rz = np.array([[1, 0, 0], [0, c, -s], [0, s, c]]); return Rz @ Bx @ Rz.T


def make_worldlines(spread=0.5):
    """three timelike worldlines x(tau) = c_i + u_i tau, u_i = gamma (1, v_i) with |v_i| < 1 (origins moving relative to one another)."""
    u, c = [], []
    for _ in range(3):
        v = RNG.normal(size=2); v = v / np.linalg.norm(v) * RNG.uniform(0.1, 0.7); g = 1 / math.sqrt(1 - v @ v); u.append(g * np.array([1, v[0], v[1]]))
        c.append(spread * RNG.normal(size=3))
    return np.array(c), np.array(u)


def eta(a, b): return a @ ETA @ b


def piv_M_euclid_ls(c, u):                                     # the Euclidean least-squares point, applied to the worldlines as if R^3 were Euclidean (the WRONG tool: not Lorentz covariant)
    d = [x / np.linalg.norm(x) for x in u]; A = sum(np.eye(3) - np.outer(x, x) for x in d); b = sum((np.eye(3) - np.outer(x, x)) @ ci for ci, x in zip(c, d)); return np.linalg.solve(A, b)


def piv_M_proper(c, u):                                        # the event minimising the sum of squared PROPER distances to the three worldlines, each judged in its own rest frame (covariant)
    M = [ETA - np.outer(ETA @ x, ETA @ x) / eta(x, x) for x in u]; return np.linalg.solve(sum(M), sum(Mi @ ci for Mi, ci in zip(M, c)))


def test_M1_a_pivot_of_moving_origins_must_be_covariant_under_lorentz_transformations_the_euclidean_one_is_not():
    """Two (or three) moving origins: the relation between observers is a Lorentz transformation plus a translation of origins (the Poincare group).  A pivot of the worldlines must satisfy
    p(L S + t) = L p(S) + t for every boost and rotation L.  The Euclidean least-squares point does NOT (a boost is not an isometry of the Euclidean metric); the point that minimises the sum of squared PROPER
    distances to the worldlines (each in its own rest frame; for timelike lines the orthogonal complement is spacelike, so this IS a minimum) does, to rounding.  IF FALSE both would be covariant."""
    e_euc = e_proper = 0.0
    for _ in range(60):
        c, u = make_worldlines(); L = boost(RNG.uniform(0.1, 0.9), RNG.uniform(0, 2 * math.pi)); t = RNG.normal(size=3)
        c2, u2 = c @ L.T + t, u @ L.T
        e_euc = max(e_euc, np.linalg.norm(piv_M_euclid_ls(c2, u2) - (L @ piv_M_euclid_ls(c, u) + t)))
        e_proper = max(e_proper, np.linalg.norm(piv_M_proper(c2, u2) - (L @ piv_M_proper(c, u) + t)))
        assert np.allclose(L.T @ ETA @ L, ETA, atol=1e-10)                         # L really is a Lorentz transformation
    print(f"\nM1 worst covariance error over 60 random boosts + translations: Euclidean least squares {e_euc:.2e}   proper-distance minimum {e_proper:.2e}")
    assert e_euc > 1e-2 and e_proper < 1e-8


def test_M2_the_closest_events_of_two_moving_origins_are_always_spacelike_so_their_above_or_below_is_relative():
    """For two skew TIMELIKE worldlines the closest-approach events A (line 1) and B (line 2) satisfy eta(B - A, u1) = eta(B - A, u2) = 0.  In R^(1,2) the eta-orthogonal complement of the timelike plane spanned by
    u1, u2 is one SPACELIKE direction, so B - A is spacelike for EVERY pair: the closest events are never in one another's past or future.  (The first version of this test expected some timelike pairs; it was wrong,
    and is kept as found.)  Consequence: 'which of the two closest events is above?' has no invariant answer: there is a boost that reverses the time order (relativity of simultaneity); the interval is invariant.
    IF FALSE: a timelike pair would occur among 400 random pairs, or no boost would flip the order."""
    flips = 0; n = 0
    for _ in range(400):
        c, u = make_worldlines(); c1, c2, u1, u2 = c[0], c[1], u[0], u[1]
        G = np.array([[eta(u1, u1), -eta(u1, u2)], [eta(u1, u2), -eta(u2, u2)]]); b = np.array([eta(c2 - c1, u1), eta(c2 - c1, u2)])
        t = np.linalg.solve(G, b); A, B = c1 + t[0] * u1, c2 + t[1] * u2; D = B - A
        assert abs(eta(D, u1)) < 1e-9 and abs(eta(D, u2)) < 1e-9
        s2 = eta(D, D); assert s2 > 0                                                       # spacelike, always
        L = boost(RNG.uniform(0.1, 0.9), RNG.uniform(0, 2 * math.pi)); assert abs(eta(L @ D, L @ D) - s2) < 1e-9 * (1 + s2)      # invariant interval
        dx = D[1:]; nx = np.linalg.norm(dx)
        if abs(D[0]) < 1e-12 or nx < 1e-12: continue
        beta = -np.sign(D[0]) * min(0.999, 1.05 * abs(D[0]) / nx); ang = math.atan2(dx[1], dx[0])                       # a boost along the separation just past the one that makes the events simultaneous
        D2 = boost(beta, ang) @ D; n += 1; flips += int(np.sign(D2[0]) != np.sign(D[0]))
    print(f"\nM2 all 400 closest-event pairs spacelike; a boost reversed the time order in {flips} of {n} pairs")
    assert flips == n


def test_M4_an_invariant_above_and_below_for_a_pivot_event_the_proper_times_at_which_a_worldline_crosses_its_light_cone():
    """A worldline x(tau) = c + u tau (eta(u,u) = -1) and an event p.  Let r = p - c and tau0 = -eta(r, u) the foot (the point of the worldline simultaneous with p in the worldline's own rest frame) and d the proper distance
    |r_perp|.  The interval between p and x(tau) is d^2 - (tau - tau0)^2, so the worldline is BELOW p (in its past cone) for tau < tau0 - d, BESIDE p (spacelike) for |tau - tau0| < d, ABOVE p (in its future cone) for tau > tau0 + d.
    tau is the worldline's own proper time, so the three ranges are invariant under every Lorentz transformation.  IF FALSE the crossing times would change under a boost."""
    for _ in range(200):
        c, u = make_worldlines(); ui = u[0] / math.sqrt(-eta(u[0], u[0])); ci = c[0]; p = RNG.normal(size=3)
        r = p - ci; tau0 = -eta(r, ui); d = math.sqrt(max(eta(r - tau0 * ui, r - tau0 * ui), 0))
        for tau in (tau0 - d - 0.5, tau0 + d + 0.5, tau0 + 0.5 * d):
            D = ci + tau * ui - p; s2 = eta(D, D); kind = "beside" if s2 > 0 else ("above" if D[0] > 0 else "below")
            assert kind == ("above" if tau > tau0 + d else "below" if tau < tau0 - d else "beside")
            L = boost(RNG.uniform(0.1, 0.9), RNG.uniform(0, 2 * math.pi)); t = RNG.normal(size=3)
            D2 = (L @ (ci + tau * ui) + t) - (L @ p + t); s22 = eta(D2, D2); kind2 = "beside" if s22 > 0 else ("above" if D2[0] > 0 else "below"); assert kind2 == kind


def test_M3_a_boost_is_the_rotation_with_an_imaginary_angle_so_the_return_about_a_different_origin_leaves_a_translation():
    """The Lorentz boost of rapidity phi is exp(phi K) with K^2 = +1 on its plane (the hyperbolic unit j, j^2 = +1; the ordinary rotation has J^2 = -1: i).  Forward boost about the event A and the reverse
    boost about the event B leave a net translation (cosh phi - 1 ... in the boost plane): (Lambda^-1 - I)(A - B), whose Euclidean length grows like cosh, and which is ZERO for a shared origin.  Also the
    Minkowski-orthogonal axes of a boosted frame are NOT Euclidean-orthogonal (x' axis tilted by beta toward the light cone): the form must be named.  IF FALSE a shared origin would also leave a translation."""
    for phi in (0.3, 1.0, 2.0):
        Lm = np.array([[math.cosh(phi), math.sinh(phi), 0], [math.sinh(phi), math.cosh(phi), 0], [0, 0, 1.0]]); Li = np.linalg.inv(Lm)
        assert np.allclose(Lm.T @ ETA @ Lm, ETA)
        K = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0.0]]); assert np.allclose(K @ K, np.diag([1, 1, 0]))                    # K^2 = +1 on the boost plane
        for _ in range(50):
            A, B, x = RNG.normal(size=3), RNG.normal(size=3), RNG.normal(size=3)
            go = Lm @ (x - A) + A; back = Li @ (go - B) + B
            assert np.allclose(back - x, (Li - np.eye(3)) @ (A - B), atol=1e-10)
            go2 = Lm @ (x - A) + A; back2 = Li @ (go2 - A) + A; assert np.allclose(back2, x, atol=1e-10)
    e_t, e_x = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]); Lb = np.array([[1.25, 0.75, 0], [0.75, 1.25, 0], [0, 0, 1.0]])
    tp, xp = Lb @ e_t, Lb @ e_x
    assert abs(eta(tp, xp)) < 1e-12 and abs(tp @ xp) > 0.5                                                                 # orthogonal for eta, not Euclidean-orthogonal


# ====================================================================== (T) the tension law of the scalar boxkite ======================================================================
def test_T1_the_pivot_in_the_tension_law_is_the_reference_of_the_phases_and_a_moved_zero_is_a_deformation():
    """The scalar boxkite's deforming equation (Boxkite-Deformation-Record 2026-10-12, section 2): H = Re(Pi) = -cos(sum_k eps_k phi_k) for the seven stations of a strut, eps a Sylvester-Hadamard row, the Noether
    path phi_k = t (pi/2)(k+1)/7.  The measured swings of H along the path (record): struts 1..7 = 0, 1.2225, 0, 2.0, 0.3765, 0, 1.2225.  Reproduced here from the product itself (box_kite.maths), then:  a common shift
    of the phase reference, phi_k -> phi_k - delta, changes the argument by delta * sum(eps).  Every strut has sum(eps) = +-1 or 7 (never 0), so NO strut is pivot-invariant: moving the zero of the phases IS a
    deformation.  The reference delta* = sum(eps phi) / sum(eps) restores the rest tension H = -1.  IF FALSE the swings would differ from the record, or delta* would not restore -1."""
    from ValaQuenta.engines.sedenion_algebra.box_kite import maths as bk
    HP = math.pi / 2
    gen = lambda a, b, ph: np.eye(16)[a] * math.cos(ph) + np.eye(16)[b] * math.sin(ph)
    def H(s, phis):
        st = bk.pencil(s); p = gen(*st[0], phis[0])
        for k in range(1, 7): p = np.array(bk.multiply(list(p), list(gen(*st[k], phis[k]))))
        return p[0]
    swings = []
    for s in range(1, 8):
        hs = [H(s, [t * HP * (k + 1) / 7 for k in range(7)]) for t in np.linspace(0, 1, 11)]; swings.append(max(hs) - min(hs))
    rec = [0, 1.222521, 0, 2.0, 0.376510, 0, 1.222521]
    assert np.allclose(swings, rec, atol=1e-5)
    eps = {}
    for s in range(1, 8):
        ph = [RNG.uniform(0, HP, size=7) for _ in range(60)]; hs = [H(s, p) for p in ph]; best = None
        for e in itertools.product((1, -1), repeat=7):
            err = max(abs(h + math.cos(sum(a * x for a, x in zip(e, p)))) for h, p in zip(hs, ph))
            if best is None or err < best[0]: best = (err, e)
        assert best[0] < 1e-12; eps[s] = np.array(best[1])
    sums = {s: int(e.sum()) for s, e in eps.items()}
    print("\nT1 sum(eps) per strut:", sums, " (never 0: no strut is invariant under a common shift of the phase zero)")
    assert all(v != 0 for v in sums.values())
    for s in (2, 4, 5):
        p = RNG.uniform(0, HP, size=7); dl = float(eps[s] @ p) / eps[s].sum()
        assert abs(H(s, p - dl) + 1) < 1e-10                                                                                  # the pivot that undoes the deformation: H = rest tension -1
        shifted = H(s, p - 0.3); assert abs(shifted + math.cos(float(eps[s] @ p) - 0.3 * eps[s].sum())) < 1e-10              # a moved zero = a changed argument
