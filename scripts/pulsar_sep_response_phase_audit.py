"""Record why the rephased SEP experiment is not a valid response contrast."""
import json
import numpy as np
from pulsar_sep_response import OUT
from pulsar_sep_stage import ROOT, digest


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'FAILED' or 'changed: turn' not in receipt['error']:
        raise ValueError('Unexpected experiment outcome')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Artifact changed')
    baseline = np.genfromtxt(ROOT / 'data/derived/pulsar-sep-boost155-control-v1/residuals.tsv', names=True)
    result = {}
    for case in ('plus', 'minus'):
        data = np.genfromtxt(OUT / case / 'residuals.tsv', names=True)
        for name in ('index', 'sat_mjd', 'frequency_MHz', 'error_us', 'bat_minus_reference_days'):
            if not np.array_equal(data[name], baseline[name]):
                raise ValueError('Unexpected non-phase identity change')
        delta = data['turn']-baseline['turn']
        if not np.all(delta == np.round(delta)):
            raise ValueError('Noninteger pulse difference')
        result[case] = dict(changed_pulse_counts=int(np.count_nonzero(delta)),
                            minimum_pulse_change=int(delta.min()), maximum_pulse_change=int(delta.max()))
    return dict(cases=result, response_interpretation_valid=False,
                step_changed=False, fitting=False, discovery=False)


if __name__ == '__main__':
    result = audit()
    with (OUT / 'phase-audit.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
