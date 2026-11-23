"""Retain pointwise resolution trends, including regressions, for the new target."""
import argparse
from decimal import Decimal, localcontext
import json
from pathlib import Path

import sgb_nonpolynomial_diagnostics as diagnostic

ROOT = diagnostic.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-comparison-v1'


def peak(row, label, key):
    values = row['pairs']['120'][label]
    selected = values['jet_error'][::6] if key == 'field_value' else values[key]
    result = [Decimal(value).copy_abs() for value in selected]
    assert all(value.is_finite() for value in result)
    return max(result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    source = diagnostic.OUT/'report.json'
    report = json.loads(source.read_text())
    assert report['passed'] and report['records'] == 144
    paths = [Path(__file__), source]
    rows = {}
    for level in ('low', 'baseline', 'high'):
        rows[level] = []
        for index in range(48):
            path = diagnostic.OUT/f'{level}-point-{index}.json'
            assert diagnostic.digest(path) == report['point_hashes'][path.name]
            row = json.loads(path.read_text())
            assert row['passed'] and row['level'] == level and row['index'] == index
            assert row['pairs']['100'] == row['pairs']['120']
            rows[level].append(row)
            paths.append(path)
    summaries, comparisons = {}, {}
    groups = {'original18': list(range(18)), 'offgrid18': list(range(18, 36)), 'horizon12': list(range(36, 48))}
    with localcontext() as context:
        context.prec = 100
        for level, records in rows.items():
            summaries[level] = {group: {label: {key: str(max(peak(records[i], label, key) for i in indices))
                                              for key in ('field_value', *records[indices[0]]['pairs']['120'][label].keys())}
                                       for label in diagnostic.LABELS} for group, indices in groups.items()}
        for before, after in (('low', 'baseline'), ('baseline', 'high')):
            entry = {}
            for group, indices in groups.items():
                entry[group] = {}
                for label in diagnostic.LABELS:
                    entry[group][label] = {}
                    for key in summaries[before][group][label]:
                        deltas = []
                        for i in indices:
                            old, new = rows[before][i], rows[after][i]
                            assert all(old[k] == new[k] for k in ('mode', 'coordinate', 'u', 'index'))
                            deltas.append(peak(new, label, key)-peak(old, label, key))
                        entry[group][label][key] = dict(improved=sum(v < 0 for v in deltas),
                                                         equal=sum(v == 0 for v in deltas),
                                                         worsened=sum(v > 0 for v in deltas),
                                                         signed_peak_differences=[str(v) for v in deltas])
            comparisons[f'{before}-to-{after}'] = entry
    result = dict(summaries=summaries, pointwise=comparisons,
                  hashes={str(path.relative_to(ROOT)): diagnostic.digest(path) for path in paths},
                  scope='Post-result descriptive extraction of all retained arms/repetitions; exact-decimal peak ranking and100-digit differences. Field values separated from derivative jets. All48points retained. Not a new fit, invariant norm, acceptance threshold or continuum-convergence proof.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(corrected_field_maxima={level: {group: values['corrected-0']['field_value'] for group, values in groups.items()}
                                                for level, groups in summaries.items()},
                         corrected_equation_counts={pair: {group: {key: value for key, value in arms['corrected-0']['equation_error'].items()
                                                                 if key != 'signed_peak_differences'} for group, arms in groups.items()}
                                                    for pair, groups in comparisons.items()}), indent=2), flush=True)


if __name__ == '__main__':
    main()
