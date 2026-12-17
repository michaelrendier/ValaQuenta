"""
ValaQuenta.engines.sedenion_algebra.demarrais_boxkite.maths
===========================================================
The de Marrais box-kite engine's mathematics in one namespace. The layers, bottom up:

  cdp         Cayley-Dickson multiplication from the doubling rule
  structure   assessors, box-kites, struts, sails, vents, squares, emanation
  lanyards    every closed zero-dividing chain
  composites  zero-dividing planes and solids, lariats, switching yard
  links       twists, brocade, GoTo listings
  symmetry    PSL(2,7)
  probe       any element in, everything the product does with it out
  atlas       every part with its address, for moving between scales

printed.py holds de Marrais's published tables. Nothing above reads it; the tests compare against it.

Imports nothing from any other engine. Pure Python, no viewer, no layout, no coordinates for drawing.
"""
from .cdp import *            # noqa: F401,F403
from .structure import *      # noqa: F401,F403
from .lanyards import walk, all_cycles, describe, classify, named
from .composites import (left_matrix, right_matrix, nullspace, annihilator, seinfeld, hyperplane, lariat_symbols,
                         line_product, mock_octonions, switching_yard, quizzical_quaternions, trigram, SEINFELD_CASES)
from .links import (twist, square_twists, brocade_grid, brocade, twist_graph, goto_listing, third_assessor,
                    strut_jump, O_TRIPS)
from . import symmetry, probe, atlas   # noqa: F401
