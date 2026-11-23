"""Spatially panelled collar response with integrated radial/spatial gates."""
import hashlib
import json
import os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_collar_panel_probe import calculate as probe
from holographic_bulk_radial_source_contraction import grid
from holographic_bulk_collar_response_run import POINTS


def calculate(job):
    name, index, s, ds, order = job
    row = probe((name, s, order, 16))
    row.update(index=index, ds=ds)
    return row


def main():
    root = Path(__file__).resolve().parents[1]
    prerequisite = root/'data/derived/holographic-bulk-collar-panel-probe-v1/report.json'
    prior = json.loads(prerequisite.read_text())
    if not all(prior['gates'][name] for name in ('order5_to7', 'source16_to24')):
        raise SystemExit('Fine-panel/source prerequisite failed; inspect probe before integration.')
    out = root/'data/derived/holographic-bulk-collar-panel-integral-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = []
    for name, spatial, radial in (('baseline', 5, 4), ('radial', 5, 6), ('spatial', 7, 6)):
        radii, weights = grid((0., .02, .08, .2, .4), [radial]*4)
        jobs.extend((name, i, float(s), float(ds), spatial) for i, (s, ds) in enumerate(zip(radii, weights)))
    rows = []
    workers = min(32, os.cpu_count() or 1)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/f"{row['case']}-{row['index']:02d}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Completed {len(rows)}/{len(jobs)}: {row['case']}-{row['index']}", flush=True)
    totals = {}
    for name in ('baseline', 'radial', 'spatial'):
        selected = sorted((r for r in rows if r['case'] == name), key=lambda r: r['index'])
        values = []
        for i, point in enumerate(POINTS):
            tensor = np.sum([r['ds']*np.array(r['values'][i]['hTT_per_G_ds']) for r in selected], axis=0)
            trace = sum(r['ds']*r['values'][i]['psi_extra_per_G_ds'] for r in selected)
            absolute = sum(r['ds']*r['values'][i]['tensor_absolute_integral'] for r in selected)
            values.append(dict(point=point, hTT_over_G=tensor.tolist(), psi_extra_over_G=trace,
                               tensor_absolute_integral=absolute, tensor_cancellation=absolute/np.linalg.norm(tensor)))
        totals[name] = values
    changes = {}
    for name, low, high in (('radial', 'baseline', 'radial'), ('spatial', 'radial', 'spatial')):
        pairs = list(zip(totals[low], totals[high]))
        changes[name] = dict(tensor=max(float(np.linalg.norm(np.array(a['hTT_over_G'])-b['hTT_over_G'])/np.linalg.norm(b['hTT_over_G'])) for a, b in pairs),
                             trace=max(abs(a['psi_extra_over_G']/b['psi_extra_over_G']-1) for a, b in pairs))
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    paths = list(prior['sha256'])+['scripts/holographic_bulk_collar_panel_integral.py', str(prerequisite.relative_to(root))]
    report = dict(rows=rows, totals=totals, changes=changes, gates=gates, threshold=1e-3, workers=workers,
                  scope='Collar s(0,.4),x/y[-2,2] only. Integrated quadrature checks, not full metric, spatial-tail bound, global source convergence or entropy.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(totals=totals, changes=changes, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Integrated panel refinement failed; evidence retained.')


if __name__ == '__main__':
    main()
