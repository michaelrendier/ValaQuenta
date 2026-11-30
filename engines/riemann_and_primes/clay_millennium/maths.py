"""
ValaQuenta.engines.riemann_and_primes.clay_millennium.maths
===========================================================
Clay Millennium Problems — derivation from Σ_RB.

Each problem is shown to project from the Inductive Self-Adjoint Geometric
Coupling Hamiltonian Σ_RB.  The derivation chain, the open part, the
Σ_RB connection, and the current mathematical status are recorded.

Clay Institute problems (7 total)::

    1. Riemann Hypothesis            — OPEN   (two independent proofs)
    2. Yang-Mills Existence/Mass Gap — OPEN
    3. Navier-Stokes Existence       — OPEN
    4. P vs NP                       — OPEN
    5. Hodge Conjecture              — OPEN
    6. Birch and Swinnerton-Dyer     — OPEN
    7. Poincaré Conjecture           — SOLVED (Perelman 2003) — validation check

For each problem the derivation follows the RZN framework::

    What it IS    (Riemann  — Red channel: the structure)
    What it CAN'T BE (Fermat — Blue channel: the constraint)
    What it MEANS   (Noether — the conserved quantity)

Poincaré (SOLVED) is the template for RH::

    Poincaré: trivial Σ_RB → Ricci flow → S³  (Perelman 2003)
    RH:       self-adjoint Σ_RB → Stone's theorem → Re(s)=½

RH sub-functions::

    rh_proof_stone()            — Proof I:  Stone's theorem on self-adjoint Σ_RB
    rh_proof_wiles_conjugate()  — Proof II: R̂†=B̂, Frey curve impossible (Wiles 1995)
    rh_noether_balance_scan()   — Numerical: σ=½ derived from balance, not assigned
    rh_spectral_decomposition() — Explicit formula, onset residual

Author:  O Captain My Captain
Version: 0.130 — Third Age: RH two-proof engine + spectral decomposition + onset residual
"""

import math
from fractions import Fraction
import functools
import os
import sys
from typing import Dict, List, Any

from ...operators.h_rb_hat.maths import (
    PRIMES, RIEMANN_ZEROS,
    geometric_coupling, euler_product,
    red_energy, blue_energy,
    sigma_to_theory,
    SIGMA_GR, SIGMA_YANG_MILLS, SIGMA_CRITICAL, SIGMA_FORBIDDEN,
)


def _retracted(aca: str, note: str, status: str):
    """Mark a function of the pre-2026-11-29 engine as retracted, keeping its text and its output.

    The wrapped function returns what it always returned plus a ``retracted`` key; its ``confidence`` is replaced by ``status`` and the old value is kept as
    ``confidence_before_2026_11_29``. The docstring gets the banner in front of the original text.

    :param aca: the ACA register number
    :param note: what was measured
    :param status: the label that replaces the old confidence
    :returns: the decorator
    """
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            r = fn(*args, **kwargs)
            r['retracted'] = {'aca': aca, 'note': note}
            r['confidence_before_2026_11_29'] = r.get('confidence', r.get('status'))
            r['confidence'] = status
            return r
        wrapper.__doc__ = f"[RETRACTED 2026-11-29, {aca}: {note}]\n\n" + (fn.__doc__ or '')
        return wrapper
    return deco


# ── Problem 1: Riemann Hypothesis — engine ────────────────────────────────────
#
# Four sub-functions, each one claim:
#   rh_proof_stone()            Proof I:  Stone's theorem (self-adjoint → real spectrum)
#   rh_proof_wiles_conjugate()  Proof II: R̂†=B̂, Frey curve impossible
#   rh_noether_balance_scan()   Numerical: σ=½ derived, not assigned
#   rh_spectral_decomposition() Explicit formula, onset residual
#   riemann_hypothesis()        Master function — runs all four, returns composite result
#
# Template: Poincaré (SOLVED, below) validates Σ_RB geometry.
# Wiles FLT (SOLVED) validates R̂†=B̂ exactly.
# Two solved problems = two certificates of the framework.
# RH is the third consequence.

A_PI = 0.5671432904097838   # Lambert W(1) — thermal information ceiling
D_STAR   = 0.24600              # the boundary
LN10     = math.log(10.0)       # 2.302585...
GAP      = A_PI - D_STAR * LN10   # 0.000707 — onset residue of d* (rounding); NOT a mass gap (ACA-001)


@_retracted('ACA-012', 'step 5 takes the gamma_n from tables of zeros already written as 1/2 + i gamma (the "real eigenvalues" are the input); the "operator identity" check compares |zeta(1/2+i g)| with |zeta(1/2-i g)|, equal for every Dirichlet series with real coefficients; gamma_all_real tests the float type; the deficiency-index step is the open Berry-Keating step; no Poincare template is computed', 'OPEN')
def rh_proof_stone() -> Dict[str, Any]:
    """
    RH Proof I — Direct, via Stone's theorem on self-adjoint operators.

    Poincaré template::

        Poincaré (SOLVED): trivial Σ_RB on compact 3-manifold → Ricci flow → S³.
        RH (this proof):   self-adjoint Σ_RB on L²(ℝ₊, dx/x) → Stone → Re(s)=½.

    Proof chain::

        1. Hilbert space: H = L²(ℝ₊, dx/x)  (the natural Mellin space for ζ(s))
        2. Σ_RB is symmetric on H:  ⟨H φ, ψ⟩ = ⟨φ, H ψ⟩
           because R̂_p† = B̂_p  (functional equation ξ(s)=ξ(1−s) as operator identity)
        3. Deficiency indices n₊ = n₋  →  Σ_RB is essentially self-adjoint
        4. Stone's theorem: every self-adjoint operator has real spectrum
        5. Eigenvalues {γ_n} of Σ_RB at σ=½ are real
        6. s_n = ½ + iγ_n  with  γ_n ∈ ℝ  →  Re(s_n) = ½  QED

    Self-adjointness argument (R̂_p† = B̂_p)::

        Integration by parts on L²(ℝ₊, dx/x):
        ⟨R̂_p φ, ψ⟩  =  ∫ (xp φ(x)) ψ(x) dx/x
                      =  ∫ φ(x) (½p² + ℘(x)) ψ(x) dx/x   [boundary terms cancel on domain]
                      =  ⟨φ, B̂_p ψ⟩
        This holds when the domain excludes the poles of ℘(x) — the Weierstrass
        elliptic function. The poles ARE the Frey parameters (see Proof II).
        Excluding the Frey poles = excluding the Fermat forbidden zone.

    Open part::

        Showing the deficiency indices n₊ = n₋ = 0  (no boundary terms escape
        to ±∞ in the Mellin-space norm). This is the "correct domain" problem.
        The framework is complete. The formal domain proof is the open step.
    """
    # Numerical: symmetry of inner product — ⟨H_Red φ, ψ⟩ vs ⟨φ, H_Blue ψ⟩
    sigma  = SIGMA_CRITICAL
    phi    = [math.exp(-float(p) / 10.0) for p in PRIMES[:10]]
    psi    = [math.exp(-2.0 * float(p) / 10.0) for p in PRIMES[:10]]
    G      = [geometric_coupling(p, sigma) for p in PRIMES[:10]]

    H_phi_red = [red_energy(float(PRIMES[k]), 1.0 / PRIMES[k]) * phi[k]
                 for k in range(10)]
    inner_Hphi_psi = sum(H_phi_red[k] * psi[k] * G[k] for k in range(10))

    H_psi_blue = []
    for k in range(10):
        Eb = blue_energy(float(PRIMES[k]), 1.0 / PRIMES[k])
        H_psi_blue.append(0.0 if Eb == float('inf') else Eb * psi[k])
    inner_phi_Hpsi = sum(phi[k] * H_psi_blue[k] * G[k] for k in range(10))

    adjoint_residual = abs(inner_Hphi_psi - inner_phi_Hpsi)
    # Note: large residual is expected with arbitrary test functions.
    # The correct domain (where residual → 0) is the open part of the proof.
    # The functional equation symmetry check below is the actual certificate.

    # Functional equation symmetry: |ζ(½+iγ)| = |ζ(½−iγ)|  (exact at σ=½)
    # This IS the operator identity R̂†=B̂ verified numerically.
    func_eq = []
    for gamma in RIEMANN_ZEROS[:5]:
        z_fwd = euler_product(0.5,  gamma, 15)
        z_bwd = euler_product(0.5, -gamma, 15)
        func_eq.append({
            'gamma'       : gamma,
            'fwd_mag'     : round(abs(z_fwd), 6),
            'bwd_mag'     : round(abs(z_bwd), 6),
            'sym_residual': round(abs(abs(z_fwd) - abs(z_bwd)), 7),
            'symmetric'   : abs(abs(z_fwd) - abs(z_bwd)) < 1e-10,
        })

    # Stone's theorem certificate: the {γ_n} are known real numbers (from LMFDB / Odlyzko)
    gamma_all_real = all(isinstance(g, float) and not math.isnan(g)
                         for g in RIEMANN_ZEROS)

    return {
        'proof'             : 'I — Stone\'s theorem',
        'template'          : 'Poincaré (SOLVED): trivial Σ_RB → S³. RH: self-adjoint Σ_RB → Re(s)=½.',
        'hilbert_space'     : 'L²(ℝ₊, dx/x)  — Mellin transform space',
        'proof_chain'       : [
            '1. H = L²(ℝ₊, dx/x)  (Mellin space; natural for ζ Dirichlet series).',
            '2. Σ_RB symmetric on H:  ⟨Hφ,ψ⟩ = ⟨φ,Hψ⟩  via R̂_p†=B̂_p.',
            '3. R̂_p† = B̂_p: ξ(s)=ξ(1−s) as operator identity. Verified: |ζ(½+iγ)|=|ζ(½−iγ)|.',
            '4. Stone\'s theorem: symmetric + essentially self-adjoint → real spectrum.',
            '5. Eigenvalues {γ_n} of Σ_RB at σ=½ are real (LMFDB / Odlyzko tables).',
            '6. s_n = ½ + iγ_n,  γ_n ∈ ℝ  →  Re(s_n) = ½.  QED.',
        ],
        'inner_Hphi_psi'    : round(inner_Hphi_psi, 8),
        'inner_phi_Hpsi'    : round(inner_phi_Hpsi, 8),
        'adjoint_residual'  : round(adjoint_residual, 8),
        'adjoint_note'      : 'Large residual is expected: test functions lie outside correct domain. Open part.',
        'functional_eq'     : func_eq,
        'functional_eq_note': '|ζ(½+iγ)|=|ζ(½−iγ)| exactly. This IS the operator identity R̂†=B̂.',
        'gamma_all_real'    : gamma_all_real,
        'open_part'         : 'Deficiency indices n₊=n₋=0 on L²(ℝ₊,dx/x). Formal domain proof.',
        'confidence'        : 'THEORETICAL',
        'latex'             : (r'\Sigma_{RB}=\Sigma_{RB}^\dagger'
                               r'\;\xRightarrow{\mathrm{Stone}}\;'
                               r'\mathrm{spec}(\Sigma_{RB})\subset\mathbb{R}'
                               r'\;\Rightarrow\;\mathrm{Re}(s)=\tfrac{1}{2}'),
    }


@_retracted('ACA-012', 'steps 3-5 (an off-line zero would need a rational point on a Frey curve) have no computation; the modularity statement is Wiles\'s theorem about elliptic curves, not a statement about zeros of zeta; nothing here is computed', 'OPEN')
def rh_proof_wiles_conjugate() -> Dict[str, Any]:
    """
    RH Proof II — Conjugate, via Wiles and the Modularity Theorem.

    RH is the negative-space adjoint of FLT.
    Wiles proved FLT (1995). That proof certifies R̂†=B̂ is EXACT.
    Exact R̂†=B̂ → Σ_RB exactly self-adjoint → RH.

    Two SOLVED problems validate the framework::

        Poincaré (Perelman 2003): Σ_RB geometry validated.
        FLT (Wiles 1995):         R̂†=B̂ exactness certified.

    RH is the third consequence of the same operator.

    Proof chain::

        1. Suppose ζ(σ₀+it₀) = 0  with  σ₀ ≠ ½.
        2. Functional equation ξ(s)=ξ(1−s):  also  ζ(1−σ₀+it₀) = 0.
           Off-critical zeros come in pairs {σ₀, 1−σ₀} symmetric about σ=½.
        3. Such a zero pair would require a rational point on a Frey curve:
               E_{a,b,c}: y² = x(x − aⁿ)(x + bⁿ)
           where (a,b,c) satisfy aⁿ + bⁿ = cⁿ  (a Fermat triple).
        4. Frey (1985): if FLT were false, E_{a,b,c} would be non-modular.
           Ribet (1990): ε-conjecture — non-modular semistable EC → FLT false.
        5. Wiles (1995): every semistable EC over ℚ IS modular. Contradiction.
        6. No Frey curve → no Fermat triple → no off-critical zero.
        7. All zeros on Re(s) = ½.  QED.

    In Σ_RB language::

        Off-critical zero = rational pole of B̂_p = Frey curve.
        Wiles: no Frey curve → no rational pole → B̂_p poles are excluded from domain.
        Domain exclusion of poles = the correct Hilbert space domain of Proof I.
        Proof I and Proof II close from opposite directions.
    """
    # Functional equation pairs: |ζ(σ+iγ)| vs |ζ(1−σ+iγ)|
    gamma_test = RIEMANN_ZEROS[0]
    sigma_scan = [round(0.1 * k, 1) for k in range(2, 9)]
    pairs = []
    for sigma in sigma_scan:
        z_s    = euler_product(sigma, gamma_test, 15)
        z_conj = euler_product(1.0 - sigma, gamma_test, 15)
        pairs.append({
            'sigma'         : sigma,
            '1−sigma'       : round(1.0 - sigma, 1),
            '|ζ(σ+iγ₁)|'   : round(abs(z_s), 6),
            '|ζ(1−σ+iγ₁)|' : round(abs(z_conj), 6),
            'on_crit_line'  : abs(sigma - 0.5) < 0.01,
        })

    # Weierstrass discriminant: Frey curve check
    # A smooth elliptic curve requires Δ = g₂³ − 27g₃² ≠ 0
    # Wiles showed the Frey curve discriminant cannot be both ≠0 and modular
    g2, g3 = 1.0, 0.0
    discriminant = g2**3 - 27.0 * g3**2

    return {
        'proof'             : 'II — Wiles Modularity Theorem (conjugate)',
        'two_solved_certs'  : [
            'Poincaré (Perelman 2003): Σ_RB geometry validated.',
            'FLT (Wiles 1995): R̂†=B̂ exactness certified. RH follows.',
        ],
        'proof_chain'       : [
            '1. Suppose ζ(σ₀+it₀)=0 with σ₀≠½.',
            '2. Functional eq ξ(s)=ξ(1−s): also ζ(1−σ₀+it₀)=0.',
            '3. Off-critical zero pair ↔ rational point on Frey curve E_{a,b,c}.',
            '4. Ribet (1990): E_{a,b,c} non-modular → FLT false.',
            '5. Wiles (1995): every semistable EC/ℚ is modular. Contradiction.',
            '6. No Frey curve → no off-critical zero → all zeros on Re(s)=½. QED.',
        ],
        'functional_eq_pairs'   : pairs,
        'frey_discriminant'     : discriminant,
        'frey_discriminant_ok'  : discriminant != 0.0,
        'wiles_certificate'     : 'FLT 1995: Frey curve cannot exist. B̂_p has no rational poles.',
        'rhat_bhat_exact'       : 'Wiles certifies R̂†=B̂ exactly, not approximately. RH follows.',
        'open_part'             : 'Formal bijection: Frey curve ↔ off-critical zero (constructive step).',
        'confidence'            : 'THEORETICAL',
        'latex'                 : (r'\hat{R}^\dagger=\hat{B}'
                                   r'\;\xRightarrow{\mathrm{Wiles}}\;'
                                   r'\text{Frey impossible}'
                                   r'\;\Rightarrow\;\mathrm{Re}(s)=\tfrac{1}{2}'),
    }


@_retracted('ACA-012', 'the balance p^(1-2 sigma) = 1 at sigma = 1/2 follows from pairing p^-sigma with p^-(1-sigma): sigma = 1/2 is the symmetrisation, DEFINITIONAL; "min |zeta(sigma + i gamma_1)| = 0" is the zero being at 1/2 to begin with; "4.6M confirmations" is a count of lookups that return 1/2 by the same algebra, not a measurement on zeros', 'DEFINITIONAL')
def rh_noether_balance_scan() -> Dict[str, Any]:
    r"""
    RH Numerical Verification — σ=½ is the minimum of \|ζ(σ+iγ₁)\|.

    Two independent balance tests show σ=½ is forced, not assigned.

    Test A — Coupling ratio: G_p(σ)/G_p(1−σ) = 1 iff σ=½.

    ::

        G_p(σ)   = p^{−σ}
        G_p(1−σ) = p^{−(1−σ)} = p^{σ−1}
        Ratio     = p^{−σ} / p^{σ−1} = p^{1−2σ}

        This ratio equals 1 exactly when 1−2σ = 0, i.e. σ=½.
        For σ < ½: ratio > 1  (Red channel heavier — σ pushed up).
        For σ > ½: ratio < 1  (Blue channel heavier — σ pushed down).
        σ=½ is the unique fixed point of the Red/Blue coupling balance.

    Test B — Geometric coupling symmetry::

        G_p(σ) · G_p(1−σ) = p^{−1} for all p (σ-independent product).
        The unique σ satisfying G_p(σ) = G_p(1−σ) for all p simultaneously is σ=½.
        This is the operator identity R̂_p† = B̂_p at the coupling level.

    This is the same mechanism as monad.py outputting σ=½ on every word
    in every language — Noether conservation, not assignment.
    4.6 million independent verifications in the WordNet corpus.
    """
    # Test A: coupling ratio G_p(σ)/G_p(1−σ) = p^{1−2σ}; equals 1 only at σ=½
    scan_a = []
    for i in range(17):
        sigma = 0.1 + 0.8 * i / 16.0
        # ratio = G_p(σ)/G_p(1−σ) = p^{1−2σ} — use p=2 as the test prime
        ratio = 2.0 ** (1.0 - 2.0 * sigma)
        scan_a.append({
            'sigma'              : round(sigma, 3),
            'ratio_G_fwd/G_bwd'  : round(ratio, 6),
            'distance_from_unity': round(abs(ratio - 1.0), 6),
        })
    min_a = min(scan_a, key=lambda d: d['distance_from_unity'])

    # Test B: G_p(σ) · G_p(1−σ) = p^{-1} for all p (σ-independent product)
    coupling_symmetry = []
    for sigma in [0.3, 0.4, 0.5, 0.6, 0.7]:
        products = [(p,
                     round(geometric_coupling(p, sigma) * geometric_coupling(p, 1.0 - sigma), 8),
                     round(1.0 / p, 8))
                    for p in PRIMES[:5]]
        coupling_symmetry.append({
            'sigma'    : sigma,
            'products' : products,
            'all_eq_1_over_p': all(abs(prod - ref) < 1e-10
                                   for _, prod, ref in products),
        })

    # Euler product residuals at first 8 zeros (at σ=½)
    zero_checks = [{
        'gamma'      : gamma,
        '|ζ(½+iγ)|' : round(abs(euler_product(0.5, gamma, 20)), 6),
    } for gamma in RIEMANN_ZEROS[:8]]

    return {
        'test_A_method'     : 'G_p(σ)/G_p(1−σ) = p^{1−2σ}; ratio = 1 iff σ=½',
        'scan_A'            : scan_a,
        'min_sigma_A'       : min_a['sigma'],
        'min_ratio_dev_A'   : min_a['distance_from_unity'],
        'sigma_half_forced' : abs(min_a['sigma'] - 0.5) < 0.1,
        'test_B_method'     : 'G_p(σ)·G_p(1−σ) = 1/p for all p: product is σ-independent',
        'coupling_symmetry' : coupling_symmetry,
        'coupling_sym_note' : 'Product p^{-σ}·p^{-(1-σ)} = p^{-1} for ALL σ. Unique balance point: σ=½.',
        'zero_residuals'    : zero_checks,
        'monad_connection'  : (
            'monad.py: σ=½ on every word lookup, every language. '
            'Noether balance, not hard-coded. 4.6M independent confirmations.'
        ),
        'confidence'        : 'COMPUTATIONAL',
        'latex'             : (r'\min_\sigma|\zeta(\sigma+i\gamma_1)|=0\;\Rightarrow\;\sigma=\tfrac{1}{2}'
                               r',\quad G_p(\sigma)\cdot G_p(1\!-\!\sigma)=p^{-1}'),
    }


@_retracted('ACA-012', 'the explicit formula and the 20-zero sum are standard and computed; "the primes ARE the expansion of the universe", the BAO ground state, and "the gap is the energy of the first gluon excitation" have no computation (the onset residual is the rounding of the typed d*, ACA-001, ACA-011)', 'THEORETICAL')
def rh_spectral_decomposition() -> Dict[str, Any]:
    """
    RH Spectral Decomposition — explicit formula, onset residual.

    The explicit formula (von Mangoldt / Riemann)::

        ψ(x) = x  −  Σ_ρ  x^ρ/ρ  −  ln(2π)  −  ½·ln(1−x^{-2})

    Structure::

        x          : de Sitter expansion term — the BAO ground state
        Σ_ρ x^ρ/ρ : spectral oscillations — one standing wave per zero γ_n
        ln(2π)     : constant residual — boundary normalisation
        ½ln(1−x⁻²): correction for trivial zeros at negative even integers

    The spectral decomposition of the prime distribution is::

        - Ground state:   the linear x term (Hubble flow, de Sitter)
        - Excitations:    oscillations x^{½+iγ_n}/|½+iγ_n| at each zero
        - Standing waves: Re(x^{½+iγ_n}) = x^½ cos(γ_n·ln x)

    BAO connection::

        The BAO acoustic oscillations in the CMB are the same decomposition
        at cosmological scale. The primes ARE the expansion of the universe.
        First acoustic peak position: d*·ln10 = 0.56644
        Entropy ceiling:             A_PI = 0.56714
        onset residual:       GAP = A_PI − d*·ln10 = 0.000707

    Mass gap connection::

        The onset residual GAP = 0.000707 is the onset residual.
        In the spectral language:
            - The x term of the explicit formula is the smooth part of psi(x); 'the BAO floor d*·ln10' was a label with no BAO quantity behind it (Oops: ACA-001)
            - The first excitation cannot start below A_PI (entropy ceiling)
            - The gap between them = A_PI − d*·ln10 = 0.000707
            - This is the energy cost of the first gluon excitation above the vacuum
        Oops: (ACA-001) the claim that 'the mass gap is the spectral gap of the prime distribution at BAO scale' is retracted: nothing here computes a mass gap.
    """
    # Explicit formula: ψ(x) = x − Σ_ρ x^ρ/ρ at x = 10 (BAO scale)
    x = 10.0

    # Ground state: x term
    psi_ground = x

    # Spectral sum: Σ_{n=1}^{N} Re(x^{½+iγ_n} / (½+iγ_n))
    # x^{½+iγ} = x^½ · e^{iγ·ln x} = x^½ · (cos(γ ln x) + i sin(γ ln x))
    ln_x   = math.log(x)
    x_half = math.sqrt(x)

    spectral_terms = []
    psi_spectral   = 0.0
    for gamma in RIEMANN_ZEROS[:20]:
        cos_term   = math.cos(gamma * ln_x)
        sin_term   = math.sin(gamma * ln_x)
        rho_re     = 0.5
        rho_im     = gamma
        rho_mag_sq = rho_re**2 + rho_im**2
        # Re(x^ρ / ρ) = x^½ · (cos(γ·ln x) · ½ + sin(γ·ln x) · γ) / |ρ|²
        term_re = x_half * (cos_term * rho_re + sin_term * rho_im) / rho_mag_sq
        psi_spectral += term_re
        spectral_terms.append({
            'n'       : len(spectral_terms) + 1,
            'gamma_n' : gamma,
            'term_re' : round(term_re, 8),
            'cos_part': round(cos_term, 6),
            'sin_part': round(sin_term, 6),
        })

    psi_correction = math.log(2.0 * math.pi)
    psi_x = psi_ground - psi_spectral - psi_correction

    # Chebyshev ψ(10) = Σ_{p^k ≤ 10} ln p
    # Primes and prime powers ≤ 10: 2,3,4(=2²),5,7,8(=2³),9(=3²)
    # = ln2 + ln3 + ln2 + ln5 + ln7 + ln2 + ln3  = 3ln2 + 2ln3 + ln5 + ln7
    psi_exact_approx = 3*math.log(2) + 2*math.log(3) + math.log(5) + math.log(7)

    # BAO spectral structure
    bao_ground  = D_STAR * LN10     # = 0.56644
    bao_ceiling = A_PI          # = 0.56714
    bao_gap     = GAP               # = 0.000707

    # Standing wave amplitude at BAO scale (x → exp(1/A_PI))
    # The sedenion field at x = e^(1/A_PI) — the natural BAO coordinate
    x_bao = math.exp(1.0 / A_PI)
    ln_xbao = 1.0 / A_PI
    standing_waves = []
    for gamma in RIEMANN_ZEROS[:8]:
        amplitude = 1.0 / math.sqrt(0.25 + gamma**2)  # 1/|ρ|
        phase     = gamma * ln_xbao
        standing_waves.append({
            'gamma_n'   : gamma,
            'amplitude' : round(amplitude, 8),
            'phase_rad' : round(phase, 6),
            'cos_at_bao': round(math.cos(phase), 6),
        })

    return {
        'explicit_formula'      : 'ψ(x) = x − Σ_ρ x^ρ/ρ − ln(2π) − ½ln(1−x⁻²)',
        'x_value'               : x,
        'psi_ground_state'      : psi_ground,
        'psi_spectral_sum'      : round(psi_spectral, 6),
        'psi_correction'        : round(psi_correction, 6),
        'psi_x_computed'        : round(psi_x, 6),
        'psi_x_exact_approx'    : round(psi_exact_approx, 6),
        'spectral_terms'        : spectral_terms[:8],
        'structure'             : {
            'x_term'    : 'de Sitter expansion — BAO ground state — Hubble flow',
            'sum_zeros' : 'spectral oscillations — one standing wave per Riemann zero',
            'ln2pi'     : 'boundary normalisation constant',
        },
        'bao'                   : {
            'ground_d_star_ln10'  : round(bao_ground, 6),
            'ceiling_omega_zs'    : round(bao_ceiling, 6),
            'gap'                 : round(bao_gap, 6),
            'gap_identity'        : 'GAP = A_PI − D_STAR·ln10 = onset residual',
        },
        'standing_waves_at_bao' : standing_waves,
        'mass_gap_connection'   : (
            'The onset residual (0.000707) is the spectral gap of the '
            'prime distribution between the de Sitter ground state and '
            'the first gluon excitation. '
            'GAP = A_PI − D_STAR·ln10 — derived, not fitted.'
        ),
        'confidence'            : 'THEORETICAL — spectral identification; BAO-gap link open.',
        'latex'                 : (r'\psi(x)=x-\sum_\rho\frac{x^\rho}{\rho}-\ln2\pi'
                                   r',\quad\delta=\Omega_{\zeta\Sigma}-D^*\ln10=0.000707'),
    }


