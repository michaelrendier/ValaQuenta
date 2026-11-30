"""The angular_rank engine: computed results, and specimen tests that pin the ACA-010 artefacts (two numbers called "the same measurement", a
"reportable" flag that fires on noise half the time, a baseline quoted as the null for the wrong question, a calibration with no null). The engine
had no tests before the Clean House pass of 2026-11-29. The phonetic-face tests need the CMUdict corpus and the VAPMIP module on this machine."""
import math
import os
import sys

import numpy as np
import pytest

from ValaQuenta.engines.sedenion_algebra.angular_rank import maths as M
from ValaQuenta.engines.sedenion_algebra.angular_rank.tools import AngularRankModule

A = [0.0] * 16
A[1] = A[10] = 1.0 / math.sqrt(2.0)
_VAPMIP = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'VAPMIP'))


def _cd_mul(x, y):
    """Cayley-Dickson product by the standard doubling (a,b)(c,d) = (ac - d*b, da + bc*), independent of box_kite."""
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    conj = lambda z: np.concatenate([z[:1], -z[1:]]) if len(z) > 1 else z.copy()
    return np.concatenate([_cd_mul(a, c) - _cd_mul(conj(d), b), _cd_mul(d, a) + _cd_mul(b, conj(c))])


def _L(a):
    n = len(a)
    return np.stack([_cd_mul(np.asarray(a, float), np.eye(n)[j]) for j in range(n)], axis=1)


# ---- computed (results treatment) ----------------------------------------------------------------------

def test_the_448_split_is_reproduced_by_an_independent_cayley_dickson_product():
    s = np.linalg.svd(_L(A), compute_uv=False)
    assert (int((abs(s - math.sqrt(2)) < 1e-9).sum()), int((abs(s - 1) < 1e-9).sum()), int((abs(s) < 1e-9).sum())) == (4, 8, 4)
    assert np.allclose(_L(A), M.left_mul_matrix(A), atol=1e-12) and M.verify_null_space()['matches_published']


def test_84_of_the_210_pairs_e_i_plus_or_minus_e_j_are_zero_divisors_each_with_nullity_4():
    import itertools
    counts = {}
    for i, j in itertools.combinations(range(1, 16), 2):
        for sg in (1, -1):
            v = np.zeros(16)
            v[i], v[j] = 1 / math.sqrt(2), sg / math.sqrt(2)
            k = int((np.linalg.svd(_L(v), compute_uv=False) < 1e-9).sum())
            counts[k] = counts.get(k, 0) + 1
    assert counts == {0: 126, 4: 84}


def test_the_internal_channel_has_zero_kernel_energy_because_L_a_is_antisymmetric():
    r = M.internal_channel_check(A)
    assert r['antisymmetry_max'] == 0.0 and r['internal_kernel_fraction'] < 1e-28 and r['isotropic_kernel_fraction'] == 0.25


def test_the_isotropic_kernel_fraction_has_mean_a_quarter_and_the_beta_standard_deviation():
    from scipy.stats import beta
    rng = np.random.default_rng(11)
    for n in (3, 20):
        fr = [M.null_occupancy(M.datum(rng.standard_normal((n, 16)), 'n'), A)['fraction'] for _ in range(3000)]
        assert np.mean(fr) == pytest.approx(0.25, abs=3 * beta.std(2 * n, 6 * n) / math.sqrt(3000))
        assert np.std(fr) == pytest.approx(beta.std(2 * n, 6 * n), rel=0.06)


def test_a_field_summed_downstream_reads_a_quarter_and_one_routed_through_L_a_reads_zero():
    rng = np.random.default_rng(5)
    x = rng.standard_normal((300, 16))
    assert M.null_occupancy(M.datum(x, 'direct'), A)['fraction'] == pytest.approx(0.25, abs=0.02)
    through = M.null_occupancy(M.datum(x @ M.left_mul_matrix(A).T, 'through'), A)
    assert through['fraction'] < 1e-28 and through['consistent_with_internal']
    assert not M.null_occupancy(M.datum(x, 'direct'), A)['consistent_with_internal']          # 0.25 refutes "purely internal"


def test_the_kernel_test_is_one_sided_an_external_signal_inside_the_image_is_invisible():
    rng = np.random.default_rng(6)
    img = M.datum(rng.standard_normal((100, 16)) @ M.left_mul_matrix(A).T, 'external_in_image')
    assert M.null_occupancy(img, A)['consistent_with_internal']                                # an external signal that looks internal


def test_the_datum_stamp_sees_a_change_of_1e_11_and_not_1e_14_on_elements_of_size_3():
    base = np.random.default_rng(0).standard_normal((5, 16)) + 3.0
    d0 = M.datum(base, 'x')
    b = base.copy(); b[0, 0] += 1e-11
    c = base.copy(); c[0, 0] += 1e-14
    assert M.datum(b, 'x').stamp != d0.stamp and M.datum(c, 'x').stamp == d0.stamp


