"""Check constructor-semantic restoration against the unchanged acceptance gates."""
import json
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_controls import compare
from pulsar_sep_boost_compat import OUT, SRC, patch_source


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'COMPLETED':
        raise ValueError('Incomplete control')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Output changed')
    case = OUT / 'legacy-semantics'
    if (case / 'AllTheories3Bodies.cpp').read_text() != patch_source((SRC / 'AllTheories3Bodies.cpp').read_text(), True):
        raise ValueError('Source patch differs')
    evidence = ROOT / 'data/derived/pulsar-sep-boost-api-v1'
    api = json.loads((evidence / 'checks.json').read_text())
    for name, sha in api['hashes'].items():
        if digest(evidence / name) != sha:
            raise ValueError('API evidence changed')
    result = compare(case / 'residuals.tsv')
    if result != receipt['cases']['legacy-semantics']['comparison']:
        raise ValueError('Comparison differs')
    baseline = json.loads((ROOT / 'data/derived/pulsar-sep-baseline-v1/comparison.json').read_text())
    result.update(allowed_norm=baseline['allowed_norm'],
                  allowed_absolute_chi2_difference=baseline['allowed_absolute_chi2_difference'],
                  reproduction_pass=(abs(result['chi2_difference_from_reference']) <= baseline['allowed_absolute_chi2_difference']
                                     and result['whitened_difference_from_reference'] <= baseline['allowed_norm']),
                  entire_historical_boost_reproduced=False, new_physics=False)
    return result


if __name__ == '__main__':
    result = audit()
    with (OUT / 'comparison.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
