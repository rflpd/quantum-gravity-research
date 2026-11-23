"""Exclusive, checkpointed production of local Ward checks."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from holographic_bulk_local_quantum_ward import calculate


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-local-quantum-ward-v1'
    out.mkdir(parents=True, exist_ok=False)
    cases = []
    with ProcessPoolExecutor(max_workers=2) as pool:
        for result in pool.map(calculate, [dict(source=8, size=129), dict(source=8, size=257)]):
            cases.append(result)
            with (out/f"grid-{result['config']['size']}.json").open('x') as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
            print(json.dumps(result), flush=True)
    maximum = max(v for row in cases[-1]['rows'] for t in row['tests'] for v in t['component_max_relative'])
    paths = ['scripts/holographic_bulk_local_quantum_ward.py',
             'scripts/holographic_bulk_local_quantum_ward_run.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py']
    report = dict(cases=cases, fine_max_relative=maximum, threshold=1e-3,
                  passed=bool(maximum < 1e-3),
                  scope='Local torus Ward check at fixed source quadrature and regulator; not gravity.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not report['passed']:
        raise SystemExit('Scientific gate failed; report retained.')


if __name__ == '__main__':
    main()
