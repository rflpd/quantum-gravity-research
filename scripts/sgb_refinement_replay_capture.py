"""Retain one diagnostic reconstruction and localize differences, never select it."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
import sgb_fixed_design_refinement as prior

ROOT = prior.ROOT
OUT = ROOT/'data/derived/sgb-refinement-replay-capture-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check-only',action='store_true')
    args = parser.parse_args()
    if not args.check_only:
        with patch.object(prior,'OUT',OUT),patch.object(sys,'argv',[str(Path(prior.__file__)),'--n','30']):
            prior.main()
    baseline = prior.OUT/'degree-30'
    observed = OUT/'degree-30'
    digest = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    for directory in (baseline,observed):
        metadata = json.loads((directory/'report.json').read_text())
        assert digest(directory/'states.npz')==metadata['array_sha256']
        for name,value in metadata['hashes'].items():
            assert digest(ROOT/name)==value
    checks = {}
    with np.load(baseline/'states.npz') as old,np.load(observed/'states.npz') as new:
        assert set(old.files)==set(new.files)
        for key in old.files:
            a,b = old[key],new[key]
            assert a.shape==b.shape and a.dtype==b.dtype
            different = a!=b
            delta = b.astype(np.longdouble)-a.astype(np.longdouble)
            indices = np.argwhere(different)
            maximum = np.unravel_index(np.argmax(abs(delta)),delta.shape)
            checks[key] = dict(exact=bool(np.array_equal(a,b)),mismatches=int(np.sum(different)),
                               max_absolute_difference=str(np.max(abs(delta))),
                               max_index=[int(v) for v in maximum],
                               original_at_max=str(a[maximum]),observed_at_max=str(b[maximum]),
                               first_indices=indices[:20].tolist(),
                               mismatches_by_step=np.sum(different,axis=1).tolist() if a.ndim==2 else None)
    old_report = json.loads((baseline/'report.json').read_text())
    new_report = json.loads((observed/'report.json').read_text())
    paths = [Path(__file__),Path(prior.__file__),baseline/'states.npz',baseline/'report.json',observed/'states.npz',observed/'report.json']
    report = dict(checks=checks,all_arrays_exact=all(v['exact'] for v in checks.values()),
                  scalar_states_exact=old_report['states']==new_report['states'],
                  hashes={str(p.relative_to(ROOT)):digest(p) for p in paths},
                  scope='One separately retained diagnostic reconstruction. Earlier failed replay arrays were lost; this cannot identify their exact differences or erase that failure. No replacement of baseline or qualified physical result.')
    path = OUT/'comparison.json'
    if args.check_only:
        assert json.loads(path.read_text())==report
        print('Saved diagnostic comparison replay passed',flush=True)
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2),flush=True)


if __name__=='__main__':
    main()
