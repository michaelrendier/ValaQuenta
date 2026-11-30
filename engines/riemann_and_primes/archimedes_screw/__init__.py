"""
ValaQuenta.engines.riemann_and_primes.archimedes_screw
======================================================
The Archimedes Screw -- Prime Coordinate Engine

0_RB is the water. The screw is the logarithm: the machine that turns
rotation into lift, one pitch of ln p per prime.

Version: 0.3
"""

from .tools import ArchimedesScrewModule
from .maths import (
    lambert_w, screw_pitch, u_axis, digits_of,
    li, prime_count_log10, nth_prime_estimate,
    zero_count_smooth, zero_height_lambert, zero_height, zeros_upto,
    mean_gap, total_spaces, gap_at_zero_scale,
    von_mangoldt, chebyshev_psi_exact, chebyshev_psi_explicit,
    leaf_drops, tone, tone_sum, interference_profile,
    clean_path_L, zero_sum, l_io_decomposition,
    lpf, gpf, fall_height, discovery_height, smoothness_u,
    dickman_rho, gpf_table, psi_smooth, harvest, harvest_curve,
    semiprime_harvest, fall_split, domain_ladder,
    mobius, mertens, mertens_envelope, sieve_extinction,
    amplitude_envelope, envelope_ratio,
    kronecker, fundamental_discriminant, splitting_type,
    splitting_vector, ramified_primes,
    screw_coordinates, shake_order,
    A_PI, ZEROS_KNOWN,
)
