"""Order64 source supplement with direct partition construction and matched controls."""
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
    name, s, order, source, index, count = job
    started = time.monotonic()
    calc, part = build_partition(source, index, count, cutoff=384.)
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
    return dict(case=name, s=s, spatial_order=order, source=source, partition=part, dimensions=[len(x), len(y)],
                values=values, elapsed_seconds=time.monotonic()-started)


def main():
    root = Path(__file__).resolve().parents[1]
    prior_path = root/'data/derived/holographic-bulk-collar-source-probe-v1/report.json'
    prior = json.loads(prior_path.read_text())
    out = root/'data/derived/holographic-bulk-collar-source64-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = [(f'source64-z{z}', z, 7, 64, i, 8) for z in (.08, .28) for i in range(8)]
    jobs += [(f'control48-z{z}', z, 7, 48, 0, 4) for z in (.08, .28)]
    rows = []
    with ProcessPoolExecutor(max_workers=18) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/(row['case']+'-part'+str(row['partition']['index'])+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Completed {len(rows)}/{len(jobs)}: {row['case']} part{row['partition']['index']}", flush=True)
    totals = {}
    for z in (.08, .28):
        name = f'source64-z{z}'
        selected = sorted((r for r in rows if r['case'] == name), key=lambda r: r['partition']['index'])
        values = [dict(point=point,
                       hTT_per_G_ds=np.sum([r['values'][i]['hTT_per_G_ds'] for r in selected], axis=0).tolist(),
                       psi_extra_per_G_ds=sum(r['values'][i]['psi_extra_per_G_ds'] for r in selected))
                  for i, point in enumerate(POINTS)]
        totals[name] = dict(values=values, source_weight=sum(r['partition']['source_weight'] for r in selected))
    pairs = [(x, y) for z in (.08, .28) for x, y in zip(prior['totals'][f'source48-z{z}']['values'], totals[f'source64-z{z}']['values'])]
    changes = dict(tensor=max(float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])) for x, y in pairs),
                   trace=max(abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1) for x, y in pairs))
    controls = []
    for z in (.08, .28):
        old = next(r for r in prior['rows'] if r['case'] == f'source48-z{z}' and r['partition']['index'] == 0)
        new = next(r for r in rows if r['case'] == f'control48-z{z}')
        for x, y in zip(old['values'], new['values']):
            controls.extend((float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])),
                             abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1)))
    expected_mass = 2*np.sum(source_grid(64,128)[2])
    mass_error = max(abs(t['source_weight']/expected_mass-1) for t in totals.values())
    gates = dict(source_refinement=all(v < 1e-3 for v in changes.values()),
                 builder_control=max(controls) < 1e-10, mass=bool(mass_error < 1e-14))
    paths = list(prior['sha256'])+['scripts/holographic_bulk_collar_source64.py',
             'scripts/holographic_bulk_source_partition_build.py', 'tests/test_holographic_bulk_source_partition_build.py',
             str(prior_path.relative_to(root))]
    report = dict(rows=rows, totals=totals, changes=changes, gates=gates,
                  builder_error=max(controls), mass_error=float(mass_error),
                  thresholds=dict(refinement=1e-3, builder=1e-10, mass=1e-14),
                  scope='Order48->64 at two radial slices and fixed panel/momentum settings; no integrated-radial or global error guarantee.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(totals=totals, changes=changes, builder_error=max(controls), mass_error=float(mass_error), gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Order64 refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
