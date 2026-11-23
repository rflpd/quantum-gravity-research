"""Retain coarse failures and test source/cutoff refinement near the cap join."""
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_preparation_run import calculate


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-preparation-refine-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = [(f'source{s}-cutoff{q}', dict(source=s, cutoff=float(q)), (.16, .3, .18), 24, False)
            for s, q in ((16, 384), (24, 384), (32, 384), (24, 512))]
    results = {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            results[row['case']] = row
            with (out/(row['case']+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    changes = {}
    for name, low, high in (
        ('source16_to24', 'source16-cutoff384', 'source24-cutoff384'),
        ('source24_to32', 'source24-cutoff384', 'source32-cutoff384'),
        ('cutoff384_to512', 'source24-cutoff384', 'source24-cutoff512')):
        a, b = results[low], results[high]
        changes[name] = dict(tensor=float(np.linalg.norm(np.array(a['tensor'])-b['tensor'])/np.linalg.norm(b['tensor'])),
                             source_trace=abs(a['source_trace']/b['source_trace']-1))
    gates = {name: all(v < 1e-3 for v in change.values()) for name, change in changes.items()}
    gates['inversion'] = all(row['inversion_error'] < 1e-4 for row in results.values())
    paths = ['scripts/holographic_bulk_continuum_preparation_refine.py',
             'scripts/holographic_bulk_continuum_preparation_run.py',
             'scripts/holographic_bulk_continuum_preparation.py',
             'scripts/holographic_bulk_continuum_collar.py']
    report = dict(results=results, changes=changes, gates=gates,
                  thresholds=dict(refinement=1e-3, inversion=1e-4),
                  scope='Separate refinements at one cap-transition point; not global accuracy or total metric.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(changes=changes, gates=gates)), flush=True)
    if not all(gates.values()):
        raise SystemExit('Refinement gate failed; evidence retained.')


if __name__ == '__main__':
    main()
