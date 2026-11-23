"""Capture solve intermediates on a retained instrumented replay."""
import hashlib
import inspect
import json
from pathlib import Path
from unittest.mock import patch
import numpy as np
import sgb_refined_precondition_fit as fit
from sgb_rotating_clustered import compare

ROOT = fit.prior.ROOT
OUT = ROOT/'data/derived/sgb-refined-solve-capture-v1'


def main():
    OUT.mkdir(parents=True,exist_ok=False)
    original = np.linalg.lstsq
    captured = {}
    def solve(A,y,rcond):
        caller = inspect.currentframe().f_back
        assert caller.f_code.co_filename==fit.prior.__file__
        state = caller.f_locals
        result = original(A,y,rcond=rcond)
        solution = result[0]
        norms = state['norms']
        scores = np.max(abs((A@solution-y).reshape(-1,8)*norms),axis=1)
        nt = state['nt']
        selected = sorted(set(np.argsort(scores)[-6:].tolist()+[0,nt//2,nt-1,nt,nt+107,nt+108,len(scores)-1]))
        expanded = np.concatenate((state['expanded'][:nt],state['extra']['expanded']))
        scale = np.concatenate((state['scale'][:nt],state['extra_scale']))
        target = np.concatenate((state['target'][:nt],state['extra']['targets']))
        points = np.concatenate((state['cache']['points'][:nt],state['extra']['points']))
        indices = np.array(selected)
        captured.update(solution=solution,columns=state['columns'],transform=state['null'],norms=norms,
                        selected=indices,points=points[indices],expanded=expanded[indices],scale=scale[indices],target=target[indices],
                        solver_matrix=A.reshape(-1,8,A.shape[1])[indices],solver_rhs=y.reshape(-1,8)[indices],
                        holdout_expanded=state['expanded'][nt:],holdout_scale=state['scale'][nt:],holdout_target=state['target'][nt:],
                        holdout_points=state['cache']['points'][nt:])
        del caller
        return result
    with patch.object(np.linalg,'lstsq',solve):
        observed = fit.compute()
    try:
        compare(json.loads((fit.OUT/'report.json').read_text()),observed)
        failure = None
    except AssertionError as exc:
        failure = str(exc)
    captured['parameters'] = np.array(observed['rows'][0]['parameters'])
    path = OUT/'intermediates.npz'
    np.savez_compressed(path,**captured)
    report = dict(replay_passed=failure is None,replay_failure=failure,observed=observed,
                  selection='Six largest scaled emitted training residuals, plus fixed first/middle/last original and added coverage controls; all41 held-out points separately retained.',
                  selected=captured['selected'].tolist(),array_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  hashes={str(Path(__file__).relative_to(ROOT)):hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
                  scope='Instrumented replay captures exact solver input rows, solution, column scales and recovery map. Does not replace any original fit or failed replay.')
    (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='observed'},indent=2))


if __name__=='__main__':
    main()
