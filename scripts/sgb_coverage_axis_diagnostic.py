"""Summarize angular trends and retained replay sensitivity, no refitting."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'data/derived/sgb-coverage-axis-map-v1'


def compute():
    paths = [BASE/f'report-{d}.json' for d in (90,110)]
    first,second = [json.loads(p.read_text()) for p in paths]
    assert first['hashes']==second['hashes']
    assert len(first['rows'])==len(second['rows'])==63
    identity = lambda row:(row['arm'],row['u'],row['offset'])
    assert len({identity(r) for r in first['rows']})==63
    with mp.workdps(100):
        errors = []
        for a,b in zip(first['rows'],second['rows']):
            assert identity(a)==identity(b)
            for key in ('signed_rr','metric_rr','source_rr'):
                x,y = mp.mpf(a[key]),mp.mpf(b[key])
                errors.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
        assert max(errors)<mp.mpf('1e-30')
        lookup = {identity(row):row for row in second['rows']}
        angles = sorted({r['u'] for r in second['rows']})
        rows = []
        for offset in sorted({r['offset'] for r in second['rows']},reverse=True):
            samples = []
            for u in angles:
                rr = {arm:mp.mpf(lookup[arm,u,offset]['signed_rr']) for arm in ('baseline','hp','hp_replay')}
                difference = abs(rr['hp']-rr['baseline'])
                replay = abs(rr['hp_replay']-rr['hp'])
                samples.append(dict(u=u,signed_rr={k:float(v) for k,v in rr.items()},
                                    hp_change_from_baseline=float(difference),hp_replay_difference=float(replay),
                                    replay_to_coverage_difference=float(replay/difference) if difference else None,
                                    peaks={arm:lookup[arm,u,offset]['ingoing_covariant'] for arm in rr}))
            rows.append(dict(offset=offset,samples=samples,
                             max_replay_difference=max(r['hp_replay_difference'] for r in samples),
                             max_coverage_difference=max(r['hp_change_from_baseline'] for r in samples),
                             max_rr_by_arm={arm:max(abs(r['signed_rr'][arm]) for r in samples) for arm in ('baseline','hp','hp_replay')}))
    paths += [Path(__file__),ROOT/'scripts/sgb_coverage_axis_map.py',ROOT/'scripts/sgb_rotating_clustered.py']
    return dict(rows=rows,max_relative_precision_step_difference=float(max(errors)),
                hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Fixed retained solutions and fresh angular/radial probes. rr is a coordinate component, not invariant. A single replay pair does not bound all solve uncertainty; finite angular trends do not prove axis regularity.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    path = BASE/'diagnostic.json'
    if args.verify:
        compare(json.loads(path.read_text()),report)
        print('Axis-map diagnostic replay passed')
    else:
        with path.open('x') as handle:
            json.dump(report,handle,indent=2)
    print(json.dumps([{k:v for k,v in row.items() if k!='samples'} for row in report['rows']],indent=2))


if __name__=='__main__':
    main()
