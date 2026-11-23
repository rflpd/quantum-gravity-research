"""Refine actual-source H3 trace amplitudes with aligned box extensions."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_trace_green import radial_slice, OBSERVATIONS


def aligned_length(size, reference_size=257, reference_length=10.):
    if size % 2 != 1 or reference_size % 2 != 1:
        raise ValueError('Aligned boxes require odd grids.')
    return reference_length*size/reference_size


def relative_change(first, second):
    return max(abs(a-b)/max(abs(a), abs(b), 1e-14)
               for key in ('scalar', 'preparation', 'total')
               for a, b in zip(first[key], second[key]))


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-trace-green-refinement-v1'
    out.mkdir(parents=True, exist_ok=False)
    configurations = {
        'baseline': (8, dict(source=16, size=257, length=10.)),
        'source': (8, dict(source=24, size=257, length=10.)),
        'spatial': (8, dict(source=16, size=385, length=10.)),
        'box20': (8, dict(source=16, size=515, length=aligned_length(515))),
        'box30': (8, dict(source=16, size=771, length=aligned_length(771))),
        'radial': (12, dict(source=16, size=257, length=10.)),
    }
    jobs = []
    for name, (order, config) in configurations.items():
        nodes, weights = leggauss(order)
        for segment, (lo, hi) in enumerate(((0., .2), (.2, .4))):
            for index, (s, measure) in enumerate(zip(lo+(nodes+1)*(hi-lo)/2, weights*(hi-lo)/2)):
                jobs.append((name, segment*order+index, float(s), float(measure), config))
    rows = []
    with ProcessPoolExecutor(max_workers=16) as pool:
        pending = [pool.submit(radial_slice, job) for job in jobs]
        for future in as_completed(pending):
            row = future.result()
            rows.append(row)
            with (out/f"{row['case']}-{row['index']:02d}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f"Checkpoint {len(rows)}/{len(jobs)}: {row['case']} {row['index']}", flush=True)
    cases = {}
    for name in configurations:
        selected = sorted((r for r in rows if r['case'] == name), key=lambda r: r['index'])
        cases[name] = {key: [float(sum(r['values'][i][key] for r in selected)) for i in range(len(OBSERVATIONS))]
                       for key in ('scalar', 'preparation', 'total')}
    changes = {name: relative_change(cases[name], cases['baseline'])
               for name in ('source', 'spatial', 'radial', 'box20')}
    changes['box20_to_30'] = relative_change(cases['box20'], cases['box30'])
    old_path = root/'data/derived/holographic-bulk-trace-green-v1/report.json'
    old = json.loads(old_path.read_text())
    paths = ['scripts/holographic_bulk_trace_green_refine.py', 'scripts/holographic_bulk_trace_green.py',
             'scripts/holographic_bulk_preparation_tail.py', 'scripts/holographic_bulk_local_quantum_ward.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py', 'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             str(old_path.relative_to(root)), 'tests/test_holographic_bulk_trace_green_refine.py']
    report = dict(observations=OBSERVATIONS, configurations=configurations, cases=cases, changes=changes,
                  source8_to_16=relative_change(old['cases']['spatial'], cases['baseline']),
                  threshold=1e-3, gates={name: bool(change < 1e-3) for name, change in changes.items()},
                  scope='Separate refinements; no joint finest-source/finest-grid/large-box calculation.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Refinement failure retained; inspect later box change separately.')


if __name__ == '__main__':
    main()
