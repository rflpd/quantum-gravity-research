"""Source-order refinement at fixed fine panels, partitioned without renormalization."""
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
from holographic_bulk_source_partition import partition


def calculate(job):
    name, s, order, source, index, count = job
    started = time.monotonic()
    calc = BlasContinuumPlane(source=source, cutoff=384.)
    part = partition(calc, index, count)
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
    prior_path = root/'data/derived/holographic-bulk-collar-panel-probe-v1/report.json'
    prior = json.loads(prior_path.read_text())
    out = root/'data/derived/holographic-bulk-collar-source-probe-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = [(f'source{source}-z{z}', z, 7, source, i, 4)
            for source in (24, 32, 48) for z in (.08, .28) for i in range(4)]
    rows = []
    with ProcessPoolExecutor(max_workers=24) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/(row['case']+'-part'+str(row['partition']['index'])+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Completed {len(rows)}/{len(jobs)}: {row['case']} part{row['partition']['index']}", flush=True)
    totals = {}
    for source in (24, 32, 48):
        for z in (.08, .28):
            name = f'source{source}-z{z}'
            selected = sorted((r for r in rows if r['case'] == name), key=lambda r: r['partition']['index'])
            values = [dict(point=point,
                           hTT_per_G_ds=np.sum([r['values'][i]['hTT_per_G_ds'] for r in selected], axis=0).tolist(),
                           psi_extra_per_G_ds=sum(r['values'][i]['psi_extra_per_G_ds'] for r in selected))
                      for i, point in enumerate(POINTS)]
            totals[name] = dict(values=values, source_weight=sum(r['partition']['source_weight'] for r in selected))
    changes = {}
    for low, high in ((24, 32), (32, 48)):
        pairs = [(x, y) for z in (.08, .28) for x, y in zip(totals[f'source{low}-z{z}']['values'], totals[f'source{high}-z{z}']['values'])]
        changes[f'source{low}_to{high}'] = dict(
            tensor=max(float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])) for x, y in pairs),
            trace=max(abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1) for x, y in pairs))
    pairs = [(x, y) for z in (.08, .28) for x, y in zip(prior['results'][f'source24-z{z}']['values'], totals[f'source24-z{z}']['values'])]
    matched = max(float(np.linalg.norm(np.array(x['hTT_per_G_ds'])-y['hTT_per_G_ds'])/np.linalg.norm(y['hTT_per_G_ds'])) for x, y in pairs)
    matched_trace = max(abs(x['psi_extra_per_G_ds']/y['psi_extra_per_G_ds']-1) for x, y in pairs)
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    gates['partition_match'] = bool(max(matched, matched_trace) < 1e-10)
    paths = list(prior['sha256'])+['scripts/holographic_bulk_collar_source_probe.py',
             'scripts/holographic_bulk_source_partition.py', 'tests/test_holographic_bulk_source_partition.py',
             str(prior_path.relative_to(root))]
    report = dict(rows=rows, totals=totals, changes=changes, gates=gates,
                  partition_match=dict(tensor=matched, trace=matched_trace),
                  thresholds=dict(refinement=1e-3, partition=1e-10),
                  scope='Source-order checks at two radial slices, fine panels and fixed momentum resolution. Per-part cancellation figures are not cancellation ratios of the total source. No full integral.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(totals=totals, changes=changes, partition_match=report['partition_match'], gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Source refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
