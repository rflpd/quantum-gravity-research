"""Replay retained local source diagnostics, including any failed sample gates."""
import json
from pathlib import Path

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, digest, sha256, validate_hashes
from holographic_bulk_exterior_spatial_run import atomic_json, read_checkpoint
from holographic_bulk_local_blas_audit import strict_difference
from holographic_bulk_local_source_refinement import PRODUCTION, sampled_gate
from holographic_bulk_spatial_partial_diagnostic import compare_results
from holographic_bulk_euclidean_kernel_fast import contract
from holographic_bulk_metric import source_grid
from holographic_bulk_collar_smear_transport import CollarWeight


def replay():
    out = ROOT/'data/derived/holographic-bulk-local-source-refinement-v1'
    report = json.loads((out/'report.json').read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(out, report['checkpoint_sha256'])
    validate_hashes(PRODUCTION, report['reference_checkpoint_sha256'])
    inputs = json.loads((out/'inputs.json').read_text())
    if any(inputs[key] != report[key] for key in ('sha256', 'reference_checkpoint_sha256')):
        raise ValueError('Input envelope differs.')
    before = json.loads((out/'binaries-before.json').read_text())
    if before != json.loads((out/'binaries-after.json').read_text()):
        raise ValueError('Binary inventories differ.')
    validate_hashes(Path('/'), before)
    manifest = json.loads((PRODUCTION/'manifest.json').read_text())
    jobs = {j['key']: j for j in manifest['jobs']}
    job = inputs['geometry']
    if job != jobs['joint6-s64-0-05-00']:
        raise ValueError('Selected geometry differs.')
    token, fields = digest(manifest), {}
    for source in (48, 64):
        key = f'joint6-s{source}-0-05-00'
        fields[source] = read_checkpoint(PRODUCTION/('checkpoint-'+key+'.json'), jobs[key], token,
                                         manifest['binary_sha256'], False)['results']
    nodes, volumes = np.asarray(job['nodes']), np.asarray(job['volumes'])
    maximum = 0.
    for source in (80, 96):
        fields[source] = {}
        for order in (24, 32):
            name = f'source{source}-order{order}'
            row = json.loads((out/(name+'-field.json')).read_text())
            start = json.loads((out/(name+'-start.json')).read_text())
            if start != dict(source=source, order=order, geometry=job):
                raise ValueError('Field metadata differs.')
            if row['radial_normalization'] != CollarWeight(.04, .4, 36).normalization or not np.isclose(
                    row['source_mass'], 2*np.sum(source_grid(source, 2*source)[2]), rtol=1e-14, atol=0):
                raise ValueError('Source normalization differs.')
            with np.load(out/(name+'-raw.npz'), allow_pickle=False) as raw:
                for key in ('tensor', 'square'):
                    np.testing.assert_array_equal(raw[key], row[key])
            terms = (16*np.pi*volumes*nodes[:, 0]**4)[:, None, None]*contract(job['point'], nodes, np.asarray(row['tensor']))
            np.testing.assert_array_equal(terms, row['terms'])
            reference = json.loads((out/(name+'-reference.json')).read_text())
            with np.load(out/(name+'-reference-raw.npz'), allow_pickle=False) as raw:
                for key in ('tensor', 'square'):
                    np.testing.assert_array_equal(raw[key], reference[key])
            checks = {key: strict_difference(np.asarray(row[key])[:2], reference[key], shape)
                      for key, shape in (('tensor', (2, 3, 3)), ('square', (2,)))}
            if checks != reference['checks'] or not all(check['passed'] for check in checks.values()):
                raise ValueError('Reference checks differ or fail.')
            maximum = max(maximum, *(check['relative'] or 0. for check in checks.values()))
            fields[source][str(order)] = row
    source_changes = {f'{a}-{b}': compare_results(fields[a]['32'], fields[b]['32']) for a, b in ((48, 64), (64, 80), (80, 96))}
    fourier = {str(s): compare_results(fields[s]['24'], fields[s]['32']) for s in (80, 96)}
    gates = {key: sampled_gate(value) for key, value in source_changes.items()}
    gates.update({'fourier-'+key: sampled_gate(value) for key, value in fourier.items()})
    if any(report[key] != value for key, value in (('source_changes', source_changes), ('fourier', fourier), ('sample_gates', gates))):
        raise ValueError('Diagnostic arithmetic does not replay.')
    return dict(replay_matches=True, sample_gates=gates, new_fields=4, reference_max_relative=maximum,
                report_sha256=sha256(out/'report.json'), auditor_sha256=sha256(Path(__file__)),
                scope='Saved arrays, contractions, reference comparisons and diagnostic gates replay; shared implementations, not independent field recomputation or continuum error certification.')


if __name__ == '__main__':
    result = replay()
    out = ROOT/'data/derived/holographic-bulk-local-source-replay-v1'
    out.mkdir(exist_ok=False)
    atomic_json(out/'report.json', result)
    print(json.dumps(result), flush=True)
