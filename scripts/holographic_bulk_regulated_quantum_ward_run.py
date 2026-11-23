"""Checkpoint the actual-source radial Ward projection; preserve failed gates."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from holographic_bulk_regulated_quantum_ward import calculate


def main():
    root = Path(__file__).resolve().parents[1]
    output = root / 'data/derived/holographic-bulk-regulated-quantum-ward-v1'
    output.mkdir(parents=True, exist_ok=False)
    cases = []
    with ProcessPoolExecutor(max_workers=2) as pool:
        for case in pool.map(calculate, (24, 36)):
            cases.append(case)
            with (output / f"radial-{case['radial_order']}.json").open('x') as stream:
                json.dump(case, stream, indent=2, allow_nan=False)
            print(json.dumps(case, allow_nan=False), flush=True)
    balance = max(v for c in cases for row in c['rows'] for v in row['relative_balance'])
    refinement = max(
        abs(a[key] - b[key]) / max(abs(a[key]), abs(b[key]), 1e-14)
        for a, b in zip(cases[0]['rows'], cases[1]['rows'])
        for key in ('Tzz', 'Txx_plus_Tyy', 'Ar')
    )
    inputs = [
        'scripts/holographic_bulk_regulated_quantum_ward.py',
        'scripts/holographic_bulk_regulated_quantum_ward_run.py',
        'scripts/holographic_bulk_collar_smear_transport.py',
        'scripts/holographic_bulk_metric.py',
        'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_radial_source_contraction.py',
        'tests/test_holographic_bulk_regulated_quantum_ward.py',
        'docs/holographic_bulk_regulated_quantum_ward_protocol_20261015.md',
    ]
    report = dict(
        cases=cases, max_relative_balance=balance,
        max_radial_refinement=refinement,
        gates=dict(radial_balance=bool(balance < 1e-3), radial_refinement=bool(refinement < 1e-3)),
        scope='Spatially integrated radial projection only; no full tensor or gravity solve.',
        sha256={name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in inputs},
    )
    with (output / 'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report['gates']), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Scientific gate failed; report retained.')


if __name__ == '__main__':
    main()
