#!/usr/bin/env python3
"""Refine the frozen unprojected test using compact-support chiral transforms."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing

import numpy as np
from scipy.fft import fft, ifft, next_fast_len

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_unprojected_cut as base
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-unprojected-cut-v2/report.json'
CUTOFFS = (1024, 2048, 3072, 4096)
LD, CD = base.LD, base.CD


def chirp_sum(values, origin, spacing, count, axis=-1, workers=1):
    """Positive-frequency discrete transform, spacing in coordinate units."""
    values = np.moveaxis(np.asarray(values, dtype=CD), axis, -1)
    size = values.shape[-1]
    if size < 1 or count < 1 or not 1 <= workers <= 28:
        raise ValueError('Require nonempty transform and1to28 workers')
    j, k = np.arange(size, dtype=LD), np.arange(count, dtype=LD)
    length = next_fast_len(size+count-1)
    kernel = np.zeros(length, dtype=CD)
    kernel[:count] = np.exp(-1j*spacing*k*k)
    if size > 1:
        negative = np.arange(1, size, dtype=LD)
        kernel[-(size-1):] = np.exp(-1j*spacing*negative[::-1]**2)
    frequency = fft(kernel, workers=workers)
    transformed = fft(values*np.exp(1j*spacing*j*j), n=length, axis=-1, workers=workers)
    transformed *= frequency
    convolved = ifft(transformed, axis=-1, workers=workers, overwrite_x=True)[..., :count]
    result = convolved*np.exp(1j*(2*k*origin+spacing*k*k))
    return np.moveaxis(result, -1, axis)


def moments(nu, nv, last, workers=1):
    base.cutoff_check(last)
    if min(nu, nv) < 32:
        raise ValueError('Require at least32 source points in each direction')
    ulo, uhi = np.arctan(LD('2.4')), np.arctan(LD('3.6'))
    vlo, vhi = np.arctan(LD('-1.6')), np.arctan(LD('-.4'))
    du, dv = (uhi-ulo)/nu, (vhi-vlo)/nv
    u, v = ulo+du*np.arange(nu, dtype=LD), vlo+dv*np.arange(nv, dtype=LD)
    tu, tv = np.tan(u), np.tan(v)
    density = np.zeros((nu, nv), dtype=CD)
    for start in range(0, nu, 64):
        sl = slice(start, start+64)
        s, b = (tu[sl, None]+tv)/2, (tu[sl, None]-tv)/2
        density[sl] = (4*np.cos(u[sl, None])*np.cos(v)*base.bump(s, '1', '.3')
            *base.bump(b, '2', '.3')*np.exp(3j*(u[sl, None]+v)))
    intermediate = chirp_sum(density, vlo, dv, last+1, axis=1, workers=workers)
    del density
    return (du*dv*chirp_sum(intermediate, ulo, du, last+1, axis=0, workers=workers).T).copy()


def adm_constraints(r, j):
    q, qt, qr, _, _, qtr, qtp, qrr, _, qpp = j
    a = 1+r*r
    return np.asarray([a/2*(a*qrr+(1/r+2*r)*qr+qpp/r**2-2*q),
                       (qtr-r*qt/a)/2, qtp/2])


def adm_controls():
    rows = []
    for p, q in base.SHELLS:
        j = base.single_jet(p, q, .8, .17, .31)
        tensor = base.tensor_from_jet(.8, j)[4:].reshape(3, 3)
        rows.append(dict(p=p, q=q, relative_error=base.relative(adm_constraints(.8, j), tensor[0]/2)))
    return rows


def make_report(workers=28):
    if not 1 <= workers <= 28:
        raise ValueError('Require1to28workers')
    coefficients = []
    for nu, nv in ((2048, 4096), (4096, 8192)):
        print(f'Computing support chiral transform {nu}x{nv}', flush=True)
        coefficients.append(moments(nu, nv, CUTOFFS[-1], workers))
    base._COEFFICIENTS = tuple(coefficients)
    base.CUTOFFS = CUTOFFS
    points = [(f'fold_{rho}_{y}', *base.original_fold(rho, y))
              for rho, y in ((1.8, .4), (1.95, .5), (2.1, .6))]
    points += [('global_5_2', 5., 2.), ('prearrival', .2, 2.)]
    with ProcessPoolExecutor(max_workers=min(workers, len(points)),
                             mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(base.case, points))
    moment_rows = []
    for p, q in base.MOMENTS:
        direct, coarse = base.direct_moment(p, q), base.direct_moment(p, q, 256)
        value = coefficients[-1][p, q]
        moment_rows.append(dict(p=p, q=q, fft=[float(value.real), float(value.imag)],
            direct=[float(direct.real), float(direct.imag)],
            relative_error=base.relative(value, direct), direct_refinement=base.relative(coarse, direct)))
    shells = [base.shell_control(p, q) for p, q in base.SHELLS]
    adm = adm_controls()

    def accepted(row, err):
        return (err['absolute'] < 1e-8 if row['name'] == 'prearrival'
                else max(err[k] for k in ('scalar', 'gradient', 'tensor')) < 1e-5)

    nonzero = [r for r in rows if r['name'] != 'prearrival']
    gates = dict(pair_shell_identity=all(r['relative_error'] < 1e-10 for r in shells),
        moments=all(max(r['relative_error'], r['direct_refinement']) < 1e-7 for r in moment_rows),
        full_advanced_response=all(accepted(r, r['modes'][-1]['errors']) for r in rows),
        mode_refinement=all(accepted(r, r['refinements']['modes']) for r in rows),
        fft_refinement=all(accepted(r, r['refinements']['fft']) for r in rows),
        exact_source_refinement=all(accepted(r, r['refinements']['exact_source']) for r in rows),
        original_fold_source=all(np.linalg.norm(r['matter_constraint']) > 1e-8 for r in rows[:3]),
        projection_negative_control=all(r['negative_controls']['angular_projection']['tensor'] > .01 for r in nonzero),
        sign_negative_control=all(r['negative_controls']['reversed_sign']['tensor'] > 1.9 for r in nonzero),
        trace=all(r['trace_absolute'] < 1e-7 for r in rows),
        initial_adm=all(r['relative_error'] < 1e-10 for r in adm))
    paths = ['scripts/holographic_bulk_unprojected_cut_refined.py',
        'tests/test_holographic_bulk_unprojected_cut_refined.py',
        'docs/holographic_bulk_unprojected_cut_refined_protocol_20261004.md',
        'scripts/holographic_bulk_unprojected_cut.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-unprojected-cut-v1/report.json']
    return dict(schema='holographic-bulk-unprojected-cut-v2', coordinates='global(t,r,phi), initial t=0',
        packed_order='q,q_t,q_r,q_phi,Htt,Htr,Htphi,Hrt,Hrr,Hrphi,Hphit,Hphir,Hphiphi',
        rows=rows, moments=moment_rows, shells=shells, adm=adm, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        numerics=dict(source_grids=[[2048, 4096], [4096, 8192]], cutoffs=list(CUTOFFS),
            fft_workers=workers, mantissa_bits=np.finfo(LD).nmant, exact_source_orders=[512, 768]),
        scope=dict(actual_unprojected_source=True, particular_sourced_representative=True,
            complete_constrained_operator=False, complete_physical_contour=False,
            selected_diagram_complete=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=28)
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full refined unprojected cut replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
