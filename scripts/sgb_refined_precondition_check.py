"""Compare precision and retained controls without selecting best retries."""
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-refined-precondition-fit-v1'


def main():
    paths = []
    def read(path):
        paths.append(path)
        return json.loads(path.read_text())
    fit = read(OUT/'report.json')
    replay = read(OUT/'replay.json')
    for path,digest in fit['hashes'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest
    reports = {}
    for mode in ('exterior','horizon'):
        a,b = [read(OUT/f'{mode}-{d}.json') for d in (90,110)]
        assert a['hashes']==b['hashes'] and len(a['rows'])==len(b['rows'])
        for x,y in zip(a['rows'],b['rows']):
            if mode=='exterior':
                assert (x['x'],x['u'])==(y['x'],y['u'])
                assert x['old_vector']==y['old_vector'] and x['factored_vector']==y['factored_vector']
            else:
                assert (x['arm'],x['u'],x['offset'])==(y['arm'],y['u'],y['offset'])
                assert x['signed_rr']==y['signed_rr']
        if mode=='horizon':
            assert a['boundaries']==b['boundaries']
        reports[mode] = a
    previous = read(ROOT/'data/derived/sgb-factored-horizon-residual-v1/report-90.json')
    comparisons = []
    with mp.workdps(80):
        for row in reports['horizon']['rows']:
            if row['arm']!='factored' or row['offset']!=1e-10:
                continue
            matching = lambda r:r['u']==row['u'] and r['offset']==row['offset']
            old = next(r for r in previous['rows'] if matching(r) and r['arm']=='old')
            unconditioned = next(r for r in previous['rows'] if matching(r) and r['arm']=='factored')
            repeated = next(r for r in reports['horizon']['rows'] if matching(r) and r['arm']=='replay')
            comparisons.append(dict(u=row['u'],old=float(old['signed_rr']),unconditioned=float(unconditioned['signed_rr']),
                                    preconditioned=float(row['signed_rr']),replay=float(repeated['signed_rr']),
                                    replay_delta=float(abs(mp.mpf(row['signed_rr'])-mp.mpf(repeated['signed_rr'])))))
    paths.append(Path(__file__))
    report = dict(precision_strings_equal=True,fit_replay_passed=replay['passed'],fit_replay_failure=replay['failure'],horizon_comparisons=comparisons,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same-implementation precision checks; three corrected horizon angles, not a limit or convergence. Fit replay status retained independently of this evidence check.')
    target = OUT/'check.json'
    if target.exists():
        assert json.loads(target.read_text())==report
    else:
        target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
