#!/usr/bin/env python3
"""Retain a diagnostic replay instead of discarding mismatching evidence."""

import json

import numpy as np

import ns5_spacelike_harvest as harvest


DIRECTORY = harvest.OUT.parent
REPORT = DIRECTORY/'replay_diagnostic_report.json'
MODES = DIRECTORY/'replay_diagnostic_modes.npz'
DIFF = DIRECTORY/'replay_differences.json'


def differences(old, new, path=''):
    if isinstance(old, dict) and isinstance(new, dict):
        if old.keys() != new.keys():
            yield dict(path=path, old_keys=sorted(old), new_keys=sorted(new))
        for key in sorted(old.keys() & new.keys()):
            yield from differences(old[key], new[key], path+'/'+key)
    elif isinstance(old, list) and isinstance(new, list):
        if len(old) != len(new):
            yield dict(path=path, old_length=len(old), new_length=len(new))
        for index, (a, b) in enumerate(zip(old, new)):
            yield from differences(a, b, path+'/'+str(index))
    elif old != new:
        row = dict(path=path, old=old, new=new)
        if isinstance(old, (float, int)) and isinstance(new, (float, int)):
            row['absolute_difference'] = abs(old-new)
            row['relative_difference'] = abs(old-new)/max(abs(old), abs(new)) if old or new else 0.
        yield row


if __name__ == '__main__':
    if any(p.exists() for p in (REPORT, MODES, DIFF)):
        raise FileExistsError('Diagnostic replay artifacts already exist')
    old = json.loads(harvest.OUT.read_text())
    report, archive = harvest.calculate(32)
    rows = list(differences(old, report))
    arrays = []
    with np.load(harvest.MODES, allow_pickle=False) as expected:
        for key in sorted(set(expected.files) | set(archive)):
            if key not in expected.files or key not in archive:
                arrays.append(dict(key=key, identical=False, reason='missing'))
                continue
            a, b = expected[key], archive[key]
            if a.shape != b.shape or a.dtype != b.dtype:
                arrays.append(dict(key=key, identical=False, reason='shape or dtype'))
                continue
            arrays.append(dict(key=key, identical=bool(np.array_equal(a, b)),
                               max_absolute_difference=float(np.max(abs(a-b)))))
    summary = dict(original_sha256=harvest.sha(harvest.OUT),
                   original_payload_sha256=old['mode_payload_sha256'],
                   replay_payload_sha256=report['mode_payload_sha256'],
                   report_exact=not rows, arrays_exact=all(r['identical'] for r in arrays),
                   differences=rows, arrays=arrays,
                   original_checks=old['checks'], replay_checks=report['checks'],
                   note='Original exact replay failed; this diagnostic neither relaxes that gate nor changes its artifacts.')
    with REPORT.open('x') as stream:
        stream.write(json.dumps(report, indent=2)+'\n')
    with MODES.open('xb') as stream:
        np.savez_compressed(stream, **archive)
    with DIFF.open('x') as stream:
        stream.write(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2))