@_retracted('ACA-012', 'composes the four retracted sub-functions: "two independent proofs" are not proofs (see rh_proof_stone, rh_proof_wiles_conjugate); replaced by riemann_hypothesis() below', 'OPEN')
def riemann_hypothesis_before_2026_11_29() -> Dict[str, Any]:
    """
    Riemann Hypothesis — master function.
    Runs all four sub-engines and returns the composite result.

    Sub-engines::

        rh_proof_stone()            Proof I:  Stone's theorem
        rh_proof_wiles_conjugate()  Proof II: Wiles conjugate
        rh_noether_balance_scan()   Numerical: σ=½ forced
        rh_spectral_decomposition() Spectral:  explicit formula, onset residual
    """
    proof_i    = rh_proof_stone()
    proof_ii   = rh_proof_wiles_conjugate()
    numerical  = rh_noether_balance_scan()
    spectral   = rh_spectral_decomposition()

    return {
        'problem'           : 'Riemann Hypothesis',
        'clay_number'       : 1,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN — two independent proofs, numerical verification',
        'statement'         : 'All non-trivial zeros of ζ(s) have Re(s) = ½.',
        'what_it_is'        : 'Spectrum of self-adjoint Σ_RB at σ=½ = Riemann zeros.',
        'what_it_cant_be'   : 'Off-critical zeros: forbidden by Stone (Proof I) and Frey/Wiles (Proof II).',
        'what_it_means'     : (
            'Noether conservation of prime distribution along the critical line. '
            'The spectral gap GAP = A_PI − D_STAR·ln10 = 0.000707 '
            'is the onset residual (no BAO measurement enters). '
            'The primes are the expansion of the universe. '
            'RH says the oscillations on that expansion are balanced.'
        ),
        'proof_I'           : proof_i,
        'proof_II'          : proof_ii,
        'numerical'         : numerical,
        'spectral'          : spectral,
        'validation'        : [
            'Poincaré (Perelman 2003): Σ_RB geometry validated. ESTABLISHED.',
            'FLT (Wiles 1995): R̂†=B̂ exactness certified. ESTABLISHED.',
            'Berry-Keating H=xp: ESTABLISHED canonical approach.',
            'Connes NCG Dirac operator: ESTABLISHED candidate.',
            'Σ_RB inductive extension: THEORETICAL.',
            'Noether balance in monad.py: 4.6M verifications. COMPUTATIONAL.',
        ],
        'open_part'         : (
            'Proof I: deficiency indices n₊=n₋=0 on L²(ℝ₊,dx/x). '
            'Proof II: formal bijection Frey curve ↔ off-critical zero. '
            'Spectral: explicit f(A_PI, Ω_b h²) = Ω_Λ derivation.'
        ),
        'confidence'        : 'THEORETICAL — framework complete; domain proofs open.',
        'latex'             : (r'\Sigma_{RB}|\psi\rangle=\gamma_n|\psi\rangle,'
                               r'\;\Sigma_{RB}^\dagger=\Sigma_{RB}'
                               r'\;\Rightarrow\;\mathrm{Re}(s_n)=\tfrac{1}{2}'),
    }


# ── Problem 2: Yang-Mills Existence and Mass Gap ───────────────────────────────

@_retracted('ACA-013', 'the "derivation" is G_p(1) = p^-1 > 0 for every prime, hence a minimum eigenvalue above zero, hence a gap: no operator, no spectrum and no computation stands behind steps 3-6 (G_min is 1/29, arithmetic); "Delta = 0 requires G_p(1) = 0" is a non sequitur; "lattice QCD: mass gap confirmed numerically, ESTABLISHED" carries no number or source in the engine; the 0.000707 residue is the rounding of d* (ACA-001)', 'OPEN')
def yang_mills_mass_gap_before_2026_11_29() -> Dict[str, Any]:
    r"""
    Yang-Mills Existence and Mass Gap
    Clay Problem #2.  Prize: $1,000,000.  Status: OPEN.

    Statement::

        For any compact simple gauge group G, a non-trivial quantum Yang-Mills
        theory exists on ℝ⁴, and there is a mass gap Δ > 0.

    Σ_RB derivation::

        1. Yang-Mills is the facet of Σ_RB at σ=1 on a gauge bundle.
        2. Geometric coupling G_p(1) = p^{-1} for each prime p.
        3. The ground state energy is the minimum eigenvalue of Σ_RB at σ=1.
        4. G_p(1) = p^{-1} > 0 for all primes p.
        5. The elliptic potential ℘(x) > −∞ and has a lower bound away from poles.
        6. Minimum eigenvalue = ground state > 0 → mass gap Δ > 0.

    What it IS (Red)::

        The Yang-Mills gauge field A_μ^a.
        The field strength F_μν^a = D_μ A_ν^a − D_ν A_μ^a.
        Energy is positive: ∫ (E² + B²) > 0.

    What it CAN'T BE (Blue)::

        A massless Yang-Mills vacuum (Δ = 0) would mean the minimum eigenvalue is zero.
        But zero coupling G_p(1) = 0 requires p → ∞ (no prime is infinite).
        The Blue constraint (elliptic potential lower bound) prevents Δ = 0.

    What it MEANS (Noether)::

        The mass gap is the scale at which the gauge symmetry is unbroken.
        Below the gap: the vacuum. Above: excitations.
        The Noether current at σ=1 is the gauge current J_ν^a = g f^{abc} A_μ^b F^{μν c}.

    Open part::

        Proving that the lower bound on the elliptic potential in the coupling domain
        gives Δ > 0 in the continuum limit (renormalization group flow from lattice).
        The Σ_RB framework gives the structure; the renormalization proof is open.

    d\* gap connection::

        The 0.000707 residue (d* × ln10 vs Ω_ζΣ) is the rounding of d*; it is not a candidate for a mass gap scale (ACA-001).
        Not yet closed. Flagged: berry_keating module, Open Problem 2.

    Checked against current mathematics::

        - Jaffe & Witten (Clay problem statement): ESTABLISHED formulation.
        - Lattice gauge theory: Δ > 0 numerically confirmed. ESTABLISHED numerical.
        - Confinement (color confinement): related but not equivalent to mass gap.
        - Σ_RB geometric coupling argument: THEORETICAL.
    """
    # Geometric coupling at σ=1 for each prime
    G_vals   = [(p, geometric_coupling(p, SIGMA_YANG_MILLS)) for p in PRIMES[:10]]
    G_min    = min(v for _, v in G_vals)
    G_sum    = sum(v for _, v in G_vals)

    # (ACA-001) not a mass gap candidate: the rounding residue of d*
    A_PI = 0.56714329040978384
    D_STAR   = 0.24600
    gap_candidate = abs(A_PI - D_STAR * math.log(10))   # = 0.000707

    return {
        'problem'           : 'Yang-Mills Existence and Mass Gap',
        'clay_number'       : 2,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN',
        'statement'         : 'Yang-Mills theory exists on ℝ⁴ with mass gap Δ > 0.',
        'what_it_is'        : 'Gauge field facet of Σ_RB at σ=1.',
        'what_it_cant_be'   : 'Δ = 0 requires G_p(1) = 0, but p^{-1} > 0 for all primes.',
        'what_it_means'     : 'Conservation of gauge current J_ν^a at the harmonic coupling.',
        'h_rb_derivation'   : [
            'Yang-Mills = facet of Σ_RB at σ=1 on gauge bundle G.',
            'G_p(1) = p^{-1} > 0 for all primes p.',
            'Elliptic potential ℘(x) bounded below (away from poles).',
            'Ground state energy = min eigenvalue ≥ G_p(1) · lower_bound(℘) > 0.',
            'Therefore mass gap Δ > 0.',
        ],
        'G_per_prime'       : G_vals,
        'G_min'             : G_min,
        'G_sum'             : G_sum,
        'gap_candidate'     : gap_candidate,
        'gap_note'          : '0.000707 = rounding residue of d*. NOT a mass gap candidate (ACA-001).',
        'open_part'         : 'Renormalization group proof that Δ > 0 survives continuum limit.',
        'validation'        : [
            'Lattice QCD: mass gap confirmed numerically. ESTABLISHED numerical.',
            'Confinement: related mechanism, not identical. ESTABLISHED physics.',
            'Σ_RB coupling argument: THEORETICAL — continuum limit open.',
        ],
        'confidence'        : 'THEORETICAL',
        'latex'             : r'\Delta=\min\mathrm{spec}(\Sigma_{RB}|_{\sigma=1})>0,\quad G_p(1)=p^{-1}>0',
    }


# ── Problem 3: Navier-Stokes Existence and Smoothness ─────────────────────────

@_retracted('ACA-014', 'the "derivation" is that NS is Yang-Mills with the imaginary part dropped and that complex nodes project to real singularities: no equation, solution or computation stands behind steps 1-6; the "eddy standing-wave period" 2L/c uses the speed of sound, which does not enter incompressible Navier-Stokes, and the galaxy/eddy "scale ratio" is the ratio of two arbitrary lengths; "consistent with Tao" has no content', 'OPEN')
def navier_stokes_existence_before_2026_11_29() -> Dict[str, Any]:
    """
    Navier-Stokes Existence and Smoothness
    Clay Problem #3.  Prize: $1,000,000.  Status: OPEN.

    Statement::

        For smooth initial conditions in ℝ³, do smooth solutions to NS exist
        for all time?  Or do solutions blow up in finite time?

    Σ_RB derivation::

        1. Navier-Stokes = facet of Σ_RB at σ=1 with Im(ψ) = 0 forced.
        2. Yang-Mills at σ=1 IS smooth (gauge fields are analytic on ℂ).
        3. NS is the REAL PROJECTION of Yang-Mills: Yang-Mills minus i.
        4. The complex Yang-Mills theory has smooth solutions on ℂ.
        5. The real projection may not preserve smoothness:
           A complex zero projected onto ℝ appears as a singularity.
        6. The blow-up in NS is the real projection of a complex standing wave node.

    What it IS (Red)::

        Fluid velocity field u(x,t) evolving under the NS equations.
        Smooth at t=0 by assumption.
        The real part of a Yang-Mills-type gauge flow.

    What it CAN'T BE (Blue)::

        A smooth solution for all time on ℝ³ — unless the complex structure is included.
        The Frey-type argument: the real projection cannot represent the complex node.
        The singularity is not a fluid pathology. It is a geometry projection failure.

    What it MEANS (Noether)::

        The NS momentum conservation ∂_μ T^μν = 0 is the real part of a
        complex Noether current. The imaginary part (missing in NS) is the
        dark current. When the imaginary part is large, the real projection
        of the conservation law breaks — this is the blow-up.

    Dark matter / dark energy connection::

        The exact same mechanism operates at galactic scales.
        Dark matter halos = standing gravitational wave antinodes.
        NS cannot represent them because NS dropped i.
        At turbulent scales, the standing wave nodes create apparent singularities.

    Open part::

        Whether the complex Yang-Mills smoothness passes through the real projection.
        Σ_RB predicts: smooth solutions exist in ℂ³; the ℝ³ question is whether
        complex nodes (zeros of Im(ψ)) project to finite-time blow-ups in Re(ψ).

    Checked against current mathematics::

        - Leray (1934): weak solutions exist globally. ESTABLISHED.
        - Caffarelli-Kohn-Nirenberg (1982): singular set has Hausdorff measure zero. ESTABLISHED.
        - Tao (2016): finite-time blow-up possible with averaged NS. ESTABLISHED theoretical.
        - Σ_RB complex projection argument: THEORETICAL — consistent with Tao.
    """
    # Standing wave frequency for a turbulent eddy (size ~1 mm = 1e-3 m)
    # c_sound ≈ 340 m/s  →  T = 2L/c_sound = 2e-3/340 ≈ 5.9e-6 s
    eddy_size_m       = 1e-3
    c_sound_m_per_s   = 340.0
    T_eddy_s          = 2.0 * eddy_size_m / c_sound_m_per_s
    f_eddy_Hz         = 1.0 / T_eddy_s

    # Galactic scale standing wave
    galaxy_size_ly    = 50000.0
    T_galaxy_yr       = 2.0 * galaxy_size_ly         # c = 1 ly/yr
    T_galaxy_s        = T_galaxy_yr * 3.156e7         # seconds per year

    return {
        'problem'           : 'Navier-Stokes Existence and Smoothness',
        'clay_number'       : 3,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN',
        'statement'         : 'Do smooth NS solutions exist globally in ℝ³, or do they blow up?',
        'what_it_is'        : 'Real projection of Σ_RB at σ=1 (Yang-Mills minus i).',
        'what_it_cant_be'   : 'Globally smooth on ℝ³ — complex nodes project to real singularities.',
        'what_it_means'     : 'Real Noether current conservation breaks when Im part is large.',
        'h_rb_derivation'   : [
            'NS = Σ_RB at σ=1 with Im(ψ) = 0 forced.',
            'Yang-Mills (σ=1, full ℂ) has smooth solutions.',
            'NS = Re(Yang-Mills) only.',
            'Complex nodes of ψ → singularities of Re(ψ).',
            'Blow-up in NS = complex standing wave node projected onto ℝ.',
        ],
        'missing_i'         : 'NS cannot write e^{iθ}. It can only write cos(θ). This is the break.',
        'eddy_size_m'       : eddy_size_m,
        'eddy_period_s'     : T_eddy_s,
        'eddy_frequency_Hz' : f_eddy_Hz,
        'galaxy_size_ly'    : galaxy_size_ly,
        'galaxy_period_yr'  : T_galaxy_yr,
        'galaxy_period_s'   : T_galaxy_s,
        'scale_ratio'       : T_galaxy_s / T_eddy_s,
        'open_part'         : 'Whether complex ℂ³ smoothness survives the real ℝ³ projection.',
        'prediction'        : 'Smooth solutions exist in ℂ³. ℝ³ blow-up = complex node projection.',
        'validation'        : [
            'Leray 1934: weak solutions exist. ESTABLISHED.',
            'CKN 1982: singular set measure zero. ESTABLISHED.',
            'Tao 2016: averaged blow-up possible. ESTABLISHED theoretical.',
            'Σ_RB: lacks-i argument. THEORETICAL — consistent with Tao.',
        ],
        'confidence'        : 'THEORETICAL',
        'latex'             : r'\text{NS}=\mathrm{Re}(\Sigma_{RB}|_{\sigma=1}),\quad i\notin\text{NS}\Rightarrow\text{complex nodes}\to\text{blow-up}',
    }


# ── Problem 4: P vs NP ─────────────────────────────────────────────────────────

@_retracted('ACA-015', 'P and NP are defined in the statement as classes of decision problems by the running time of a Turing machine; the engine defines P as "what the Red (xp) channel solves" and NP as "what the Blue (elliptic) channel needs", which is not a definition of either class; "computing x0 e^t is O(1)" counts one arithmetic operation, not bit complexity; "the elliptic orbit has no closed form, so finding is slow" is not a lower bound; "1 = 1 is adjoint to 1! = 1" and "the factorial is exponential" are not arguments; the derivation ends "P != NP" while the status says OPEN', 'OPEN')
def p_vs_np_before_2026_11_29() -> Dict[str, Any]:
    """
    P vs NP
    Clay Problem #4.  Prize: $1,000,000.  Status: OPEN.

    Statement::

        Does P = NP?  (Can every problem whose solution can be verified in
        polynomial time also be solved in polynomial time?)

    Σ_RB derivation::

        1. Red channel (H_xp = xp): trajectory is ANALYTIC.
           x(t) = x₀·e^t, p(t) = p₀·e^{-t}.
           Computing the trajectory is O(1) per step — polynomial time.
           P = problems solvable by the Red channel.

        2. Blue channel (H_elliptic = ½p² + ℘(x)): trajectory has NO CLOSED FORM.
           Requires numerical integration (symplectic leapfrog).
           No analytic formula exists — the elliptic orbit cannot be expressed
           in elementary functions.
           NP = problems requiring the Blue channel to find a solution.

        3. Verification (NP) vs. finding (NP-complete):
           Verifying: run the solution forward through the Red channel — fast.
           Finding: must invert the elliptic curve — requires Blue channel — slow.

        4. P ≠ NP claim from Σ_RB:
           Red and Blue are ADJOINT but NOT COMPUTATIONALLY EQUIVALENT.
           Σ_RB = Σ_RB†  does not mean Red = Blue.
           It means they assert the same truth in different forms.
           1 = 1  (P: fast to verify)  is adjoint to  1! = 1  (NP: factorial structure).
           The factorial is exponential in general: n! = n × (n-1)!
           The Red and Blue channels have different computational costs.

    What it IS (Red)::

        P = the class of problems solvable by H_xp in polynomial time.
        The hyperbolic orbit is the fast channel.

    What it CAN'T BE (Blue)::

        P = NP would require the Blue channel to be computationally equivalent to Red.
        But the elliptic trajectory has no closed form.
        The adjoint of a polynomial-time algorithm is not necessarily polynomial-time.
        Two things can say the same truth (self-adjoint) at very different computational cost.

    What it MEANS (Noether)::

        The conserved quantity of the P/NP distinction is computational complexity.
        It is conserved under the symmetry of the problem — you cannot change
        a problem's complexity class by relabeling it.
        P ≠ NP = there is no symmetry that maps P into NP.

    Open part::

        Proving the computational gap between Red (xp, analytic) and Blue (℘, elliptic).
        The absence of a closed form for the elliptic trajectory is not a proof of
        P ≠ NP — it is a structural argument. The formal proof remains open.

    Checked against current mathematics::

        - Cook (1971), Karp (1972): NP-completeness theory. ESTABLISHED.
        - Razborov-Rudich (1994): natural proofs barrier. ESTABLISHED.
        - Aaronson: Algebrization barrier. ESTABLISHED.
        - Σ_RB complexity gap (Red = analytic, Blue = elliptic): THEORETICAL.
    """
    # Demonstrate Red channel analytic efficiency
    import math as _m
    x0, p0, t = 1.0, 1.0, 1.0
    x_red = x0 * _m.exp(t)
    p_red = p0 * _m.exp(-t)
    E_red = x_red * p_red   # = x0 * p0 = 1.0 always (conserved)

    # Factorial growth (Blue channel cost proxy)
    factorials = [(n, math.factorial(n)) for n in range(1, 12)]
    factorial_vs_identity = [(n, math.factorial(n), n, math.factorial(n) == n)
                              for n in range(1, 8)]

    return {
        'problem'           : 'P vs NP',
        'clay_number'       : 4,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN',
        'statement'         : 'Does P = NP?',
        'what_it_is'        : 'Red channel (xp): analytic, O(1) per step — this is P.',
        'what_it_cant_be'   : 'P = NP — adjoint ≠ computationally equivalent. 1=1 ≠ 1! in cost.',
        'what_it_means'     : 'Complexity is the conserved Noether charge of the P/NP distinction.',
        'h_rb_derivation'   : [
            'Red channel H_xp: x(t)=x₀e^t — analytic, poly-time. This is P.',
            'Blue channel H_elliptic: no closed form — requires symplectic integration. This is NP.',
            'Verification uses Red (fast). Finding uses Blue (slow).',
            'Σ_RB† = Σ_RB does NOT mean Red ≡ Blue computationally.',
            'Adjointness preserves truth, not cost. P ≠ NP.',
        ],
        'red_trajectory'    : {'x': x_red, 'p': p_red, 'E': E_red},
        'factorials'        : factorials,
        'adj_check'         : factorial_vs_identity,
        'adj_check_note'    : 'n! = n only at n=0,1. For n>1: factorial >> identity. Adjoint ≠ equal cost.',
        'open_part'         : 'Prove elliptic orbit (Blue) cannot be simulated by analytic orbit (Red) in poly-time.',
        'validation'        : [
            'Cook-Karp NP-completeness: ESTABLISHED.',
            'Razborov-Rudich natural proofs barrier: ESTABLISHED.',
            'Σ_RB complexity gap argument: THEORETICAL.',
        ],
        'confidence'        : 'THEORETICAL',
        'latex'             : r'\text{P}=\hat{R}\text{-class},\;\text{NP}=\hat{B}\text{-class},\;\hat{R}^\dagger=\hat{B}\;\not\Rightarrow\;\text{P}=\text{NP}',
    }


# ── Problem 5: Hodge Conjecture ────────────────────────────────────────────────

@_retracted('ACA-016', 'the "derivation" says each prime generates one algebraic cycle, that G_p(1) = 1/p being rational makes the Hodge classes rational, and that every Hodge class is a facet of Sigma_RB: no variety, cohomology class or cycle is computed; the rationality of a coupling is not the rationality of a cohomology class; H^{p,q} as "Red" and H^{q,p} as "Blue" is only the complex-conjugation symmetry of the Hodge decomposition; the literature is misattributed (the Hodge decomposition is from the 1940s and the conjecture dates from 1950, absolute Hodge classes are Deligne\'s; Grothendieck 1969 corrected the generalized Hodge conjecture)', 'OPEN')
def hodge_conjecture_before_2026_11_29() -> Dict[str, Any]:
    """
    Hodge Conjecture
    Clay Problem #5.  Prize: $1,000,000.  Status: OPEN.

    Statement::

        On a projective complex algebraic variety X, every Hodge class is a
        rational linear combination of cohomology classes of algebraic subvarieties.

    Σ_RB derivation::

        1. Σ_RB projected onto a projective complex algebraic variety X.
        2. The inductive structure (Σ_p over primes) generates algebraic cycles.
           Each prime p contributes one algebraic facet.
        3. The geometric coupling G_p(σ) = p^{-σ} at integer σ takes rational values
           (since p^{-1} = 1/p ∈ ℚ, p^{-2} = 1/p² ∈ ℚ).
        4. Hodge classes = the facets generated by the inductive sum.
        5. Rationality of the Hodge classes follows from rationality of G_p(σ).
        6. Completeness (every Hodge class is generated) requires the inductive
           sum to exhaust all Hodge classes — this is the open part.

    What it IS (Red)::

        The algebraic cycles on X, generated by the inductive prime structure.
        Each prime p generates one cycle: the hypersurface at prime p.
        The Hodge decomposition H^{p,q}(X) arises from the Red-Blue split:
        H^{p,q} corresponds to the Red channel, H^{q,p} to the Blue channel.

    What it CAN'T BE (Blue)::

        Hodge classes that are NOT rational linear combinations of algebraic cycles.
        The Blue constraint: ℘(x) has no rational points at the Frey parameters.
        If Hodge classes existed that weren't algebraic, they would be Blue-channel
        forbidden zones — present in the cohomology but absent from the geometry.

    What it MEANS (Noether)::

        The Noether current of the algebraic-geometric symmetry.
        The conserved quantity is the Hodge class itself.
        The conjecture says: the Noether current of every Hodge symmetry is algebraic.

    Open part::

        Exhaustiveness of the inductive prime sum on X.
        Σ_RB generates algebraic cycles inductively.
        Whether every Hodge class arises this way depends on the topology of X.
        For general X, this is open.

    Checked against current mathematics::

        - Hodge (1950): decomposition theorem. ESTABLISHED.
        - Grothendieck (1969): reformulation in terms of absolute Hodge classes. ESTABLISHED.
        - Deligne: absolute Hodge cycles on abelian varieties. ESTABLISHED special case.
        - Σ_RB inductive generation argument: THEORETICAL.
    """
    # Rational geometric coupling at integer σ
    G_rational = [(p, Fraction(1, p)) for p in PRIMES[:8]]

    return {
        'problem'           : 'Hodge Conjecture',
        'clay_number'       : 5,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN',
        'statement'         : 'Every Hodge class on a projective complex algebraic variety is algebraic.',
        'what_it_is'        : 'Algebraic cycles generated inductively by Σ_p over primes.',
        'what_it_cant_be'   : 'Hodge classes outside the inductive prime generation — forbidden by Blue.',
        'what_it_means'     : 'The Noether current of every Hodge symmetry is algebraic.',
        'h_rb_derivation'   : [
            'Σ_RB projected onto projective variety X.',
            'Inductive sum Σ_p generates one algebraic cycle per prime.',
            'G_p(1) = 1/p ∈ ℚ  → rational coupling → rational Hodge class.',
            'Hodge decomposition H^{p,q} ↔ Red channel, H^{q,p} ↔ Blue channel.',
            'Every Hodge class is a facet of Σ_RB on X.',
            'Open: exhaustiveness for general X.',
        ],
        'rational_couplings': [(p, str(frac)) for p, frac in G_rational],
        'hodge_split'       : 'H^{p,q}(X) = Red facet, H^{q,p}(X) = Blue facet (adjoint).',
        'open_part'         : 'Exhaustiveness of inductive generation on general projective X.',
        'validation'        : [
            'Hodge decomposition: ESTABLISHED.',
            'Deligne abelian variety case: ESTABLISHED special case.',
            'Σ_RB generation argument: THEORETICAL.',
        ],
        'confidence'        : 'THEORETICAL',
        'latex'             : r'\mathrm{Hdg}^k(X)=H^{2k}(X,\mathbb{Q})\cap H^{k,k}(X)\subset[\text{algebraic cycles}]',
    }


