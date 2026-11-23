"""Check new evaluator routing against nine retained polynomial benchmark cases."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import sgb_nonpolynomial_diagnostics as diagnostic

ROOT = diagnostic.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-diagnostic-control-v1'


def polynomial(a, r, u, p):
    return diagnostic.physics.jets(TARGET, 26, 30, p/r, u, p)


def evaluate(task):
    level, index, mode, coordinate, u = task
    row = diagnostic.evaluate(task)
    old = REFERENCES[level][index]
    matches = row['pairs'] == old['pairs']
    return dict(level=level, index=index, passed=row['passed'] and matches,
                pairs_exact=matches, observed=row, reference_pairs=old['pairs'])


def main():
    global TARGET, REFERENCES
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    field = json.loads(diagnostic.FIELD.read_text())
    TARGET = field['parameters']
    diagnostic.target.jets = polynomial
    diagnostic.FN, diagnostic.MAPPING = diagnostic.physics.metric_function(), diagnostic.physics.local_maps()[0]
    protocol = json.loads(diagnostic.recovered.qr.PROTOCOL.read_text())
    diagnostic.DEGREES = {row['name']: (row['n'], row['L']) for row in protocol['levels']}
    diagnostic.PARAMETERS, REFERENCES = {}, {}
    paths = {Path(__file__), Path(diagnostic.__file__), diagnostic.FIELD, diagnostic.recovered.qr.PROTOCOL}
    tasks = []
    for level in diagnostic.DEGREES:
        if level == 'baseline':
            benchmark = ROOT/'data/derived/sgb-native-paired-benchmark-v1'
            fresh = ROOT/'data/derived/sgb-native-fresh-probes-v2'
        else:
            benchmark = ROOT/'data/derived/sgb-native-resolution-benchmark-v1'/level
            fresh = ROOT/'data/derived/sgb-native-resolution-fresh-v1'/level
        original_report = json.loads((benchmark/'report.json').read_text())
        fresh_report = json.loads((fresh/'report.json').read_text())
        for report in (original_report, fresh_report):
            assert report['passed']
            for name, value in report['hashes'].items():
                assert diagnostic.digest(ROOT/name) == value
                paths.add(ROOT/name)
        paths.update((benchmark/'report.json', fresh/'report.json'))
        diagnostic.PARAMETERS[level] = {}
        for label in diagnostic.LABELS:
            path = benchmark/f'recovery-{label}.json'
            report = json.loads(path.read_text())
            assert report['passed']
            diagnostic.PARAMETERS[level][label] = report['parameters']
            paths.add(path)
        REFERENCES[level] = original_report['rows']+fresh_report['rows']
        for index in (0, 18, 47):
            row = REFERENCES[level][index]
            mode = 'original' if index < 18 else row['mode']
            coordinate = row['x'] if index < 18 else row['coordinate']
            tasks.append((level, index, mode, coordinate, row['u']))
    hashes = {str(path.relative_to(ROOT)): diagnostic.digest(path) for path in sorted(paths)}
    with ProcessPoolExecutor(max_workers=9) as pool:
        rows = list(pool.map(evaluate, tasks))
    assert hashes == {name: diagnostic.digest(ROOT/name) for name in hashes}
    result = dict(passed=all(row['passed'] for row in rows), rows=rows, hashes=hashes,
                  scope='Nine fixed polynomial regression cases: original index0, offgrid index18 and final horizon index47 at all three resolutions; all four fits and both precisions. Only reference target callback replaced in this separate process. Exact saved40-digit pair equality, not independent physics validation or new non-polynomial fit acceptance.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(passed=result['passed'], cases=[(row['level'], row['index'], row['pairs_exact']) for row in rows]), indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
