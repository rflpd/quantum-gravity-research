"""Resolve collar response spatial panels before repeating the radial integral."""
import hashlib
import json
import time
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_trace_green import green_times_four_pi
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_collar_response_run import POINTS


def calculate(job):
    name, s, order, source = job
    started = time.monotonic()
    calc = BlasContinuumPlane(source=source, cutoff=384.)
    xe = np.linspace(-2., 2., 17)
    ye = sorted(set(xe.tolist()+[-GAP, -GAP/2, GAP/2, GAP]))
    x, wx = grid(xe, [order]*(len(xe)-1))
    y, wy = grid(ye, [order]*(len(ye)-1))
    tensor, _, extra = calc.plane(s, x, y)
    xx, yy = np.meshgrid(x, y, indexing='ij')
    measure = wx[:, None]*wy[None, :]
    sources = np.column_stack((np.full(xx.size, s), xx.ravel(), yy.ravel()))
    tensors = tensor.transpose(2, 3, 0, 1).reshape(-1, 3, 3)
    values = []
    for point in POINTS:
        terms = 16*np.pi*s*contract(point, sources, tensors)*measure.ravel()[:, None, None]
        tt = np.sum(terms, axis=0)
        trace_terms = -green_times_four_pi(*point, s, xx, yy)*extra*measure/s**3
        psi = np.sum(trace_terms)
        values.append(dict(point=point, hTT_per_G_ds=tt.tolist(), psi_extra_per_G_ds=float(psi),
                           tensor_absolute_integral=float(np.sum(np.linalg.norm(terms, axis=(1, 2)))),
                           tensor_cancellation=float(np.sum(np.linalg.norm(terms, axis=(1, 2)))/np.linalg.norm(tt)),
                           trace_cancellation=float(np.sum(abs(trace_terms))/abs(psi))))
    return dict(case=name, s=s, spatial_order=order, source=source, dimensions=[len(x), len(y)],
                values=values, elapsed_seconds=time.monotonic()-started)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-collar-panel-probe-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = [(f'order{o}-z{s}', s, o, 16) for s in (.08, .28) for o in (3, 5, 7)]
    jobs += [(f'source24-z{s}', s, 7, 24) for s in (.08, .28)]
    results = {}
    with ProcessPoolExecutor(max_workers=8) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            results[row['case']] = row
            with (out/(row['case']+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    changes = {}
    for name, a, b in (('order3_to5', 'order3', 'order5'), ('order5_to7', 'order5', 'order7'),
                        ('source16_to24', 'order7', 'source24')):
        pairs = [(x, y) for s in (.08, .28) for x, y in zip(results[f'{a}-z{s}']['values'], results[f'{b}-z{s}']['values'])]
        changes[name] = dict(tensor=max(float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])) for x, y in pairs),
                             trace=max(abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1) for x, y in pairs))
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    paths = ['scripts/'+name+'.py' for name in (
        'holographic_bulk_collar_panel_probe', 'holographic_bulk_continuum_plane_blas',
        'holographic_bulk_euclidean_kernel_fast', 'holographic_bulk_euclidean_closed_precision',
        'holographic_bulk_continuum_preparation', 'holographic_bulk_continuum_collar',
        'holographic_bulk_preparation_tail', 'holographic_bulk_regulated_quantum_ward',
        'holographic_bulk_trace_green', 'holographic_bulk_collar_smear_transport',
        'holographic_bulk_radial_source_contraction', 'holographic_bulk_heat_preparation',
        'holographic_bulk_source_functional_derivatives', 'holographic_bulk_heat_realspace',
        'holographic_bulk_metric', 'holographic_bulk_collar_response_run', 'holographic_bulk_global')]
    paths += ['tests/test_holographic_bulk_response_fast.py']
    report = dict(results=results, changes=changes, gates=gates, threshold=1e-3,
                  scope='Two fixed radial slices, finite spatial square [-2,2]. Not a radial integral, spatial-tail bound or full metric.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(changes=changes, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Panel/source probe failed; evidence retained.')


if __name__ == '__main__':
    main()
