"""Retain replay differences without relaxing tolerances or replacing results."""
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import numpy as np
import sgb_rotating_radial_crosscheck as experiment


def main():
    target = experiment.OUT/'report.json'
    assert (experiment.OUT/'operators.npz').exists()
    original = json.loads(target.read_text())
    captured = []

    def capture(path,data,*args,**kwargs):
        assert path==target
        captured.append(json.loads(data))
        return len(data)

    with patch.object(sys,'argv',[experiment.__file__]),patch.object(Path,'write_text',capture):
        experiment.main()
    assert len(captured)==1
    changes,failures = [],[]

    def inspect(a,b,path='root'):
        assert type(a) is type(b),path
        if isinstance(a,dict):
            assert a.keys()==b.keys(),path
            for key in a:
                inspect(a[key],b[key],path+'.'+key)
        elif isinstance(a,list):
            assert len(a)==len(b),path
            for i,(left,right) in enumerate(zip(a,b)):
                inspect(left,right,path+f'[{i}]')
        elif isinstance(a,float):
            if a!=b:
                entry=dict(path=path,original=a,replayed=b,absolute_difference=abs(a-b))
                changes.append(entry)
                if not np.isclose(a,b,atol=1e-10,rtol=1e-8):
                    failures.append(entry)
        else:
            assert a==b,path

    inspect(original,captured[0])
    result=dict(atol=1e-10,rtol=1e-8,numerical_replay_passed=not failures,
                changes=changes,failures=failures,
                original_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
                audit_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (experiment.OUT/'replay-audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(changed_fields=len(changes),failed_fields=len(failures),failures=failures),indent=2))


if __name__=='__main__':
    main()