def test_the_winding_of_the_phase_error_is_zero_for_e_below_R_and_not_for_e_above():
    phi = np.linspace(0, 2 * math.pi, 200001); k = 3
    w = lambda e: float(np.sum(np.diff(np.unwrap(np.angle((np.exp(1j * phi) + e * np.exp(-1j * k * phi)) * np.exp(-1j * phi))))) / (2 * math.pi))
    assert all(abs(w(e)) < 1e-9 for e in (0.05, 0.25, 0.7, 0.95))
    assert w(1.3) == pytest.approx(-(k + 1), abs=1e-6)                    # 1 + e exp(-4 i phi) winds four times the other way
    # a net winding of 0 follows from e < R for any e: it is not a property of the gearing ratio


# ---- specimen tests: the retracted statements stay measured ---------------------------------------------

def test_specimen_question_1_and_question_3_are_independent():
    K = np.asarray(M.null_space(A)['basis']).T
    inside = M.datum(np.tile(K[:, 0], (50, 1)), 'identical_in_kernel')
    rng = np.random.default_rng(2)
    outside = M.datum(rng.standard_normal((50, 16)) @ (np.eye(16) - K @ K.T), 'outside_kernel')
    r1, e1 = M.angular_residual(inside)['mean_angular_residual'], M.null_occupancy(inside, A)['excess']
    r2, e2 = M.angular_residual(outside)['mean_angular_residual'], M.null_occupancy(outside, A)['excess']
    assert r1 == pytest.approx(0.0, abs=1e-7) and e1 == pytest.approx(0.75, abs=1e-9)        # no direction, all in the kernel
    assert r2 > 0.9 and e2 == pytest.approx(-0.25, abs=1e-9)                                  # all direction, none in the kernel


def test_specimen_the_old_reportable_rule_fires_on_noise_about_half_the_time_and_the_new_one_about_5_percent():
    rng = np.random.default_rng(8)
    old = new = 0
    N = 1000
    for _ in range(N):
        r = M.null_occupancy(M.datum(rng.standard_normal((20, 16)), 'n'), A)
        old += r['reportable_before_2026_11_29']
        new += r['reportable']
    assert 0.44 < old / N < 0.57 and 0.03 < new / N < 0.08


def test_specimen_the_isotropic_baseline_is_the_wrong_null_for_a_nonnegative_embedding():
    rng = np.random.default_rng(4)
    E = M.datum([M.embed_log_bands(rng.exponential(1.0, 4096)) for _ in range(120)], 'white_noise_bands')
    r = M.null_occupancy(E, A)
    assert r['fraction'] > 0.45 and r['reportable']                       # the isotropic null calls white noise a signal
    m = M.null_occupancy_matched(E, A, trials=100)
    assert abs(m['excess_over_null']) < 1e-3                              # the matched null does not
    assert M.angular_residual(E)['mean_angular_residual'] < 0.05          # and the residual sits near the common mode
    assert M.score_against_calibration(0.027)['verdict'].startswith('COLLAPSED')       # not a scalar address (that is < 0.01), and not noise either


def test_the_residual_of_an_isotropic_field_scores_highly_angular_so_a_verdict_needs_its_null():
    rng = np.random.default_rng(9)
    d = M.datum(rng.standard_normal((23, 16)), 'iso23')
    n = M.angular_residual_null(d, trials=60)
    assert n['isotropic_mean'] > 0.9 and M.score_against_calibration(n['residual'])['verdict'].startswith('HIGHLY')
    assert 'ASSIGNED' in M.score_against_calibration(0.3)['verdict_basis']


@pytest.mark.skipif(not os.path.isdir(_VAPMIP) or not os.path.exists(os.path.join(_VAPMIP, 'phonetic_face.py')), reason='VAPMIP/phonetic_face.py not on this machine')
def test_the_phonetic_face_residual_is_0_385_on_23_words_and_a_column_shuffle_gives_the_same():
    sys.path.insert(0, _VAPMIP)
    try:
        import phonetic_face as PF
        sp = PF.PhoneticSpace()
    except Exception as ex:                                                                # CMUdict not installed
        pytest.skip('phonetic face unavailable: %r' % (ex,))
    words = ['hot', 'cold', 'up', 'down', 'light', 'dark', 'stone', 'river', 'engine', 'copper', 'quiet', 'orbit', 'iron', 'garden', 'day', 'night',
             'good', 'bad', 'true', 'false', 'man', 'dog', 'water']
    V = np.array([sp.noun(w) for w in words]); V = V[np.linalg.norm(V, axis=1) > 0]
    n = M.angular_residual_null(M.datum(V, 'phonetic_23'), trials=200)
    assert n['residual'] == pytest.approx(0.3852, abs=2e-3)                               # the page quotes 0.4020
    assert abs(n['residual'] - n['shuffled_mean']) < 3 * n['shuffled_sd'] + 2e-3         # nothing beyond the per-feature values


def test_the_calibration_note_carries_the_retraction():
    assert 'RETRACTED' in M.CALIBRATION['phonetic_face']['note_']


def test_module_registers_the_computed_equations():
    m = AngularRankModule()
    names = {e.name for e in m.formulary()}
    assert m.version == '0.2' and m.confidence_floor == 'THEORETICAL' and len(names) == 15
    assert {'internal_channel_check', 'null_occupancy_matched', 'angular_residual_null'} <= names
