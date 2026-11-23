"""Supplement the frozen probe replay with state, rank and provenance checks."""
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes
from holographic_bulk_exterior_spatial_run import atomic_json, read_checkpoint
from holographic_bulk_factorized_probe import PRODUCTION


def check_row(row, reference, factors):
    if row['order'] not in (24, 32):
        raise ValueError('Unexpected Fourier order.')
    for key in ('source_mass', 'radial_normalization'):
        if not np.isfinite(row[key]) or row[key] != reference[key]:
            raise ValueError('State metadata mismatch: '+key)
    if row['mode'] == 'dense':
        if factors is not None or row['factors'] is not None or row['rank'] is not None or row['certificates']:
            raise ValueError('Dense mode must not declare factors.')
        return
    if row['mode'] not in ('qualification-cold', 'factorized-cold', 'factorized-warm'):
        raise ValueError('Unknown mode.')
    if row['rank'] != 64 or isinstance(row['rank'], bool) or factors is None or not row['factors']:
        raise ValueError('Require actual rank64 operands.')
    if len(row['certificates']) != 2:
        raise ValueError('Require two factor certificates.')
    shape = (14*row['order'], 18*row['order'])
    expected = {name+suffix for name in ('P', 'Pz') for suffix in ('', '_left', '_right')}
    if set(factors) != expected:
        raise ValueError('Incomplete factor operands.')
    for name in ('P', 'Pz'):
        for key, size in ((name, shape), (name+'_left', (shape[0], 64)), (name+'_right', (64, shape[1]))):
            value = np.asarray(factors[key])
            if value.shape != size or value.dtype != np.float64 or not np.all(np.isfinite(value)):
                raise ValueError('Invalid operand dimensions/type/values: '+key)


def audit():
    directory = ROOT/'data/derived/holographic-bulk-factorized-probe-v2'
    report = json.loads((directory/'report.json').read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(directory, report['checkpoint_sha256'])
    validate_hashes(PRODUCTION, report['reference_checkpoint_sha256'])
    required = {'inputs.json', 'binaries-before.json', 'binaries-after.json'}
    if not required <= report['checkpoint_sha256'].keys():
        raise ValueError('Missing global provenance artifacts.')
    inputs = json.loads((directory/'inputs.json').read_text())
    for key in ('sha256', 'reference_checkpoint_sha256'):
        if inputs[key] != report[key]:
            raise ValueError('Inputs and report differ.')
    manifest_path = PRODUCTION/'manifest.json'
    progress_path = PRODUCTION/'progress-0384.json'
    for path in (manifest_path, progress_path):
        if report['sha256'].get(str(path.relative_to(ROOT))) != sha256(path):
            raise ValueError('Unsealed manifest/progress input.')
    manifest = json.loads(manifest_path.read_text())
    progress = json.loads(progress_path.read_text())
    if inputs['manifest_sha256'] != sha256(manifest_path) or progress['input_digest'] != digest(manifest):
        raise ValueError('Manifest binding mismatch.')
    for name, checksum in report['reference_checkpoint_sha256'].items():
        if progress['checkpoint_sha256'].get(name) != checksum:
            raise ValueError('Reference differs from sealed progress.')
    sequence = []
    for row in report['rows']:
        reference = read_checkpoint(PRODUCTION/('checkpoint-'+row['job']['key']+'.json'), row['job'],
                                    digest(manifest), manifest['binary_sha256'], True)
        if row['factors']:
            with np.load(directory/row['factors'], allow_pickle=False) as data:
                check_row(row, reference['results'][str(row['order'])], data)
        else:
            check_row(row, reference['results'][str(row['order'])], None)
        sequence.append((row['repeat'], row['mode']))
    expected = [(None, 'qualification-cold')]*8
    modes = ('dense', 'factorized-cold', 'factorized-warm')
    for repeat in range(3):
        expected.extend((repeat, mode) for mode in modes[repeat:]+modes[:repeat])
    if sequence != expected:
        raise ValueError('Timing chronology differs from protocol.')
    replay_path = ROOT/'data/derived/holographic-bulk-factorized-probe-replay-v1/report.json'
    replay = json.loads(replay_path.read_text())
    if replay['passed'] is not True or replay['probe_report_sha256'] != sha256(directory/'report.json'):
        raise ValueError('Prior arithmetic replay missing or mismatched.')
    return dict(passed=True, rows_checked=len(sequence), probe_report_sha256=sha256(directory/'report.json'),
                replay_report_sha256=sha256(replay_path),
                scope='Supplemental rank, finite operand shape, mode, source mass, radial normalization, timing chronology and provenance semantics. Does not rerun fields or certify rounded field error.')


if __name__ == '__main__':
    result = audit()
    names = ('scripts/holographic_bulk_factorized_semantics.py',
             'tests/test_holographic_bulk_factorized_semantics.py',
             'docs/holographic_bulk_factorized_probe_v2_review_20261015.md')
    result['sha256'] = {name: sha256(ROOT/name) for name in names}
    out = ROOT/'data/derived/holographic-bulk-factorized-semantics-v1'
    out.mkdir(exist_ok=False)
    atomic_json(out/'report.json', result)
    print(json.dumps(result), flush=True)
