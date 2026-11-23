"""Retain two isolated fit runs and fingerprint their intermediate arrays."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
import scipy

import sgb_coefficient_angular_sequence as solver

OUT = solver.ROOT / 'data/derived/sgb-fit-stage-audit-v1'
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

    sys.settrace(trace)
    try:
        solver.fit((26, False))
    finally:
        sys.settrace(None)
    report = dict(stages=captured, numpy=np.__version__, scipy=scipy.__version__,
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
    return dict(stage_matches=matching,
                first_differing_stage=next((k for k in STAGES if not matching[k]), None),
                repeat_coefficient_max_change=float(np.max(abs(solutions[0]['coefficients']-solutions[1]['coefficients']))),
                repeat_residual_max_change=float(np.max(abs(solutions[0]['residual']-solutions[1]['residual']))),
                comparisons=comparisons,
                hashes=solver.hashes([Path(__file__), reference]+[OUT/run/name for run in ('run-1', 'run-2') for name in ('stages.json', 'solution.npz', 'degree-26.json')]),
                limitation='Two isolated runs only. Historical failed replay has no stage arrays; agreement here cannot erase or localize that failure. No scientific discovery.')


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
