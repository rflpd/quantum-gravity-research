"""Focused decimal-ranking and existing-result controls for the comparison."""
import json
import sgb_native_resolution_comparison as comparison


def row(value):
    return {'pairs':{'120':{'corrected-0':{'equation_error':[value]}}}}


def main():
    result = comparison.compare_rows(
        [row('1.000000000000000000000000000002')],
        [row('1.000000000000000000000000000001')],
        'corrected-0','equation_error')
    assert result['new_smaller'] == 1 and result['equal'] == 0
    assert result['max_component_error_change'] == '1E-30'
    for value in ('NaN','Infinity','-Infinity'):
        try:
            comparison.peak([value])
        except AssertionError:
            pass
        else:
            raise AssertionError('Non-finite comparison input was accepted')
    root = comparison.ROOT/'data/derived'
    low = json.loads((root/'sgb-native-resolution-fresh-v1/low/report.json').read_text())
    baseline = json.loads((root/'sgb-native-fresh-probes-v2/report.json').read_text())
    tags = lambda rows:[(r['mode'],r['coordinate'],r['u']) for r in rows]
    assert tags(low['rows']) == tags(baseline['rows'])
    result = comparison.compare_rows(low['rows'],baseline['rows'],'corrected-0','equation_error')
    assert (result['points'],result['new_smaller'],result['equal'],result['new_larger']) == (30,17,0,13)
    print('PASS: full saved decimal ranking, non-finite rejection, and existing low/baseline pointwise counts',flush=True)


if __name__ == '__main__':
    main()
