#!/usr/bin/env python3
"""Separated-point limit with explicit homogeneous subtraction, G=1."""
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import hashlib
import multiprocessing
from pathlib import Path
import time

import mpmath as mp
import numpy as np
import sympy as sp

from holographic_bulk_crossed_metric import (
    compile_jets, unpack, background, einstein_variation, relative)
from holographic_json_records import write, show

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-bulk-crossed-metric-coincident-v1'
POINTS = (('.6', '.2', '.3'), ('1.1', '-.4', '.7'), ('.3', '.5', '-.2'))
SEPARATIONS = ('.1', '.01', '.001', '.0001', '.00001')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = ['scripts/holographic_bulk_crossed_metric_coincident.py',
             'scripts/holographic_bulk_crossed_metric.py',
             'scripts/holographic_json_records.py',
             'docs/holographic_bulk_crossed_metric_coincident_argument_20261024.md',
             'data/derived/holographic-bulk-crossed-metric-v1/report.json']
    return {n: sha(ROOT/n) for n in names}


@lru_cache(maxsize=1)
def functions():
    z, x, y = sp.symbols('z x y', real=True)
    coords = (z, x, y)
    D = z*z+x*x+y*y
    f, q = z/D, x/D
    df, dq = [sp.Matrix([sp.diff(v, w) for w in coords]) for v in (f, q)]
    g = sp.eye(3)/z**2
    F = f**3/(2*sp.pi)
    K = 6*(df*df.T-dq*dq.T)
    finite = -6*f*df*df.T
    tt = 18*f*df*df.T-6*f**3*g
    dF = [sp.diff(F, w) for w in coords]
    hessian = sp.zeros(3)
    for a in range(3):
        for b in range(3):
            hessian[a, b] = sp.diff(F, coords[a], coords[b])
            for k in range(3):
                gamma = -sp.Rational(1, 1)/z*(int(a == 0)*int(k == b)
                          + int(b == 0)*int(k == a)-int(a == b)*int(k == 0))
                hessian[a, b] -= gamma*dF[k]
    # Independent canonical stress from the first derivative of B=f^(3/2)/sqrt(2pi).
    dB2 = sp.Rational(9, 8)/sp.pi*f*df*df.T
    kinetic = sp.trace(dB2)*z*z
    stress = dB2-g*(kinetic-sp.Rational(3, 4)*F)/2
    residuals = {
        'finite_to_tt_gauge': [str(sp.factor(v)) for v in finite-tt+4*sp.pi*hessian],
        'mean_stress_hessian': [str(sp.factor(v)) for v in stress-sp.Rational(3, 16)*(hessian-g*F)],
        'tt_representation': [str(sp.factor(v)) for v in tt-3*sp.pi*(hessian-g*F)],
        'traceless_source': [str(sp.factor(sp.trace(stress)*z*z))],
    }
    funcs = [compile_jets(m, coords, coords) for m in (K, finite, tt)]
    return funcs, sp.lambdify(coords, stress, 'numpy', cse=True), residuals


def high_precision_limit(point, separation, digits):
    mp.mp.dps = digits
    z, x, y = map(mp.mpf, point)
    R = mp.mpf(separation)
    D = z*z+x*x+y*y
    db, dc = D+R*x+R*R/4, D-R*x+R*R/4
    dbv, dcv = mp.matrix([2*z, 2*x+R, 2*y]), mp.matrix([2*z, 2*x-R, 2*y])
    A = db*dc/(R*R*z*z)
    de = (dbv/db-dcv/dc)/2
    da = A*(dbv/db+dcv/dc-mp.matrix([2/z, 0, 0]))
    h = -6/R**3*(de*de.T)+3/(2*R**3*A**mp.mpf('2.5')*(mp.sqrt(A)+1))*(da*da.T)
    dD = mp.matrix([2*z, 2*x, 2*y])
    f = z/D
    df = mp.matrix([1, 0, 0])/D-z*dD/D**2
    dq = mp.matrix([0, 1, 0])/D-x*dD/D**2
    K = 6*(df*df.T-dq*dq.T)
    finite = -6*f*(df*df.T)
    subtracted = h-K/R
    def norm(matrix):
        return mp.sqrt(sum(abs(v)**2 for v in matrix))
    def values(matrix):
        return [[mp.nstr(matrix[a, b], digits-5) for b in range(3)] for a in range(3)]
    return dict(R=separation, digits=digits,
                R_times_h=values(R*h), subtracted=values(subtracted),
                leading_relative_error=float(norm(R*h-K)/norm(K)),
                finite_relative_error=float(norm(subtracted-finite)/norm(finite)))


def case(point):
    coords = tuple(map(float, point))
    z = coords[0]
    funcs, sf, _ = functions()
    jets = [unpack(f(*coords)) for f in funcs]
    target = 8*math_pi()*z*z*np.asarray(sf(*coords))
    values = [einstein_variation(background(z), j) for j in jets]
    rows = [high_precision_limit(point, R, 50) for R in SEPARATIONS]
    high = high_precision_limit(point, '.00001', 80)
    mp.mp.dps = 80
    lo_mat, hi_mat = [mp.matrix(r['subtracted']) for r in (rows[-1], high)]
    precision = float(mp.norm(lo_mat-hi_mat)/mp.norm(hi_mat))
    return dict(point=point, homogeneous_K_residual=float(np.linalg.norm(values[0])),
                finite_einstein_error=relative(values[1], target),
                tt_einstein_error=relative(values[2], target),
                rows=rows, high_precision=high, precision_comparison=precision)


def math_pi():
    return float(np.pi)


def main():
    start = time.monotonic()
    before = inputs()
    OUT.mkdir(parents=True, exist_ok=False)
    print('Compiling distinct coincident-limit metric jets.', flush=True)
    _, _, symbolic = functions()
    write(OUT/'symbolic-identities.json', symbolic)
    with ProcessPoolExecutor(max_workers=3, mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(case, POINTS))
    write(OUT/'point-limits.json', rows)
    gates = dict(
        symbolic_identities=all(v == '0' for values in symbolic.values() for v in values),
        homogeneous_subtraction=max(r['homogeneous_K_residual'] for r in rows) < 1e-9,
        full_mean_equations=max(max(r['finite_einstein_error'], r['tt_einstein_error']) for r in rows) < 1e-9,
        decreasing_finite_remainder=all(r['rows'][-1]['finite_relative_error'] < r['rows'][-2]['finite_relative_error'] for r in rows),
        finite_limit=max(r['rows'][-1]['finite_relative_error'] for r in rows) < 1e-3,
        precision_comparison=max(r['precision_comparison'] for r in rows) < 1e-35,
        inputs_unchanged=inputs() == before,
    )
    report = dict(inputs=before, gates=gates, all_pass=all(gates.values()),
                  maximum_homogeneous_residual=max(r['homogeneous_K_residual'] for r in rows),
                  maximum_mean_equation_error=max(max(r['finite_einstein_error'], r['tt_einstein_error']) for r in rows),
                  maximum_finest_limit_error=max(r['rows'][-1]['finite_relative_error'] for r in rows),
                  maximum_precision_difference=max(r['precision_comparison'] for r in rows),
                  workers=3, seconds=time.monotonic()-start,
                  artifacts={p.name: sha(p) for p in sorted(OUT.glob('*.json'))},
                  scope='Local compact-interior expansion, explicit homogeneous subtraction and mean-metric gauge relation',
                  physical_composite_subtraction_identified=False,
                  common_regulator_removed=False,
                  selected_modular_volume_and_surface_complete=False,
                  independent_bulk_entropy_complete=False)
    write(OUT/'report.json', report)
    show(report)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
