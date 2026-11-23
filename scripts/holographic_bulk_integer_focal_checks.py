#!/usr/bin/env python3
"""Reproduce the actual n=2 focal/support witness, not an entropy result."""
import argparse
import ast
from functools import lru_cache
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import expit
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-integer-focal-20261030/checks-v1.json'
INPUTS = [
    'scripts/holographic_bulk_collar_smear_transport.py',
    'scripts/holographic_bulk_heat_preparation.py',
    'scripts/holographic_bulk_metric.py',
    'scripts/holographic_bulk_continuum_collar.py',
    'docs/holographic_bulk_finite_replica_fg_geometry_review_20261028.md',
    'docs/holographic_bulk_integer_focal_review_20261030.md',
    'scripts/holographic_bulk_integer_focal_checks.py',
]


def definition(path, name, env):
    """Execute the actual named definition without unrelated campaign imports."""
    tree = ast.parse((ROOT / path).read_text())
    nodes = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))
             and n.name == name]
    if len(nodes) != 1:
        raise ValueError((path, name, len(nodes)))
    exec(compile(ast.Module(body=nodes, type_ignores=[]), path, 'exec'), env)
    return env[name]


def report():
    env = dict(np=np, leggauss=leggauss, expit=expit, lru_cache=lru_cache,
               GAP=float(np.tanh(.25)))
    Weight = definition(INPUTS[0], 'CollarWeight', env)
    cap = definition(INPUTS[1], 'cap_filter', env)
    grid = definition(INPUTS[2], '_source_grid', env)
    a, y, R = sp.sqrt(2)-1, sp.Rational(13, 100), sp.Rational(2, 5)
    x2, z = a*a-y*y, 4*y/sp.sqrt(3)
    denominator = sp.expand((a*a-x2+y*y)**2+4*x2*y*y)
    k = sp.simplify(z*z*a*a*sp.Rational(3, 4)/denominator)
    t = sp.symbols('t', real=True)
    cutoff = 1-10*t**3+15*t**4-6*t**5
    radial = Weight(.04, .4, 36)
    xf, yf, zf = float(sp.sqrt(x2)), float(y), float(z)
    tau = float(-radial.base(zf)[1])
    bra_cap, ket_cap = float(cap(yf, +1)), float(cap(-yf, -1))
    bx, by, weights = grid(4, 8)
    index = int(np.argmax(weights))
    heat = float(np.exp(-((xf-bx[index])**2+(yf+by[index])**2)/(2*.16**2))
                 /(2*np.pi*.16**2))
    gates = {
        'exact_focal_rank_two': bool(k == 1 and (1-k)**2 == 0 and (1+k)**2 == 4),
        'actual_transition_interior': bool(R/2 < z < R and x2 > 0),
        'cap_interior_analytic_bounds': bool(sp.Rational(1, 8) < y < sp.Rational(47, 192)),
        'radial_positive_factorization': bool(sp.expand(cutoff-(1-t)**3*(1+3*t+6*t*t)) == 0
            and sp.expand(sp.diff(cutoff, t)+30*t*t*(1-t)**2) == 0
            and radial.normalization > 0 and tau > 0),
        'actual_both_bank_weights_positive': bool(bra_cap > 0 and bra_cap == ket_cap
            and weights[index] > 0 and heat > 0 and tau*bra_cap*heat > 0),
        'wrong_bank_negative_control': bool(float(cap(yf)) == 0),
        'same_point_near_one_not_focal': bool(0 < sp.Rational(4, 3)*(1-sp.Rational(10, 11)**2) < 1),
    }
    return dict(gates=gates, all_pass=all(gates.values()),
        witness=dict(n=2, x=xf, y=yf, z=zf, radius=.4, k=float(k), tau=tau,
                     bra_cap=bra_cap, ket_cap=ket_cap, center_index=index,
                     bra_center=[float(bx[index]), float(-by[index])],
                     center_weight=float(weights[index]), heat=heat,
                     source_weight=tau*bra_cap*heat),
        input_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
        scope='Exact focal/support witness and implementation diagnostics. No state invalidity, source covariance bound, entropy, or new physics follows.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = report()
    if args.verify:
        if json.loads(OUT.read_text()) != result:
            raise SystemExit('Frozen witness differs from replay')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['all_pass'] else 1)
