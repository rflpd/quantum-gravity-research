"""Replay saved probe evidence; does not rerun fields or certify their rounding."""
import json
from collections import Counter
from pathlib import Path
from statistics import median

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes
from holographic_bulk_exterior_spatial_run import atomic_json, read_checkpoint
from holographic_bulk_factorized_probe import PRODUCTION, compare
from holographic_bulk_spectral_factor_safe import finite_certificate


def check_coverage(qualified, timed):
    expected_qualification = [(f'joint6-s{s}-{o}-00-00', q, 'qualification-cold')
                              for s in (48, 64) for q in (24, 32) for o in (0, 1)]
    expected_timed = [(r, mode, 'joint6-s64-1-00-00', 32) for r in range(3)
                      for mode in ('dense', 'factorized-cold', 'factorized-warm')]
    if Counter(qualified) != Counter(expected_qualification) or Counter(timed) != Counter(expected_timed):
        raise ValueError('Missing or duplicate scheduled coverage.')


def replay(directory):
    directory = Path(directory)
    report = json.loads((directory/'report.json').read_text())
    if report['passed'] is not True or len(report['rows']) != 17:
        raise ValueError('Incomplete probe.')
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(directory, report['checkpoint_sha256'])
    validate_hashes(PRODUCTION, report['reference_checkpoint_sha256'])
    manifest = json.loads((PRODUCTION/'manifest.json').read_text())
    jobs = {job['key']: job for job in manifest['jobs']}
    before = json.loads((directory/'binaries-before.json').read_text())
    after = json.loads((directory/'binaries-after.json').read_text())
    if before != after:
        raise ValueError('Binary inventory changed.')
    validate_hashes(Path('/'), before)
    qualified, timed, residuals, relative_errors = [], [], [], []
    seconds = {}
    for i, row in enumerate(report['rows']):
        prefix = f'field-{i:02d}'
        required = [prefix+'-result.json', prefix+'-start.json', row['raw'], row['comparison']]
        if row['factors']:
            required.append(row['factors'])
        if any(name not in report['checkpoint_sha256'] for name in required):
            raise ValueError('Unsealed row evidence.')
        stored = json.loads((directory/(prefix+'-result.json')).read_text())
        start = json.loads((directory/(prefix+'-start.json')).read_text())
        if row != stored or any(start[key] != row[key] for key in start):
            raise ValueError('Row metadata mismatch.')
        job = row['job']
        if job != jobs[job['key']]:
            raise ValueError('Job differs from frozen manifest.')
        name = 'checkpoint-'+job['key']+'.json'
        if name not in report['reference_checkpoint_sha256']:
            raise ValueError('Unsealed reference.')
        reference = read_checkpoint(PRODUCTION/name, job, digest(manifest), manifest['binary_sha256'], True)
        with np.load(directory/row['raw'], allow_pickle=False) as raw:
            actual, checks = compare(job, raw['tensor'], raw['square'], reference['results'][str(row['order'])])
        comparison = json.loads((directory/row['comparison']).read_text())
        if comparison != dict(actual=actual, checks=checks) or row['checks'] != checks:
            raise ValueError('Field comparison does not replay.')
        if not all(check['passed'] for check in checks.values()):
            raise ValueError('Failed physical comparison.')
        relative_errors.extend(check['relative'] for check in checks.values() if check['relative'] is not None)
        if row['factors']:
            with np.load(directory/row['factors'], allow_pickle=False) as factors:
                certificates = [finite_certificate(factors[name], factors[name+'_left'], factors[name+'_right'])
                                for name in ('P', 'Pz')]
            if certificates != row['certificates']:
                raise ValueError('Matrix certificates do not replay.')
            for certificate in certificates:
                value = certificate['relative_frobenius_upper']
                if certificate['relative_bound_status'] != 'finite' or value >= 1e-12:
                    raise ValueError('Failed residual gate.')
                residuals.append(value)
        elif row['mode'] != 'dense' or row['certificates']:
            raise ValueError('Missing factor evidence.')
        if row['repeat'] is None:
            qualified.append((job['key'], row['order'], row['mode']))
        else:
            timed.append((row['repeat'], row['mode'], job['key'], row['order']))
            if not np.isfinite(row['seconds']) or row['seconds'] <= 0:
                raise ValueError('Invalid time.')
            seconds.setdefault(row['mode'], []).append(row['seconds'])
    check_coverage(qualified, timed)
    return dict(passed=True, fields_replayed=17, certificates_replayed=len(residuals),
                max_relative_field_comparison=max(relative_errors),
                max_relative_matrix_bound=max(residuals),
                median_field_seconds={mode: median(values) for mode, values in seconds.items()},
                scope='Saved field comparisons and matrix certificates replayed, not independent field recomputation, rounded field error control or production adoption.')


if __name__ == '__main__':
    directory = ROOT/'data/derived/holographic-bulk-factorized-probe-v2'
    result = replay(directory)
    result['probe_report_sha256'] = sha256(directory/'report.json')
    result['auditor_sha256'] = sha256(Path(__file__))
    output = ROOT/'data/derived/holographic-bulk-factorized-probe-replay-v1'
    output.mkdir(exist_ok=False)
    atomic_json(output/'report.json', result)
    print(json.dumps(result), flush=True)
