#!/usr/bin/env python3
"""Audit numerical reproducibility without erasing failed bitwise replay."""

import argparse
import json
from pathlib import Path

import quantum_cubic_remainder as cubic

ROOT = cubic.ROOT
OUT = cubic.OUT.with_name('numerical-replay-audit.json')


def differences(old, new, path=''):
    if type(old)!=type(new):
        return [dict(path=path,passed=False,reason='type mismatch')]
    if isinstance(old,dict):
        if old.keys()!=new.keys():
            return [dict(path=path,passed=False,reason='key mismatch')]
        return [row for key in old for row in differences(old[key],new[key],path+'/'+key)]
    if isinstance(old,list):
        if len(old)!=len(new):
            return [dict(path=path,passed=False,reason='length mismatch')]
        return [row for i,(a,b) in enumerate(zip(old,new)) for row in differences(a,b,path+'/'+str(i))]
    if old==new:
        return []
    if isinstance(old,float):
        if path.endswith('/refinement'):
            tolerance = 1e-12
        elif path.endswith('/quadrature_error') or path.endswith('/signed_error'):
            tolerance = 1e-3*max(abs(old),abs(new))+1e-300
        else:
            tolerance = 2e-12*max(abs(old),abs(new))+1e-300
        return [dict(path=path,old=old,new=new,tolerance=tolerance,
                     passed=abs(old-new)<=tolerance)]
    return [dict(path=path,passed=False,reason='non-numeric value changed')]


def calculate():
    expected = json.loads(cubic.OUT.read_text())
    actual = cubic.calculate()
    changed = differences(expected,actual)
    hashes_pass = all(cubic.previous.sha(ROOT/name)==digest for name,digest in expected['hashes'].items())
    return dict(parent_sha256=cubic.previous.sha(cubic.OUT),script_sha256=cubic.previous.sha(Path(__file__)),
                original_exact_replay='FAILED_OBSERVED_LAST_DIGIT_QUADRATURE_VARIATION',
                differences=changed,hashes_match=hashes_pass,
                all_checks_pass=hashes_pass and actual['all_checks_pass'] and all(x['passed'] for x in changed),
                policy=dict(physical_relative_tolerance=2e-12,quadrature_error_estimate_relative_tolerance=1e-3,
                            refinement_diagnostic_absolute_tolerance=1e-12,absolute_floor=1e-300),
                limitations=['Numerical replay against frozen result, not exact serialized replay.',
                             'Run-to-run difference lists may differ; booleans, hashes and structure must match.',
                             'Tolerances do not establish continuum or rigorous quadrature error bars.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen replay receipt exists')
    result = calculate()
    if args.verify:
        frozen = json.loads(OUT.read_text())
        for key in ('parent_sha256','script_sha256','original_exact_replay','policy','limitations'):
            if frozen[key]!=result[key]:
                raise AssertionError('Replay policy or provenance changed')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(passed=result['all_checks_pass'],changed_leaves=len(result['differences']),
                         exact=not result['differences']),indent=2))
    if not result['all_checks_pass']:
        raise SystemExit(1)
