#!/usr/bin/env python3
"""Audit the frozen quench report without modifying its failed replay command."""

import argparse
import json
from pathlib import Path

import holographic_quench_control as quench


ROOT = quench.ROOT
OUT = quench.source.DERIVED / 'replay-audit.json'
PINS = {
    'scripts/holographic_quench_control.py': 'f87c15ce3cbef5453e47e917b5cd519900bd038f4f28361276e84de1fe43c31d',
    'scripts/holographic_quench_sources.py': '6ba1c1158e1b75d3b6bad9418b7a6ec51faf58d03215dc0d2c1877c4b3f871c9',
    'docs/holographic_quench_protocol_20260930.md': '0ef708177801de8d9f078bba76a9da780fae49727c38f61e30a5844ae646d5b6',
    'data/derived/holographic-quantum-quench-v1/report.json': 'cc15c92fa92f4956e036116ee8868d64e4528f4dabb18291dc5e0e95e692df37',
}


def differences(left, right, path=''):
    result = []
    if type(left) is not type(right):
        result.append(dict(path=path, kind='type', left=type(left).__name__, right=type(right).__name__))
    if isinstance(left, dict) and isinstance(right, dict):
        for key in sorted(left.keys() | right.keys()):
            if key not in left or key not in right:
                result.append(dict(path=path+'/'+key, kind='missing'))
            else:
                result.extend(differences(left[key], right[key], path+'/'+key))
    elif isinstance(left, (list, tuple)) and isinstance(right, (list, tuple)):
        if len(left) != len(right):
            result.append(dict(path=path, kind='length', left=len(left), right=len(right)))
        for index, (a, b) in enumerate(zip(left, right)):
            result.extend(differences(a, b, path+'/'+str(index)))
    elif left != right:
        result.append(dict(path=path, kind='value', left=left, right=right))
    return result


def json_roundtrip(value):
    return json.loads(json.dumps(value, allow_nan=False))


def calculate():
    actual_hashes = {name: quench.source.sha(ROOT/name) for name in PINS}
    if actual_hashes != PINS:
        raise AssertionError('Frozen artifact changed; do not proceed with replay')
    fresh = quench.calculate()
    saved_text = quench.OUT.read_text()
    saved = json.loads(saved_text)
    raw_differences = differences(fresh, saved)
    expected = [dict(path=f'/wave_controls/{i}/point', kind='type', left='tuple', right='list')
                for i in range(6)]
    checks = {
        'frozen_artifact_hashes': actual_hashes == PINS,
        'original_python_object_comparison_still_fails': fresh != saved,
        'only_six_tuple_list_differences': raw_differences == expected,
        'json_structure_exact': json_roundtrip(fresh) == saved,
        'serialized_text_exact': json.dumps(fresh, indent=2, allow_nan=False)+'\n' == saved_text,
        'numerical_gates_pass': fresh['all_checks_pass'] and all(fresh['checks'].values()),
    }
    return dict(script_sha256=quench.source.sha(Path(__file__)), artifacts=actual_hashes,
                original_verify_status='FAIL_PRESERVED_TUPLE_LIST_COMPARISON',
                raw_differences=raw_differences, checks=checks,
                all_checks_pass=all(checks.values()),
                scope='Exact serialized replay on this environment; no numerical tolerance used.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and OUT.exists():
        raise FileExistsError('Replay audit already exists')
    report = calculate()
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Replay audit differs')
        print('Exact replay-audit receipt matches')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Replay audit gate failed; receipt retained')
