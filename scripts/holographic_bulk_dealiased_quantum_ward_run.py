"""Checkpoint aliasing diagnosis without changing frozen baseline inputs."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from holographic_bulk_dealiased_quantum_ward import calculate


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-dealiased-quantum-ward-v1'
    out.mkdir(parents=True, exist_ok=False)
    cases = []
    with ProcessPoolExecutor(max_workers=2) as pool:
        for case in pool.map(calculate, [dict(source=8, size=129), dict(source=8, size=257)]):
            cases.append(case)
            with (out/f"grid-{case['config']['size']}.json").open('x') as stream:
                json.dump(case, stream, indent=2, allow_nan=False)
            print(json.dumps(case), flush=True)
    maximum = max(v for case in cases for row in case['rows'] for v in row['dealiased_relative'])
    paths = ['scripts/holographic_bulk_dealiased_quantum_ward.py',
             'scripts/holographic_bulk_dealiased_quantum_ward_run.py',
             'scripts/holographic_bulk_local_quantum_ward.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_dealiased_quantum_ward.py']
    report = dict(cases=cases, max_relative=maximum, threshold=1e-6, passed=bool(maximum < 1e-6),
                  scope='Finite-grid aliasing diagnosis; no source/domain/regulator convergence or gravity.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not report['passed']:
        raise SystemExit('Dealiased conservation gate failed; report retained.')


if __name__ == '__main__':
    main()
