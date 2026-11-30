#!/usr/bin/env python3
"""gallery/two_trees/build_data.py -- bakes tt_data.js for the two_trees gallery from the Python engine (ValaQuenta.engines.riemann_and_primes.two_trees) and mpmath (the zeros and the Dirichlet series
at fixed points). Run:  python3 gallery/two_trees/build_data.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from mpmath import mp, mpc, zeta, zetazero
from ValaQuenta.engines.riemann_and_primes.two_trees import maths as T
from ValaQuenta.engines.sedenion_algebra.box_kite import maths as BK
mp.dps = 20
zeros = [float(zetazero(n).imag) for n in range(1, 101)]
split = []
for s in (complex(2, 0), complex(2, 3), complex(2, 10), complex(1.5, 5)):
    z = zeta(mpc(s)); dz = zeta(mpc(s), derivative=1); Tt = -dz / z; Ll = z - 1 - Tt
    split.append(dict(s=[s.real, s.imag], zeta=[float(z.real), float(z.imag)], T=[float(Tt.real), float(Tt.imag)], L=[float(Ll.real), float(Ll.imag)]))
cr = T.mingling_crossings(1000000); tw = T.cd_tower(); zd = T.zero_divisor_locus()
mul = [[list(BK.basis_mul(i, j)) for j in range(16)] for i in range(16)]
kites = {str(s): [list(x) for x in v] for s, v in BK.box_kites().items()}
out = dict(zeros=zeros, split=split, crossings=cr["crossings"], last_ge=cr["last_n_with_primes_ge_composites"], tower=tw, zd=zd, mul=mul, kites=kites, fano=[[1, 2, 4], [2, 3, 5], [3, 4, 6], [4, 5, 7], [5, 6, 1], [6, 7, 2], [7, 1, 3]],
           part=T.partition(100000)["sieve"], silver=T.silver_leaves(1000000)["counts"], gap=T.silver_leaves(1000)["gap_residues"], unfold=T.zero_unfold_residual(100)["mean_n_minus_w"])
out["silver"] = {str(k): v for k, v in out["silver"].items()}
open(os.path.join(HERE, "tt_data.js"), "w", encoding="utf-8").write("window.TTDATA = " + json.dumps(out) + ";\n"); print("tt_data.js", os.path.getsize(os.path.join(HERE, "tt_data.js")))