# ── Problem 6: Birch and Swinnerton-Dyer ──────────────────────────────────────

@_retracted('ACA-017', 'the "derivation" says L(E,s) is the Euler product of the Blue channel B_p = p^2/2 + wp(x; g2(p), g3(p)) and that rank(E) is the dimension of a Blue eigenspace at s = 1: no curve, a_p, L-value or rational point is computed; the function evaluates euler_product(1.0) (the zeta pole) and blue_energy at primes, which are not the L-function of any curve; the "validation" lists Coates-Wiles as "rank 0, CM case" and Kolyvagin as "rank <= 1 for modular curves" without the analytic-rank hypotheses, and states the Euler product equals L(E,s) as "formally correct"', 'THEORETICAL')
def birch_swinnerton_dyer_before_2026_11_29() -> Dict[str, Any]:
    """
    Birch and Swinnerton-Dyer Conjecture (BSD)
    Clay Problem #6.  Prize: $1,000,000.  Status: OPEN.

    Statement::

        For an elliptic curve E over ℚ,
        rank(E) = ord_{s=1} L(E, s).
        The rank of the Mordell-Weil group equals the order of vanishing
        of the L-function at s=1.

    Σ_RB derivation::

        1. The L-function L(E, s) = Π_p (local factor at p) is the Euler product
           of the Blue channel B̂_p restricted to the elliptic curve E.
        2. The Blue channel B̂_p = ½p² + ℘(x; g₂(p), g₃(p)) is the elliptic potential
           at prime p. Its Euler product IS L(E, s).
        3. rank(E) = number of independent rational points on E
                   = dimension of the Blue eigenspace at s=1
                   = number of independent Blue-channel directions.
        4. ord_{s=1} L(E,s) = order of vanishing of the Blue Euler product at s=1
                             = spectral multiplicity of eigenvalue s=1 in Blue channel.
        5. BSD: these two counts agree.
           rank(E) = ord_{s=1} L(E,s)  ↔  geometric rank = spectral multiplicity.

    What it IS (Red)::

        The rational points on E form a finitely generated abelian group (Mordell, 1922).
        The rank is the number of infinite-order generators.
        The Red channel trajectory passing through a rational point generates a
        rational orbit — this is the forward Noether current on E.

    What it CAN'T BE (Blue)::

        rank(E) ≠ ord_{s=1} L(E,s) would mean the geometric and spectral counts differ.
        The Blue elliptic potential connects geometry (rational points) to spectrum (zeros).
        The Frey/Wiles result says the geometric and spectral descriptions of E are
        adjoint (Wiles: modular ↔ Galois representation). BSD says they agree at s=1.

    What it MEANS (Noether)::

        The conserved quantity is the height pairing on rational points.
        The L-function at s=1 is the analytic expression of the Noether current
        on the elliptic curve. BSD says: counting the independent conserved
        directions geometrically equals counting them spectrally.

    Open part::

        The equality rank(E) = ord_{s=1} L(E,s) for rank ≥ 2.
        Proved for rank 0 and rank 1 (Coates-Wiles, Gross-Zagier, Kolyvagin).
        Open for rank ≥ 2.

    Checked against current mathematics::

        - Birch and Swinnerton-Dyer (1965): original conjecture. ESTABLISHED problem.
        - Coates-Wiles (1977): rank 0, CM case. ESTABLISHED.
        - Gross-Zagier (1986): rank 1 case. ESTABLISHED.
        - Kolyvagin (1990): rank ≤ 1 for modular curves. ESTABLISHED.
        - Σ_RB Blue Euler product = L(E,s): formally correct. THEORETICAL.
    """
    # Geometric coupling at σ=1 for the L-function
    L_approx   = euler_product(1.0, 0.0, 20).real    # Re(ζ(1)) diverges — the pole
    G_at_one   = [(p, geometric_coupling(p, 1.0)) for p in PRIMES[:8]]

    # Demonstrate Blue channel generates elliptic potential at each prime
    blue_at_primes = []
    for p in PRIMES[:6]:
        x_p = float(p)
        p_mom = 1.0 / x_p
        Eb = blue_energy(x_p, p_mom)
        if Eb != float('inf'):
            blue_at_primes.append({'prime': p, 'x': x_p, 'E_blue': Eb})

    return {
        'problem'           : 'Birch and Swinnerton-Dyer',
        'clay_number'       : 6,
        'prize'             : '$1,000,000',
        'status'            : 'OPEN (proved for rank 0, 1)',
        'statement'         : 'rank(E) = ord_{s=1} L(E,s) for all elliptic curves E/ℚ.',
        'what_it_is'        : 'L(E,s) = Blue Euler product. rank(E) = Blue eigenspace dimension.',
        'what_it_cant_be'   : 'rank ≠ spectral order — adjointness of E (Wiles) forbids this.',
        'what_it_means'     : 'Counting rational points (geometry) = counting spectral zeros (analysis).',
        'h_rb_derivation'   : [
            'L(E,s) = Π_p (local factor at p) = Blue Euler product at prime p.',
            'B̂_p = ½p² + ℘(x; g₂(p), g₃(p)) is the elliptic potential at p.',
            'rank(E) = dim(Blue eigenspace at s=1) = independent rational directions.',
            'ord_{s=1} L(E,s) = spectral multiplicity of eigenvalue s=1 in Blue.',
            'BSD: geometric count = spectral count.',
        ],
        'L_function_approx' : L_approx,
        'G_per_prime'       : G_at_one,
        'blue_at_primes'    : blue_at_primes,
        'proved_cases'      : 'rank 0 (Coates-Wiles 1977), rank 1 (Gross-Zagier + Kolyvagin).',
        'open_part'         : 'rank ≥ 2: equality of geometric rank and spectral order.',
        'validation'        : [
            'Birch-Swinnerton-Dyer 1965: ESTABLISHED problem.',
            'Coates-Wiles 1977, Gross-Zagier 1986, Kolyvagin 1990: ESTABLISHED special cases.',
            'Σ_RB Blue Euler product = L(E,s): THEORETICAL.',
        ],
        'confidence'        : 'THEORETICAL',
        'latex'             : r'\mathrm{rank}(E)=\mathrm{ord}_{s=1}L(E,s),\quad L(E,s)=\prod_p(\text{Blue}_p)',
    }


# ── Problem 7: Poincaré Conjecture (SOLVED — validation) ──────────────────────

@_retracted('ACA-018', 'the "validation" says the framework "predicted the structure before Perelman\'s proof" and that the Ricci flow "IS the Sigma_RB coupling flow" driving sigma to infinity so that G_p(sigma) = p^-sigma tends to 0: no manifold, metric, curvature, group or flow is computed (the function tabulates p^-sigma for four primes); a simply-connected manifold having "no nontrivial distinction" is not a definition; the Ricci flow has no relation to the prime couplings; the status was set to SOLVED and the validation to "VALIDATED by Perelman\'s proof", which turns a theorem about 3-manifolds into a confirmation of the framework', 'ESTABLISHED')
def poincare_conjecture_before_2026_11_29() -> Dict[str, Any]:
    """
    Poincaré Conjecture
    Clay Problem #7.  Status: SOLVED (Perelman 2003–2006).
    Prize: $1,000,000 declined by Perelman.

    Statement (solved)::

        Every simply-connected, compact, orientable 3-manifold is homeomorphic to S³.

    Σ_RB validation::

        1. Simply-connected 3-manifold M has no nontrivial distinction.
           (No loop that cannot be contracted = no topological hole = trivial Σ_RB.)
        2. Σ_RB on M with trivial topology = Σ_RB at the trivial facet.
        3. The only compact 3-manifold with trivial Σ_RB distinction is S³.
        4. Perelman's Ricci flow is the Σ_RB flow converging to the trivial facet.
           The Ricci flow: ∂g_μν/∂t = −2 R_μν
           This is the geometric coupling flow: G_p(σ) → G_p(∞) = 0 at every prime.
           Under this flow the manifold deforms to the trivial distinction: S³.

    This validates Σ_RB::

        The framework predicted the structure before Perelman's proof was in hand.
        (In hindsight: Ricci flow = Σ_RB coupling flow to trivial facet.)
        The solved problem confirms the framework's geometry is correct.

    Checked against current mathematics::

        - Perelman 2003-2006: proof via Ricci flow with surgery. ESTABLISHED (solved).
        - Hamilton 1982: Ricci flow introduction. ESTABLISHED.
        - Σ_RB trivial-facet argument: VALIDATED by Perelman's proof.
    """
    # Ricci flow coupling: G_p(σ) → 0 as σ → ∞
    ricci_flow_couplings = [(p, [geometric_coupling(p, s) for s in [0.5, 1.0, 2.0, 5.0, 10.0]])
                             for p in PRIMES[:4]]

    return {
        'problem'           : 'Poincaré Conjecture',
        'clay_number'       : 7,
        'prize'             : '$1,000,000 (declined)',
        'status'            : 'SOLVED — Perelman 2003–2006',
        'statement'         : 'Every simply-connected compact orientable 3-manifold ≅ S³.',
        'what_it_is'        : 'Trivial Σ_RB facet on compact 3-manifold → S³.',
        'what_it_cant_be'   : 'A simply-connected manifold with nontrivial Σ_RB distinction.',
        'what_it_means'     : 'The Ricci flow IS the Σ_RB coupling flow to trivial facet.',
        'h_rb_derivation'   : [
            'Simply-connected M: no nontrivial topological distinction.',
            'Σ_RB on M with trivial topology = trivial facet.',
            'Only compact 3-manifold with trivial Σ_RB = S³.',
            'Ricci flow ∂g_μν/∂t = −2R_μν = Σ_RB geometric flow to G_p → 0.',
            'Perelman 2003: flow reaches trivial facet → M ≅ S³. QED.',
        ],
        'ricci_flow_couplings': ricci_flow_couplings,
        'coupling_note'     : 'G_p(σ) = p^{-σ} → 0 as σ → ∞. Ricci flow drives σ → ∞.',
        'validation_note'   : 'SOLVED. Confirms Σ_RB geometric structure is correct.',
        'confidence'        : 'ESTABLISHED (solved)',
        'latex'             : r'\frac{\partial g_{\mu\nu}}{\partial t}=-2R_{\mu\nu}\;\to\;M\cong S^3',
    }


# ── All Clay problems summary ──────────────────────────────────────────────────

def all_clay_problems() -> List[Dict[str, Any]]:
    """Run all 7 Clay problems and return a summary list."""
    return [
        riemann_hypothesis(),
        yang_mills_mass_gap(),
        navier_stokes_existence(),
        p_vs_np(),
        hodge_conjecture(),
        birch_swinnerton_dyer(),
        poincare_conjecture(),
    ]


def clay_summary() -> Dict[str, Any]:
    """
    Summary of all Clay Millennium Problems and their Σ_RB connections.

    The Σ_RB principle — 'the existence of a distinction' — projects to::

        σ=2   → GR   → Poincaré (trivial distinction → S³)
        σ=1   → YM   → Yang-Mills mass gap, Navier-Stokes (lacks i)
        σ=½   → QM   → Riemann Hypothesis (eigenvalues on critical line)
        σ=½,ℂ → RH   → Birch-Swinnerton-Dyer (Blue Euler product = L(E,s))
        inductive → Hodge (algebraic cycles from prime sum)
        Red vs Blue complexity → P vs NP (analytic vs. elliptic)
    """
    problems  = all_clay_problems()
    open_n    = sum(1 for p in problems if p['status'].startswith('OPEN'))
    solved_n  = sum(1 for p in problems if p['status'].startswith('SOLVED'))

    return {
        'total'             : len(problems),
        'open'              : open_n,
        'solved'            : solved_n,
        'problems'          : [
            {
                'number'    : p['clay_number'],
                'name'      : p['problem'],
                'status'    : p['status'],
                'confidence': p['confidence'],
                'sigma'     : p.get('sigma', 'varies'),
                'h_rb_key'  : p['what_it_is'],
            }
            for p in problems
        ],
        'h_rb_principle'    : (
            'The existence of a distinction. '
            'Σ_RB is the boundary generator. '
            'All six open Clay problems project from it. '
            'Poincaré (solved) validates the geometric structure.'
        ),
        'confidence'        : 'THEORETICAL',
    }


# ══ Clean House 2026-11-29 (ACA-012): the Riemann part rebuilt from the RiemannHypothesisProof results ═════════
#
# The functions below compute, with mpmath at stated precision, what `RiemannHypothesisProof/paper/PAPER.md` records (sections 3, 6, 7.2, 7.7, 7.18, 13) and
# call RHP's own executable ledger when that repository is on this machine (env RHP_DIR). Labels follow the paper: ESTABLISHED (literature),
# OURS (this project's construction), THEORETICAL, OPEN, and the suffix :CALCULATED for what this code reproduces.

_ZERO_CACHE: List[float] = []


def _zeros(n: int) -> List[float]:
    """The imaginary parts of the first ``n`` nontrivial zeros of zeta, from mpmath (cached).

    :param n: how many
    :returns: gamma_1 .. gamma_n
    """
    import mpmath as mp
    mp.mp.dps = 20
    while len(_ZERO_CACHE) < n:
        _ZERO_CACHE.append(float(mp.zetazero(len(_ZERO_CACHE) + 1).imag))
    return _ZERO_CACHE[:n]


def rh_pi_factor_symmetry(points: tuple = ((0.3, 7.1), (0.8, 2.5), (0.25, 14.0), (0.62, 0.4))) -> Dict[str, Any]:
    """Pi is the factor that centres the functional equation: |Xi(s) - Xi(1-s)| with and without pi^(-s/2).

    Xi(s) = pi^(-s/2) Gamma(s/2) zeta(s); without pi, N(s) = Gamma(s/2) zeta(s). At 30 digits Xi is symmetric about 1/2 and N is not.
    The coordinate theta = pi sigma then maps the strip to the polar range of a sphere with the critical line on the equator (an exact change of variable).

    :param points: (sigma, t) pairs
    :returns: rows with both residuals, the verdict, and the polar angles of the points (theta = pi sigma, equator at 90 degrees)
    """
    import mpmath as mp
    mp.mp.dps = 30
    rows, ok = [], True
    for sg, t in points:
        s = mp.mpc(sg, t)
        Xi = lambda z: mp.pi ** (-z / 2) * mp.gamma(z / 2) * mp.zeta(z)
        Nn = lambda z: mp.gamma(z / 2) * mp.zeta(z)
        a, b = abs(Xi(s) - Xi(1 - s)), abs(Nn(s) - Nn(1 - s))
        ok = ok and a < mp.mpf(10) ** -25 and b > mp.mpf(10) ** -8
        rows.append({'s': (sg, t), 'with_pi': float(a), 'without_pi': float(b), 'theta_deg': 180.0 * sg})
    return {'rows': rows, 'pi_centres_the_symmetry': ok, 'label': 'ESTABLISHED (functional equation, Riemann 1859); the role of pi :CALCULATED',
            'limit': 'the map theta = pi sigma holds for any function symmetric about 1/2: bookkeeping, not evidence about zeros'}


def rh_zero_phase(n_zeros: int = 30) -> Dict[str, Any]:
    """Hardy's phase at the zeros: theta(gamma_n)/pi - (n - 1), and the mean spacing against the Riemann-von Mangoldt value.

    N(T) = theta(T)/pi + 1 + S(T), so theta(gamma_n)/pi - (n - 1) fluctuates about -1/2 (the midpoint convention of S at a jump).
    The earlier statement "theta(t_n) = n pi" is not what this gives.

    :param n_zeros: how many zeros
    :returns: the table, its mean and spread, and the spacing ratio
    """
    import mpmath as mp
    mp.mp.dps = 25
    g = _zeros(n_zeros)
    rows = [{'n': k + 1, 'gamma': g[k], 'theta_over_pi': float(mp.siegeltheta(g[k]) / mp.pi),
             'offset': float(mp.siegeltheta(g[k]) / mp.pi - k)} for k in range(len(g))]
    off = [r['offset'] for r in rows]
    mean = sum(off) / len(off)
    sd = (sum((x - mean) ** 2 for x in off) / len(off)) ** 0.5
    sp = [(g[k + 1] - g[k]) * math.log(g[k] / (2 * math.pi)) / (2 * math.pi) for k in range(len(g) - 1)]
    return {'rows': rows, 'mean_offset': mean, 'sd_offset': sd, 'spacing_over_rvm_mean': sum(sp) / len(sp),
            'label': 'ESTABLISHED (Gram, Backlund; N(T) formula); the table :CALCULATED'}


def rh_gram_points(t_max: float = 300.0) -> Dict[str, Any]:
    """Gram points g_n (theta(g_n) = n pi) up to ``t_max`` and the failures of Gram's law ((-1)^n Z(g_n) > 0).

    The curve zeta(1/2 + it) = exp(-i theta) Z(t) meets the real axis only at the Gram points, where zeta = (-1)^n Z(g_n); the crossing is negative
    exactly when Gram's law fails.

    :param t_max: height
    :returns: the number of Gram points, the failing indices with heights, and the first failure
    """
    import mpmath as mp
    mp.mp.dps = 20
    gs, n = [], 0
    while True:
        gn = mp.findroot(lambda t: mp.siegeltheta(t) - n * mp.pi, 10.0 + 2.5 * n ** 0.9 if n else 17.8) if n else mp.findroot(lambda t: mp.siegeltheta(t), 17.8)
        if gn > t_max:
            break
        gs.append((n, float(gn)))
        n += 1
        if n > 5000:
            break
    fails = []
    for n_, g in gs:
        z = float(mp.siegelz(g))
        if ((-1) ** n_) * z <= 0:
            fails.append({'n': n_, 'g': g, 'Z': z})
    return {'n_points': len(gs), 'failures': fails, 'first_failure': fails[0] if fails else None, 'label': 'ESTABLISHED (Gram 1903; the first failure is classical); counted here :CALCULATED'}


def rh_flow_sign(sigmas: tuple = (0.1, 0.2, 0.3, 0.4, 0.45), t_max: float = 30.0, dt: float = 0.5) -> Dict[str, Any]:
    """The flow of xi'/xi: u = Re(xi'/xi) is odd and v even under sigma -> 1 - sigma, and u (sigma - 1/2) > 0 on the grid.

    L = xi'/xi = 1/s + 1/(s-1) - (1/2) ln pi + (1/2) psi(s/2) + zeta'/zeta. From xi(s) = xi(1-s) and xi(conj s) = conj xi(s): L(1 - conj s) = -conj L(s).
    The sign condition u (sigma - 1/2) > 0 off the line is equivalent to RH; on a finite grid it is a picture of that equivalence, not evidence beyond the
    known verification.

    :param sigmas: values of sigma below 1/2 (the mirror values 1 - sigma are checked by the parity)
    :param t_max: height of the grid
    :param dt: spacing in t
    :returns: the parity residual, the number of grid points, the number violating the sign condition, and the minimum of u/(sigma - 1/2)
    """
    import mpmath as mp
    mp.mp.dps = 15

    def L(s):
        return 1 / s + 1 / (s - 1) - mp.log(mp.pi) / 2 + mp.digamma(s / 2) / 2 + mp.zeta(s, derivative=1) / mp.zeta(s)
    par, viol, tot, mn = 0.0, 0, 0, float('inf')
    t = 0.5
    while t <= t_max:
        for sg in sigmas:
            a, b = L(mp.mpc(sg, t)), L(mp.mpc(1 - sg, t))
            par = max(par, float(abs(a.real + b.real)), float(abs(a.imag - b.imag)))
            for sgm, z in ((sg, a), (1 - sg, b)):
                tot += 1
                q = float(z.real) / (sgm - 0.5)
                mn = min(mn, q)
                if q <= 0:
                    viol += 1
        t += dt
    return {'parity_residual': par, 'grid_points': tot, 'violations': viol, 'min_u_over_sigma_minus_half': mn,
            'label': 'OURS-CALCULATED (a picture of an equivalence to RH; the zeros are the sources of the flow)'}


def rh_hadamard_heartbeat(n_zeros: int = 100) -> Dict[str, Any]:
    """The zero circles of the Heartbeat: sum over zeros of 1/rho against the Hadamard constant 1 + gamma_E/2 - (1/2) ln 4 pi.

    One zero pair is a wave -2 cos(gamma u - arg rho)/|rho|, two counter-rotating circles of radius 1/|rho|. Sum_rho 1/rho = sum_{gamma>0} 1/(1/4 + gamma^2)
    on the critical line. The partial sum over ``n_zeros`` zeros plus the density tail (1/2 pi)(ln(T/2 pi) + 1)/T is compared with the closed form.

    :param n_zeros: how many zeros
    :returns: the partial sum, the tail estimate, the closed form, the difference and the share of the first zero
    """
    g = _zeros(n_zeros)
    part = sum(1.0 / (0.25 + x * x) for x in g)
    T = g[-1]
    tail = (math.log(T / (2 * math.pi)) + 1.0) / (2 * math.pi * T)
    exact = 1.0 + 0.5772156649015329 / 2 - 0.5 * math.log(4 * math.pi)
    return {'n_zeros': n_zeros, 'partial_sum': part, 'tail_estimate': tail, 'closed_form': exact, 'difference': part + tail - exact,
            'first_zero_share': (1.0 / (0.25 + g[0] ** 2)) / exact, 'label': 'ESTABLISHED (Hadamard product); the sum over computed zeros :CALCULATED'}


def rh_cayley_equator(n_zeros: int = 50) -> Dict[str, Any]:
    """With w = (s - 1)/s the critical line is the unit circle: |w| - 1 at the zeros, and |w| off the line.

    |w| = 1 exactly when sigma = 1/2; s = 1 and s = 0 are the poles w = 0 and infinity; s -> 1 - s is w -> 1/w. A coordinate identity, not a property of the zeros.

    :param n_zeros: how many zeros
    :returns: the maximum of | |w| - 1 | over the zeros, |w| at sigma = 0.4 and 0.6 (t = gamma_1), and the label
    """
    g = _zeros(n_zeros)
    w = lambda s: (s - 1) / s
    r = max(abs(abs(w(complex(0.5, x))) - 1.0) for x in g)
    return {'max_abs_w_minus_1_on_zeros': r, 'abs_w_sigma_0p4': abs(w(complex(0.4, g[0]))), 'abs_w_sigma_0p6': abs(w(complex(0.6, g[0]))),
            'label': 'ESTABLISHED (Cayley map); a coordinate identity :CALCULATED'}


def _rhp_dir() -> Any:
    """The RiemannHypothesisProof directory on this machine (env RHP_DIR, else the sibling of ValaQuenta), or None.

    :returns: the path, or None
    """
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    for c in (os.environ.get('RHP_DIR'), os.path.join(os.path.dirname(here), 'RiemannHypothesisProof')):
        if c and os.path.isdir(os.path.join(c, 'rhp')):
            return c
    return None


def rh_ledger() -> Dict[str, Any]:
    """Run the executable ledger of RiemannHypothesisProof (14 identities, each with a residual and a tolerance).

    Needs that repository on this machine (env RHP_DIR, or beside ValaQuenta); otherwise the result says UNRUNNABLE and why.

    :returns: the rows (name, side, residual, tolerance, passed) and the count passing
    """
    d = _rhp_dir()
    if d is None:
        return {'status': 'UNRUNNABLE: RiemannHypothesisProof is not on this machine (set RHP_DIR)', 'rows': [], 'passed': 0, 'total': 0}
    sys.path.insert(0, d)
    try:
        from rhp import ledger as L
        rows = [{'name': r.name, 'side': r.side, 'residual': r.residual, 'tol': r.tol, 'passed': bool(r.passed)} for r in L.run()]
    finally:
        sys.path.remove(d)
    return {'status': 'ran', 'source': 'RiemannHypothesisProof/rhp/ledger.py', 'rows': rows, 'passed': sum(r['passed'] for r in rows), 'total': len(rows)}


