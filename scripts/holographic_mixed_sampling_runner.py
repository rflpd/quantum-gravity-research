#!/usr/bin/env python3
"""Serialization-only runner for the frozen source-sampling experiment."""
import argparse
import json
import os
from pathlib import Path

import numpy as np
import holographic_mixed_sampling as scientific

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = scientific.OUT
scientific.OUT = ROOT/'data/derived/holographic-mixed-sampling-v2'
old_inputs = scientific.inputs


def inputs(review=False):
    result = old_inputs(review)
    for p in (Path(__file__), ROOT/'docs/holographic_mixed_sampling_serialization_correction_20261024.md'):
        result[str(p.relative_to(ROOT))] = scientific.sha(p)
    return result


def dump(path, value):
    def default(v):
        if isinstance(v, np.generic):
            return v.item()
        raise TypeError('Unsupported serialization type: '+type(v).__name__)
    with path.open('x') as stream:
        json.dump(value, stream, indent=2, allow_nan=False, default=default)
        stream.write('\n')


scientific.inputs = inputs
scientific.dump = dump


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preflight', action='store_true')
    parser.add_argument('--workers', type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.workers <= 32 or any(os.environ.get(k) != '1' for k in scientific.conv.THREADS):
        raise ValueError('Use1..32workers with scientific libraries single-threaded')
    if args.preflight:
        code = scientific.preflight()
        before, after = ORIGINAL/'preflight-free.npz', scientific.OUT/'preflight-free.npz'
        with np.load(before) as a, np.load(after) as b:
            equal = a.files == b.files and all(np.array_equal(a[k], b[k]) for k in a.files)
        receipt = {'original_arrays_sha256': scientific.sha(before),
                   'corrected_arrays_sha256': scientific.sha(after),
                   'truncated_original_report_sha256': scientific.sha(ORIGINAL/'preflight.json'),
                   'exact_array_replay': bool(equal), 'original_exit_code': 1,
                   'original_error': 'TypeError: Object of type bool_ is not JSON serializable',
                   'scientific_script_sha256': scientific.sha(ROOT/'scripts/holographic_mixed_sampling.py'),
                   'runner_sha256': scientific.sha(Path(__file__)), 'preflight_exit_code': code}
        dump(scientific.OUT/'serialization-replay.json', receipt)
        print(json.dumps({'exact_array_replay': equal, 'preflight_exit_code': code}))
        return code if equal else 2
    return scientific.pilot(args.workers)


if __name__ == '__main__':
    raise SystemExit(main())
