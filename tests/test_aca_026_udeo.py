"""Specimen tests for ACA-026 (UDEO, TuringStack/udeo_crypto): the exact facts, the false origin of the IV constants, and the control the original omitted."""
import os
import random
from decimal import Decimal, getcontext

import pytest

SHA1_IV = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
SHA1_K = [0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xCA62C1D6]
MD5_IV = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476]
SHA256_IV = [0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19]
parity = lambda x: bin(x).count("1") % 2


def test_the_iv_words_are_not_square_root_fractions():
    getcontext().prec = 60

    def frac32(p):
        r = Decimal(p).sqrt()
        return int((r - int(r)) * 2 ** 32)
    assert [frac32(p) for p in (2, 3, 5, 7, 11)] == SHA256_IV[:5]        # the square-root fractions are SHA-256's constants
    assert not any(frac32(p) == h for p, h in zip((2, 3, 5, 7, 11), SHA1_IV))
    assert [int(Decimal(n).sqrt() * 2 ** 30) for n in (2, 3, 5, 10)] == SHA1_K   # SHA-1's K constants are square roots, scaled by 2^30


def test_h0_to_h3_are_the_byte_counting_pattern_shared_with_md5():
    pats = [bytes([0x01, 0x23, 0x45, 0x67]), bytes([0x89, 0xAB, 0xCD, 0xEF]), bytes([0xFE, 0xDC, 0xBA, 0x98]), bytes([0x76, 0x54, 0x32, 0x10])]
    assert [int.from_bytes(b, "little") for b in pats] == SHA1_IV[:4] == MD5_IV
    assert SHA1_IV[0] ^ SHA1_IV[2] == 0xFFFFFFFF and SHA1_IV[1] ^ SHA1_IV[3] == 0xFFFFFFFF


def test_the_exact_facts_stand():
    from ValaQuenta.engines.foundations.t32_nilpotency import maths as T
    assert [parity(x) for x in SHA1_IV] == [0] * 5 and [parity(x) for x in SHA1_K] == [1] * 4     # even = nilpotent, odd = involutory
    assert all(T.t32_mul(a, b) == 0 for a in SHA1_IV for b in SHA1_IV)                            # the null subalgebra
    assert T.t32_mul(SHA1_K[0], SHA1_K[0]) != 0                                                    # an odd word squares to e0


def test_the_missing_control_random_even_sets_are_not_null_subalgebras():
    from ValaQuenta.engines.foundations.t32_nilpotency import maths as T
    rng = random.Random(3)

    def even():
        while True:
            x = rng.getrandbits(32)
            if parity(x) == 0:
                return x
    hits = sum(all(T.t32_mul(a, b) == 0 for a in ws for b in ws) for ws in ([even() for _ in range(5)] for _ in range(1500)))
    assert hits == 0                                                                                # the table is zero because of the complement pairing, not parity alone


def test_the_sqrt_derived_constants_show_no_such_structure():
    from ValaQuenta.engines.foundations.t32_nilpotency import maths as T
    nil = [parity(x) == 0 for x in SHA256_IV]
    assert sum(nil) == 4                                                                            # 4 of 8, the square-law expectation
    assert not all(T.t32_mul(a, b) == 0 for a in SHA256_IV for b in SHA256_IV)


def test_chance_of_the_split():
    assert 2 ** -9 < 0.002


def _shattered():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "TuringStack", "udeo_crypto")
    return os.path.abspath(base)


def test_specimen_the_zero_words_are_not_all_in_the_linear_windows():
    base = _shattered()
    f1, f2 = os.path.join(base, "shattered_data", "shattered-1.pdf"), os.path.join(base, "shattered_data", "shattered-2.pdf")
    if not (os.path.exists(f1) and os.path.exists(f2)):
        pytest.skip("TuringStack/udeo_crypto/shattered_data is not next to this repository")
    import importlib.util
    spec = importlib.util.spec_from_file_location("aca026_sha1_engine", os.path.join(base, "sha1_zero_divisor_engine.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    d1, d2 = open(f1, "rb").read(), open(f2, "rb").read()
    b1 = [d1[i:i + 64] for i in range(0, len(d1), 64)]
    b2 = [d2[i:i + 64] for i in range(0, len(d2), 64)]
    diff = [i for i in range(len(b1)) if b1[i] != b2[i]]
    zw = sorted({w for i in diff for w in m.expanded_schedule_collapse(b1[i], b2[i])["zero_words"]})
    assert zw == [30, 31, 35, 55, 58, 61, 62, 63, 64, 65, 66]
    lin = [w for w in zw if 20 <= w <= 39 or 60 <= w <= 79]
    assert len(lin) == 9 and len(zw) - len(lin) == 2        # 55 and 58 are in the Maj window: "specifically inside the linear windows" is contradicted