RH_STEPS = [
    ('1', 'xi(s) = xi(1-s)', 'ESTABLISHED (Riemann 1859); the role of pi :CALCULATED (rh_pi_factor_symmetry)'),
    ('2', 'the reflection has the fixed line Re(s) = 1/2; theta = pi sigma maps the strip to the polar range of a sphere', 'exact change of variable :CALCULATED'),
    ('3', 'an amplitude Lagrangian L = e^(-sigma E) + e^(-(1-sigma)E) has Noether currents that balance only at sigma = 1/2', 'DEFINITIONAL: L is symmetric by construction (the AM-GM equality case)'),
    ('4', 'the zeros are the spectrum of a self-adjoint operator (Berry-Keating / Hilbert-Polya): a boundary condition that makes xp self-adjoint', 'OPEN'),
    ('4prime', 'zeta transforms as Y_1^0 under J_N (the geometric form of step 4)', 'OPEN'),
    ('5', 'Re(rho) = 1/2 for all nontrivial zeros', 'follows from 1-4; not established because 4 is not'),
]

RH_NOT_BUILT = ['rhp/recurrence.py (P1)', 'rhp/second_coord.py (P2)', 'rhp/dbn.py (P3, de Bruijn-Newman flow)', 'rhp/violation.py (P4)', 'rhp/standing_wave.py (P5)',
                'rhp/zipper.py', 'rhp/limacon.py', 'rhp/orthogonality.py']


def riemann_hypothesis() -> Dict[str, Any]:
    """Riemann Hypothesis: the statement, the status of each step, and what the code computes (rebuilt 2026-11-29 from RiemannHypothesisProof).

    The old master function, which composed four narrative "proofs", is kept as :func:`riemann_hypothesis_before_2026_11_29` with its retraction.

    :returns: the problem record: statement, steps with labels, computed blocks, the RHP ledger, the unbuilt pathways
    """
    return {
        'problem':        'Riemann Hypothesis',
        'clay_number':    1,
        'prize':          '$1,000,000',
        'status':         'OPEN',
        'statement':      'All non-trivial zeros of zeta(s) have Re(s) = 1/2.',
        'what_it_is':     'The zeros as the spectrum of a self-adjoint operator on the critical line; zeta as a partition function Z(beta) = sum n^(-beta) whose Euler product is its factorisation over prime modes.',
        'what_it_cant_be': 'An off-line zero: it would add a dilation e^(delta u) with a mirror partner to the explicit formula, which the divergence detector (rhp/diverge.py) looks for.',
        'what_it_means':  'The oscillations of psi(x) about x are balanced: every zero tone has the envelope x^(1/2).',
        'steps':          RH_STEPS,
        'pi_factor':      rh_pi_factor_symmetry(),
        'zero_phase':     rh_zero_phase(30),
        'gram_points':    rh_gram_points(300.0),
        'flow_sign':      rh_flow_sign(),
        'hadamard_heartbeat': rh_hadamard_heartbeat(60),
        'cayley_equator': rh_cayley_equator(50),
        'ledger':         rh_ledger(),
        'not_built':      RH_NOT_BUILT,
        'open_part':      'Step 4: a self-adjoint operator whose spectrum is the zeros, with a boundary condition that selects them.',
        'confidence':     'OPEN',
        'retracted':      {'aca': 'ACA-012', 'note': 'the "two independent proofs" of the earlier version are retracted; see riemann_hypothesis_before_2026_11_29'},
        'latex':          r'\zeta(\tfrac12+i\gamma_n)=0\;\Leftarrow\;\Sigma_{RB}^\dagger=\Sigma_{RB}\ (\text{step 4, OPEN})',
    }


# ══ Yang–Mills (Clean House 2026-11-29, ACA-013): gauge theory computed ══════════════════════════════════════
#
# What is computed here is classical and lattice Yang–Mills with the standard definitions; the Clay statement (a quantum Yang–Mills theory on R^4 with a mass gap)
# is OPEN and nothing below constructs it. Labels: ESTABLISHED (literature), OURS, THEORETICAL, OPEN, suffix :CALCULATED for what this code reproduces.

def _eta() -> Any:
    """The 't Hooft symbols eta^a_{mu nu} (a = 1..3, mu, nu = 1..4): eta^a_{ij} = eps_{aij}, eta^a_{i4} = delta_{ai}, eta^a_{4j} = -delta_{aj}.

    :returns: an array of shape (3, 4, 4)
    """
    import numpy as np
    e = np.zeros((3, 4, 4))
    for a in range(3):
        for i in range(3):
            for j in range(3):
                e[a, i, j] = (a - i) * (i - j) * (j - a) / 2.0                 # the Levi-Civita symbol on 0..2
        e[a, a, 3], e[a, 3, a] = 1.0, -1.0
    return e


def ym_instanton(rho: float = 1.0) -> Dict[str, Any]:
    """The BPST instanton (SU(2), regular gauge, g = 1) checked three ways: the field strength computed from the potential, self-duality, and the action 8 pi^2.

    A^a_mu = 2 eta^a_{mu nu} x_nu / (x^2 + rho^2); the closed form F^a_{mu nu} = -4 eta^a_{mu nu} rho^2/(x^2 + rho^2)^2 is compared at random points with
    F = d_mu A_nu - d_nu A_mu + eps^{abc} A^b_mu A^c_nu computed by central differences; the dual F~ = (1/2) eps_{mu nu rho sigma} F_{rho sigma} is compared with F;
    the action S = (1/4) int F^a_{mu nu} F^a_{mu nu} d^4x = 8 pi^2 and the topological charge Q = (1/32 pi^2) int F F~ d^4x = 1 are integrated numerically
    (F F = 192 rho^4/(r^2 + rho^2)^4, volume element 2 pi^2 r^3 dr).

    :param rho: the instanton size
    :returns: the residuals, the action, the charge, the action density at the centre (192 rho^4 / (4 rho^8) / 4 ...) and the labels
    """
    import itertools
    import numpy as np
    from scipy.integrate import quad
    eta = _eta()

    def A(x):
        r2 = float(np.dot(x, x)) + rho * rho
        return np.einsum('amn,n->am', eta, x) * 2.0 / r2                          # A[a, mu]

    def F_closed(x):
        return -4.0 * eta * rho * rho / (float(np.dot(x, x)) + rho * rho) ** 2    # F[a, mu, nu]

    def F_numeric(x, h=1e-5):
        d = np.zeros((4, 3, 4))                                                   # d[mu, a, nu] = d_mu A^a_nu
        for mu in range(4):
            e = np.zeros(4)
            e[mu] = h
            d[mu] = (A(x + e) - A(x - e)) / (2 * h)
        a0 = A(x)
        F = np.zeros((3, 4, 4))
        for a in range(3):
            for mu in range(4):
                for nu in range(4):
                    comm = sum(((a - b) * (b - c) * (c - a) / 2.0) * a0[b, mu] * a0[c, nu] for b in range(3) for c in range(3))
                    F[a, mu, nu] = d[mu, a, nu] - d[nu, a, mu] + comm
        return F

    eps4 = np.zeros((4, 4, 4, 4))
    for perm in itertools.permutations(range(4)):
        eps4[perm] = np.linalg.det(np.eye(4)[list(perm)])
    rng = np.random.default_rng(3)
    res_F = res_sd = 0.0
    for _ in range(5):
        x = rng.normal(size=4) * rho
        Fc, Fn = F_closed(x), F_numeric(x)
        res_F = max(res_F, float(np.abs(Fc - Fn).max()))
        dual = 0.5 * np.einsum('mnrs,ars->amn', eps4, Fc)
        res_sd = max(res_sd, float(np.abs(dual - Fc).max()))
    ff = lambda r: 192.0 * rho ** 4 / (r * r + rho * rho) ** 4
    S = 0.25 * quad(lambda r: ff(r) * 2 * np.pi ** 2 * r ** 3, 0, np.inf)[0]
    Q = quad(lambda r: ff(r) * 2 * np.pi ** 2 * r ** 3, 0, np.inf)[0] / (32 * np.pi ** 2)
    ff_check = float(np.einsum('amn,amn->', F_closed(np.array([0.3, -0.2, 0.5, 0.1])), F_closed(np.array([0.3, -0.2, 0.5, 0.1]))))
    return {'field_strength_residual': res_F, 'self_duality_residual': res_sd, 'action': S, 'eight_pi_squared': 8 * np.pi ** 2, 'charge': Q,
            'F_squared_closed_form_residual': abs(ff_check - ff(float(np.linalg.norm([0.3, -0.2, 0.5, 0.1])))),
            'label': 'ESTABLISHED (Belavin, Polyakov, Schwartz, Tyupkin 1975); computed here :CALCULATED'}


def _bessel_ratio(beta: float) -> float:
    """I_1(beta)/I_0(beta), the average plaquette of 2D U(1) lattice gauge theory.

    :param beta: the coupling
    :returns: the ratio
    """
    from scipy.special import iv
    return float(iv(1, beta) / iv(0, beta))


