"""Controlled same-input driver comparison; not a model convergence test."""
import argparse
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import threading
import time

import numpy as np
import scipy
from scipy.linalg import lstsq

import sgb_coefficient_angular_sequence as solver
from sgb_fit_stage_audit import fingerprint

OUT = solver.ROOT/'data/derived/sgb-solver-driver-audit-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify:
        report = json.loads((OUT/'report.json').read_text())
        for relative, expected in report['hashes'].items():
            assert solver.hashes([solver.ROOT/relative])[relative] == expected
        arrays = np.load(OUT/'solutions.npz')
        for row in report['rows']:
            assert fingerprint(arrays[row['driver']]) == row['coefficient_fingerprint']
        print('Artifact hashes and coefficient fingerprints verified; no solver rerun.')
        return
    OUT.mkdir(parents=True, exist_ok=False)
    solver.BASE = OUT
    state = {}

    def trace(frame, event, arg):
        if frame.f_code is solver.fit.__code__ and event == 'return':
            state.update(frame.f_locals)
        return trace

    sys.settrace(trace)
    try:
        solver.fit((26, False))
    finally:
        sys.settrace(None)
    a = state['design']/state['columns']
    b = state['y']
    input_hashes = dict(a=fingerprint(a), b=fingerprint(b))
    captured = json.loads((solver.ROOT/'data/derived/sgb-fit-stage-audit-v2/run-1/stages.json').read_text())
    assert all(input_hashes[k] == captured['lstsq_calls'][0]['before'][k]['fingerprint'] for k in ('a','b'))
    nt, ne = state['nt'], state['ne']
    basis = [solver.basis_jets(x,u,26,26,state['rp']) for x,u in state['cache']['points'][nt:]]
    local_ops = np.array([[m[i,j] for i,j in solver.COMPONENTS] for m in state['cache']['operators'][nt:]])
    scale = state['scale'][nt:].astype(np.longdouble)
    target = state['target'][nt:].astype(np.longdouble)
    rows, saved, extended_residuals = [], {}, []
    for driver in ('numpy', 'gelsd', 'gelsy'):
        samples = []
        stop = threading.Event()

        def sample_threads():
            while not stop.is_set():
                samples.append(len(list(Path('/proc/self/task').iterdir())))
                stop.wait(.02)

        monitor = threading.Thread(target=sample_threads)
        monitor.start()
        start = time.monotonic()
        try:
            if driver == 'numpy':
                solution, _, rank, singular = np.linalg.lstsq(a,b,rcond=1e-11)
            else:
                solution, _, rank, singular = lstsq(a,b,cond=1e-11,lapack_driver=driver)
        finally:
            stop.set()
            monitor.join()
        elapsed = time.monotonic()-start
        assert dict(a=fingerprint(a),b=fingerprint(b)) == input_hashes
        coefficients = state['null']@(solution/state['columns'])
        saved[driver] = coefficients
        residual = np.array([op.astype(np.longdouble)@(mat.astype(np.longdouble)@coefficients.astype(np.longdouble))
                             for op,mat in zip(local_ops,basis)])-target
        extended_residuals.append(residual)
        row = dict(driver=driver,rank=int(rank),seconds=elapsed,
                   sampled_process_thread_count_range=[min(samples),max(samples)],
                   coefficient_fingerprint=fingerprint(coefficients),
                   coefficient_max_change_from_original_fit=float(np.max(abs(coefficients-state['full']))),
                   normalized_training_l2=float(np.linalg.norm(a@solution-b)),
                   scaled_holdout_max={label:float(np.max(abs(residual[sl]*scale[sl])))
                                       for label,sl in (('interior',slice(0,ne)),('corner',slice(ne,None)))})
        rows.append(row)
        print(json.dumps(row),flush=True)
    pairs = []
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            delta = saved[rows[j]['driver']]-saved[rows[i]['driver']]
            jets = np.array([mat.astype(np.longdouble)@delta.astype(np.longdouble) for mat in basis])
            pairs.append(dict(drivers=[rows[i]['driver'],rows[j]['driver']],
                              coefficient_max_difference=float(np.max(abs(delta))),
                              field_jet_max_difference=np.max(abs(jets.reshape(-1,4,6)),axis=(0,1)).astype(float).tolist(),
                              scaled_residual_max_difference=float(np.max(abs((extended_residuals[j]-extended_residuals[i])*scale)))))
    np.savez(OUT/'solutions.npz',**saved)
    config = io.StringIO()
    with contextlib.redirect_stdout(config):
        np.show_config()
        scipy.show_config()
    paths = [Path(__file__),Path(solver.__file__),solver.ROOT/'scripts/sgb_fit_stage_audit.py',
             OUT/'degree-26.json',OUT/'solutions.npz',solver.ROOT/'data/derived/sgb-fit-stage-audit-v2/run-1/stages.json']
    paths += [solver.ROOT/relative for relative in json.loads((OUT/'degree-26.json').read_text())['hashes']]
    report = dict(rows=rows,pairs=pairs,input_fingerprints=input_hashes,
                  numpy=np.__version__,scipy=scipy.__version__,numeric_config=config.getvalue(),
                  environment={k:os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS')},
                  thread_sampling_scope='Total OS threads during solve, including one monitoring thread. Does not measure active compute threads or BLAS internal settings.',
                  hashes=solver.hashes(paths),
                  scope='Identical normalized inputs verified against prior audit. Different drivers share system libraries; not fully independent implementations. Frozen double cache/basis, extended holdout evaluation. No corrected horizon evaluation or metric qualification.')
    (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
