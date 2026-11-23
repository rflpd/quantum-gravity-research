"""Provisional exterior Einstein response of the extra physical trace alone."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from holographic_bulk_trace_source_fast import TraceSource
from holographic_bulk_trace_green import green_times_four_pi, OBSERVATIONS
from holographic_bulk_trace_green_hessian import hessian_minus_metric


def calculate(job):
    index, s, ds = job
    calc = TraceSource(source=16, size=257, length=10.)
    scalar, preparation = calc.traces(s)
    source = scalar+preparation
    xx, yy = np.meshgrid(calc.xy, calc.xy, indexing='ij')
    values = []
    factor = ds*calc.d**2/s**3
    for z, x, y in OBSERVATIONS:
        kernel = green_times_four_pi(z, x, y, s, xx, yy)
        hessian = hessian_minus_metric(z, x, y, s, xx, yy)
        psi = -factor*np.sum(kernel*source)
        einstein = factor*np.einsum('abij,ij->ab', hessian, source)
        values.append(dict(psi_over_G=float(psi), einstein_over_G=einstein.tolist()))
    return dict(index=index, s=s, measure=ds, values=values)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-trace-einstein-v1'
    out.mkdir(parents=True, exist_ok=False)
    reference_dir = root/'data/derived/holographic-bulk-trace-green-refinement-v1'
    reference_paths = [reference_dir/f'baseline-{i:02d}.json' for i in range(16)]
    reference = [json.loads(p.read_text()) for p in reference_paths]
    nodes, weights = leggauss(8)
    jobs = [(segment*8+i, float(lo+(node+1)*(hi-lo)/2), float(w*(hi-lo)/2))
            for segment, (lo, hi) in enumerate(((0., .2), (.2, .4)))
            for i, (node, w) in enumerate(zip(nodes, weights))]
    rows = []
    with ProcessPoolExecutor(max_workers=4) as pool:
        for future in as_completed([pool.submit(calculate, job) for job in jobs]):
            row = future.result()
            rows.append(row)
            with (out/f"slice-{row['index']:02d}.json").open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(f'Einstein response checkpoint {len(rows)}/16', flush=True)
    rows.sort(key=lambda r: r['index'])
    results = []
    for i, point in enumerate(OBSERVATIONS):
        psi = sum(row['values'][i]['psi_over_G'] for row in rows)
        original = sum(row['values'][i]['total'] for row in reference)
        E = sum(np.array(row['values'][i]['einstein_over_G']) for row in rows)
        results.append(dict(point=point, psi_over_G=psi, einstein_over_G=E.tolist(),
                            scalar_agreement=abs(psi-original)/max(abs(original), 1e-14),
                            relative_tensor_trace=float(abs(np.trace(E))/max(np.max(abs(E)), 1e-14))))
    gate = all(r['scalar_agreement'] < 1e-10 and r['relative_tensor_trace'] < 1e-10 for r in results)
    paths = [Path(__file__), root/'scripts/holographic_bulk_trace_source_fast.py',
             root/'scripts/holographic_bulk_trace_green_hessian.py', root/'scripts/holographic_bulk_trace_green.py',
             root/'docs/holographic_bulk_trace_green_hessian_argument_20261015.md', *reference_paths]
    report = dict(results=results, passed=bool(gate), threshold=1e-10,
                  scope='Only E[2 psi_extra g]/G outside collar; provisional box10 amplitudes, not full Einstein response.',
                  sha256={str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    print(json.dumps(report), flush=True)
    if not gate:
        raise SystemExit('Einstein trace/scalar equivalence gate failed; report retained.')


if __name__ == '__main__':
    main()
