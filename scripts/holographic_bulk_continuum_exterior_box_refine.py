"""Retain failed size30 overlap, test larger aligned boxes without fitting."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from holographic_bulk_continuum_exterior_supplement import periodic_point


def calculate(size):
    return periodic_point(size, 10*size/257)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-continuum-exterior-box-v1'
    out.mkdir(parents=True, exist_ok=False)
    original_path = root/'data/derived/holographic-bulk-continuum-exterior-v1/report.json'
    supplement_path = root/'data/derived/holographic-bulk-continuum-exterior-supplement-v1/report.json'
    original = json.loads(original_path.read_text())
    supplement = json.loads(supplement_path.read_text())
    reference = np.array(next(r['tensor'] for r in original['rows'] if r['case'] == 'baseline' and r['point'] == [.8, .3, .4]))
    previous = next(r['relative_to_continuum'] for r in supplement['rows'] if r.get('size') == 771)
    rows = []
    with ProcessPoolExecutor(max_workers=2) as pool:
        for future in as_completed([pool.submit(calculate, size) for size in (1029, 1285)]):
            row = future.result()
            row['relative_to_continuum'] = float(np.linalg.norm(np.array(row['tensor'])-reference)/np.linalg.norm(reference))
            rows.append(row)
            with (out/f"box-{row['size']}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    rows.sort(key=lambda r: r['size'])
    gates = dict(final_overlap=bool(rows[-1]['relative_to_continuum'] < 1e-3),
                 decreasing=bool(rows[-1]['relative_to_continuum'] < rows[0]['relative_to_continuum'] < previous))
    paths = [Path(__file__), root/'scripts/holographic_bulk_continuum_exterior_supplement.py', original_path, supplement_path]
    report = dict(rows=rows, previous_box30_error=previous, threshold=1e-3, gates=gates,
                  scope='Single finite-depth point overlap only; no uniform infinite-box error bound.',
                  sha256={str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not all(gates.values()):
        raise SystemExit('Further overlap refinement failed; report retained.')


if __name__ == '__main__':
    main()
