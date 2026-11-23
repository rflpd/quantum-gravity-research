"""Paired fit using coefficient-norm orthonormalized factored coordinates."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch
import numpy as np
from scipy.linalg import null_space,qr,solve_triangular
import sgb_factored_fit as prior
from sgb_factored_map import constraints
from sgb_rotating_clustered import compare

OUT = prior.ROOT/'data/derived/sgb-factored-precondition-v1'


def compute():
    mapping,boundary = constraints(.85,26,30)
    null = null_space(boundary,rcond=1e-11)
    Q,R = qr(mapping@null,mode='economic')
    transformed = solve_triangular(R.T,null.T,lower=True).T
    mapped = mapping@transformed
    audit = dict(map_error=float(np.max(abs(mapped-Q))),
                 gram_error=float(np.max(abs(mapped.T@mapped-np.eye(mapped.shape[1])))),
                 constraint_error=float(np.max(abs(boundary@transformed))),
                 span_error=float(np.max(abs(transformed-null@(null.T@transformed)))),
                 free=transformed.shape[1])
    assert audit['free']==1543
    assert max(v for k,v in audit.items() if k!='free')<1e-8
    def replacement(matrix,rcond):
        assert rcond==1e-11 and np.array_equal(matrix,boundary)
        return transformed
    # Reuse the unchanged fit assembly and frozen added expansion; no prior writes.
    with patch.object(prior,'null_space',replacement):
        report = prior.compute(True)
    report['preconditioner'] = audit
    report['hashes'].update(prior.hashes([Path(__file__),prior.OUT/'report.json']))
    report['scope'] = 'Only allowed-coordinate preconditioning changed relative to factored degree26. Same assembly, weights, rows and rcond. Parameters remain native factored; no horizon corrections, convergence or physical qualification.'
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    if args.verify:
        try:
            compare(json.loads((OUT/'report.json').read_text()),report)
            failure = None
        except AssertionError as exc:
            failure = str(exc)
        with (OUT/'replay.json').open('x') as stream:
            stream.write(json.dumps(dict(passed=failure is None,failure=failure,observed=report),indent=2)+'\n')
        print('Preconditioned replay '+('passed' if failure is None else 'FAILED: '+failure),flush=True)
        if failure is not None:
            raise SystemExit(1)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(preconditioner=report['preconditioner'],fit={k:v for k,v in report['rows'][0].items() if k!='parameters'}),indent=2))


if __name__=='__main__':
    main()
