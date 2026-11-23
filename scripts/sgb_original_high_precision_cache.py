"""Full original training-grid operator rebuild; retain unmasked raw pairs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
import sgb_original_operator_precision_pilot as audit

ROOT = audit.ROOT
OUT = ROOT/'data/derived/sgb-original-high-precision-cache-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    prior = json.loads((audit.OUT/'report.json').read_text())
    assert prior['passed']
    for name, value in prior['hashes'].items():
        assert audit.digest(ROOT/name) == value
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=32, initializer=audit.pilot.initialize) as pool:
        for row in pool.map(audit.evaluate, range(1728)):
            path = OUT/f'point-{row["index"]}.json'
            if args.verify:
                assert json.loads(path.read_text()) == row
            else:
                with path.open('x') as stream:
                    stream.write(json.dumps(row, indent=2)+'\n')
            rows.append(row)
            if len(rows) % 128 == 0:
                print(f'{len(rows)}/1728 points', flush=True)
    arrays = dict(points=np.array([r['point'] for r in rows]),
                  operators=np.array([r['pairs']['100']['operator'] for r in rows]))
    assert np.array_equal(arrays['points'], np.load(audit.OLD)['points'][:1728])
    report = dict(passed=all(r['passed'] for r in rows), points=len(rows), workers=32,
                  failed_indices=[r['index'] for r in rows if not r['passed']], gates=prior['gates'],
                  maxima=dict(precision_error=max(float(r['precision_error']) for r in rows),
                              **{key:max(float(r['pairs'][d][key]) for r in rows for d in ('100','120'))
                                 for key in ('closure','old_action_error','old_coefficient_error')}),
                  hashes={str(p.relative_to(ROOT)):audit.digest(p) for p in
                          (Path(__file__), Path(audit.__file__), audit.OUT/'report.json', audit.OLD)},
                  point_hashes={f'point-{r["index"]}.json':audit.digest(OUT/f'point-{r["index"]}.json') for r in rows},
                  scope='All1728 original training points; dual precision all24 operator columns and six fixed corrected-map actions per point. Raw near-zero tails retained, no masks or exact-zero claims. Gates are scaled absolute tolerances, not 80-digit equality. No source change, full design, rank or fit.')
    path = OUT/'report.json'
    array_path = OUT/'operators.npz'
    if args.verify:
        if report['passed']:
            with np.load(array_path) as saved:
                assert set(saved.files) == set(arrays)
                for key, value in arrays.items():
                    assert np.array_equal(saved[key], value)
            report['array_sha256'] = audit.digest(array_path)
        assert json.loads(path.read_text()) == report
    else:
        if report['passed']:
            np.savez_compressed(array_path, **arrays)
            report['array_sha256'] = audit.digest(array_path)
        path.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','point_hashes')}, indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
