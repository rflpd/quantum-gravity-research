"""Numerical replay audit preserving the original exact-replay failure."""
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import sys

import sgb_rotating_refinement as experiment


def main():
    target = experiment.OUT/'report.json'
    assert (experiment.OUT/'operators.npz').exists()
    original = json.loads(target.read_text())
    captured = []

    def capture(path, data, *args, **kwargs):
        assert path == target, 'Unexpected write during replay'
        captured.append(json.loads(data))
        return len(data)

    with patch.object(sys,'argv',[str(experiment.__file__)]), patch.object(Path,'write_text',capture):
        experiment.main()
    assert len(captured)==1
    replay = captured[0]
    diffs = []

    def compare(left,right,path='root'):
        assert type(left) is type(right), path
        if isinstance(left,dict):
            assert left.keys()==right.keys(), path
            for key in left:
                compare(left[key],right[key],path+'.'+key)
        elif isinstance(left,list):
            assert len(left)==len(right), path
            for i,(a,b) in enumerate(zip(left,right)):
                compare(a,b,path+f'[{i}]')
        elif isinstance(left,float):
            delta=abs(left-right)
            tolerance=1e-10+1e-8*abs(left)
            assert delta<=tolerance, (path,left,right,tolerance)
            if delta:
                diffs.append(dict(path=path,absolute_difference=delta,tolerance=tolerance))
        else:
            assert left==right, path

    compare(original,replay)
    report = dict(exact_replay_passed=original==replay,numerical_replay_passed=True,
                  atol=1e-10,rtol=1e-8,differences=diffs,
                  original_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                  verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope='All report fields compared; hashes and discrete metadata exact. Same cache, no fresh tensor reconstruction.')
    (experiment.OUT/'numerical-replay.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='differences'},indent=2))
    print('Changed floating fields:',len(diffs))


if __name__=='__main__':
    main()
