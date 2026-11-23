"""Separate amplitude refinement from Ward cancellation at fixed regulator."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from holographic_bulk_regulated_quantum_ward import calculate


def run(config):
    return calculate(**config)


def main():
    root = Path(__file__).resolve().parents[1]
    baseline_path = root / 'data/derived/holographic-bulk-regulated-quantum-ward-v1/report.json'
    baseline = json.loads(baseline_path.read_text())['cases'][1]
    output = root / 'data/derived/holographic-bulk-regulated-quantum-ward-refinement-v1'
    output.mkdir(parents=True, exist_ok=False)
    configs = [dict(radial_order=36, source=24), dict(radial_order=36, size=1537),
               dict(radial_order=36, korder=96)]
    results = []
    with ProcessPoolExecutor(max_workers=3) as pool:
        for name, case in zip(('source', 'spatial', 'momentum'), pool.map(run, configs)):
            changes = {key: max(abs(a[key]-b[key])/max(abs(a[key]), abs(b[key]), 1e-14)
                               for a, b in zip(baseline['rows'], case['rows']))
                       for key in ('Tzz', 'Txx_plus_Tyy', 'Ar')}
            balance = max(v for row in case['rows'] for v in row['relative_balance'])
            result = dict(name=name, case=case, changes=changes, max_balance=balance,
                          passed=bool(max(changes.values()) < 1e-3 and balance < 1e-3))
            with (output / (name + '.json')).open('x') as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
            results.append(result)
            print(json.dumps({k: v for k, v in result.items() if k != 'case'}), flush=True)
    paths = [baseline_path, Path(__file__), root / 'scripts/holographic_bulk_regulated_quantum_ward.py']
    report = dict(results=results, threshold=1e-3,
                  omitted_vertex_relative_residual=1.0,
                  omission_scope='Algebraic normalization control, not an independent numerical run.',
                  limitations='No box/regulator limit, pointwise tensor conservation or gravitational inverse.',
                  sha256={str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    with (output / 'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not all(r['passed'] for r in results):
        raise SystemExit('Refinement gate failed; report retained.')


if __name__ == '__main__':
    main()
