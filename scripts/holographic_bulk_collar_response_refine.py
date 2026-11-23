"""Positive-momentum collar response, matched-grid check and finer quadrature."""
import hashlib
import json
import time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_plane_real import RealContinuumPlane
from holographic_bulk_euclidean_kernel import contract
from holographic_bulk_trace_green import green_times_four_pi
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_collar_response_run import POINTS


def calculate(job):
    started = time.monotonic()
    name, index, s, ds, order = job
    calc = RealContinuumPlane(source=16, cutoff=384.)
    x, wx = grid((-2., -.5, 0., .5, 2.), [order]*4)
    y, wy = grid((-2., -GAP, -GAP/2, 0., GAP/2, GAP, 2.), [order]*6)
    tensor, _, extra = calc.plane(s, x, y)
    xx, yy = np.meshgrid(x, y, indexing='ij')
    measure = wx[:, None]*wy[None, :]
    sources = np.column_stack((np.full(xx.size, s), xx.ravel(), yy.ravel()))
    tensors = tensor.transpose(2, 3, 0, 1).reshape(-1, 3, 3)
    values = []
    for point in POINTS:
        tt = 16*np.pi*ds*s*np.einsum('nij,n->ij', contract(point, sources, tensors), measure.ravel())
        psi = -ds/s**3*np.sum(green_times_four_pi(*point, s, xx, yy)*extra*measure)
        values.append(dict(point=point, hTT_over_G=tt.tolist(), psi_extra_over_G=float(psi)))
    return dict(case=name, index=index, s=float(s), ds=float(ds), spatial_order=order,
                values=values, elapsed_seconds=time.monotonic()-started)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-collar-response-refine-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = []
    for name, spatial, radial in (('matched', 6, 3), ('spatial', 10, 3), ('radial', 10, 5)):
        radii, weights = grid((0., .02, .08, .2, .4), [radial]*4)
        jobs.extend((name, i, float(s), float(ds), spatial) for i, (s, ds) in enumerate(zip(radii, weights)))
    rows = []
    with ProcessPoolExecutor(max_workers=8) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/f"{row['case']}-{row['index']:02d}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Completed {len(rows)}/{len(jobs)}: {row['case']}-{row['index']}", flush=True)
    totals = {}
    for name in ('matched', 'spatial', 'radial'):
        selected = sorted((r for r in rows if r['case'] == name), key=lambda r: r['index'])
        totals[name] = [dict(point=point,
                            hTT_over_G=np.sum([r['values'][i]['hTT_over_G'] for r in selected], axis=0).tolist(),
                            psi_extra_over_G=sum(r['values'][i]['psi_extra_over_G'] for r in selected))
                        for i, point in enumerate(POINTS)]
    changes = {}
    for name, low, high in (('spatial', 'matched', 'spatial'), ('radial', 'spatial', 'radial')):
        pairs = list(zip(totals[low], totals[high]))
        changes[name] = dict(tensor=max(float(np.linalg.norm(np.array(a['hTT_over_G'])-b['hTT_over_G'])/np.linalg.norm(b['hTT_over_G'])) for a, b in pairs),
                             trace=max(abs(a['psi_extra_over_G']/b['psi_extra_over_G']-1) for a, b in pairs))
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    paths = ['scripts/'+name+'.py' for name in (
        'holographic_bulk_collar_response_refine', 'holographic_bulk_continuum_plane_real',
        'holographic_bulk_continuum_preparation', 'holographic_bulk_continuum_collar',
        'holographic_bulk_euclidean_kernel', 'holographic_bulk_collar_response_run')]
    paths += ['tests/test_holographic_bulk_continuum_plane_real.py']
    report = dict(rows=rows, totals=totals, changes=changes, gates=gates, threshold=1e-3,
                  domain=dict(z=[0., .4], x=[-2., 2.], y=[-2., 2.]),
                  scope='Partial collar integral; no exterior TT response, spatial-tail completion or full metric. Matched-grid comparison to original runner must be recorded separately.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(totals=totals, changes=changes, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Collar-response refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
