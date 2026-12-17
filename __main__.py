"""
ValaQuenta.__main__
===================
Single callable entry point.

How it's called determines which GUI it uses:

    python3 -m ValaQuenta              # auto-detect
    python3 -m ValaQuenta --qt         # Qt viewer + VisPy + QTermWidget
    python3 -m ValaQuenta --curses     # curses console (Ptolemy /derivation)
    python3 -m ValaQuenta --headless   # no GUI, JSON output
    python3 -m ValaQuenta --info       # print registry, exit

Ptolemy shortcut (/derivation):
    The curses mode is the self-contained console GUI that lives at
    the /derivation shortcut in Ptolemy. No Qt dependency required.

Version: 0.111
"""

import sys
import argparse

# ── Register all available modules ───────────────────────────────────────────

from .engine.registry import get_registry, register
from .engines.operators.inversion import InversionModule
from .engines.physics.lagrangian import LagrangianModule
from .engines.physics.noether import NoetherModule
from .engines.physics.noether_information import NoetherInformationModule
from .engines.riemann_and_primes.berry_keating import BerryKeatingModule
from .engines.statistics_and_signal.sonification import SonificationModule
from .engines.language_and_semantics.hyperwebster import HyperWebsterModule
from .engines.physics.jwst import JWSTModule
from .engines.number_theory_and_crypto.turing_diagonal import TuringDiagonalModule
from .engines.operators.singularity_null import SingularityNullModule
from .engines.operators.sigma_expansion import SigmaExpansionModule
from .engines.foundations.t32_nilpotency import T32NilpotencyModule
from .engines.sedenion_algebra.hypergon_constructibility import HypergonConstructibilityModule
from .engines.physics.l_io_photon_path import LIOPhotonPathModule
from .engines.riemann_and_primes.archimedes_screw import ArchimedesScrewModule
from .engines.sedenion_algebra.box_kite import BoxKiteModule
from .engines.sedenion_algebra.demarrais_boxkite import DeMarraisBoxKiteModule
from .engines.operators.inductive_onset_residual import InductiveOnsetResidualModule
from .engines.sedenion_algebra.angular_rank import AngularRankModule
from .engines.foundations.scale import ScaleModule
from .engines.foundations.units import UnitsModule
from .engines.foundations.add_scale_sign import AddScaleSignModule
from .engines.physics.desitter_cavitation import DeSitterCavitationModule
from .engines.sedenion_algebra.emerger import EmergerModule
from .engines.foundations.constants import ConstantsModule
from .engines.riemann_and_primes.derivation_chain import DerivationChainModule
from .engines.operators.h_rb_hat import SigmaRBModule
from .engines.riemann_and_primes.clay_millennium import ClayMillenniumModule
from .engines.physics.tier6_physics import Tier6PhysicsModule
from .engines.physics.tier7_cosmos import Tier7CosmosModule
from .engines.sedenion_algebra.tier8_sedenion import Tier8SedenionModule
from .engines.chemistry.tier9_chem import Tier9ChemModule
from .engines.language_and_semantics.translator_discocat import DisCoCatTranslatorModule
from .engines.language_and_semantics.translator_vsa import VSATranslatorModule
from .engines.number_theory_and_crypto.udeo_crypto import UDEOCryptoModule
from .engines.foundations.bracketing_firing_order import BracketingFiringOrderModule
from .engines.operators.oblique_gear import ObliqueGearModule
from .engines.number_theory_and_crypto.nightmare_group import NightmareGroupModule
from .engines.riemann_and_primes.two_trees import TwoTreesModule
from .engines.operators.phase_operator import PhaseOperatorModule
from .engines.foundations.uns import UnsModule
from .engines.operators.prime_gauge_field import PrimeGaugeFieldModule
from .engines.riemann_and_primes.spectral_primes import SpectralPrimesModule
from .engines.language_and_semantics.basile import BasileModule
from .engines.number_theory_and_crypto.addition_matrix import AdditionMatrixModule
from .engines.physics.ptycho_weak_lensing import PtychoWeakLensingModule
from .engines.foundations.pi_derivations import PiDerivationsModule
from .engines.foundations.circle_atlas import CircleAtlasModule
from .engines.physics.witches_hat import WitchesHatModule
from .engines.physics.lagrangian_sm import LagrangianSMModule
from .engines.physics.relativity import RelativityModule
from .engines.statistics_and_signal.bell_curve import BellCurveModule
from .engines.riemann_and_primes.aizawa_attractor import AizawaAttractorModule
from .engines.riemann_and_primes.zeta_uns_path import ZetaUNSPathModule

