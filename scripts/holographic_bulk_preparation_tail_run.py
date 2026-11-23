"""Construct actual preparation stress and corrected trace forcing."""
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from holographic_bulk_preparation_tail import TailContraction


def calculate(job):
    z, order = job
    calc = TailContraction(source=8, size=129)
    tensor, source_trace = calc.preparation_tensor(z, order)
    return z, order, tensor, source_trace


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-preparation-tail-v1'
    out.mkdir(parents=True, exist_ok=False)
    jobs = [(z, order) for z in (0., .03, .16, .28) for order in (24, 36)]
    rows, arrays = [], {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        for z, order, tensor, source_trace in pool.map(calculate, jobs):
            name = f'z{z:.2f}-order{order}'
            target = out/(name+'.npz')
            with target.open('xb') as stream:
                np.savez_compressed(stream, Tzz=tensor[0], Tzx_over_z=tensor[1],
                                    Tzy_over_z=tensor[2], scalar_source_trace=source_trace,
                                    extra_trace=source_trace+z*z*tensor[0])
            arrays[(z, order)] = tensor
            row = dict(z=z, order=order, tensor_component_max=np.max(abs(tensor), axis=(1, 2)).tolist(),
                       scalar_source_trace_max=float(np.max(abs(source_trace))),
                       preparation_trace_max=float(np.max(abs(z*z*tensor[0]))),
                       extra_trace_max=float(np.max(abs(source_trace+z*z*tensor[0]))),
                       artifact=name+'.npz', sha256=hashlib.sha256(target.read_bytes()).hexdigest())
            rows.append(row)
            print(json.dumps(row), flush=True)
    refinement = max(float(np.max(abs(arrays[(z, 24)]-arrays[(z, 36)]))/max(np.max(abs(arrays[(z, 36)])), 1e-14))
                     for z in (0., .03, .16, .28))
    paths = ['scripts/holographic_bulk_preparation_tail.py', 'scripts/holographic_bulk_preparation_tail_run.py',
             'scripts/holographic_bulk_local_quantum_ward.py', 'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_collar_smear_transport.py', 'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py', 'tests/test_holographic_bulk_preparation_tail.py']
    report = dict(rows=rows, radial_refinement=refinement, threshold=1e-6, passed=bool(refinement < 1e-6),
                  config=dict(source=8, size=129, length=10., epsilon=.04, radius=.4),
                  scope='Finite-grid actual tail tensor; z=0 rows are boundary limits, not a bulk point.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not report['passed']:
        raise SystemExit('Tail quadrature gate failed; report retained.')


if __name__ == '__main__':
    main()
