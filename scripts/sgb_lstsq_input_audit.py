"""Retain two isolated fit runs and fingerprint their intermediate arrays."""
import argparse
import contextlib
import io
import platform
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy

import sgb_coefficient_angular_sequence as solver

OUT = solver.ROOT / 'data/derived/sgb-fit-stage-audit-v2'
STAGES = ('constraints', 'null', 'op', 'target', 'scale', 'mat', 'rhs',
          'native_norms', 'norms', 'design', 'y', 'columns', 'solution',
          'sv', 'full', 'residual')


def fingerprint(value):
    array = np.ascontiguousarray(value)
    return dict(shape=list(array.shape), dtype=str(array.dtype),
                sha256=hashlib.sha256(array.tobytes()).hexdigest())


def worker(run):
    destination = OUT / run
    destination.mkdir(parents=True, exist_ok=False)
    solver.BASE = destination
    captured = {}

    # Observe the existing implementation without duplicating its solver math.
    def trace(frame, event, arg):
        if frame.f_code is solver.fit.__code__ and event == 'return':
            captured.update({name: fingerprint(frame.f_locals[name]) for name in STAGES})
            np.savez(destination / 'solution.npz',
                     coefficients=frame.f_locals['full'], residual=frame.f_locals['residual'])
        return trace

    original_lstsq = np.linalg.lstsq
    calls = []

    def layout(array):
        return dict(fingerprint=fingerprint(array), strides=list(array.strides),
                    c_contiguous=bool(array.flags.c_contiguous),
                    f_contiguous=bool(array.flags.f_contiguous),
                    aligned=bool(array.flags.aligned),
                    address_mod64=int(array.ctypes.data % 64))

    def audited_lstsq(a, b, rcond=None):
        before = dict(a=layout(a), b=layout(b), rcond=rcond)
        result = original_lstsq(a, b, rcond=rcond)
        calls.append(dict(before=before, after=dict(a=layout(a), b=layout(b)),
                          solution=fingerprint(result[0]), rank=int(result[2]),
                          singular_values=fingerprint(result[3])))
        return result

    np.linalg.lstsq = audited_lstsq
    sys.settrace(trace)
    try:
        solver.fit((26, False))
    finally:
        sys.settrace(None)
        np.linalg.lstsq = original_lstsq
    config = io.StringIO()
    with contextlib.redirect_stdout(config):
        np.show_config()
        scipy.show_config()
    libraries = sorted({line.split()[-1] for line in Path('/proc/self/maps').read_text().splitlines()
                        if any(token in line.lower() for token in ('blas', 'lapack', 'mkl'))})
    report = dict(lstsq_calls=calls, numeric_config=config.getvalue(), loaded_libraries=libraries,
                  platform=platform.platform(), machine=platform.machine(), stages=captured, numpy=np.__version__, scipy=scipy.__version__,
                  python=sys.version, threads={k: os.environ.get(k) for k in
                  ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')},
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (destination / 'stages.json').write_text(json.dumps(report, indent=2)+'\n')


def summarize():
    runs = [json.loads((OUT / run / 'stages.json').read_text()) for run in ('run-1', 'run-2')]
    matching = {key: runs[0]['stages'][key] == runs[1]['stages'][key] for key in STAGES}
    solutions = [np.load(OUT / run / 'solution.npz') for run in ('run-1', 'run-2')]
    reference = solver.ROOT / 'data/derived/sgb-coefficient-angular-sequence-v1/degree-26.json'
    saved = json.loads(reference.read_text())['rows'][0]
    comparisons = []
    for run, solution in zip(('run-1', 'run-2'), solutions):
        row = json.loads((OUT / run / 'degree-26.json').read_text())['rows'][0]
        try:
            solver.compare(saved, row)
            error = None
        except AssertionError as exc:
            error = str(exc)
        comparisons.append(dict(run=run, original_row_replay_passed=error is None,
                                first_replay_failure=error,
                                coefficient_max_change=float(np.max(abs(solution['coefficients']-np.array(saved['coefficients'])))),
                                interior_max=row['test_frame_r4_max'],
                                original_interior_max=saved['test_frame_r4_max']))
    assert all(len(r['lstsq_calls']) == 1 for r in runs)
    call1, call2 = [r['lstsq_calls'][0] for r in runs]
    actual_inputs_match = {k: call1['before'][k]['fingerprint'] == call2['before'][k]['fingerprint'] for k in ('a','b')}
    input_layouts = [{k: {field: value for field, value in call['before'][k].items() if field != 'fingerprint'} for k in ('a','b')} for call in (call1,call2)]
    return dict(actual_lstsq_input_values_match=actual_inputs_match,
                actual_lstsq_input_layouts=input_layouts,
                inputs_unchanged=[call['before']['a'] == call['after']['a'] and call['before']['b'] == call['after']['b'] for call in (call1,call2)],
                loaded_libraries=[r['loaded_libraries'] for r in runs],
                stage_matches=matching,
                first_differing_stage=next((k for k in STAGES if not matching[k]), None),
                repeat_coefficient_max_change=float(np.max(abs(solutions[0]['coefficients']-solutions[1]['coefficients']))),
                repeat_residual_max_change=float(np.max(abs(solutions[0]['residual']-solutions[1]['residual']))),
                comparisons=comparisons,
                hashes=solver.hashes([Path(__file__), reference]+[OUT/run/name for run in ('run-1', 'run-2') for name in ('stages.json', 'solution.npz', 'degree-26.json')]),
                limitation='Two isolated instrumented runs; layout and exact lstsq inputs captured. Thread environment recorded, runtime thread count not measured. Historical failed replay remains; no scientific discovery.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--worker', choices=('run-1', 'run-2'))
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.worker:
        worker(args.worker)
        return
    path = OUT / 'report.json'
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
        env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
        for run in ('run-1', 'run-2'):
            with (OUT / (run+'.log')).open('x') as log:
                subprocess.run([sys.executable, __file__, '--worker', run], env=env,
                               stdout=log, stderr=subprocess.STDOUT, check=True)
    report = summarize()
    if args.verify:
        solver.compare(json.loads(path.read_text()), report)
        print('Saved-stage summary verification passed; fits not rerun.')
    else:
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

