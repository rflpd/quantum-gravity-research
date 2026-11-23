"""Precision, replay and retained-control comparisons for split-design fit."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-split-design-fit-v2'


def main():
    paths = []
    def read(path):
        paths.append(path)
        return json.loads(path.read_text())
    fit = read(OUT/'report.json')
    replay = read(OUT/'replay.json')
    for path,digest in fit['hashes'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest
    comparisons = {}
    for mode in ('exterior','horizon'):
        a,b = [read(OUT/f'{mode}-{digits}.json') for digits in (90,110)]
        assert a['hashes']==b['hashes'] and len(a['rows'])==len(b['rows'])
        previous = read(ROOT/f'data/derived/sgb-mp-recovery-v1/{mode}-90.json')
        baseline_path = ROOT/'data/derived/sgb-factored-fit-v1/probes-90.json' if mode=='exterior' else ROOT/'data/derived/sgb-factored-horizon-residual-v1/report-90.json'
        baseline = read(baseline_path)
        rows = []
        for x,y in zip(a['rows'],b['rows']):
            if mode=='exterior':
                assert (x['x'],x['u'])==(y['x'],y['u'])
                assert x['factored_vector']==y['factored_vector'] and x['old_vector']==y['old_vector']
                matches = lambda r:(r['x'],r['u'])==(x['x'],x['u'])
                old = next(r for r in previous['rows'] if matches(r))
                base = next(r for r in baseline['rows'] if matches(r))
                rows.append(dict(x=x['x'],u=x['u'],unconditioned=base['factored_max'],recovery_only=old['factored_max'],split_fit=x['factored_max']))
            else:
                assert (x['u'],x['offset'])==(y['u'],y['offset']) and x['signed_rr']==y['signed_rr']
                matches = lambda r:(r['u'],r['offset'])==(x['u'],x['offset'])
                old = next(r for r in previous['rows'] if matches(r))
                base = next(r for r in baseline['rows'] if r['arm']=='factored' and matches(r))
                rows.append(dict(u=x['u'],offset=x['offset'],unconditioned=float(base['signed_rr']),recovery_only=float(old['signed_rr']),split_fit=float(x['signed_rr'])))
        comparisons[mode] = rows
    paths.append(Path(__file__))
    report = dict(precision_strings_equal=True,fit_replay_passed=replay['passed'],fit_replay_failure=replay['failure'],comparisons=comparisons,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Fixed degree26, unchanged sample coverage and physical weights. Same-code checks, no resolution convergence or independent physical review.')
    path = OUT/'check.json'
    if path.exists():
        assert json.loads(path.read_text())==report
    else:
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
