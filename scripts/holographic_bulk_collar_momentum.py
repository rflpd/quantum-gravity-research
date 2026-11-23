"""Fixed-source64 momentum refinement of the spatially integrated collar slices."""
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
from holographic_bulk_source_partition_build import build_partition
from holographic_bulk_metric import source_grid


def calculate(job):
    name, s, order, source, index, count, momentum_order, cutoff = job
    started = time.monotonic()
    calc, part = build_partition(source, index, count, order=momentum_order, cutoff=cutoff)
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
    return dict(case=name, s=s, spatial_order=order, source=source, partition=part,
                momentum_order=momentum_order, cutoff=cutoff, dimensions=[len(x), len(y)],
                values=values, elapsed_seconds=time.monotonic()-started)


def main():
    root = Path(__file__).resolve().parents[1]
    prior_path = root/'data/derived/holographic-bulk-collar-source64-v1/report.json'
    prior = json.loads(prior_path.read_text())
    if not all(prior['gates'].values()):
        raise SystemExit('Source64 prerequisite failed.')
    out = root/'data/derived/holographic-bulk-collar-momentum-v1'
    out.mkdir(parents=True, exist_ok=False)
    configs = dict(order16=(16,384.), order24=(24,384.), cutoff512=(24,512.))
    jobs = [(f'{name}-z{z}', z, 7, 64, i, 16, order, cutoff)
            for name,(order,cutoff) in configs.items() for z in (.08,.28) for i in range(16)]
    rows = []
    with ProcessPoolExecutor(max_workers=32) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/(row['case']+'-part'+str(row['partition']['index'])+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Completed {len(rows)}/{len(jobs)}: {row['case']} part{row['partition']['index']}", flush=True)
    totals = {f'order12-z{z}': prior['totals'][f'source64-z{z}'] for z in (.08,.28)}
    for name in configs:
        for z in (.08,.28):
            key = f'{name}-z{z}'
            selected = sorted((r for r in rows if r['case'] == key), key=lambda r: r['partition']['index'])
            values = [dict(point=point,
                           hTT_per_G_ds=np.sum([r['values'][i]['hTT_per_G_ds'] for r in selected], axis=0).tolist(),
                           psi_extra_per_G_ds=sum(r['values'][i]['psi_extra_per_G_ds'] for r in selected))
                      for i, point in enumerate(POINTS)]
            totals[key] = dict(values=values, source_weight=sum(r['partition']['source_weight'] for r in selected))
    changes = {}
    for low, high in (('order12','order16'), ('order16','order24'), ('order24','cutoff512')):
        pairs = [(x,y) for z in (.08,.28) for x,y in zip(totals[f'{low}-z{z}']['values'],totals[f'{high}-z{z}']['values'])]
        changes[f'{low}_to_{high}'] = dict(
            tensor=max(float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])) for x,y in pairs),
            trace=max(abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1) for x,y in pairs))
    mass = 2*np.sum(source_grid(64,128)[2])
    mass_error = max(abs(t['source_weight']/mass-1) for t in totals.values())
    gates = {name:all(v<1e-3 for v in change.values()) for name,change in changes.items()}
    gates['partition_mass'] = bool(mass_error<1e-14)
    paths = list(prior['sha256'])+['scripts/holographic_bulk_collar_momentum.py', str(prior_path.relative_to(root))]
    report = dict(rows=rows, totals=totals, changes=changes, gates=gates, mass_error=float(mass_error),
                  thresholds=dict(refinement=1e-3,mass=1e-14), workers=32,
                  scope='Fixed source64, panel7, two radial slices and finite square. Momentum refinement only; not full radial response, tails or entropy. Per-part cancellation figures are not full-source cancellation.',
                  sha256={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
    print(json.dumps(dict(totals=totals,changes=changes,gates=gates,mass_error=float(mass_error))),flush=True)
    if not all(gates.values()):
        raise SystemExit('Momentum refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
