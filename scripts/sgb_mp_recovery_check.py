"""Precision and outcome comparisons for recovery-only variant."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-mp-recovery-v1'
PRIOR = ROOT/'data/derived/sgb-refined-precondition-fit-v1'


def main():
    paths = []
    def read(path):
        paths.append(path)
        return json.loads(path.read_text())
    parameters = read(OUT/'report.json')
    assert all(isinstance(p,str) for p in parameters['rows'][0]['parameters'])
    comparisons = {}
    for mode in ('exterior','horizon'):
        a,b = [read(OUT/f'{mode}-{d}.json') for d in (90,110)]
        previous = read(PRIOR/f'{mode}-90.json')
        assert a['hashes']==b['hashes'] and len(a['rows'])==len(b['rows'])
        results = []
        for x,y in zip(a['rows'],b['rows']):
            if mode=='exterior':
                assert (x['x'],x['u'])==(y['x'],y['u'])
                assert x['factored_vector']==y['factored_vector'] and x['old_vector']==y['old_vector']
                old = next(r for r in previous['rows'] if (r['x'],r['u'])==(x['x'],x['u']))
                results.append(dict(x=x['x'],u=x['u'],before=old['factored_max'],after=x['factored_max']))
            else:
                assert (x['u'],x['offset'])==(y['u'],y['offset']) and x['signed_rr']==y['signed_rr']
                old = next(r for r in previous['rows'] if r['arm']=='factored' and (r['u'],r['offset'])==(x['u'],x['offset']))
                results.append(dict(u=x['u'],offset=x['offset'],before=float(old['signed_rr']),after=float(x['signed_rr'])))
        comparisons[mode] = results
    for path in list(paths):
        report = json.loads(path.read_text())
        for relative,digest in report.get('hashes',{}).items():
            assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==digest
    paths.append(Path(__file__))
    report = dict(precision_strings_equal=True,decimal_parameters_preserved=True,comparisons=comparisons,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same-code precision consistency, raw exterior and corrected horizon comparisons. Fixed solve, recovery only; not a qualified metric.')
    target = OUT/'check.json'
    if target.exists():
        assert json.loads(target.read_text())==report
    else:
        target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
