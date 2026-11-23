#!/usr/bin/env python3
"""Record/order diagnostics only; barycentric conversion is not reproduced."""
import hashlib
import json
import tarfile

import numpy as np

import pulsar_sep_residuals as run
import pulsar_sep_rows as rows


def main():
    with tarfile.open(rows.ARCHIVE, 'r:bz2') as archive:
        member = next(m for m in archive if m.name.endswith('_clipped.tim'))
        raw, _ = rows.parse(archive.extractfile(member).read().decode('ascii'))
    errors = np.array([float(r['error_us']) for r in raw])
    loaded = {model: run.arrays((run.OUT/f'{model}.npz').read_bytes()) for model in run.MODELS}
    reference = loaded[run.MODELS[0]]
    report = {}
    for model, data in loaded.items():
        if data['errs'].shape != errors.shape or data['toas'].shape != errors.shape:
            raise ValueError('Record count mismatch')
        report[model] = {
            'max_error_absolute_difference_microseconds': float(np.max(np.abs(data['errs']-errors))),
            'max_error_relative_difference': float(np.max(np.abs(data['errs']/errors-1))),
            'error_ratio_min': float(np.min(data['errs']/errors)),
            'error_ratio_max': float(np.max(data['errs']/errors)),
            'errors_equal_across_models': bool(np.array_equal(data['errs'], reference['errs'])),
            'times_equal_across_models': bool(np.array_equal(data['toas'], reference['toas'])),
            'max_time_difference_vs_PL2_days': float(np.max(np.abs(data['toas']-reference['toas']))),
            'stored_time_min': float(data['toas'].min()),
            'stored_time_max': float(data['toas'].max()),
        }
    result = {'diagnostics': report,
              'full_row_identity_proven': False,
              'caveat': 'Matching ordered error vectors is not a full row identity proof; stored times require timing conventions and may be model dependent.',
              'hashes': {str(p.relative_to(run.ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (rows.ARCHIVE, run.ROOT/'scripts/pulsar_sep_rows.py',
                                   run.ROOT/'scripts/pulsar_sep_residual_alignment.py',
                                   run.OUT/'checks.json')}}
    with (run.OUT/'alignment.json').open('x') as stream:
        json.dump(result, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
