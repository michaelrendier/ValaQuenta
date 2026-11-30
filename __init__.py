"""
ValaQuenta

The mathematical derivation engine for Ptolemy.
Built on H = xp (Berry-Keating, 1999).

A multidimensional context IS the word.
The prime preexists every alphabet invented to point at it.

Five operations::

    Read       — surface form → candidate prime
    Listen     — acoustic signal → formant prime
    Ponder     — H = xp evolution → conserved prime
    Calculate  — ValaQuenta operations → projections
    Understand — Capacitor extraction → DC prime

No inference. No training data. No GPU. No eddy currents.
Runs on a laptop.

Usage::

    from ValaQuenta import Understand

    engine = Understand(tau=1.0)
    word   = engine.process("tree")
    print(word)
    # SemanticWord('tree' → prime=..., faces=4, dc=...)
"""

from .working.engines_pending.semantic_word import SemanticWord
from .working.engines_pending.semantic_domain import SemanticDomain
from .working.engines_pending.hamiltonian import HamiltonianXP, FermatEllipticHamiltonian, RedBlueHamiltonian, RIEMANN_ZEROS
from .working.engines_pending.noether import NoetherCurrents
from .working.engines_pending.capacitor import Capacitor
from .working.engines_pending.understand import Understand
from .working.engines_pending.lexicon import Lexicon
from .working.engines_pending.corpus import CorpusProcessor

__all__ = [
    'SemanticWord',
    'SemanticDomain',
    'HamiltonianXP',
    'FermatEllipticHamiltonian',
    'RedBlueHamiltonian',
    'RIEMANN_ZEROS',
    'NoetherCurrents',
    'Capacitor',
    'Understand',
    'Lexicon',
    'CorpusProcessor',
]

__version__ = '0.159'
__author__  = 'Cody Michael Allison'

# Compatibility (2026-11-30 restructure): the old names ValaQuenta.<loose file> and ValaQuenta.modules.<engine> keep working for one release.
from . import _aliases
_aliases.install({
    "ValaQuenta.bao_mass_gap": "ValaQuenta.working.engines_pending.bao_mass_gap",
    "ValaQuenta.capacitor": "ValaQuenta.working.engines_pending.capacitor",
    "ValaQuenta.corpus": "ValaQuenta.working.engines_pending.corpus",
    "ValaQuenta.fixed_point": "ValaQuenta.working.engines_pending.fixed_point",
    "ValaQuenta.galactic_cavity": "ValaQuenta.working.engines_pending.galactic_cavity",
    "ValaQuenta.hamiltonian": "ValaQuenta.working.engines_pending.hamiltonian",
    "ValaQuenta.lexicon": "ValaQuenta.working.engines_pending.lexicon",
    "ValaQuenta.noether": "ValaQuenta.working.engines_pending.noether",
    "ValaQuenta.prime_gate": "ValaQuenta.working.engines_pending.prime_gate",
    "ValaQuenta.semantic_domain": "ValaQuenta.working.engines_pending.semantic_domain",
    "ValaQuenta.semantic_word": "ValaQuenta.working.engines_pending.semantic_word",
    "ValaQuenta.telperion": "ValaQuenta.working.engines_pending.telperion",
    "ValaQuenta.understand": "ValaQuenta.working.engines_pending.understand",
    "ValaQuenta.zero_lattice": "ValaQuenta.working.engines_pending.zero_lattice",
})
