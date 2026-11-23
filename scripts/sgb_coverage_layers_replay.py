"""Replay coverage fits from saved added rows, preserving every outcome."""
import json
from pathlib import Path

import numpy as np

import sgb_coverage_layers as pilot

ORIGINAL = pilot.OUT
OUT = pilot.solver.ROOT/'data/derived/sgb-coverage-layers-replay-v1'


def saved_rows(point):
    index = pilot.POINTS.index(point)
    with np.load(ORIGINAL/'extra-rows.npz') as cache:
        rows = [cache[key][index] for key in ('double','double_target','hp','hp_target')]
    audit = json.loads((ORIGINAL/'report.json').read_text())['assembly_audits'][index]
    return (*rows,audit)


def main():
    reference = json.loads((ORIGINAL/'report.json').read_text())
    for path,expected in reference['hashes'].items():
        assert pilot.solver.hashes([pilot.solver.ROOT/path])[path] == expected
    pilot.OUT = OUT
    pilot.build = saved_rows
    pilot.main()
    current = json.loads((OUT/'report.json').read_text())
    results = []
    for first,second in zip(reference['rows'],current['rows']):
        assert first['arm']==second['arm']
        try:
            pilot.solver.compare(first,second)
            error = None
        except AssertionError as exc:
            error = str(exc)
        results.append(dict(arm=first['arm'],passed=error is None,first_failure=error,
                            coefficient_max_change=float(np.max(abs(np.array(first['coefficients'])-np.array(second['coefficients']))))))
    report = dict(results=results,all_passed=all(row['passed'] for row in results),
                  hashes=pilot.solver.hashes([Path(__file__),Path(pilot.__file__),ORIGINAL/'report.json',OUT/'report.json']),
                  scope='Reassembled original-grid fit matrices and replayed all solves; added expanded rows loaded from hashed cache, not reassembled. Original and observed outputs retained. Comparator unchanged.')
    with (OUT/'comparison.json').open('x') as handle:
        json.dump(report,handle,indent=2)
    print(json.dumps(report,indent=2))
    if not report['all_passed']:
        raise SystemExit(1)


if __name__=='__main__':
    main()

