"""Controlled fit using the fully audited refined coordinate map."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import numpy as np
import sgb_factored_fit as prior
from sgb_factored_map import constraints
from sgb_rotating_clustered import compare

MAP = prior.ROOT/'data/derived/sgb-refined-coordinate-map-v1'
OUT = prior.ROOT/'data/derived/sgb-refined-precondition-fit-v1'


def compute():
    audit = json.loads((MAP/'report.json').read_text())
    assert audit['rounded']['passed'] and audit['gate']==1e-8
    for path,digest in audit['hashes'].items():
        assert hashlib.sha256((prior.ROOT/path).read_bytes()).hexdigest()==digest
    assert hashlib.sha256((MAP/'transform.npz').read_bytes()).hexdigest()==audit['array_sha256']
    transformed = np.load(MAP/'transform.npz')['rounded']
    _,boundary = constraints(.85,26,30)
    assert np.max(abs(boundary@transformed))<1e-8
    def replacement(matrix,rcond):
        assert rcond==1e-11 and np.array_equal(matrix,boundary)
        return transformed
    with patch.object(prior,'null_space',replacement):
        report = prior.compute(True)
    report['preconditioner'] = audit['rounded']
    report['hashes'].update(prior.hashes([Path(__file__),MAP/'report.json',MAP/'transform.npz',prior.OUT/'report.json']))
    report['scope'] = 'Same factored degree26 assembly, weights and points. Only allowed-coordinate map replaced by audited refined coefficient-norm map, rounded to double. Native parameters retained; no convergence or physical qualification.'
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
        print('Refined fit replay '+('passed' if failure is None else 'FAILED: '+failure),flush=True)
        if failure is not None:
            raise SystemExit(1)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report['rows'][0].items() if k!='parameters'},indent=2))


if __name__=='__main__':
    main()