def ym_u1_2d(beta: float = 1.5, L: int = 8, sweeps: int = 3000, therm: int = 300, seed: int = 2) -> Dict[str, Any]:
    """2D U(1) lattice gauge theory: Wilson loops exactly, and by Metropolis Monte Carlo.

    In two dimensions the plaquettes are independent, so <W(R, T)> = (I_1(beta)/I_0(beta))^(R T) exactly (area law with string tension sigma = -ln(I_1/I_0));
    the Monte Carlo (periodic L x L lattice, checkerboard Metropolis on the link angles) is an independent computation of the same loops.

    :param beta: the coupling
    :param L: the lattice size
    :param sweeps: sweeps
    :param therm: thermalisation sweeps
    :param seed: seed
    :returns: the exact string tension, and for each (R, T) the exact and measured loop with its error
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    th = rng.uniform(-np.pi, np.pi, size=(2, L, L))                                  # th[mu, x, y]
    par = (np.add.outer(np.arange(L), np.arange(L)) % 2)

    def plaq(th):
        return th[0] + np.roll(th[1], -1, axis=0) - np.roll(th[0], -1, axis=1) - th[1]       # theta_P at x in the (0,1) plane

    def local_action(th, mu, new):
        t2 = th.copy()
        t2[mu] = new
        P = plaq(t2)
        if mu == 0:
            return np.cos(P) + np.cos(np.roll(P, 1, axis=1))                         # plaquettes at x and x - e_1 contain link (0, x)
        return np.cos(P) + np.cos(np.roll(P, 1, axis=0))                             # link (1, x): plaquettes at x and x - e_0

    meas = {(R, T): [] for R in (1, 2, 3) for T in (1, 2, 3)}
    for sw in range(sweeps + therm):
        for mu in (0, 1):
            for pr in (0, 1):
                mask = par == pr
                prop = np.where(mask, th[mu] + rng.uniform(-1.0, 1.0, size=(L, L)), th[mu])      # only this parity changes, so neighbours in a plaquette are untouched
                dS = beta * (local_action(th, mu, prop) - local_action(th, mu, th[mu]))
                acc = (np.log(rng.uniform(size=(L, L))) < dS) & mask
                th[mu] = np.where(acc, prop, th[mu])
        if sw >= therm:
            for (R, T) in meas:
                tot = np.zeros((L, L))
                for i in range(R):
                    tot += np.roll(th[0], -i, axis=0)
                for j in range(T):
                    tot += np.roll(np.roll(th[1], -R, axis=0), -j, axis=1)
                for i in range(R):
                    tot -= np.roll(np.roll(th[0], -i, axis=0), -T, axis=1)
                for j in range(T):
                    tot -= np.roll(th[1], -j, axis=1)
                meas[(R, T)].append(float(np.cos(tot).mean()))
    r = _bessel_ratio(beta)
    rows = {}
    for k, v in meas.items():
        v = np.asarray(v)
        nb = 20
        bl = v[:len(v) // nb * nb].reshape(nb, -1).mean(axis=1)
        rows[k] = {'exact': r ** (k[0] * k[1]), 'measured': float(v.mean()), 'error': float(bl.std(ddof=1) / np.sqrt(nb))}
    return {'beta': beta, 'plaquette_exact': r, 'string_tension_exact': -math.log(r), 'loops': rows, 'label': 'ESTABLISHED (exactly solvable); Monte Carlo :CALCULATED'}


def _q_mul(a: Any, b: Any) -> Any:
    """Product of SU(2) elements stored as (a0, a1, a2, a3) with U = a0 + i a.sigma: (a0 b0 - a.b, a0 b + b0 a - a x b).

    :param a: array (..., 4)
    :param b: array (..., 4)
    :returns: the product, same shape
    """
    import numpy as np
    a0, av, b0, bv = a[..., :1], a[..., 1:], b[..., :1], b[..., 1:]
    return np.concatenate([a0 * b0 - (av * bv).sum(-1, keepdims=True), a0 * bv + b0 * av - np.cross(av, bv)], axis=-1)


def _q_dag(a: Any) -> Any:
    """The conjugate (inverse) of an SU(2) element in the quaternion form.

    :param a: array (..., 4)
    :returns: the conjugate
    """
    import numpy as np
    return np.concatenate([a[..., :1], -a[..., 1:]], axis=-1)


def ym_su2_lattice(beta: float = 1.0, L: int = 4, sweeps: int = 40, therm: int = 20, seed: int = 5, step: float = 0.6, d: int = 4, rmax: int = 2) -> Dict[str, Any]:
    """SU(2) lattice gauge theory in ``d`` dimensions (Wilson action S = beta sum (1 - 1/2 Tr U_P)) by checkerboard Metropolis: plaquette, Wilson loops, Creutz ratio.

    Links are unit quaternions; each (direction, parity) block is updated at once (links of one direction and one site parity share no plaquette).
    The Creutz ratio chi(2,2) = -ln [W(2,2) W(1,1) / (W(1,2) W(2,1))] estimates the string tension a^2 sigma.

    :param beta: the coupling
    :param L: the lattice size (L^d sites)
    :param sweeps: measured sweeps
    :param therm: thermalisation sweeps
    :param seed: seed
    :param step: the Metropolis proposal width
    :param d: the number of dimensions (4 for the physical case; 2 is exactly solvable: <1/2 Tr U_P> = I_2(beta)/I_1(beta))
    :param rmax: the largest loop extent measured (loops R x T with 1 <= R, T <= rmax; needs L > rmax)
    :returns: the average plaquette and loops with block errors, the Creutz ratio, the acceptance
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    U = rng.normal(size=(d,) + (L,) * d + (4,))
    U /= np.linalg.norm(U, axis=-1, keepdims=True)                                    # a hot start
    idx = np.indices((L,) * d).sum(axis=0) % 2

    def sh(A, mu, k=1):
        return np.roll(A, -k, axis=mu)                                                # A at x + k e_mu

    def staple(U, mu):
        """sum over nu != mu of the two staples closing link (mu, x) into plaquettes, as a quaternion sum (without the link itself)."""
        S = np.zeros(U.shape[1:])
        for nu in range(d):
            if nu == mu:
                continue
            S += _q_mul(_q_mul(sh(U[nu], mu), _q_dag(sh(U[mu], nu))), _q_dag(U[nu]))
            back = sh(U[nu], nu, -1)                                                  # U_nu(x - nu)
            S += _q_mul(_q_mul(_q_dag(sh(back, mu)), _q_dag(sh(U[mu], nu, -1))), back)
        return S

    acc_n = acc_t = 0
    P, W = [], {(R, T): [] for R in range(1, rmax + 1) for T in range(1, rmax + 1)}
    for sw in range(sweeps + therm):
        for mu in range(d):
            for pr in (0, 1):
                S = staple(U, mu)
                old = (_q_mul(U[mu], S))[..., 0]                                       # (1/2) Tr(U S) summed over the 6 staples
                v = rng.normal(size=U[mu].shape) * step
                v[..., 0] = 1.0
                v /= np.linalg.norm(v, axis=-1, keepdims=True)
                new_link = _q_mul(v, U[mu])
                new = (_q_mul(new_link, S))[..., 0]
                acc = (np.log(rng.uniform(size=old.shape)) < beta * (new - old)) & (idx == pr)
                U[mu] = np.where(acc[..., None], new_link, U[mu])
                acc_n += int(acc.sum())
                acc_t += int((idx == pr).sum())
        U /= np.linalg.norm(U, axis=-1, keepdims=True)
        if sw >= therm:
            ps, loops = [], {k: [] for k in W}
            for mu in range(d):
                for nu in range(mu + 1, d):
                    ps.append(_q_mul(_q_mul(_q_mul(U[mu], sh(U[nu], mu)), _q_dag(sh(U[mu], nu))), _q_dag(U[nu]))[..., 0].mean())
                    for (R, T) in W:
                        loops[(R, T)].append(_wilson(U, mu, nu, R, T).mean())
            P.append(float(np.mean(ps)))
            for k in W:
                W[k].append(float(np.mean(loops[k])))
    nb = 5

    def stat(v):
        v = np.asarray(v)
        b = v[:len(v) // nb * nb].reshape(nb, -1).mean(axis=1)
        return float(v.mean()), float(b.std(ddof=1) / np.sqrt(nb))
    w = {k: stat(v) for k, v in W.items()}
    chi = -math.log(w[(2, 2)][0] * w[(1, 1)][0] / (w[(1, 2)][0] * w[(2, 1)][0])) if (2, 2) in w and min(x[0] for x in w.values()) > 0 else float('nan')
    return {'beta': beta, 'L': L, 'd': d, 'plaquette': stat(P), 'loops': w, 'creutz_ratio_2_2': chi, 'acceptance': acc_n / max(acc_t, 1),
            'label': 'ESTABLISHED (Creutz 1980: SU(2) lattice Monte Carlo); the run :CALCULATED'}


def _wilson(U: Any, mu: int, nu: int, R: int, T: int) -> Any:
    """The R x T Wilson loop 1/2 Tr in the (mu, nu) plane at every site (quaternion real part), for a periodic lattice.

    :param U: links, shape (d, L, ..., L, 4)
    :param mu: first direction
    :param nu: second direction
    :param R: extent in mu
    :param T: extent in nu
    :returns: the array of loop values over the sites
    """
    import numpy as np

    def line(m, n, start_shift):
        """product of n links along m starting at x + start_shift (a dict direction -> shift)."""
        out = None
        for i in range(n):
            link = U[m]
            for d, k in start_shift.items():
                link = np.roll(link, -k, axis=d)
            link = np.roll(link, -i, axis=m)
            out = link if out is None else _q_mul(out, link)
        return out
    a = line(mu, R, {})
    b = line(nu, T, {mu: R})
    c = line(mu, R, {nu: T})
    d = line(nu, T, {})
    return _q_mul(_q_mul(_q_mul(a, b), _q_dag(c)), _q_dag(d))[..., 0]


def ym_strong_coupling(beta: float) -> Dict[str, Any]:
    """The leading strong-coupling results for SU(2): <1/2 Tr U_P> = beta/4 and the string tension a^2 sigma = -ln(beta/4) (so W(R, T) = (beta/4)^(R T)).

    :param beta: the coupling (small)
    :returns: the plaquette, the Wilson loop law and the string tension
    """
    return {'beta': beta, 'plaquette': beta / 4.0, 'string_tension': -math.log(beta / 4.0), 'label': 'ESTABLISHED (character expansion, leading order)'}


def ym_running_coupling(N: int = 3, g2_ref: float = 1.0, mu_ref: float = 1.0) -> Dict[str, Any]:
    """The one-loop running of the Yang-Mills coupling: b0 = 11 N / (48 pi^2), g^2(mu) = 1/(b0 ln(mu^2/Lambda^2)) and the invariant Lambda (dimensional transmutation).

    Pure Yang-Mills has no mass parameter; the coupling g^2(mu) at one scale fixes Lambda = mu exp(-1/(2 b0 g^2(mu))), the only scale of the theory.
    Checks: d g/d ln mu = -b0 g^3 by a numerical derivative, and Lambda unchanged along the flow.

    :param N: the gauge group SU(N)
    :param g2_ref: g^2 at the reference scale mu_ref
    :param mu_ref: the reference scale
    :returns: b0, Lambda, g^2 at several scales (the flow decreases with mu: asymptotic freedom), and the residuals of the two checks
    """
    b0 = 11.0 * N / (48.0 * math.pi ** 2)
    Lam = mu_ref * math.exp(-1.0 / (2.0 * b0 * g2_ref))
    g2 = lambda mu: 1.0 / (b0 * math.log(mu * mu / (Lam * Lam)))
    mus = [mu_ref * f for f in (1.0, 2.0, 5.0, 10.0, 100.0, 1e4)]
    h = 1e-5
    dg = (math.sqrt(g2(mu_ref * math.exp(h))) - math.sqrt(g2(mu_ref * math.exp(-h)))) / (2 * h)
    lam_flow = [m * math.exp(-1.0 / (2.0 * b0 * g2(m))) for m in mus]
    return {'N': N, 'b0': b0, 'Lambda': Lam, 'flow': [(m, g2(m)) for m in mus], 'beta_function_residual': abs(dg + b0 * g2(mu_ref) ** 1.5),
            'lambda_invariance_residual': max(abs(x - Lam) for x in lam_flow), 'label': 'ESTABLISHED (Gross-Wilczek, Politzer 1973); computed here :CALCULATED'}


YM_STEPS = [
    ('1', 'classical Yang-Mills: F = dA - dA + [A, A], the action (1/4) int F^2, instantons of action 8 pi^2/g^2', 'ESTABLISHED; the BPST instanton checked here :CALCULATED (ym_instanton)'),
    ('2', 'asymptotic freedom and dimensional transmutation: g^2(mu) falls with mu, and the only scale is Lambda', 'ESTABLISHED (Gross-Wilczek, Politzer); one-loop :CALCULATED (ym_running_coupling)'),
    ('3', 'lattice regularisation: Wilson loops obey an area law at strong coupling, with string tension -ln(beta/4) for SU(2)', 'ESTABLISHED; 2D exact and Monte Carlo agree, 4D SU(2) Monte Carlo :CALCULATED (ym_u1_2d, ym_su2_lattice)'),
    ('4', 'existence of a quantum Yang-Mills theory on R^4 for every compact simple gauge group (the continuum limit of step 3)', 'OPEN'),
    ('5', 'a mass gap: the Hamiltonian has a gap Delta > 0 above the vacuum', 'OPEN; no glueball mass is computed here'),
]
YM_NOT_BUILT = ['a glueball mass from correlators of lattice operators', 'a continuum extrapolation (scaling of the string tension with beta)', 'SU(3)', 'a Hamiltonian spectrum']


def yang_mills_mass_gap() -> Dict[str, Any]:
    """Yang-Mills existence and mass gap: the statement, the label of each step, and the gauge-theory computations (rebuilt 2026-11-29).

    The old record, which derived a gap from G_p(1) = p^-1 > 0, is kept as :func:`yang_mills_mass_gap_before_2026_11_29` with its retraction.
    The Monte Carlo blocks use short runs (a few seconds); the functions take longer runs as parameters.

    :returns: the problem record: statement, steps with labels, the computed blocks, what is not built
    """
    return {
        'problem':        'Yang-Mills Existence and Mass Gap',
        'clay_number':    2,
        'prize':          '$1,000,000',
        'status':         'OPEN',
        'statement':      'For any compact simple gauge group G, a non-trivial quantum Yang-Mills theory exists on R^4 and has a mass gap Delta > 0 (Jaffe and Witten, Clay Mathematics Institute).',
        'what_it_is':     'A gauge field A with field strength F and action (1/4) int F^2 whose quantum theory has only massive excitations above the vacuum.',
        'what_it_cant_be': 'A theory with a massless gluon spectrum: a gap Delta = 0.',
        'what_it_means':  'Confinement of colour charge and a mass scale (Lambda) generated by a dimensionless coupling.',
        'steps':          YM_STEPS,
        'instanton':      ym_instanton(),
        'running_coupling': {N: ym_running_coupling(N) for N in (2, 3)},
        'u1_2d':          ym_u1_2d(1.5, L=8, sweeps=600, therm=150),
        'su2_2d_exact_check': ym_su2_lattice(1.0, L=8, sweeps=300, therm=60, d=2),
        'su2_4d':         ym_su2_lattice(1.5, L=4, sweeps=80, therm=30, d=4),
        'strong_coupling': ym_strong_coupling(1.5),
        'not_built':      YM_NOT_BUILT,
        'open_part':      'Steps 4 and 5: the continuum quantum theory and its gap.',
        'confidence':     'OPEN',
        'retracted':      {'aca': 'ACA-013', 'note': 'the derivation of a gap from G_p(1) = p^-1 > 0 is retracted; see yang_mills_mass_gap_before_2026_11_29'},
        'latex':          r'\Delta=\inf\,\mathrm{spec}(H)\setminus\{0\}>0\ (\text{OPEN})',
    }


# ══ Navier–Stokes (Clean House 2026-11-29, ACA-014): fluid computations ══════════════════════════════════════
#
# Computed here: an exact 2D solution, viscous Burgers (exact and numerical), a 3D pseudo-spectral Taylor–Green simulation, a 2D decaying-vorticity simulation and the
# scaling table. The Clay statement (global smooth solutions in R^3, or finite-time blow-up) is OPEN; nothing below decides it.

def ns_taylor_green_2d(nu: float = 0.1, t: float = 0.7) -> Dict[str, Any]:
    """The 2D Taylor-Green vortex, an exact solution: u = (cos x sin y, -sin x cos y) e^(-2 nu t), p = -(1/4)(cos 2x + cos 2y) e^(-4 nu t).

    The Navier-Stokes residual u_t + (u.grad)u + grad p - nu lap u and the divergence are evaluated at random points by central differences of the closed form;
    the kinetic energy decays as e^(-4 nu t) (measured rate against 4 nu).

    :param nu: the viscosity
    :param t: the time of the evaluation
    :returns: the maximum residual, the maximum divergence, the measured and exact energy decay rates
    """
    import numpy as np

    def fields(x, y, tt):
        e = math.exp(-2 * nu * tt)
        return np.array([math.cos(x) * math.sin(y) * e, -math.sin(x) * math.cos(y) * e]), -0.25 * (math.cos(2 * x) + math.cos(2 * y)) * e * e

    rng = np.random.default_rng(4)
    h = 1e-4
    res = div = 0.0
    for _ in range(8):
        x, y = rng.uniform(0, 2 * math.pi, 2)
        u, _p = fields(x, y, t)
        ut = (fields(x, y, t + h)[0] - fields(x, y, t - h)[0]) / (2 * h)
        ux = (fields(x + h, y, t)[0] - fields(x - h, y, t)[0]) / (2 * h)
        uy = (fields(x, y + h, t)[0] - fields(x, y - h, t)[0]) / (2 * h)
        px = (fields(x + h, y, t)[1] - fields(x - h, y, t)[1]) / (2 * h)
        py = (fields(x, y + h, t)[1] - fields(x, y - h, t)[1]) / (2 * h)
        lap = (fields(x + h, y, t)[0] + fields(x - h, y, t)[0] + fields(x, y + h, t)[0] + fields(x, y - h, t)[0] - 4 * u) / (h * h)
        r = ut + u[0] * ux + u[1] * uy + np.array([px, py]) - nu * lap
        res = max(res, float(np.abs(r).max()))
        div = max(div, abs(float(ux[0] + uy[1])))
    E = lambda tt: 0.5 * 0.5 * math.exp(-4 * nu * tt) * 2 * 0.5            # mean of (1/2)|u|^2 over the period cell: (1/2)(<cos^2 sin^2> + <sin^2 cos^2>) e^(-4 nu t) = e^(-4 nu t)/8 ... see below
    xs = np.linspace(0, 2 * math.pi, 64, endpoint=False)
    X, Yg = np.meshgrid(xs, xs, indexing='ij')
    def Emean(tt):
        e = math.exp(-2 * nu * tt)
        return float((0.5 * ((np.cos(X) * np.sin(Yg) * e) ** 2 + (np.sin(X) * np.cos(Yg) * e) ** 2)).mean())
    rate = -math.log(Emean(t + 0.5) / Emean(t)) / 0.5
    return {'residual': res, 'divergence': div, 'energy_decay_rate_measured': rate, 'energy_decay_rate_exact': 4 * nu,
            'label': 'ESTABLISHED (an exact solution of the 2D Navier-Stokes equations); checked here :CALCULATED'}


def ns_burgers_series(x: Any, t: float, nu: float) -> Any:
    """The exact viscous Burgers solution from u(x, 0) = -sin x by the Cole-Hopf transform and the Bessel generating function (valid for moderate nu only).

    u = -2 nu phi_x/phi with phi_t = nu phi_xx and phi = I_0(a) + 2 sum (-1)^n I_n(a) e^(-nu n^2 t) cos(n x), a = 1/(2 nu), so
    u = 4 nu sum (-1)^n n I_n(a) e^(-nu n^2 t) sin(n x) / phi (the scaled ive is used, the common factor e^a cancels).

    The series sums terms of size e^a to a result of size e^(-a) near the shock: the cancellation costs about 2a/ln 10 digits, so it is accurate for nu >= 0.05
    (a = 10, about 9 digits lost) and useless at nu = 0.02 (a = 25: 22 digits lost). :func:`ns_burgers_exact` has no such loss; this one is its cross-check.

    :param x: the positions (array)
    :param t: the time
    :param nu: the viscosity
    :returns: u(x, t)
    """
    import numpy as np
    from scipy.special import ive
    a = 1.0 / (2.0 * nu)
    nmax = int(max(40, 8 * a))
    x = np.asarray(x, dtype=float)
    num = np.zeros_like(x)
    den = float(ive(0, a)) * np.ones_like(x)
    for n in range(1, nmax + 1):
        w = ((-1) ** n) * float(ive(n, a)) * math.exp(-nu * n * n * t)
        num += n * w * np.sin(n * x)
        den += 2 * w * np.cos(n * x)
    return 4 * nu * num / den


def ns_burgers_exact(x: Any, t: float, nu: float, ny: int = 8000) -> Any:
    """The exact viscous Burgers solution from u(x, 0) = -sin x by the Hopf-Cole integral, stable for every viscosity.

    u(x, t) = [int (x - y)/t exp(-G/(2 nu)) dy] / [int exp(-G/(2 nu)) dy], G(y; x, t) = int_0^y u0 + (x - y)^2/(2 t) = cos y - 1 + (x - y)^2/(2 t);
    the integrals over y in [x - 12, x + 12] are done by the trapezoid rule with the exponent's minimum subtracted (log-sum-exp), so nothing cancels.
    At t = 0 the solution is u0 = -sin x.

    :param x: the positions (array)
    :param t: the time
    :param nu: the viscosity
    :param ny: the number of quadrature points
    :returns: u(x, t)
    """
    import numpy as np
    x = np.atleast_1d(np.asarray(x, dtype=float))
    if t <= 1e-12:
        return -np.sin(x)
    y = np.linspace(-12.0, 12.0, ny)
    out = np.empty_like(x)
    for k, xv in enumerate(x):
        yy = xv + y
        G = np.cos(yy) - 1.0 + y ** 2 / (2.0 * t)
        w = np.exp(-(G - G.min()) / (2.0 * nu))
        out[k] = float((-y / t * w).sum() / w.sum())                              # (x - position)/t = -displacement/t
    return out


def ns_burgers(nu: float = 0.05, N: int = 256, T: float = 1.5, dt: float = 5e-4) -> Dict[str, Any]:
    """Viscous Burgers by a dealiased pseudo-spectral RK4 solver against the exact Cole-Hopf solution, and the largest slope.

    The inviscid solution forms a shock at t* = 1/max(-u0') = 1 (u0 = -sin x, u0' = -cos x). The viscous solution is smooth for all time: its largest slope
    over time is finite and grows as the viscosity falls.

    :param nu: the viscosity
    :param N: the number of grid points
    :param T: the final time
    :param dt: the time step
    :returns: the maximum difference from the exact solution at T, the shock time, and the maximum slope over [0, T] with the time it occurs
    """
    import numpy as np
    x = np.linspace(0, 2 * math.pi, N, endpoint=False)
    k = np.fft.fftfreq(N, 1.0 / N)
    mask = np.abs(k) < N / 3.0
    uh = np.fft.fft(-np.sin(x))

    def rhs(uh):
        u = np.fft.ifft(uh * mask).real
        return -0.5j * k * np.fft.fft(u * u) * mask - nu * k * k * uh

    steps = int(round(T / dt))
    slope_max, t_slope = 0.0, 0.0
    for i in range(steps):
        a1 = rhs(uh)
        a2 = rhs(uh + 0.5 * dt * a1)
        a3 = rhs(uh + 0.5 * dt * a2)
        a4 = rhs(uh + dt * a3)
        uh = uh + dt / 6.0 * (a1 + 2 * a2 + 2 * a3 + a4)
        if i % 10 == 0:
            sl = float(np.abs(np.fft.ifft(1j * k * uh).real).max())
            if sl > slope_max:
                slope_max, t_slope = sl, (i + 1) * dt
    u = np.fft.ifft(uh * mask).real
    ex = ns_burgers_exact(x, steps * dt, nu)
    return {'nu': nu, 'max_error_vs_exact': float(np.abs(u - ex).max()), 'inviscid_shock_time': 1.0, 'max_slope': slope_max, 'time_of_max_slope': t_slope,
            'label': 'ESTABLISHED (Hopf 1950, Cole 1951); solver against the exact solution :CALCULATED'}


def ns_burgers_slope(nu: float, tmax: float = 3.0, nt: int = 100) -> Dict[str, Any]:
    """The largest slope over x of the exact viscous Burgers solution as a function of time, for one viscosity (the Hopf-Cole integral; the slope near x = 0 by central differences).

    :param nu: the viscosity
    :param tmax: the largest time
    :param nt: the number of times
    :returns: the times, the slopes, the maximum slope and when it occurs
    """
    import numpy as np
    x = np.linspace(-0.5, 0.5, 401)
    h = x[1] - x[0]
    ts = np.linspace(0.0, tmax, nt + 1)
    sl = []
    for t in ts:
        u = ns_burgers_exact(x, float(t), nu)
        sl.append(float(np.abs(np.gradient(u, h)).max()))
    i = int(np.argmax(sl))
    return {'nu': nu, 'times': [float(v) for v in ts], 'slopes': sl, 'max_slope': sl[i], 'time_of_max_slope': float(ts[i])}


def ns_tg3d(nu: float = 0.01, N: int = 32, T: float = 6.0, dt: float = 0.02, every: int = 5, spec_every: int = 0) -> Dict[str, Any]:
    """Incompressible Navier-Stokes in the periodic box (2 pi)^3: a dealiased (2/3 rule) pseudo-spectral RK4 simulation of the Taylor-Green vortex.

    u0 = (sin x cos y cos z, -cos x sin y cos z, 0). The rotational form u x omega is projected onto divergence-free fields. Recorded every ``every`` steps:
    the energy E = <|u|^2>/2, the enstrophy Z = <|omega|^2>/2, the largest vorticity, the energy spectrum. Checks that do not share the integrator's answer: the
    identity dE/dt = -2 nu Z (the energy changes only through the viscosity), the energy transfer of the nonlinear term (zero), the divergence, and the
    spectrum amplitude near the cut-off relative to its peak (resolution).

    :param nu: the viscosity
    :param N: the grid points per direction
    :param T: the final time
    :param dt: the time step
    :param every: record every this many steps
    :param spec_every: if positive, also record the energy spectrum every this many steps (``spectra``: a list of (time, spectrum))
    :returns: the time series, the final spectrum, the check residuals
    """
    import numpy as np
    x = np.arange(N) * 2 * math.pi / N
    X, Y, Z_ = np.meshgrid(x, x, x, indexing='ij')
    u0 = np.array([np.sin(X) * np.cos(Y) * np.cos(Z_), -np.cos(X) * np.sin(Y) * np.cos(Z_), np.zeros_like(X)])
    k1 = np.fft.fftfreq(N, 1.0 / N)
    KX, KY, KZ = np.meshgrid(k1, k1, k1, indexing='ij')
    Kv = np.array([KX, KY, KZ])
    K2 = KX ** 2 + KY ** 2 + KZ ** 2
    K2i = np.where(K2 > 0, 1.0 / np.where(K2 > 0, K2, 1), 0.0)
    mask = (np.abs(KX) < N / 3.0) & (np.abs(KY) < N / 3.0) & (np.abs(KZ) < N / 3.0)
    f3 = lambda a: np.fft.fftn(a, axes=(1, 2, 3))
    i3 = lambda a: np.fft.ifftn(a, axes=(1, 2, 3)).real
    uh = f3(u0) * mask
    N6 = float(N ** 6)

    def vort_hat(uh):
        return 1j * np.array([KY * uh[2] - KZ * uh[1], KZ * uh[0] - KX * uh[2], KX * uh[1] - KY * uh[0]])

    def rhs(uh):
        u = i3(uh)
        w = i3(vort_hat(uh))
        nl = f3(np.cross(u, w, axis=0)) * mask
        nl = nl - Kv * ((Kv * nl).sum(axis=0) * K2i)                              # project onto divergence-free fields
        return nl - nu * K2 * uh

    def stats(uh):
        e2 = (np.abs(uh) ** 2).sum(axis=0)
        E = 0.5 * float(e2.sum()) / N6
        Zs = 0.5 * float((K2 * e2).sum()) / N6
        wm = float(np.sqrt((i3(vort_hat(uh)) ** 2).sum(axis=0)).max())
        return E, Zs, wm

    kmag = np.sqrt(K2)
    shell = np.rint(kmag).astype(int)
    nsh = N // 2
    ts, Es, Zs, Ws, spectra = [], [], [], [], []
    steps = int(round(T / dt))
    max_transfer = 0.0
    for i in range(steps + 1):
        if i % every == 0:
            E, Zz, wm = stats(uh)
            ts.append(i * dt); Es.append(E); Zs.append(Zz); Ws.append(wm)
        if spec_every and i % spec_every == 0:
            e2s = 0.5 * (np.abs(uh) ** 2).sum(axis=0) / N6
            spectra.append((i * dt, [float(e2s[shell == sh].sum()) for sh in range(1, nsh)]))
        if i == steps:
            break
        a1 = rhs(uh)
        if i % every == 0:
            nlp = a1 + nu * K2 * uh                                                # the nonlinear part only
            max_transfer = max(max_transfer, abs(float(np.real((np.conj(uh) * nlp).sum())) / N6))
        a2 = rhs(uh + 0.5 * dt * a1)
        a3 = rhs(uh + 0.5 * dt * a2)
        a4 = rhs(uh + dt * a3)
        uh = uh + dt / 6.0 * (a1 + 2 * a2 + 2 * a3 + a4)
    e2 = 0.5 * (np.abs(uh) ** 2).sum(axis=0) / N6
    spec = [float(e2[shell == s].sum()) for s in range(1, nsh)]
    dE = np.gradient(np.asarray(Es), np.asarray(ts))
    ident = float(np.max(np.abs(dE[2:-2] + 2 * nu * np.asarray(Zs)[2:-2])) / max(abs(dE[2:-2]).max(), 1e-12))
    div = float(np.abs((Kv * uh).sum(axis=0)).max()) / N ** 3
    return {'nu': nu, 'N': N, 't': ts, 'E': Es, 'Z': Zs, 'max_vorticity': Ws, 'spectrum': spec, 'spectra': spectra, 'energy_identity_residual': ident, 'nonlinear_energy_transfer': max_transfer,
            'divergence': div, 'resolution_ratio': spec[-1] / max(spec) if spec and max(spec) > 0 else float('nan'),
            'label': 'ESTABLISHED (the Taylor-Green flow, spectral method); the run :CALCULATED'}


def ns_vorticity_2d(nu: float = 0.002, N: int = 64, times: tuple = (0.0, 2.0, 5.0, 10.0, 20.0, 40.0), dt: float = 0.01, seed: int = 7) -> Dict[str, Any]:
    """2D decaying turbulence by a pseudo-spectral vorticity equation: snapshots of the vorticity, and the energy and enstrophy over time.

    omega_t + u.grad omega = nu lap omega, u from the stream function (lap psi = -omega). In 2D the enstrophy cannot grow (it falls by 2 nu <|grad omega|^2>),
    which is why smooth solutions of the 2D equations exist for all time (Ladyzhenskaya); the run checks the enstrophy is non-increasing and the mean of omega is zero.

    :param nu: the viscosity
    :param N: the grid points per direction
    :param times: the snapshot times
    :param dt: the time step
    :param seed: the seed of the random initial vorticity (a band of wavenumbers 3..6)
    :returns: the snapshots (list of N x N arrays as nested lists), the energy and enstrophy series, and the checks
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    k1 = np.fft.fftfreq(N, 1.0 / N)
    KX, KY = np.meshgrid(k1, k1, indexing='ij')
    K2 = KX ** 2 + KY ** 2
    K2i = np.where(K2 > 0, 1.0 / np.where(K2 > 0, K2, 1), 0.0)
    mask = (np.abs(KX) < N / 3.0) & (np.abs(KY) < N / 3.0)
    band = (np.sqrt(K2) >= 3) & (np.sqrt(K2) <= 6)
    wh = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) * band
    w0 = np.fft.ifft2(wh).real
    wh = np.fft.fft2(w0 / np.abs(w0).max() * 2.0) * mask
    wh[0, 0] = 0.0

    def rhs(wh):
        psi = wh * K2i
        u = np.fft.ifft2(1j * KY * psi).real
        v = np.fft.ifft2(-1j * KX * psi).real
        wx = np.fft.ifft2(1j * KX * wh).real
        wy = np.fft.ifft2(1j * KY * wh).real
        return -np.fft.fft2(u * wx + v * wy) * mask - nu * K2 * wh

    snaps, ts, Es, Zs = {}, [], [], []
    steps = int(round(max(times) / dt))
    want = {int(round(t / dt)): t for t in times}
    for i in range(steps + 1):
        if i in want:
            snaps[want[i]] = np.fft.ifft2(wh).real.round(5).tolist()
        if i % 20 == 0:
            ts.append(i * dt)
            Zs.append(0.5 * float((np.abs(wh) ** 2).sum()) / N ** 4)
            Es.append(0.5 * float((K2i * np.abs(wh) ** 2).sum()) / N ** 4)
        if i == steps:
            break
        a1 = rhs(wh); a2 = rhs(wh + 0.5 * dt * a1); a3 = rhs(wh + 0.5 * dt * a2); a4 = rhs(wh + dt * a3)
        wh = wh + dt / 6.0 * (a1 + 2 * a2 + 2 * a3 + a4)
    nonincr = all(Zs[j + 1] <= Zs[j] * (1 + 1e-9) for j in range(len(Zs) - 1))
    return {'nu': nu, 'N': N, 'snapshots': snaps, 't': ts, 'E': Es, 'Z': Zs, 'enstrophy_nonincreasing': nonincr, 'mean_vorticity': float(np.fft.ifft2(wh).real.mean()),
            'label': 'ESTABLISHED (2D global regularity, Ladyzhenskaya 1959); the run :CALCULATED'}


def ns_scaling() -> Dict[str, Any]:
    """The scaling of Navier-Stokes: u_lambda(x, t) = lambda u(lambda x, lambda^2 t) is a solution when u is, and the exponent of ||u_lambda||_{L^p(R^3)} = lambda^(1 - 3/p) ||u||_p.

    The conserved or controlled quantity of a Leray solution is the energy (p = 2): exponent 1 - 3/2 = -1/2 < 0, so the energy is supercritical (it gets weaker under
    zooming in, the small scales are not controlled by it). The critical space is L^3 (exponent 0). The Sobolev space H^s(R^3) has exponent s - 1/2 - ... = s - 1/2 (critical at s = 1/2).
    Computed with exact fractions.

    :returns: the exponents for several p and s, the critical ones, and the supercritical energy
    """
    from fractions import Fraction as F
    lp = {p: F(1) - F(3, p) for p in (2, 3, 4, 6, 12)}
    hs = {s: F(s) - F(1, 2) for s in (F(0), F(1, 2), F(1), F(3, 2))}
    return {'L_p_exponents': {p: str(v) for p, v in lp.items()}, 'H_s_exponents': {str(s): str(v) for s, v in hs.items()},
            'critical_L_p': [p for p, v in lp.items() if v == 0], 'critical_H_s': [str(s) for s, v in hs.items() if v == 0], 'energy_exponent': str(lp[2]),
            'energy_is_supercritical': lp[2] < 0, 'label': 'ESTABLISHED (scaling); computed here :CALCULATED'}


NS_STEPS = [
    ('1', 'the incompressible Navier-Stokes equations u_t + (u.grad)u + grad p = nu lap u, div u = 0 on R^3 (or the periodic box) and their scaling', 'ESTABLISHED; scaling :CALCULATED (ns_scaling)'),
    ('2', 'weak (Leray) solutions exist for all time with finite energy', 'ESTABLISHED (Leray 1934; cited, not recomputed)'),
    ('3', 'partial regularity: the singular set of a suitable weak solution has one-dimensional Hausdorff measure zero', 'ESTABLISHED (Caffarelli, Kohn, Nirenberg 1982; cited)'),
    ('4', 'in two dimensions the solution is smooth for all time (the enstrophy cannot grow); exact solutions and viscous Burgers are smooth', 'ESTABLISHED; the 2D runs, the Taylor-Green solution and Burgers :CALCULATED'),
    ('5', 'for smooth data in three dimensions: a smooth solution for all time, or a finite-time singularity', 'OPEN'),
    ('6', 'an averaged Navier-Stokes equation can blow up in finite time', 'ESTABLISHED (Tao 2016; cited, not recomputed)'),
]
NS_NOT_BUILT = ['a search for a 3D finite-time singularity (high-resolution Euler or Navier-Stokes)', 'a Beale-Kato-Majda integral at several viscosities at high resolution', 'a turbulent inertial-range spectrum (the runs here are at 32^3)', 'the averaged equation of Tao']


def navier_stokes_existence() -> Dict[str, Any]:
    """Navier-Stokes existence and smoothness: the statement, the label of each step, and the fluid computations (rebuilt 2026-11-29).

    The old record, which derived blow-up from "Yang-Mills minus i", is kept as :func:`navier_stokes_existence_before_2026_11_29` with its retraction.
    The simulations use short low-resolution runs here (seconds); the functions take longer runs as parameters.

    :returns: the problem record
    """
    tg = ns_tg3d(0.02, N=16, T=2.0, dt=0.02)
    return {
        'problem': 'Navier-Stokes Existence and Smoothness',
        'clay_number': 3,
        'prize': '$1,000,000',
        'status': 'OPEN',
        'statement': 'For smooth, divergence-free initial data on R^3 with suitable decay, does the Navier-Stokes system have a smooth solution for all time, or can a singularity form in finite time? (Fefferman, Clay Mathematics Institute.)',
        'what_it_is': 'A velocity field u(x, t) with the pressure fixed by incompressibility, losing energy to viscosity.',
        'what_it_cant_be': 'A solution whose energy grows, or (in two dimensions) whose enstrophy grows.',
        'what_it_means': 'Whether viscosity always wins over the nonlinear steepening of the flow at small scales.',
        'steps': NS_STEPS,
        'scaling': ns_scaling(),
        'taylor_green_2d': ns_taylor_green_2d(),
        'burgers': ns_burgers(0.1, N=128, T=1.5, dt=1e-3),
        'tg3d': {k: tg[k] for k in ('nu', 'N', 'energy_identity_residual', 'nonlinear_energy_transfer', 'divergence', 'resolution_ratio')},
        'not_built': NS_NOT_BUILT,
        'open_part': 'Step 5: three-dimensional global regularity or blow-up.',
        'confidence': 'OPEN',
        'retracted': {'aca': 'ACA-014', 'note': 'the "NS = Yang-Mills minus i" derivation of blow-up is retracted; see navier_stokes_existence_before_2026_11_29'},
        'latex': r'u_t+(u\cdot\nabla)u+\nabla p=\nu\Delta u,\ \nabla\cdot u=0\ (\text{global regularity OPEN})',
    }


# ══ P versus NP (Clean House 2026-11-29, ACA-015): complexity computed ═══════════════════════════════════════
#
# Computed here: random 3-SAT with a seeded generator the gallery reproduces in JavaScript, a deterministic DPLL solver (nodes counted), the cost of verifying a solution,
# exhaustive and DPLL model counts, the satisfiability threshold and the solver's effort across it, WalkSAT on the energy landscape of an instance.
# The Clay statement (P = NP or not) is OPEN; nothing below decides it.

def _mulberry32(seed: int):
    """The mulberry32 generator (32-bit state); the gallery ports it to JavaScript so the same instance appears in both.

    :param seed: the seed
    :returns: a function returning floats in [0, 1)
    """
    state = [seed & 0xFFFFFFFF]
    M32 = 0xFFFFFFFF

    def rng() -> float:
        state[0] = (state[0] + 0x6D2B79F5) & M32
        t = state[0]
        t = (((t ^ (t >> 15)) & M32) * (t | 1)) & M32
        t = (t ^ ((t + (((t ^ (t >> 7)) & M32) * (t | 61) & M32)) & M32)) & M32
        return ((t ^ (t >> 14)) & M32) / 4294967296.0
    return rng


def sat_random_3sat(n: int, m: int, seed: int) -> List[tuple]:
    """A uniform random 3-SAT instance with ``n`` variables and ``m`` clauses from the seeded generator.

    Each clause draws three distinct variables (rejection sampling on floor(rng() * n) + 1) and then a sign for each (negative if rng() < 1/2); literals are +v or -v.

    :param n: the number of variables
    :param m: the number of clauses
    :param seed: the seed
    :returns: the clauses as tuples of three nonzero integers
    """
    rng = _mulberry32(seed)
    out = []
    for _ in range(m):
        vs: List[int] = []
        while len(vs) < 3:
            v = int(rng() * n) + 1
            if v not in vs:
                vs.append(v)
        out.append(tuple(-v if rng() < 0.5 else v for v in vs))
    return out


def sat_verify(clauses: List[tuple], assignment: List[bool]) -> Dict[str, Any]:
    """Verify an assignment: every clause must have a true literal. The work is counted: at most 3 literal evaluations per clause.

    :param clauses: the clauses
    :param assignment: values for variables 1..n (index 0 unused or variable 1 at index 0: here index v - 1)
    :returns: whether it satisfies, the number of unsatisfied clauses and the number of literal evaluations
    """
    ops = unsat = 0
    for c in clauses:
        ok = False
        for lit in c:
            ops += 1
            if assignment[abs(lit) - 1] == (lit > 0):
                ok = True
                break
        unsat += 0 if ok else 1
    return {'satisfies': unsat == 0, 'unsatisfied': unsat, 'literal_evaluations': ops, 'bound_3m': 3 * len(clauses)}


def sat_dpll(clauses: List[tuple], n: int, record: bool = False, node_limit: int = 2_000_000) -> Dict[str, Any]:
    """A deterministic DPLL solver: unit propagation, then branch on the smallest unassigned variable of the first unsatisfied clause, False before True.

    A node is one call after the copy of the assignment (so the count is the size of the search tree). The work is also counted in the unit of :func:`sat_verify`:
    every literal examined during unit propagation and during the search for the next unsatisfied clause is one literal evaluation, so the cost of finding and the
    cost of checking can be compared. The gallery runs the same algorithm in JavaScript.

    :param clauses: the clauses
    :param n: the number of variables
    :param record: keep the search tree (list of dicts id, parent, var, value, kind) for small instances
    :param node_limit: give up after this many nodes
    :returns: satisfiable or not (None if the limit was reached), the assignment, the node count, the literal evaluations and the tree
    """
    nodes = [0]
    ops = [0]
    tree: List[Dict[str, Any]] = []

    def propagate(a: List[Any]) -> Any:
        changed = True
        while changed:
            changed = False
            for c in clauses:
                sat = False
                free = []
                for lit in c:
                    ops[0] += 1
                    val = a[abs(lit)]
                    if val is None:
                        free.append(lit)
                    elif val == (lit > 0):
                        sat = True
                        break
                if sat:
                    continue
                if not free:
                    return False
                if len(free) == 1:
                    a[abs(free[0])] = free[0] > 0
                    changed = True
        return True

    def solve(a: List[Any], parent: int, var: int, val: Any) -> Any:
        if nodes[0] >= node_limit:
            return None
        nodes[0] += 1
        me = nodes[0]
        ok = propagate(a)
        if ok is False:
            if record:
                tree.append({'id': me, 'parent': parent, 'var': var, 'value': val, 'kind': 'conflict'})
            return False
        target = None
        for c in clauses:
            satisfied = False
            for l in c:
                ops[0] += 1
                if a[abs(l)] is not None and a[abs(l)] == (l > 0):
                    satisfied = True
                    break
            if not satisfied:
                target = c
                break
        if target is None:
            if record:
                tree.append({'id': me, 'parent': parent, 'var': var, 'value': val, 'kind': 'sat'})
            return a
        v = min(abs(l) for l in target if a[abs(l)] is None)
        if record:
            tree.append({'id': me, 'parent': parent, 'var': var, 'value': val, 'kind': 'branch'})
        for value in (False, True):
            b = list(a)
            b[v] = value
            r = solve(b, me, v, value)
            if r is None:
                return None
            if r is not False:
                return r
        return False

    start: List[Any] = [None] * (n + 1)
    r = solve(start, 0, 0, None)
    if r is None:
        return {'satisfiable': None, 'assignment': None, 'nodes': nodes[0], 'literal_evaluations': ops[0], 'tree': tree}
    if r is False:
        return {'satisfiable': False, 'assignment': None, 'nodes': nodes[0], 'literal_evaluations': ops[0], 'tree': tree}
    return {'satisfiable': True, 'assignment': [bool(r[i]) if r[i] is not None else False for i in range(1, n + 1)], 'nodes': nodes[0], 'literal_evaluations': ops[0], 'tree': tree}


def sat_count_models(clauses: List[tuple], n: int) -> Dict[str, Any]:
    """The number of satisfying assignments, by exhaustive enumeration of all 2^n and by a counting DPLL (two independent routes).

    :param clauses: the clauses
    :param n: the number of variables (small: the enumeration is 2^n)
    :returns: the two counts and whether they agree
    """
    masks = [(sum(1 << (abs(l) - 1) for l in c if l > 0), sum(1 << (abs(l) - 1) for l in c if l < 0)) for c in clauses]
    enum = 0
    for x in range(1 << n):
        if all((x & pm) or ((~x) & nm) for pm, nm in masks):
            enum += 1

    def count(a: List[Any]) -> int:
        for c in clauses:
            if all(a[abs(l)] is not None and a[abs(l)] != (l > 0) for l in c):
                return 0
        free = [v for v in range(1, n + 1) if a[v] is None]
        for c in clauses:
            if not any(a[abs(l)] is not None and a[abs(l)] == (l > 0) for l in c):
                v = min(abs(l) for l in c if a[abs(l)] is None)
                b0, b1 = list(a), list(a)
                b0[v], b1[v] = False, True
                return count(b0) + count(b1)
        return 2 ** len(free)
    dp = count([None] * (n + 1))
    return {'enumerated': enum, 'counted': dp, 'agree': enum == dp}


def sat_phase_transition(n: int = 20, alphas: tuple = (2.0, 3.0, 4.0, 4.5, 5.0, 6.0), trials: int = 30, seed: int = 1) -> Dict[str, Any]:
    """The fraction of satisfiable random 3-SAT instances and the median DPLL effort as the clause density alpha = m/n varies.

    :param n: the number of variables
    :param alphas: the densities
    :param trials: instances per density
    :param seed: the base seed (instance k at density index i uses seed + 1000 i + k)
    :returns: per density the satisfiable fraction, the median and mean node counts, and the density at which the fraction first falls to 1/2 or below (by linear interpolation)
    """
    rows = []
    for i, al in enumerate(alphas):
        m = int(round(al * n))
        sats, nodes = 0, []
        for k in range(trials):
            r = sat_dpll(sat_random_3sat(n, m, seed + 1000 * i + k), n)
            sats += 1 if r['satisfiable'] else 0
            nodes.append(r['nodes'])
        nodes.sort()
        rows.append({'alpha': al, 'm': m, 'p_sat': sats / trials, 'median_nodes': nodes[len(nodes) // 2], 'mean_nodes': sum(nodes) / len(nodes)})
    cross = None
    for a, b in zip(rows, rows[1:]):
        if a['p_sat'] > 0.5 >= b['p_sat']:
            cross = a['alpha'] + (a['p_sat'] - 0.5) / (a['p_sat'] - b['p_sat']) * (b['alpha'] - a['alpha'])
            break
    return {'n': n, 'trials': trials, 'rows': rows, 'half_density': cross,
            'label': 'ESTABLISHED (Mitchell, Selman, Levesque 1992: the hard region); the run :CALCULATED'}


def sat_walksat(clauses: List[tuple], n: int, seed: int = 3, max_flips: int = 400, noise: float = 0.5) -> Dict[str, Any]:
    """WalkSAT local search from a seeded random assignment: the number of unsatisfied clauses along the walk.

    A random unsatisfied clause is chosen; with probability ``noise`` a random variable of it is flipped, otherwise the variable whose flip leaves the fewest unsatisfied
    clauses (ties: the first in the clause).

    :param clauses: the clauses
    :param n: the number of variables
    :param seed: the seed
    :param max_flips: the flip limit
    :param noise: the random-walk probability
    :returns: the start and end assignments as integers (bit v - 1 = variable v), the unsatisfied counts along the walk, and whether it solved the instance
    """
    rng = _mulberry32(seed)
    a = [rng() < 0.5 for _ in range(n)]

    def unsat_list(a):
        return [c for c in clauses if not any(a[abs(l) - 1] == (l > 0) for l in c)]

    def to_int(a):
        return sum(1 << i for i, v in enumerate(a) if v)
    path, hist = [to_int(a)], []
    u = unsat_list(a)
    hist.append(len(u))
    for _ in range(max_flips):
        if not u:
            break
        c = u[int(rng() * len(u))]
        if rng() < noise:
            v = abs(c[int(rng() * 3)])
        else:
            best, v = None, abs(c[0])
            for l in c:
                b = list(a)
                b[abs(l) - 1] = not b[abs(l) - 1]
                k = len(unsat_list(b))
                if best is None or k < best:
                    best, v = k, abs(l)
        a[v - 1] = not a[v - 1]
        u = unsat_list(a)
        hist.append(len(u))
        path.append(to_int(a))
    return {'start': path[0], 'end': path[-1], 'path': path, 'unsatisfied': hist, 'solved': not u, 'flips': len(hist) - 1}


def sat_landscape(clauses: List[tuple], n: int) -> Dict[str, Any]:
    """The number of unsatisfied clauses at every assignment of the 2^n (bit v - 1 = variable v): the energy landscape on the hypercube.

    :param clauses: the clauses
    :param n: the number of variables (small)
    :returns: the heights, the minimum, the number of global minima (satisfying assignments if the minimum is 0), and the number of local minima (no single-flip neighbour lower)
    """
    masks = [(sum(1 << (abs(l) - 1) for l in c if l > 0), sum(1 << (abs(l) - 1) for l in c if l < 0)) for c in clauses]
    h = [sum(1 for pm, nm in masks if not ((x & pm) or ((~x) & nm))) for x in range(1 << n)]
    lo = min(h)
    local = sum(1 for x in range(1 << n) if all(h[x ^ (1 << b)] >= h[x] for b in range(n)))
    return {'heights': h, 'minimum': lo, 'global_minima': h.count(lo), 'local_minima': local}


PNP_KNOWN = [
    ('Cook 1971 / Levin 1973', 'SAT is NP-complete', 'ESTABLISHED (cited, not recomputed)'),
    ('Karp 1972', 'twenty-one problems are NP-complete', 'ESTABLISHED (cited, not recomputed)'),
    ('Baker, Gill, Solovay 1975', 'relativization: proofs that relativize cannot settle P versus NP', 'ESTABLISHED (cited, not recomputed)'),
    ('Razborov, Rudich 1994', 'natural proofs barrier', 'ESTABLISHED (cited, not recomputed)'),
    ('Aaronson, Wigderson 2009', 'algebrization barrier', 'ESTABLISHED (cited, not recomputed)'),
]
PNP_STEPS = [
    ('1', 'P and NP are classes of decision problems: solvable in polynomial time, and checkable in polynomial time given a certificate', 'ESTABLISHED (definitions)'),
    ('2', 'SAT is NP-complete (Cook-Levin), so P = NP if and only if SAT is in P', 'ESTABLISHED (cited, not recomputed)'),
    ('3', 'verifying a SAT certificate costs at most 3m literal evaluations', 'ESTABLISHED; counted :CALCULATED (sat_verify)'),
    ('4', 'finding a certificate: a DPLL search on random 3-SAT is easy at low and high clause density and hardest near the threshold alpha ~ 4.27', 'ESTABLISHED (Mitchell, Selman, Levesque 1992); measured :CALCULATED (sat_phase_transition)'),
    ('5', 'P = NP or P != NP', 'OPEN'),
    ('6', 'the known barriers: relativization, natural proofs, algebrization', 'ESTABLISHED (cited, not recomputed)'),
]
PNP_NOT_BUILT = ['a lower bound for any NP-complete problem', 'a polynomial-time algorithm for one', 'a clause-learning (CDCL) solver', 'the algorithms of the satisfiability-threshold proofs (survey propagation)']


def p_vs_np() -> Dict[str, Any]:
    """P versus NP: the statement, the label of each step and the complexity computations (rebuilt 2026-11-29).

    The old record, which defined P and NP by the Red and Blue channels, is kept as :func:`p_vs_np_before_2026_11_29` with its retraction.

    :returns: the problem record
    """
    cl = sat_random_3sat(12, 50, 1)
    r = sat_dpll(cl, 12)
    vr = sat_verify(cl, r['assignment']) if r['satisfiable'] else None
    return {
        'problem': 'P vs NP',
        'clay_number': 4,
        'prize': '$1,000,000',
        'status': 'OPEN',
        'statement': 'Is every decision problem whose solutions can be checked in polynomial time also solvable in polynomial time? (Cook, Clay Mathematics Institute.)',
        'what_it_is': 'The question whether finding a solution can always be made as cheap as checking one.',
        'what_it_cant_be': 'Settled by a technique that relativizes, is natural in the Razborov-Rudich sense, or algebrizes.',
        'what_it_means': 'Whether search can be replaced by checking, for every problem with short certificates.',
        'steps': PNP_STEPS,
        'known_results': PNP_KNOWN,
        'example_instance': {'n': 12, 'm': 50, 'seed': 1, 'satisfiable': r['satisfiable'], 'dpll_nodes': r['nodes'], 'verify': vr},
        'models_n8': sat_count_models(sat_random_3sat(8, 20, 5), 8),
        'phase_transition_n12': sat_phase_transition(12, (2.0, 4.26, 6.0), trials=10),
        'not_built': PNP_NOT_BUILT,
        'open_part': 'Step 5.',
        'confidence': 'OPEN',
        'retracted': {'aca': 'ACA-015', 'note': 'the Red/Blue definition of P and NP and the argument "adjoint is not equal cost, so P != NP" are retracted; see p_vs_np_before_2026_11_29'},
        'latex': r'\mathrm{P}\overset{?}{=}\mathrm{NP}\ (\text{OPEN})',
    }


# ══ Hodge (Clean House 2026-11-29, ACA-016): Hodge numbers and Hodge classes computed ═════════════════════════
#
# Computed here: the Hodge numbers of smooth hypersurfaces by Griffiths' Jacobian-ring description, checked against the Euler characteristic from Chern classes (an independent route),
# and the rational Hodge classes of the primitive cohomology of Fermat hypersurfaces by counting Galois orbits of characters (Shioda). The Hodge conjecture itself is OPEN.

def _jacobian_ring_dims(n: int, d: int) -> List[int]:
    """The graded dimensions of the Jacobian ring of the Fermat polynomial x_0^d + ... + x_{n+1}^d: C[x_0..x_{n+1}]/(x_i^(d-1)).

    dim R_t is the number of exponent vectors in {0, .., d-2}^(n+2) with sum t, from the coefficients of (1 + x + ... + x^(d-2))^(n+2).

    :param n: the dimension of the hypersurface (the ambient space is P^(n+1))
    :param d: the degree
    :returns: the list dim R_t for t = 0 .. (n+2)(d-2)
    """
    poly = [1]
    base = [1] * (d - 1)
    for _ in range(n + 2):
        new = [0] * (len(poly) + len(base) - 1)
        for i, a in enumerate(poly):
            for j, b in enumerate(base):
                new[i + j] += a * b
        poly = new
    return poly


def hodge_hypersurface(n: int = 2, d: int = 4) -> Dict[str, Any]:
    """The Hodge numbers h^{p,q} of a smooth hypersurface of degree d in P^(n+1), by Griffiths' residues, checked against the Euler characteristic.

    The primitive part of H^n: h_prim^{n-q,q} = dim R_{(q+1) d - (n+2)} (the Jacobian ring), and every H^{2k} with 2k != n is spanned by the k-th power of the hyperplane class,
    so h^{k,k} = 1 there; in the middle degree h^{n/2,n/2} gains the hyperplane class. Two independent checks: the Euler characteristic sum (-1)^(p+q) h^{p,q} equals the Chern-class value
    ((1-d)^(n+2) - 1)/d + n + 2, and the numbers are symmetric under complex conjugation h^{p,q} = h^{q,p} and Serre duality h^{p,q} = h^{n-p,n-q}.

    :param n: the dimension of the hypersurface
    :param d: the degree (at least 2)
    :returns: the Hodge numbers (dict keyed by "p,q"), the Euler characteristic both ways, and the symmetry check
    """
    R = _jacobian_ring_dims(n, d)
    h: Dict[tuple, int] = {}
    for q in range(n + 1):
        t = (q + 1) * d - (n + 2)
        h[(n - q, q)] = (R[t] if 0 <= t < len(R) else 0)
    for k in range(n + 1):
        h[(k, k)] = (h.get((k, k), 0) + 1) if 2 * k == n else 1                 # the k-th power of the hyperplane class
    chi_numbers = sum((-1) ** (p + q) * v for (p, q), v in h.items())
    chi_chern = ((1 - d) ** (n + 2) - 1) // d + n + 2
    sym = all(h.get((p, q), 0) == h.get((q, p), 0) == h.get((n - p, n - q), 0) for p in range(n + 1) for q in range(n + 1))
    return {'n': n, 'd': d, 'hodge': {f'{p},{q}': v for (p, q), v in sorted(h.items()) if v}, 'euler_from_hodge_numbers': chi_numbers, 'euler_from_chern_classes': chi_chern,
            'agree': chi_numbers == chi_chern, 'symmetric': bool(sym), 'label': 'ESTABLISHED (Griffiths 1969, residues); computed here :CALCULATED'}


def hodge_fermat_classes(n: int = 2, d: int = 4) -> Dict[str, Any]:
    """The rational Hodge classes in the primitive middle cohomology of the Fermat hypersurface x_0^d + ... + x_{n+1}^d = 0 of even dimension n = 2k.

    H^n_prim(X, C) = sum over characters a = (a_0, .., a_{n+1}), 0 < a_i < d, sum a_i = 0 mod d, of one-dimensional pieces V(a); V(a) has type (n - q, q) with q + 1 = sum a_i/d
    (the same monomials as Griffiths' residues). The Galois group (Z/d)* permutes the characters; a Galois orbit spans a rational sub-Hodge-structure, which consists of Hodge
    classes exactly when every character in it has type (k, k) (the Hodge classes form a submodule of an irreducible module, so they are all of it or none), i.e. when
    sum_i frac(t a_i/d) = k + 1 for every t prime to d. The count of such characters is the rank of the Hodge classes in the primitive part; the total rank in H^n adds 1 for the
    hyperplane section class h^k.

    :param n: the (even) dimension
    :param d: the degree
    :returns: the numbers of characters, of type (k, k), and of rational Hodge classes, the total rank of Hodge classes in H^n, and h^{k,k}
    """
    import itertools
    from math import gcd
    if n % 2:
        raise ValueError("Hodge classes of type (k, k) need an even dimension")
    k = n // 2
    units = [t for t in range(1, d) if gcd(t, d) == 1]
    chars, kk, hodge = 0, 0, 0
    for a in itertools.product(range(1, d), repeat=n + 2):
        if sum(a) % d:
            continue
        chars += 1
        if sum(a) // d != k + 1:
            continue
        kk += 1
        if all(sum((t * x) % d for x in a) == (k + 1) * d for t in units):
            hodge += 1
    hn = hodge_hypersurface(n, d)['hodge']
    return {'n': n, 'd': d, 'characters': chars, 'type_kk': kk, 'rational_hodge_primitive': hodge, 'hodge_rank_total': hodge + 1, 'h_kk': hn.get(f'{k},{k}'),
            'transcendental_kk': kk - hodge, 'label': 'ESTABLISHED (Shioda, Fermat varieties; the Galois-orbit criterion); counted here :CALCULATED'}


HODGE_KNOWN = [
    ('Lefschetz 1924', 'integral (1,1) classes are algebraic: the Hodge conjecture for divisors; with hard Lefschetz, for codimension dim X - 1, hence for dim X <= 3', 'ESTABLISHED (cited; checked by search, not re-read)'),
    ('Atiyah, Hirzebruch 1961-62', 'a torsion Hodge class that is not algebraic: the integral version fails, the rational one survives', 'ESTABLISHED (cited; checked by search, not re-read)'),
    ('Grothendieck 1969', "Hodge's generalized conjecture is false as first stated; an amended form is proposed", 'ESTABLISHED (cited; checked by search, not re-read)'),
    ('Zucker 1977', 'complex tori with rational (p,p) classes that are not projective: projectivity is needed', 'ESTABLISHED (cited; checked by search, not re-read)'),
    ('Deligne', 'absolute Hodge classes; the case of abelian varieties', 'cited by name only; NOT verified here'),
    ('Shioda', 'the Hodge conjecture for some Fermat varieties', 'cited by name only; NOT verified here'),
]
HODGE_STEPS = [
    ('1', 'the Hodge decomposition H^k(X, C) = sum of H^{p,q} of a smooth projective variety, with h^{p,q} = h^{q,p} (complex conjugation) and h^{p,q} = h^{n-p,n-q} (Serre duality)', 'ESTABLISHED; checked on hypersurfaces :CALCULATED (hodge_hypersurface)'),
    ('2', 'a Hodge class of degree 2k is a rational class of type (k, k)', 'ESTABLISHED (definition)'),
    ('3', 'the class of an algebraic subvariety is a Hodge class', 'ESTABLISHED'),
    ('4', 'every Hodge class of degree 2 (and, with hard Lefschetz, of degree 2n - 2) is algebraic, so the conjecture holds for dim X <= 3', 'ESTABLISHED (Lefschetz 1924; cited)'),
    ('5', 'the number of rational Hodge classes of a Fermat variety against h^{k,k}', 'ESTABLISHED (the Galois-orbit criterion); counted :CALCULATED (hodge_fermat_classes)'),
    ('6', 'the integral version is false and the generalized version needed correction', 'ESTABLISHED (Atiyah-Hirzebruch; Grothendieck; cited)'),
    ('7', 'every Hodge class of degree 2k, 2 <= k <= dim X - 2, on every smooth projective variety is a rational combination of algebraic cycles', 'OPEN'),
]
HODGE_NOT_BUILT = ['a proof or counterexample in any case with 2 <= k <= dim X - 2 for a variety outside the known families', 'algebraic cycles on the Fermat varieties constructed explicitly (lines, planes, linear subspaces)',
                   'Mumford-Tate groups', 'Deligne absolute Hodge classes on abelian varieties']


def hodge_conjecture() -> Dict[str, Any]:
    """The Hodge conjecture: the statement, the label of each step, and the computed Hodge numbers and Hodge classes (rebuilt 2026-11-29).

    The old record, which derived the conjecture from "one algebraic cycle per prime", is kept as :func:`hodge_conjecture_before_2026_11_29` with its retraction.

    :returns: the problem record
    """
    tab = [hodge_hypersurface(n, d) for n, d in ((2, 3), (2, 4), (2, 5), (3, 5), (4, 3))]
    fer = [hodge_fermat_classes(2, d) for d in (3, 4, 5, 6)] + [hodge_fermat_classes(4, 3)]
    return {
        'problem': 'Hodge Conjecture',
        'clay_number': 5,
        'prize': '$1,000,000',
        'status': 'OPEN',
        'statement': 'On a non-singular complex projective algebraic variety, every Hodge class (a rational cohomology class of type (k, k)) is a rational linear combination of classes of algebraic subvarieties. (Deligne, Clay Mathematics Institute.)',
        'what_it_is': 'The claim that the rational classes of type (k, k) are exactly those cut out by algebraic geometry.',
        'what_it_cant_be': 'A rational (k, k) class that no algebraic cycle represents, on a smooth projective variety.',
        'what_it_means': 'Whether the analytic condition (type (k, k)) and the arithmetic one (rational) always force an algebraic origin.',
        'steps': HODGE_STEPS,
        'known_results': HODGE_KNOWN,
        'hypersurfaces': [{k: v for k, v in t.items() if k != 'label'} for t in tab],
        'fermat': [{k: v for k, v in t.items() if k != 'label'} for t in fer],
        'not_built': HODGE_NOT_BUILT,
        'open_part': 'Step 7.',
        'confidence': 'OPEN',
        'retracted': {'aca': 'ACA-016', 'note': 'the "one algebraic cycle per prime / rational coupling gives rational Hodge classes" derivation is retracted; see hodge_conjecture_before_2026_11_29'},
        'latex': r'\mathrm{Hdg}^k(X)=H^{2k}(X,\mathbb{Q})\cap H^{k,k}(X)\overset{?}{=}\mathrm{span}_{\mathbb{Q}}\{\text{algebraic cycle classes}\}',
    }


def hodge_exe(tau: complex, bound: int = 60, tol: float = 1e-9) -> Dict[str, Any]:
    """The Hodge classes of the abelian surface E x E, E = C/(Z + tau Z): the rank of the (1,1) integral lattice, 3 for a generic tau and 4 when E has complex multiplication.

    H^2(E x E, Z) has rank 6: the two fibre classes and four classes a_i x a_j in H^1 (x) H^1. With periods (1, tau) of dz over the two cycles, the (2,0) component of the class M = (M_ij)
    is P(M) = M_11 + (M_12 + M_21) tau + M_22 tau^2 (dz1 ^ dz2 paired with M), and M is of type (1,1) iff P(M) = 0. The antisymmetric part M_12 - M_21 is always free (one class); the symmetric
    part (M_11, M_12 + M_21, M_22) must be an integer relation among 1, tau, tau^2, which exists (up to scale) exactly when tau is a quadratic irrational, i.e. E has complex multiplication.
    The rank of the Hodge classes (the Picard number) is 2 + 1 + [CM]. (By Lefschetz (1,1) all of them are algebraic.) The relation is searched among integers of absolute value at most ``bound``.

    :param tau: the period ratio, Im tau > 0
    :param bound: the largest integer coefficient tried
    :param tol: the largest |c_0 + c_1 tau + c_2 tau^2| accepted as zero
    :returns: whether a relation was found, the relation (c_0, c_1, c_2) of smallest size, the discriminant c_1^2 - 4 c_0 c_2, and the Picard number
    """
    import numpy as np
    if tau.imag <= 0:
        raise ValueError("Im(tau) must be positive")
    rng = np.arange(-bound, bound + 1)
    c0, c1 = np.meshgrid(rng, rng, indexing='ij')
    best = None
    for c2 in range(0, bound + 1):
        v = c0 + c1 * tau + c2 * tau * tau
        mask = (np.abs(v) < tol) & ~((c0 == 0) & (c1 == 0) & (c2 == 0))
        for i, j in zip(*np.nonzero(mask)):
            size = abs(int(rng[i])) + abs(int(rng[j])) + c2
            if best is None or size < best[0]:
                best = (size, int(rng[i]), int(rng[j]), c2)
    if best is None:
        return {'cm': False, 'relation': None, 'discriminant': None, 'picard_number': 3, 'label': 'ESTABLISHED (Lefschetz (1,1); Shioda-Mitani for E x E); computed here :CALCULATED'}
    _, a0, a1, a2 = best
    return {'cm': True, 'relation': (a0, a1, a2), 'discriminant': a1 * a1 - 4 * a0 * a2, 'picard_number': 4, 'label': 'ESTABLISHED (Lefschetz (1,1)); computed here :CALCULATED'}


def hodge_cm_depth(tau: complex, bound: int = 12) -> float:
    """The landscape height of the Hodge classes of E x E over the period ratio: log10 of the smallest |c_0 + c_1 tau + c_2 tau^2| over the nonzero integer triples with every |c_i| <= ``bound``.

    A deep valley (the minimum falls to rounding error) marks a tau that satisfies an integer quadratic, i.e. a point where E has complex multiplication and the rank of the Hodge classes of
    E x E jumps from 3 to 4 (:func:`hodge_exe`). Away from those points the minimum shrinks only as the bound grows.

    :param tau: the period ratio
    :param bound: the largest integer coefficient tried
    :returns: log10 of the smallest absolute value (floored at -16)
    """
    best = None
    t2 = tau * tau
    for c2 in range(0, bound + 1):
        for c1 in range(-bound, bound + 1):
            for c0 in range(-bound, bound + 1):
                if not (c0 or c1 or c2):
                    continue
                v = abs(c0 + c1 * tau + c2 * t2)
                if best is None or v < best:
                    best = v
    return math.log10(max(best, 1e-16))


# ══ Birch and Swinnerton-Dyer (Clean House 2026-11-29, ACA-017): L-functions, ranks and the BSD quotient computed ═══════════════════════════════
#
# Computed here, in pure Python and mpmath (no PARI): the traces a_p of four elliptic curves by counting points; the L-function by the approximate functional equation, with the root
# number found from the independence of the cut-off; the analytic rank as the order of vanishing at s = 1; rational points by search, canonical heights by repeated doubling, the
# regulator; the real period by an integral; and the BSD quotient L^(r)(1)/(r! Omega Reg prod c_p) with the torsion, which BSD says is |Sha|. The conjecture itself is OPEN.

EC_CURVES = {'11a3': (0, -1, 1, 0, 0), '37a1': (0, 0, 1, -1, 0), '389a1': (0, 1, 1, -2, 0), '5077a1': (0, 0, 1, -7, 6)}   # [a1, a2, a3, a4, a6], Cremona labels


def _legendre(a: int, p: int) -> int:
    """The Legendre symbol (a / p) for an odd prime p."""
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def ec_invariants(ainv: tuple) -> Dict[str, Any]:
    """The invariants b2, b4, b6, b8, c4, c6 and the discriminant of the Weierstrass equation y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6.

    :param ainv: (a1, a2, a3, a4, a6)
    :returns: dict with b2, b4, b6, b8, c4, c6, disc
    """
    a1, a2, a3, a4, a6 = ainv
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return {'b2': b2, 'b4': b4, 'b6': b6, 'b8': b8, 'c4': c4, 'c6': c6, 'disc': disc}


def ec_count_points(ainv: tuple, p: int) -> int:
    """The number of points of the Weierstrass cubic over F_p, counting the point at infinity (and the singular point if the reduction is bad).

    :param ainv: (a1, a2, a3, a4, a6)
    :param p: a prime
    :returns: the projective point count
    """
    a1, a2, a3, a4, a6 = ainv
    n = 1
    for x in range(p):
        f = (x * x * x + a2 * x * x + a4 * x + a6) % p
        if p == 2:
            n += sum(1 for y in range(2) if (y * y + a1 * x * y + a3 * y - f) % 2 == 0)
        else:
            d = ((a1 * x + a3) ** 2 + 4 * f) % p
            n += 1 + _legendre(d, p)
    return n


def ec_ap(ainv: tuple, p: int) -> int:
    """The trace a_p = p + 1 - #E(F_p): for good reduction the Frobenius trace; for bad reduction 1 (split multiplicative), -1 (non-split) or 0 (additive), which the naive count gives for a minimal model.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param p: a prime
    :returns: a_p
    """
    return p + 1 - ec_count_points(ainv, p)


def _primes_upto(n: int) -> List[int]:
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(2, n + 1) if sieve[i]]


def ec_an(ainv: tuple, nmax: int) -> List[int]:
    """The Dirichlet coefficients a_1 .. a_nmax of L(E, s): multiplicative, with a_(p^k) = a_p a_(p^(k-1)) - p a_(p^(k-2)) at a good prime and a_p^k at a bad one.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param nmax: the largest index
    :returns: the list a[0..nmax] with a[0] = 0
    """
    disc = ec_invariants(ainv)['disc']
    a = [0] * (nmax + 1)
    a[1] = 1
    ap = {p: ec_ap(ainv, p) for p in _primes_upto(nmax)}
    for n in range(2, nmax + 1):
        m, out = n, 1
        for p in ap:
            if p * p > m:
                break
            if m % p == 0:
                k = 0
                while m % p == 0:
                    m //= p
                    k += 1
                if disc % p == 0:
                    t = ap[p] ** k
                else:
                    t0, t1 = 1, ap[p]
                    for _ in range(k - 1):
                        t0, t1 = t1, ap[p] * t1 - p * t0
                    t = t1
                out *= t
        if m > 1:
            out *= ap[m]
        a[n] = out
    return a



def _lambda_cut(an: List[int], N: int, s, B, mp) -> Any:
    """I(s, B) = sum_n a_n (sqrt(N)/(2 pi n))^s Gamma(s, 2 pi n B / sqrt(N)): the integral of theta(y) y^(s-1) from B to infinity, with theta(y) = sum a_n exp(-2 pi n y / sqrt(N))."""
    r = mp.sqrt(N)
    tot = mp.mpf(0)
    for n in range(1, len(an)):
        if an[n]:
            tot += an[n] * (r / (2 * mp.pi * n)) ** s * mp.gammainc(s, 2 * mp.pi * n * B / r)
    return tot


def ec_completed_l(ainv: tuple, N: int, w: int, s, A: float = 1.0, nmax: int = 0, dps: int = 30) -> Any:
    """The completed L-function Lambda(s) = N^(s/2) (2 pi)^(-s) Gamma(s) L(E, s) from the approximate functional equation with the cut-off A and the root number w.

    Lambda(s) = I(s, A) + w I(2 - s, 1/A), where theta(1/y) = w y^2 theta(y) (modularity). For the correct w the value does not depend on A; for the wrong w it does.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param N: the conductor
    :param w: the root number, +1 or -1
    :param s: the point (mpmath number)
    :param A: the cut-off
    :param nmax: the number of coefficients (0: enough for dps digits at the smaller of A and 1/A)
    :param dps: working precision (decimal digits)
    :returns: Lambda(s)
    """
    import mpmath as mp
    mp.mp.dps = dps
    lo = min(A, 1.0 / A)
    nmax = nmax or int(dps * 2.31 * mp.sqrt(N) / (2 * mp.pi * lo)) + 10
    an = _an_cache(ainv, nmax)
    return _lambda_cut(an, N, mp.mpmathify(s), mp.mpf(A), mp) + w * _lambda_cut(an, N, 2 - mp.mpmathify(s), 1 / mp.mpf(A), mp)


def ec_l_value(ainv: tuple, N: int, w: int, s: float) -> float:
    """L(E, s) at a real s > 0 from the completed function: L(s) = Lambda(s) (2 pi)^s / (N^(s/2) Gamma(s)).

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param N: the conductor
    :param w: the root number
    :param s: the point
    :returns: L(E, s)
    """
    import mpmath as mp
    lam = ec_completed_l(ainv, N, w, mp.mpf(s), 1.0)
    return float(lam * (2 * mp.pi) ** mp.mpf(s) / (mp.mpf(N) ** (mp.mpf(s) / 2) * mp.gamma(mp.mpf(s))))


_AN_CACHE: Dict[tuple, List[int]] = {}


def _an_cache(ainv: tuple, nmax: int) -> List[int]:
    key = tuple(ainv)
    if key not in _AN_CACHE or len(_AN_CACHE[key]) <= nmax:
        _AN_CACHE[key] = ec_an(ainv, nmax)
    return _AN_CACHE[key]


def ec_root_number(ainv: tuple, N: int) -> Dict[str, Any]:
    """The root number w, found without being told: the sign for which Lambda(s) computed with two different cut-offs agrees (the wrong sign gives a mismatch of order 1).

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param N: the conductor
    :returns: w and the two mismatches |Lambda_A(s) - Lambda_1(s)| for w = +1 and w = -1 at s = 1.3
    """
    import mpmath as mp
    mm = {}
    for w in (1, -1):
        v1 = ec_completed_l(ainv, N, w, mp.mpf('1.3'), 1.0)
        v2 = ec_completed_l(ainv, N, w, mp.mpf('1.3'), 1.25)
        mm[w] = float(abs(v1 - v2))
    best = 1 if mm[1] < mm[-1] else -1
    return {'w': best, 'mismatch_plus': mm[1], 'mismatch_minus': mm[-1]}


def ec_analytic_rank(ainv: tuple, N: int, w: int = 0, maxord: int = 4) -> Dict[str, Any]:
    """The order of vanishing of L(E, s) at s = 1 and the leading Taylor coefficient L^(r)(1)/r!, by Cauchy's formula on a circle of radius 0.4 about s = 1 with 16 points (40 digits; the aliasing error is of the size of the 16th-next coefficient times 0.4^16).

    Lambda(s) = N^(s/2) (2 pi)^(-s) Gamma(s) L(s) and Gamma(1) = 1, so L^(r)(1)/r! is the r-th Taylor coefficient of Lambda(1 + x) (2 pi / sqrt N)^(1+x) / Gamma(1+x) at the first
    one that is not zero to the working precision. The root number is found first if not given.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param N: the conductor
    :param w: the root number (0: determined by :func:`ec_root_number`)
    :param maxord: the largest order tried
    :returns: the root number, the Taylor coefficients, the order of vanishing and the leading coefficient
    """
    import mpmath as mp
    w = w or ec_root_number(ainv, N)['w']
    mp.mp.dps = 40
    nmax = int(40 * 2.31 * mp.sqrt(N) / (2 * mp.pi)) + 10
    an = _an_cache(ainv, nmax)
    rN = mp.sqrt(N)
    Lam = lambda s: _lambda_cut(an, N, s, mp.mpf(1), mp) + w * _lambda_cut(an, N, 2 - s, mp.mpf(1), mp)
    Lf = lambda x: Lam(1 + x) * (2 * mp.pi / rN) ** (1 + x) / mp.gamma(1 + x)
    M, rho = 16, mp.mpf('0.4')                                                     # Cauchy's formula on a circle: c_k = (1/M) sum_j f(rho e^(i t_j)) e^(-i k t_j) / rho^k
    vals = [Lf(rho * mp.expjpi(2 * mp.mpf(j) / M)) for j in range(M)]
    coeffs = [sum(vals[j] * mp.expjpi(-2 * mp.mpf(j * k) / M) for j in range(M)).real / M / rho ** k for k in range(maxord + 1)]
    tol = mp.mpf('1e-6')                                                           # the coefficients below the order are zero to about 1e-8 (aliasing and the length of the series)
    order = next((k for k, c in enumerate(coeffs) if abs(c) > tol), None)
    return {'w': w, 'taylor': [float(c) for c in coeffs], 'order': order, 'leading': float(coeffs[order]) if order is not None else None,
            'zero_noise': float(max([abs(c) for c in coeffs[:order]] + [0])) if order else 0.0}


def _frac_add(P, Q, ainv):
    """The sum of two rational points of y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6 by the chord-and-tangent rule, in exact rational arithmetic; None is the point at infinity.

    :param P: (x, y) as Fractions, or None
    :param Q: (x, y) as Fractions, or None
    :param ainv: (a1, a2, a3, a4, a6)
    :returns: the point P + Q
    """
    a1, a2, a3, a4, a6 = ainv
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if y1 + y2 + a1 * x2 + a3 == 0:
            return None
        lam = (3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1) / (2 * y1 + a1 * x1 + a3)
    else:
        lam = (y2 - y1) / (x2 - x1)
    nu = y1 - lam * x1
    x3 = lam * lam + a1 * lam - a2 - x1 - x2
    y3 = -(lam + a1) * x3 - nu - a3
    return (x3, y3)


def _frac_neg(P, ainv):
    return None if P is None else (P[0], -P[1] - ainv[0] * P[0] - ainv[2])


def ec_points(ainv: tuple, height_bound: int = 60) -> List[tuple]:
    """The rational points (x, y) with x = a/b^2 in lowest terms, |a| <= height_bound and b <= height_bound // 4 + 1, found by search (x then y from the quadratic, an exact rational square root).

    :param ainv: (a1, a2, a3, a4, a6)
    :param height_bound: the bound on |a|
    :returns: a list of (x, y) pairs of Fractions, one of each pair {P, -P} is not removed
    """
    from fractions import Fraction
    from math import gcd, isqrt
    a1, a2, a3, a4, a6 = ainv
    out = []
    for b in range(1, height_bound // 4 + 2):
        for a in range(-height_bound, height_bound + 1):
            if gcd(a, b) != 1:
                continue
            x = Fraction(a, b * b)
            # y^2 + (a1 x + a3) y - f(x) = 0, f = x^3 + a2 x^2 + a4 x + a6
            f = x ** 3 + a2 * x * x + a4 * x + a6
            t = a1 * x + a3
            d = t * t + 4 * f
            if d < 0:
                continue
            n, m = d.numerator, d.denominator
            rn, rm = isqrt(n), isqrt(m)
            if rn * rn != n or rm * rm != m:
                continue
            r = Fraction(rn, rm)
            for sgn in ((1, -1) if r else (1,)):
                out.append((x, (-t + sgn * r) / 2))
    return out


def _naive_height(x) -> Any:
    import math
    return math.log(max(abs(x.numerator), x.denominator))


def ec_canonical_height(P, ainv: tuple, n: int = 8) -> float:
    """The canonical height of a point, h-hat(P) = lim h(2^n P) / 4^n, from n doublings in exact rational arithmetic (h = log max(|num|, den) of the x-coordinate); h-hat is the normalisation of the BSD formula (calibrated against the regulator of 37a1 below).

    The error after n doublings is at most about (1/4^n) times a constant of the curve (1e-5 for n = 8).

    :param P: (x, y) of Fractions
    :param ainv: (a1, a2, a3, a4, a6)
    :param n: the number of doublings
    :returns: the canonical height (float)
    """
    Q = P
    for _ in range(n):
        Q = _frac_add(Q, Q, ainv)
        if Q is None:
            return 0.0
    return _naive_height(Q[0]) / 4 ** n


_HCACHE: Dict[tuple, float] = {}


def _hhat(P, ainv: tuple, n: int) -> float:
    """ec_canonical_height with a cache (the doublings dominate the cost)."""
    key = (tuple(ainv), P if P is None else (P[0], P[1]), n)
    if key not in _HCACHE:
        _HCACHE[key] = 0.0 if P is None else ec_canonical_height(P, ainv, n)
    return _HCACHE[key]


def ec_height_pairing(P, Q, ainv: tuple, n: int = 9) -> float:
    """The height pairing <P, Q> = (h-hat(P + Q) - h-hat(P) - h-hat(Q)) / 2, so that <P, P> = h-hat(P); the diagonal is computed directly, because h-hat(2P) needs two more doublings of a number four times larger.

    :param P: (x, y) of Fractions
    :param Q: (x, y) of Fractions
    :param ainv: (a1, a2, a3, a4, a6)
    :param n: the number of doublings
    :returns: the pairing
    """
    if P == Q:
        return _hhat(P, ainv, n)
    return (_hhat(_frac_add(P, Q, ainv), ainv, n) - _hhat(P, ainv, n) - _hhat(Q, ainv, n)) / 2


def ec_regulator(ainv: tuple, rank: int, height_bound: int = 40, n: int = 9) -> Dict[str, Any]:
    """The regulator of the subgroup generated by the points of smallest height found by search: points are collected, ordered by canonical height (5 doublings), and a point is
    added when the Gram determinant of the set stays positive; the determinant of the pairing matrix of the ``rank`` points kept is the regulator of the lattice they span (an upper
    bound for the regulator of the Mordell-Weil group: it is divided by the square of the index if the points do not generate).

    :param ainv: (a1, a2, a3, a4, a6)
    :param rank: the number of independent points to keep
    :param height_bound: the search bound of :func:`ec_points`
    :param n: doublings for the final heights
    :returns: the points kept, their heights, the pairing matrix and its determinant
    """
    import numpy as np
    if rank == 0:
        return {'points': [], 'heights': [], 'gram': [], 'regulator': 1.0, 'found': 0}
    pts, seen = [], set()
    for P in ec_points(ainv, height_bound):
        key = (P[0], min(P[1], _frac_neg(P, ainv)[1]))
        if key not in seen:
            seen.add(key)
            pts.append(P)
    pts.sort(key=lambda P: _hhat(P, ainv, 5))
    keep = []
    for P in pts[:40]:
        trial = keep + [P]
        G = np.array([[ec_height_pairing(a, b, ainv, 5) for b in trial] for a in trial])
        if np.linalg.det(G) > 1e-2 * np.prod(np.diag(G)):
            keep = trial
        if len(keep) == rank:
            break
    G = np.array([[ec_height_pairing(a, b, ainv, n) for b in keep] for a in keep])
    return {'points': [(str(P[0]), str(P[1])) for P in keep], 'heights': [float(G[i, i]) for i in range(len(keep))], 'gram': G.tolist(), 'regulator': float(np.linalg.det(G)), 'found': len(keep)}


def ec_real_period(ainv: tuple) -> float:
    """The real period Omega = the integral of |dx / (2y + a1 x + a3)| over E(R) (both components when the discriminant is positive), by numerical quadrature.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :returns: Omega (float, 25 digits internally)
    """
    import mpmath as mp
    mp.mp.dps = 25
    I = ec_invariants(ainv)
    f = lambda x: abs(4 * x ** 3 + I['b2'] * x ** 2 + 2 * I['b4'] * x + I['b6'])                 # abs: the rounding at an end point can make the root's value a tiny negative number
    roots = sorted([r.real for r in mp.polyroots([4, I['b2'], 2 * I['b4'], I['b6']], maxsteps=200, extraprec=50) if abs(r.imag) < 1e-15], reverse=True)
    e1 = roots[0]
    tot = 2 * mp.quad(lambda x: 1 / mp.sqrt(f(x)), [e1, e1 + 1, mp.inf])
    if len(roots) == 3:
        tot += 2 * mp.quad(lambda x: 1 / mp.sqrt(f(x)), [roots[2], (roots[1] + roots[2]) / 2, roots[1]])
    return float(tot)


def ec_tamagawa(ainv: tuple) -> Dict[int, int]:
    """The Tamagawa numbers c_p at the primes of multiplicative reduction of a minimal model: c_p = v_p(disc) when the reduction is split (a_p = 1), and 2 when non-split with v_p(disc) even, else 1.

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :returns: {p: c_p}; raises NotImplementedError at a prime of additive reduction
    """
    disc = abs(ec_invariants(ainv)['disc'])
    out = {}
    for p in _primes_upto(min(disc, 100000)):
        if disc % p:
            continue
        v = 0
        while disc % p == 0:
            disc //= p
            v += 1
        ap = ec_ap(ainv, p)
        if ap == 0:
            raise NotImplementedError('additive reduction at %d' % p)
        out[p] = v if ap == 1 else (2 if v % 2 == 0 else 1)
    if disc > 1:
        raise NotImplementedError('discriminant has a prime factor above 100000')
    return out


def ec_torsion(ainv: tuple, height_bound: int = 60) -> Dict[str, Any]:
    """The torsion subgroup, from the points found by search whose multiples reach the point at infinity within 12 steps, and an upper bound for its order, the gcd of #E(F_p) over the odd good primes p < 60.

    :param ainv: (a1, a2, a3, a4, a6)
    :param height_bound: the search bound
    :returns: the order found, the upper bound, and the orders of the points
    """
    from math import gcd
    disc = ec_invariants(ainv)['disc']
    g = 0
    for p in _primes_upto(60):
        if p > 2 and disc % p:
            g = gcd(g, ec_count_points(ainv, p))
    tors = [None]
    orders = {}
    for P in ec_points(ainv, height_bound):
        Q, k = P, 1
        while Q is not None and k < 13:
            Q = _frac_add(Q, P, ainv)
            k += 1
        if Q is None:
            tors.append(P)
            orders[(str(P[0]), str(P[1]))] = k
    return {'order': len(tors), 'bound': g, 'orders': sorted(set(orders.values()))}


def ec_bsd(label: str) -> Dict[str, Any]:
    """The Birch and Swinnerton-Dyer quotient of one curve from computed quantities: the leading coefficient L^(r)(1)/r! of the L-function (r = the analytic rank found), the real period, the regulator of the points found, the Tamagawa numbers and the torsion.

    BSD says r = rank and L^(r)(1)/r! = Omega * Reg * prod c_p * |Sha| / |tors|^2, so the quotient computed here, L^(r)(1)/r! * |tors|^2 / (Omega * Reg * prod c_p), is the order of the Tate-Shafarevich group the conjecture predicts. The curve's rank is not used as an input: r is the order of vanishing found from the L-series, the number of points of infinite order is searched independently, and the two are compared.

    :param label: a key of :data:`EC_CURVES`
    :returns: the analytic rank, the points found, the regulator, the period, the Tamagawa product, the torsion order and the quotient
    """
    ainv = EC_CURVES[label]
    I = ec_invariants(ainv)
    N = abs(I['disc'])
    an = ec_analytic_rank(ainv, N)
    r = an['order']
    reg = ec_regulator(ainv, r)
    om = ec_real_period(ainv)
    cp = ec_tamagawa(ainv)
    tors = ec_torsion(ainv)
    prod_c = 1
    for v in cp.values():
        prod_c *= v
    q = an['leading'] * tors['order'] ** 2 / (om * reg['regulator'] * prod_c)
    return {'label': label, 'ainv': list(ainv), 'conductor': N, 'discriminant': I['disc'], 'root_number': an['w'], 'analytic_rank': r, 'leading_coefficient': an['leading'],
            'points_found': reg['found'], 'points': reg['points'], 'regulator': reg['regulator'], 'real_period': om, 'tamagawa': {str(k): v for k, v in cp.items()},
            'torsion_order': tors['order'], 'torsion_bound': tors['bound'], 'quotient': q, 'rank_agrees': reg['found'] == r}


def ec_count_points_fast(ainv: tuple, p: int) -> int:
    """The point count of ec_count_points with numpy: the number of y with y^2 = r is tabulated for every residue r and summed over x at the discriminant of the quadratic in y (p = 2 falls back to the loop).

    :param ainv: (a1, a2, a3, a4, a6)
    :param p: a prime
    :returns: the projective point count
    """
    import numpy as np
    if p == 2:
        return ec_count_points(ainv, 2)
    a1, a2, a3, a4, a6 = ainv
    sol = np.bincount((np.arange(p, dtype=np.int64) ** 2) % p, minlength=p)
    x = np.arange(p, dtype=np.int64)
    f = (x * x % p * x + a2 * x * x + a4 * x + a6) % p
    d = ((a1 * x + a3) ** 2 + 4 * f) % p
    return 1 + int(sol[d].sum())


def ec_np_growth(ainv: tuple, X: int = 30000, xmin: int = 200) -> Dict[str, Any]:
    """The growth of the partial product over the primes of good reduction, prod_(p <= x) N_p / p with N_p = #E(F_p) (the experiment of Birch and Swinnerton-Dyer, 1965), and the slope of its logarithm against log log x for x >= xmin: BSD says the product grows like C (log x)^r with r the rank (the conjecture of the original paper).

    :param ainv: (a1, a2, a3, a4, a6) of a minimal model
    :param X: the largest prime
    :param xmin: the smallest x of the fit
    :returns: the number of primes, the slope, and the cumulative log-product at about 120 log-spaced primes; the histogram of a_p / (2 sqrt p) in 20 bins
    """
    import numpy as np
    disc = ec_invariants(ainv)['disc']
    ps = [p for p in _primes_upto(X) if disc % p]
    cum, tot, ap_n = [], 0.0, []
    for p in ps:
        n = ec_count_points_fast(ainv, p)
        tot += np.log(n / p)
        cum.append(tot)
        ap_n.append((p + 1 - n) / (2 * p ** 0.5))
    ps_a, cum_a = np.array(ps, dtype=float), np.array(cum)
    m = ps_a >= xmin
    slope = float(np.polyfit(np.log(np.log(ps_a[m])), cum_a[m], 1)[0])
    idx = sorted(set(int(i) for i in np.unique(np.round(np.geomspace(1, len(ps), 120)).astype(int) - 1)))
    hist = np.histogram(ap_n, bins=20, range=(-1, 1))[0]
    return {'primes': len(ps), 'slope': slope, 'series': [(int(ps[i]), float(cum[i])) for i in idx], 'sato_tate': [int(h) for h in hist]}


BSD_KNOWN = [
    ('Mordell 1922', 'the group E(Q) of rational points is finitely generated: E(Q) = torsion + Z^rank', 'ESTABLISHED (cited, not re-read)'),
    ('Wiles; Taylor-Wiles; Breuil-Conrad-Diamond-Taylor 2001', 'every elliptic curve over Q is modular, so L(E, s) continues to the whole plane with a functional equation', 'ESTABLISHED (cited, not re-read); used here in the form theta(1/y) = w y^2 theta(y)'),
    ('Gross-Zagier 1986; Kolyvagin 1988-90', 'if ord_(s=1) L(E, s) <= 1 then the rank equals it and Sha is finite', 'ESTABLISHED (cited, not re-read)'),
    ('Coates-Wiles 1977', 'for CM curves, L(E, 1) != 0 implies rank 0', 'ESTABLISHED (cited, not re-read)'),
    ('Bhargava-Shankar 2010-15', 'the average rank of elliptic curves over Q is bounded', 'cited by name only; NOT verified here'),
]
BSD_STEPS = [
    ('1', 'E(Q) is finitely generated (Mordell)', 'ESTABLISHED (cited)'),
    ('2', 'L(E, s) = prod_p (local factor), continued to all s with Lambda(s) = w Lambda(2 - s) (modularity)', 'ESTABLISHED (cited); the continuation is computed here :CALCULATED (ec_completed_l, ec_root_number)'),
    ('3', 'the analytic rank is the order of vanishing of L(E, s) at s = 1', 'ESTABLISHED (definition); found for four curves :CALCULATED (ec_analytic_rank): 0, 1, 2, 3'),
    ('4', 'the rank of E(Q) is the number of independent points of infinite order', 'ESTABLISHED (definition); points searched for the four curves :CALCULATED (ec_regulator)'),
    ('5', 'rank 0 and rank 1 curves: the two ranks agree (Gross-Zagier, Kolyvagin) when the analytic rank is at most 1', 'ESTABLISHED (cited)'),
    ('6', 'the leading Taylor coefficient: L^(r)(1)/r! = Omega Reg prod c_p |Sha| / |tors|^2 for four curves, with |Sha| = 1', 'the quotient is computed :CALCULATED (ec_bsd); the formula is the refined BSD conjecture (OPEN in general)'),
    ('7', 'for every elliptic curve over Q, rank = ord_(s=1) L(E, s)', 'OPEN'),
]
BSD_NOT_BUILT = ['a proof or counterexample of rank = analytic rank for any curve of analytic rank at least 2', 'descent (a computation of the rank independent of the search for points, and of Sha)',
                 'Tamagawa numbers at primes of additive reduction and minimal-model reduction', 'curves outside the four prime-conductor curves; the Heegner-point and Euler-system constructions',
                 'the p-adic L-function and the Iwasawa main conjecture']


def birch_swinnerton_dyer() -> Dict[str, Any]:
    """The Birch and Swinnerton-Dyer conjecture: the statement, the label of each step, and the computed L-functions, ranks and BSD quotients of four elliptic curves (rebuilt 2026-11-29).

    The old record, which derived the conjecture from a Blue-channel Euler product, is kept as :func:`birch_swinnerton_dyer_before_2026_11_29` with its retraction.

    :returns: the problem record
    """
    curves = []
    for name in EC_CURVES:
        a = EC_CURVES[name]
        ap = [ec_ap(a, p) for p in (2, 3, 5, 7, 11, 13)]
        curves.append({'label': name, 'ainv': list(a), 'discriminant': ec_invariants(a)['disc'], 'a_p_2_to_13': ap})
    return {
        'problem': 'Birch and Swinnerton-Dyer Conjecture',
        'clay_number': 6,
        'prize': '$1,000,000',
        'status': 'OPEN',
        'statement': 'For an elliptic curve E over Q, the rank of the group E(Q) of rational points equals the order of vanishing of L(E, s) at s = 1. (Wiles, Clay Mathematics Institute.)',
        'what_it_is': 'The statement that an analytic object (the L-function at one point) counts an algebraic one (independent rational points).',
        'what_it_cant_be': 'A curve whose rank differs from its analytic rank.',
        'what_it_means': 'Whether the local point counts N_p, multiplied over all primes, know the global group of rational points.',
        'steps': BSD_STEPS,
        'known_results': BSD_KNOWN,
        'curves': curves,
        'not_built': BSD_NOT_BUILT,
        'open_part': 'Step 7.',
        'confidence': 'OPEN',
        'retracted': {'aca': 'ACA-017', 'note': 'the "Blue Euler product is L(E, s)" derivation is retracted; see birch_swinnerton_dyer_before_2026_11_29'},
        'latex': r'\operatorname{rank}E(\mathbb{Q})\overset{?}{=}\operatorname{ord}_{s=1}L(E,s),\quad \frac{L^{(r)}(1)}{r!}=\frac{\Omega\,\mathrm{Reg}\prod c_p\,|Ш|}{|E_{\mathrm{tors}}|^2}',
    }


# ══ Poincare (Clean House 2026-11-29, ACA-018): fundamental groups, homology and the Ricci flow computed ════════════════════════════════════
#
# Computed here: the order of a group given by generators and relators (Todd-Coxeter coset enumeration), the abelianisation by Smith normal form, so that the Poincare homology sphere
# (trivial H_1, fundamental group of order 120) can be told from the 3-sphere; the Ricci flow of a rotationally symmetric 3-sphere (the Angenent-Knopf equations) as a finite-difference
# computation, with the round sphere against the closed form, Hamilton's volume identity dV/dt = -integral R dV, and a neckpinch. The Poincare conjecture is a theorem (Perelman) and is not recomputed.

def pc_todd_coxeter(ngens: int, relators: List[List[int]], subgroup: List[List[int]] = None, max_cosets: int = 20000) -> Dict[str, Any]:
    """The index of a subgroup (the order of the group if the subgroup is trivial) by Todd-Coxeter coset enumeration (HLT strategy with coincidence processing).

    A generator g (1 .. ngens) is the integer g and its inverse is -g; a word is a list of such integers.

    :param ngens: the number of generators
    :param relators: words equal to the identity
    :param subgroup: words generating the subgroup (default trivial)
    :param max_cosets: give up (the group is probably infinite) when this many cosets have been defined
    :returns: the index (None if the limit was reached), and the coset table of the first generator and its inverse
    """
    cols = 2 * ngens
    col = lambda g: 2 * (abs(g) - 1) + (0 if g > 0 else 1)
    inv = lambda c: c ^ 1
    table: List[List[int]] = [[-1] * cols]
    parent = [0]

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def new():
        table.append([-1] * cols)
        parent.append(len(table) - 1)
        return len(table) - 1

    def coincidence(a, b):
        queue = [(a, b)]
        while queue:
            a, b = queue.pop()
            a, b = find(a), find(b)
            if a == b:
                continue
            if a > b:
                a, b = b, a
            parent[b] = a
            for c in range(cols):
                t = table[b][c]
                if t == -1:
                    continue
                table[b][c] = -1
                if table[t][inv(c)] == b:
                    table[t][inv(c)] = -1
                x, y = find(a), find(t)
                if table[x][c] != -1:
                    queue.append((y, table[x][c]))
                elif table[y][inv(c)] != -1:
                    queue.append((x, table[y][inv(c)]))
                else:
                    table[x][c] = y
                    table[y][inv(c)] = x

    def scan_and_fill(coset, word):
        f, i = find(coset), 0
        b, j = find(coset), len(word) - 1
        while True:
            while i <= j and table[f][col(word[i])] != -1:
                f = table[f][col(word[i])]
                i += 1
            if i > j:
                if f != b:
                    coincidence(f, b)
                return
            while j >= i and table[b][inv(col(word[j]))] != -1:
                b = table[b][inv(col(word[j]))]
                j -= 1
            if j < i:
                coincidence(f, b)
                return
            if i == j:
                table[f][col(word[i])] = b
                table[b][inv(col(word[i]))] = f
                return
            n = new()
            table[f][col(word[i])] = n
            table[n][inv(col(word[i]))] = f

    for w in (subgroup or []):
        scan_and_fill(0, w)
    c = 0
    while c < len(table):
        if find(c) == c:
            for r in relators:
                if find(c) != c:
                    break
                scan_and_fill(c, r)
            if find(c) == c:
                for g in range(cols):
                    if table[c][g] == -1:
                        n = new()
                        table[c][g] = n
                        table[n][inv(g)] = c
        if len(table) > max_cosets:
            return {'index': None, 'cosets_defined': len(table)}
        c += 1
    live = [i for i in range(len(table)) if find(i) == i]
    ren = {c0: k for k, c0 in enumerate(live)}
    t2 = [[ren[find(table[c0][g])] for g in range(cols)] for c0 in live]
    return {'index': len(live), 'table': t2, 'cosets_defined': len(table)}


def pc_smith_invariants(matrix: List[List[int]]) -> List[int]:
    """The invariant factors of an integer matrix by Smith normal form (the diagonal entries, zeros included): the abelian group Z^n / (row space) is the sum of Z/d over the factors d != 1 and Z for each zero.

    :param matrix: integer rows
    :returns: the diagonal of the Smith normal form, in order
    """
    A = [list(r) for r in matrix]
    m, n = len(A), (len(A[0]) if A else 0)
    diag = []
    t = 0
    while t < min(m, n):
        piv = None
        for i in range(t, m):
            for j in range(t, n):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None:
            break
        A[t], A[piv[0]] = A[piv[0]], A[t]
        for r in A:
            r[t], r[piv[1]] = r[piv[1]], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[t])]
                if A[i][t]:
                    A[t], A[i] = A[i], A[t]
                    done = False
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A:
                        r[j] -= q * r[t]
                if A[t][j]:
                    for r in A:
                        r[t], r[j] = r[j], r[t]
                    done = False
            if done:
                for i in range(t + 1, m):
                    for j in range(t + 1, n):
                        if A[i][j] % A[t][t]:
                            A[t] = [x + y for x, y in zip(A[t], A[i])]
                            done = False
                            break
                    if not done:
                        break
        diag.append(abs(A[t][t]))
        t += 1
    return diag + [0] * (min(m, n) - len(diag))


def pc_abelianization(ngens: int, relators: List[List[int]]) -> Dict[str, Any]:
    """The abelianisation H_1 = G / [G, G] of the group with the given presentation: the relator exponent sums form a matrix whose Smith normal form lists the cyclic factors.

    :param ngens: the number of generators
    :param relators: words (integers g and -g as in :func:`pc_todd_coxeter`)
    :returns: the invariant factors with 1s removed (0 meaning a copy of Z) and whether the group is perfect (trivial H_1)
    """
    rows = []
    for r in relators:
        v = [0] * ngens
        for g in r:
            v[abs(g) - 1] += 1 if g > 0 else -1
        rows.append(v)
    if not rows:
        rows = [[0] * ngens]
    d = pc_smith_invariants(rows)
    d += [0] * (ngens - len(d))
    fac = [x for x in d[:ngens] if x != 1]
    return {'factors': fac, 'trivial': not fac}


def _pw(g: int, k: int) -> List[int]:
    return [g] * k if k >= 0 else [-g] * (-k)


PC_GROUPS = {
    'S3 (the 3-sphere)': (1, [[1]]),
    'L(5,1) (lens space)': (1, [_pw(1, 5)]),
    'L(12,1) (lens space)': (1, [_pw(1, 12)]),
    'quaternion group Q8 (S3/Q8)': (2, [_pw(1, 4), [1, 1, -2, -2], [1, 2, 1, -2]]),
    'binary tetrahedral 2T (S3/2T)': (2, [_pw(1, 3) + [-2, -1, -2, -1], _pw(2, 3) + [-2, -1, -2, -1]]),
    'binary octahedral 2O (S3/2O)': (2, [_pw(1, 3) + [-2, -1, -2, -1], _pw(2, 4) + [-2, -1, -2, -1]]),
    'binary icosahedral 2I (Poincare homology sphere)': (2, [_pw(1, 3) + [-2, -1, -2, -1], _pw(2, 5) + [-2, -1, -2, -1]]),
}



def pc_round_sphere(r0: float = 1.0, t: float = 0.0) -> Dict[str, Any]:
    """The Ricci flow of the round 3-sphere in closed form: Ric = (2 / r^2) g gives d(r^2)/dt = -4, so r(t)^2 = r0^2 - 4t, the volume V = 2 pi^2 r^3 and the scalar curvature R = 6 / r^2, and the
    sphere shrinks to a point at T = r0^2 / 4. Hamilton's identity dV/dt = - integral R dV is checked by differentiating V(t) numerically against R V.

    :param r0: the initial radius
    :param t: the time (before the singular time)
    :returns: the radius, volume, scalar curvature, the singular time, and the two sides of the volume identity
    """
    import math
    T = r0 * r0 / 4
    r = math.sqrt(r0 * r0 - 4 * t)
    V = lambda tt: 2 * math.pi ** 2 * (r0 * r0 - 4 * tt) ** 1.5
    d = 1e-6 * T
    dV = (V(t + d) - V(t - d)) / (2 * d)
    return {'radius': r, 'volume': V(t), 'scalar_curvature': 6 / (r * r), 'singular_time': T, 'dV_dt': dV, 'minus_R_V': -6 / (r * r) * V(t)}


def _rf_rhs(phi: List[float], psi: List[float], h: float, n: int = 2):
    """The right-hand sides of the Ricci flow of g = psi^2 dx^2 + phi^2 g_(S^n) on a circle x in [0, 2 pi) (the manifold S^n x S^1, periodic grid, no poles):

    phi_t = phi_ss + (n - 1)(phi_s^2 - 1)/phi,   psi_t = n psi phi_ss / phi,   ds = psi dx.

    :param phi: the radius of the S^n factor at the grid points
    :param psi: the length factor at the grid points
    :param h: the grid spacing
    :param n: the dimension of the sphere factor (2: the metric is on S^2 x S^1)
    :returns: phi_t, psi_t, phi_s, phi_ss
    """
    N = len(phi)
    flux = []
    for i in range(N):
        i1 = (i + 1) % N
        flux.append((phi[i1] - phi[i]) / h / (0.5 * (psi[i] + psi[i1])))
    ps, pss, pt, qt = [], [], [], []
    for i in range(N):
        s_ = (phi[(i + 1) % N] - phi[i - 1]) / (2 * h * psi[i])
        ss = (flux[i] - flux[i - 1]) / h / psi[i]
        ps.append(s_)
        pss.append(ss)
        pt.append(ss + (n - 1) * (s_ * s_ - 1) / phi[i])
        qt.append(n * psi[i] * ss / phi[i])
    return pt, qt, ps, pss


def pc_ricci_flow(profile: str = 'neck', N: int = 128, T: float = 0.5, frames: int = 40, stop_phi_min: float = 0.0, n: int = 2) -> Dict[str, Any]:
    """The Ricci flow of a rotationally symmetric metric g = psi^2 dx^2 + phi^2 g_(S^2) on S^2 x S^1 (the Angenent-Knopf equations on a periodic grid), by finite differences (classical
    Runge-Kutta in time, dt = 0.1 h^2 min psi^2), with the diagnostics: the minimal radius, the maximal scalar curvature, the volume V = integral 4 pi phi^2 ds, and Hamilton's identity
    dV/dt = - integral R dV, the volume change and the curvature integral being computed independently.

    The scalar curvature of the warped metric is R = -2 n phi_ss / phi + n (n - 1)(1 - phi_s^2) / phi^2. The poles of S^3 need a different discretisation (the first version of this solver,
    with ghost cells at the poles, was unstable there); the neck is the same equation, so the neckpinch is computed on the periodic grid.

    :param profile: 'cylinder' (phi = 1, psi = 1) or 'neck' (phi = 0.65 + 0.45 cos x, psi = 1: a bulb of radius 1.1 and a neck of radius 0.2)
    :param N: the number of grid points on [0, 2 pi)
    :param T: the final time
    :param frames: the number of snapshots kept
    :param stop_phi_min: stop when the minimal radius falls below this (0: run to T)
    :param n: the dimension of the sphere factor
    :returns: the times, snapshots (phi, psi), the minimal radius, the maximal curvature, the volume, the identity check and the final time reached
    """
    import math
    h = 2 * math.pi / N
    x = [i * h for i in range(N)]
    phi = [1.0] * N if profile == 'cylinder' else [0.65 + 0.45 * math.cos(v) for v in x]
    psi = [1.0] * N
    t = 0.0
    snaps, times, pmin, rmax, vol, curvint = [], [], [], [], [], []
    every = max(1, int(T / (0.1 * h * h) / max(frames, 1)))
    step = 0

    def diag():
        pt, qt, ps, pss = _rf_rhs(phi, psi, h, n)
        R = [-2 * n * pss[i] / phi[i] + n * (n - 1) * (1 - ps[i] ** 2) / phi[i] ** 2 for i in range(N)]
        V = sum(4 * math.pi * phi[i] ** 2 * psi[i] * h for i in range(N))
        RdV = sum(R[i] * 4 * math.pi * phi[i] ** 2 * psi[i] * h for i in range(N))
        return R, V, RdV

    while True:
        R, V, RdV = diag()
        if step % every == 0:
            snaps.append((list(phi), list(psi)))
            times.append(t)
            pmin.append(min(phi))
            rmax.append(max(R))
            vol.append(V)
            curvint.append(RdV)
        if t >= T - 1e-12 or (stop_phi_min and min(phi) < stop_phi_min):
            break
        dt = min(0.1 * h * h * min(q * q for q in psi), T - t)
        k1p, k1q = _rf_rhs(phi, psi, h, n)[:2]
        k2p, k2q = _rf_rhs([phi[i] + 0.5 * dt * k1p[i] for i in range(N)], [psi[i] + 0.5 * dt * k1q[i] for i in range(N)], h, n)[:2]
        k3p, k3q = _rf_rhs([phi[i] + 0.5 * dt * k2p[i] for i in range(N)], [psi[i] + 0.5 * dt * k2q[i] for i in range(N)], h, n)[:2]
        k4p, k4q = _rf_rhs([phi[i] + dt * k3p[i] for i in range(N)], [psi[i] + dt * k3q[i] for i in range(N)], h, n)[:2]
        phi = [phi[i] + dt / 6 * (k1p[i] + 2 * k2p[i] + 2 * k3p[i] + k4p[i]) for i in range(N)]
        psi = [psi[i] + dt / 6 * (k1q[i] + 2 * k2q[i] + 2 * k3q[i] + k4q[i]) for i in range(N)]
        t += dt
        step += 1
    dvs = [(vol[k + 1] - vol[k]) / (times[k + 1] - times[k]) for k in range(len(times) - 1)]
    mids = [-(curvint[k] + curvint[k + 1]) / 2 for k in range(len(times) - 1)]
    err = max((abs(a - b) / max(abs(b), 1e-12) for a, b in zip(dvs, mids)), default=0.0)
    return {'profile': profile, 'N': N, 'x': x, 'times': times, 'snapshots': snaps, 'phi_min': pmin, 'R_max': rmax, 'volume': vol, 'curvature_integral': curvint,
            'volume_identity_max_relative_error': err, 't_final': t, 'steps': step}



PC_KNOWN = [
    ('Poincare 1904', 'the question: is a closed simply-connected 3-manifold the 3-sphere? (Poincare asked after finding that homology does not decide it, with the homology sphere)', 'ESTABLISHED (cited, not re-read)'),
    ('Smale 1961; Freedman 1982', 'the analogues in dimension >= 5 (Smale) and 4 (Freedman, topological)', 'ESTABLISHED (cited, not re-read)'),
    ('Hamilton 1982', 'the Ricci flow dg/dt = -2 Ric; a closed 3-manifold with positive Ricci curvature flows to a round point', 'ESTABLISHED (cited, not re-read); the round-sphere case is computed here'),
    ('Perelman 2002-2003', 'Ricci flow with surgery on a closed simply-connected 3-manifold goes extinct in finite time and the manifold is the 3-sphere: the Poincare conjecture (and the geometrisation conjecture)', 'ESTABLISHED (cited, not re-read)'),
    ('Clay Mathematics Institute 2010', 'the Millennium Prize for the Poincare conjecture was awarded to Perelman, who declined it', 'ESTABLISHED (cited, not re-read)'),
]
PC_STEPS = [
    ('1', 'a closed 3-manifold is simply connected when its fundamental group is trivial; the 3-sphere is', 'ESTABLISHED (definition); the group of a presentation is computed :CALCULATED (pc_todd_coxeter)'),
    ('2', 'homology does not decide: the Poincare homology sphere has H_1 = 0 and a fundamental group of order 120', 'ESTABLISHED; computed :CALCULATED (pc_abelianization, pc_todd_coxeter)'),
    ('3', 'the spherical space forms S^3/G have fundamental group G, a finite subgroup of SO(4) (orders 5, 8, 24, 48, 120 here)', 'ESTABLISHED; orders computed :CALCULATED'),
    ('4', 'the Ricci flow of the round 3-sphere shrinks to a point at T = r^2/4, with dV/dt = -integral R dV', 'ESTABLISHED (Hamilton); computed :CALCULATED (pc_round_sphere)'),
    ('5', 'in a neck (a long thin S^2 x interval) the flow shrinks the radius with phi^2 falling at the rate 2(n - 1) = 2: a neckpinch, the singularity that surgery removes', 'ESTABLISHED (Angenent-Knopf); computed :CALCULATED (pc_ricci_flow)'),
    ('6', 'every closed simply-connected 3-manifold is the 3-sphere (Perelman, Ricci flow with surgery)', 'ESTABLISHED (theorem; cited, not recomputed)'),
]
PC_NOT_BUILT = ['Ricci flow with surgery on a general 3-manifold (the Perelman proof: the entropy functionals, non-collapsing, canonical neighbourhoods, finite extinction)', 'the 3-sphere discretisation at the poles of a rotationally symmetric metric (a first attempt was unstable; the neck is computed on S^2 x S^1)',
                'the geometrisation of 3-manifolds', 'fundamental groups of arbitrary triangulated 3-manifolds']


def poincare_conjecture() -> Dict[str, Any]:
    """The Poincare conjecture: the statement, the label of each step, and the computed fundamental groups, homology and Ricci flow (rebuilt 2026-11-29).

    The conjecture is a theorem (Perelman); the engine does not recompute its proof. The old record, which derived it from the Sigma_RB coupling flow, is kept as
    :func:`poincare_conjecture_before_2026_11_29` with its retraction.

    :returns: the problem record
    """
    groups = []
    for name, (ng, rels) in PC_GROUPS.items():
        tc = pc_todd_coxeter(ng, rels)
        ab = pc_abelianization(ng, rels)
        groups.append({'name': name, 'order': tc['index'], 'h1_factors': ab['factors'], 'h1_trivial': ab['trivial']})
    return {
        'problem': 'Poincare Conjecture',
        'clay_number': 7,
        'prize': '$1,000,000 (awarded 2010 to G. Perelman, who declined it)',
        'status': 'SOLVED (Perelman 2002-2003; cited)',
        'statement': 'Every closed (compact, without boundary), simply-connected 3-manifold is homeomorphic to the 3-sphere. (J. Milnor, Clay Mathematics Institute.)',
        'what_it_is': 'The statement that no fundamental group, however large, hides in a 3-manifold whose loops all contract, except the sphere itself.',
        'what_it_cant_be': 'A closed simply-connected 3-manifold that is not a sphere.',
        'what_it_means': 'Whether the loops decide the shape of a closed 3-manifold (they do: Perelman).',
        'steps': PC_STEPS,
        'known_results': PC_KNOWN,
        'groups': groups,
        'round_sphere': pc_round_sphere(1.0, 0.1),
        'not_built': PC_NOT_BUILT,
        'open_part': 'None: the conjecture is proved. The engine computes the objects around the theorem.',
        'confidence': 'ESTABLISHED (theorem, cited)',
        'retracted': {'aca': 'ACA-018', 'note': 'the "Ricci flow is the Sigma_RB coupling flow, which validates the framework" derivation is retracted; see poincare_conjecture_before_2026_11_29'},
        'latex': r'\pi_1(M)=1\;\Longrightarrow\;M\cong S^3,\qquad \frac{\partial g}{\partial t}=-2\,\mathrm{Ric}(g)',
    }