def _register_all():
    registry = get_registry()
    register(InductiveOnsetResidualModule())   # headline result — first in the module list
    register(InversionModule())
    register(LagrangianModule())
    register(NoetherModule())
    register(NoetherInformationModule())
    register(BerryKeatingModule())
    register(SonificationModule())
    register(HyperWebsterModule())
    register(JWSTModule())
    register(TuringDiagonalModule())
    register(SingularityNullModule())
    register(SigmaExpansionModule())
    register(T32NilpotencyModule())
    register(HypergonConstructibilityModule())
    register(LIOPhotonPathModule())
    register(ArchimedesScrewModule())
    register(BoxKiteModule())
    register(DeMarraisBoxKiteModule())
    register(AngularRankModule())
    register(ScaleModule())
    register(UnitsModule())
    register(AddScaleSignModule())
    register(DeSitterCavitationModule())
    register(EmergerModule())
    register(ConstantsModule())
    register(DerivationChainModule())
    register(SigmaRBModule())
    register(ClayMillenniumModule())
    register(Tier6PhysicsModule())
    register(Tier7CosmosModule())
    register(Tier8SedenionModule())
    register(Tier9ChemModule())
    register(DisCoCatTranslatorModule())
    register(VSATranslatorModule())
    register(UDEOCryptoModule())
    register(BracketingFiringOrderModule())
    register(ObliqueGearModule())
    register(NightmareGroupModule())
    register(TwoTreesModule())
    register(PhaseOperatorModule())
    register(UnsModule())
    register(PrimeGaugeFieldModule())
    register(SpectralPrimesModule())
    register(BasileModule())
    register(AdditionMatrixModule())
    register(PtychoWeakLensingModule())
    register(PiDerivationsModule())
    register(CircleAtlasModule())
    register(WitchesHatModule())
    register(LagrangianSMModule())
    register(RelativityModule())
    register(BellCurveModule())
    register(AizawaAttractorModule())
    register(ZetaUNSPathModule())
    return registry

# ── GUI routers ───────────────────────────────────────────────────────────────

def _run_headless(registry):
    """Headless mode: print registry summary and exit."""
    print(registry.summary())

def _run_curses(registry):
    """Curses console GUI — Ptolemy /derivation mode."""
    try:
        from .engine.console_curses import run_curses
        run_curses(registry)
    except ImportError as exc:
        print(f"[ValaQuenta] curses console unavailable ({exc})")
        print("Running headless mode instead.")
        _run_headless(registry)

def _run_qt(registry):
    """Qt viewer with VisPy + QTermWidget."""
    try:
        from .engine.console_qt import run_qt
        run_qt(registry)
    except ImportError as exc:
        print(f"[ValaQuenta] Qt viewer unavailable ({exc})")
        print("Falling back to curses.")
        _run_curses(registry)

def _auto_detect(registry):
    """Auto-detect best available GUI."""
    try:
        from PyQt5 import QtWidgets
        _run_qt(registry)
    except ImportError:
        try:
            import curses
            _run_curses(registry)
        except ImportError:
            _run_headless(registry)

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    """
    Parse the command line, register the modules and launch the requested interface.

    Flags: --qt, --curses, --headless, --info, --manifests, --version. With no
    flag the best available interface is chosen automatically.
    """
    parser = argparse.ArgumentParser(
        description="ValaQuenta Derivation Engine and Viewer",
        epilog=(
            "Ptolemy /derivation shortcut uses --curses mode.\n"
            "The GUI skin is the only difference between modes."
        )
    )
    parser.add_argument('--qt',       action='store_true', help='Qt viewer (VisPy + QTermWidget)')
    parser.add_argument('--curses',   action='store_true', help='Curses console GUI')
    parser.add_argument('--headless', action='store_true', help='No GUI, text output')
    parser.add_argument('--info',     action='store_true', help='Print registry info and exit')
    parser.add_argument('--manifests', action='store_true',
                        help='Validate the engine manifests (Full Engine Protocol 2c) and exit')
    parser.add_argument('--version',  action='store_true', help='Print version and exit')

    args = parser.parse_args()

    if args.version:
        from . import __version__
        print(f"ValaQuenta {__version__}")
        return

    print("[ValaQuenta] loading modules...")
    get_registry().verbose = True
    registry = _register_all()

    if args.info:
        print(registry.summary())
        return

    if args.manifests:
        from .engine import manifest as _m
        bad = 0
        for engine in registry.list_modules():
            probs = _m.validate(engine, registry.get_module(engine))
            for pr in probs:
                print("  ✗", pr); bad += 1
            if not probs:
                print("  ✓", engine)
        tree = _m.menu_tree(registry)
        print(f"\n{len(tree['groups'])} menu groups, {tree['count']} engines, "
              f"{bad} manifest problem(s)")
        if tree['missing_manifest']:
            print("  (live scaffold, not written: "
                  + ", ".join(tree['missing_manifest']) + ")")
        return

    if args.headless:
        _run_headless(registry)
    elif args.curses:
        _run_curses(registry)
    elif args.qt:
        _run_qt(registry)
    else:
        _auto_detect(registry)


if __name__ == "__main__":
    main()
