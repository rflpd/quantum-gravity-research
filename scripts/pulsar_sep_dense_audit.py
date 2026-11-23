"""Audit a fixed alternative dense integrator without choosing by fit quality."""
import json
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_controls import compare
from pulsar_sep_dense_control import OUT, SRC, patch_source


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'COMPLETED':
        raise ValueError('Control incomplete')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Output changed')
    for name, sha in receipt['hashes'].items():
        if digest(ROOT / name) != sha:
            raise ValueError('Build dependency changed')
    baseline = json.loads((ROOT / 'data/derived/pulsar-sep-baseline-v1/comparison.json').read_text())
    results = {}
    for name, alternate in [('guarded-bs', False), ('guarded-dopri5', True)]:
        source = (OUT / name / 'AllTheories3Bodies.cpp').read_text()
        if source != patch_source((SRC / 'AllTheories3Bodies.cpp').read_text(), alternate):
            raise ValueError('Unexpected source change')
        comparison = compare(OUT / name / 'residuals.tsv')
        if comparison != receipt['cases'][name]['comparison']:
            raise ValueError('Comparison replay differs')
        if not comparison['bat_coordinates_unchanged']:
            raise ValueError('Barycentric times changed')
        comparison['reproduction_pass'] = (
            abs(comparison['chi2_difference_from_reference']) <= baseline['allowed_absolute_chi2_difference']
            and comparison['whitened_difference_from_reference'] <= baseline['allowed_norm'])
        results[name] = comparison
    if not results['guarded-bs']['residual_bytes_identical_to_baseline']:
        raise ValueError('Bounds-order correction is not neutral')
    return dict(cases=results, allowed_norm=baseline['allowed_norm'],
                allowed_absolute_chi2_difference=baseline['allowed_absolute_chi2_difference'],
                selected_by_fit=False, alternate_is_certified_reference=False,
                same_algorithm_as_prior_rkf78_comparison=False, discovery=False)


if __name__ == '__main__':
    result = audit()
    with (OUT / 'comparison.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
