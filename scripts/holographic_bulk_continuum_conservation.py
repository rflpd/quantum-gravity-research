"""Differentiate scalar stress and combine with measured preparation divergence."""
import hashlib
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from holographic_bulk_continuum_collar import ContinuumCollar


def calculate(case):
    calc = ContinuumCollar(**case['config'])
    point = np.array(case['point'])
    z = point[0]
    tensor, square = calc.stress(*point)
    scale = np.linalg.norm(case['expected_divergence'])
    rows = []
    for prep in case['ward']:
        step = prep['step']
        derivative = np.zeros(3)
        laplacian = 0.
        radial = 0.
        for axis in range(3):
            delta = np.eye(3)[axis]*step
            plus, sp = calc.stress(*(point+delta))
            minus, sm = calc.stress(*(point-delta))
            derivative += (plus[axis]-minus[axis])/(2*step)
            laplacian += (sp-2*square+sm)/step**2
            if axis == 0:
                radial = (sp-sm)/(2*step)
        measured = z**4*derivative-z**3*tensor[0]
        measured[0] += z**3*np.trace(tensor)
        total = measured+prep['measured']
        trace = z*z*np.trace(tensor)
        expected_trace = -(z*z*laplacian-z*radial-3*square)/4+case['source_trace']
        rows.append(dict(step=step, scalar_divergence=measured.tolist(),
                         total_divergence=total.tolist(), relative_total=float(np.linalg.norm(total)/scale),
                         trace=float(trace), expected_trace=float(expected_trace),
                         relative_trace=float(abs(trace-expected_trace)/max(abs(trace), abs(expected_trace), 1e-20))))
    return dict(case=case['case'], point=point.tolist(), rows=rows)


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/holographic-bulk-continuum-preparation-v1/report.json'
    inputs = json.loads(source.read_text())
    out = root/'data/derived/holographic-bulk-continuum-conservation-v1'
    out.mkdir(parents=True, exist_ok=False)
    results = []
    jobs = [case for case in inputs['results'].values() if 'ward' in case]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for future in as_completed([pool.submit(calculate, case) for case in jobs]):
            row = future.result()
            results.append(row)
            with (out/(row['case']+'.json')).open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    total = max(r['relative_total'] for case in results for r in case['rows'])
    trace = max(r['relative_trace'] for case in results for r in case['rows'])
    paths = ['scripts/holographic_bulk_continuum_conservation.py',
             'scripts/holographic_bulk_continuum_collar.py', str(source.relative_to(root))]
    report = dict(results=results, max_total_divergence=total, max_trace_error=trace,
                  gates=dict(conservation=bool(total < 1e-3), trace=bool(trace < 1e-4)),
                  thresholds=dict(conservation=1e-3, trace=1e-4),
                  scope='Measured finite-difference scalar plus preparation divergence at sampled points; no global bound.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(dict(max_total_divergence=total, max_trace_error=trace, gates=report['gates'])), flush=True)
    if not all(report['gates'].values()):
        raise SystemExit('Conservation/trace gate failed; evidence retained.')


if __name__ == '__main__':
    main()
