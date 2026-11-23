#!/usr/bin/env python3
"""Canonical JSON replay preserving the original NumPy/Python type failure."""

import argparse
import json
from pathlib import Path

import numpy as np

import holographic_modular_moment as moment

OUT=moment.OUT.with_name('replay-audit.json')


def numpy_paths(value,path=''):
    if isinstance(value,dict):
        return [p for k,v in value.items() for p in numpy_paths(v,path+'/'+k)]
    if isinstance(value,list):
        return [p for i,v in enumerate(value) for p in numpy_paths(v,path+'/'+str(i))]
    return [path] if isinstance(value,np.generic) else []


def canonical(value):
    return json.loads(json.dumps(value,allow_nan=False))


def calculate():
    frozen=json.loads(moment.OUT.read_text())
    actual=moment.calculate()
    paths=numpy_paths(actual)
    moment.compare(frozen,canonical(actual))
    if not actual['all_checks_pass']:
        raise AssertionError('Numerical gates fail')
    hashes={str(p.relative_to(moment.ROOT)):moment.source.sha(p) for p in (Path(__file__),moment.OUT)}
    return dict(hashes=hashes,original_verify='FAIL_RETAINED_NUMPY_FLOAT_VS_JSON_FLOAT_TYPE_CHECK',
                numpy_scalar_paths=paths,normalized_replay_passed=True,
                policy='Canonical JSON representation; original per-field numerical tolerances unchanged.',
                limitation='This is not proof of bitwise floating replay or continuum entropy transfer.')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen audit already exists')
    report=calculate()
    serialized=json.dumps(report,indent=2)+'\n'
    if args.verify:
        if OUT.read_text()!=serialized:
            raise AssertionError('Replay receipt differs')
        print('Exact modular replay receipt; canonical numerical replay passed')
    else:
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(json.dumps(report,indent=2))
