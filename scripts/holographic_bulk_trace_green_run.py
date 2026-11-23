"""Checkpoint actual-source regular trace convolution and independent refinements."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_trace_green import radial_slice, OBSERVATIONS


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-trace-green-v1'
    out.mkdir(parents=True, exist_ok=False)
    configurations = {
        'baseline': (8, dict(source=8, size=129, length=10.)),
        'radial': (12, dict(source=8, size=129, length=10.)),
        'spatial': (8, dict(source=8, size=257, length=10.)),
        'box': (8, dict(source=8, size=257, length=20.)),
        'source': (8, dict(source=12, size=129, length=10.)),
    }
    jobs = []
    for name, (order, config) in configurations.items():
        nodes, weights = leggauss(order)
        for segment, (lo, hi) in enumerate(((0., .2), (.2, .4))):
            for index, (s, measure) in enumerate(zip(lo+(nodes+1)*(hi-lo)/2, weights*(hi-lo)/2)):
                jobs.append((name, segment*order+index, float(s), float(measure), config))
    rows = []
    with ProcessPoolExecutor(max_workers=8) as pool:
        pending = [pool.submit(radial_slice, job) for job in jobs]
        for future in as_completed(pending):
            row = future.result()
            rows.append(row)
            with (out/f"{row['case']}-{row['index']:02d}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            if len(rows) % 8 == 0:
                print(f'Checkpointed {len(rows)}/{len(jobs)} radial slices', flush=True)
    cases = {}
    for name in configurations:
        selected = sorted((row for row in rows if row['case'] == name), key=lambda r: r['index'])
        cases[name] = {key: [float(sum(row['values'][i][key] for row in selected)) for i in range(len(OBSERVATIONS))]
                       for key in ('scalar', 'preparation', 'total')}
    changes = {name: max(abs(a-b)/max(abs(a), abs(b), 1e-14)
                        for key in ('scalar', 'preparation', 'total')
                        for a, b in zip(cases[name][key], cases['baseline'][key]))
               for name in configurations if name != 'baseline'}
    paths = ['scripts/holographic_bulk_trace_green.py', 'scripts/holographic_bulk_trace_green_run.py',
             'scripts/holographic_bulk_preparation_tail.py', 'scripts/holographic_bulk_local_quantum_ward.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py', 'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_trace_green.py']
    report = dict(observations=OBSERVATIONS, configurations=configurations, cases=cases, changes=changes,
                  threshold=1e-3, gates={name: bool(change < 1e-3) for name, change in changes.items()},
                  scope='psi_extra/G on H3 at exterior-to-collar points; approximate source evaluated with FFT boxes.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Trace convolution refinement failed; results retained.')


if __name__ == '__main__':
    main()
