#!/usr/bin/env python3
"""Verify saved bank reproducibility without rerunning scientific integration."""
import hashlib
import json
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    original=ROOT/'data/derived/holographic-bulk-occupied-bank-v1'
    replay=ROOT/'data/derived/holographic-bulk-occupied-bank-replay-v1'
    audit=ROOT/'data/derived/holographic-bulk-occupied-bank-audit-20261025'
    pre=json.loads((audit/'pre-execution-manifest.json').read_text())
    saved=json.loads((audit/'replay-audit.json').read_text())
    snapshots=json.loads((audit/'input-snapshots.json').read_text())
    first=json.loads((original/'report.json').read_text())
    second=json.loads((replay/'report.json').read_text())
    inputs=all(sha(ROOT/name)==value for name,value in pre['inputs'].items())
    artifacts=all(sha(directory/name)==value
        for directory,report in ((original,first),(replay,second))
        for name,value in report['artifacts'].items())
    arrays={}
    for path in sorted(original.glob('*.npz')):
        with np.load(path,allow_pickle=False) as a,np.load(replay/path.name,allow_pickle=False) as b:
            arrays[path.name]=a.files==b.files and all(np.array_equal(a[k],b[k]) for k in a.files)
    snapshot_ok=all(sha(ROOT/row['snapshot'])==row['sha256']==pre['inputs'][name]
                    for name,row in snapshots.items())
    total_seconds=first['seconds']+second['seconds']
    total_bytes=sum(p.stat().st_size for directory in (original,replay,audit)
                    for p in directory.rglob('*') if p.is_file())
    limitations=('global_numerical_error_certified','selected_modular_residual_computed',
                 'physical_interacting_inverse_identified','full_entropy_computed')
    gates=dict(pre_execution_hashes=inputs,saved_artifacts=artifacts,
        snapshots=snapshot_ok and len(snapshots)==15,
        numeric_arrays_bit_exact=len(arrays)==10 and all(arrays.values()),
        original_gates=first['all_pass'] and all(first['gates'].values()),
        replay_gates=second['all_pass'] and all(second['gates'].values()),
        recorded_audit=saved['all_pass'] and all(saved['gates'].values()),
        report_hashes=sha(original/'report.json')==saved['original_report_sha']
            and sha(replay/'report.json')==saved['replay_report_sha'],
        resource_budget=total_seconds<600 and total_bytes<1000000000,
        limitations=all(report[k] is False for report in (first,second) for k in limitations))
    print(json.dumps(dict(all_pass=all(gates.values()),gates=gates,
        input_count=len(pre['inputs']),array_count=len(arrays),
        computation_seconds=total_seconds,current_bytes=total_bytes)))
    raise SystemExit(0 if all(gates.values()) else 1)


if __name__=='__main__':
    main()
