"""Audit a documented-version control with unchanged scientific acceptance."""
import json
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_controls import compare
from pulsar_sep_dense_control import patch_source
from pulsar_sep_boost155_source import HEADERS, OUT as SOURCE, SHA
from pulsar_sep_boost155_build import WORK as BUILD, OUT as BUILD_OUT
from pulsar_sep_boost155_run import OUT


def audit():
    acquisition = json.loads((SOURCE / 'checks.json').read_text())
    build = json.loads((BUILD_OUT / 'checks.json').read_text())
    run = json.loads((OUT / 'checks.json').read_text())
    if acquisition['status'] != 'VERIFIED' or build['status'] != 'BUILT' or run['status'] != 'EVALUATED_UNVALIDATED':
        raise ValueError('Incomplete control')
    if digest(SOURCE / 'boost_1_55_0.tar.bz2') != SHA:
        raise ValueError('Archive changed')
    for name, sha in build['boost_dependencies'].items():
        if digest(HEADERS / name) != sha or sha != acquisition['header_hashes'][name]:
            raise ValueError('Dependency not from verified release')
    for name, sha in build['source_files'].items():
        if digest(BUILD / name) != sha:
            raise ValueError('Build source/dependency manifest changed')
    original = ROOT / '.tools/pulsar-nutimo-v1'
    for path in original.iterdir():
        if path.suffix not in ('.cpp', '.h'):
            continue
        expected = path.read_text()
        if path.name == 'AllTheories3Bodies.cpp':
            expected = patch_source(expected, False)
        if (BUILD / path.name).read_text() != expected:
            raise ValueError('Unexpected core source change')
    if digest(BUILD / 'evaluator') != build['executable_sha256'] or run['executable_sha256'] != build['executable_sha256']:
        raise ValueError('Executable changed')
    for name, sha in run['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Run artifact changed')
    result = compare(OUT / 'residuals.tsv')
    baseline = json.loads((ROOT / 'data/derived/pulsar-sep-baseline-v1/comparison.json').read_text())
    result.update(allowed_norm=baseline['allowed_norm'],
                  allowed_absolute_chi2_difference=baseline['allowed_absolute_chi2_difference'],
                  reproduction_pass=(abs(result['chi2_difference_from_reference']) <= baseline['allowed_absolute_chi2_difference']
                                     and result['whitened_difference_from_reference'] <= baseline['allowed_norm']),
                  verified_boost_headers_consumed=len(build['boost_dependencies']),
                  full_publication_environment_reproduced=False, discovery=False)
    return result


if __name__ == '__main__':
    result = audit()
    with (OUT / 'comparison.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
