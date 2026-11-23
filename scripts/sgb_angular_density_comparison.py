"""One-factor training-density comparison against fixed-weight degree30."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-angular-density-fit-v1/comparison.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = []
    def read(name):
        path = ROOT/'data/derived'/name
        paths.append(path)
        return json.loads(path.read_text())
    old = read('sgb-fixed-weight-angular-v1/degree-30.json')['rows'][0]
    new = read('sgb-angular-density-fit-v1/degree-30.json')['rows'][0]
    assert (old['n'],old['lmax'],old['component_norms'])==(new['n'],new['lmax'],new['component_norms'])
    old_ext = read('sgb-fixed-weight-exterior-v1/degree-30.json')
    new_ext = read('sgb-angular-density-exterior-v1/degree-30.json')
    assert [(r['x'],r['u']) for r in old_ext['rows']]==[(r['x'],r['u']) for r in new_ext['rows']]
    old_h = read('sgb-fixed-weight-horizon-v1/report-110.json')
    low = read('sgb-angular-density-horizon-v1/report-90.json')
    high = read('sgb-angular-density-horizon-v1/report-110.json')
    assert low['hashes']==high['hashes']
    assert len(low['rows'])==len(high['rows'])==6
    errors = []
    with mp.workdps(80):
        for a,b in zip(low['rows'],high['rows']):
            assert (a['u'],a['offset'])==(b['u'],b['offset'])
            for key in ('signed_rr','metric_rr','source_rr'):
                x,y = mp.mpf(a[key]),mp.mpf(b[key])
                errors.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
        assert max(errors)<mp.mpf('1e-30')
    horizon = []
    for point in high['rows']:
        old_point = next(r for r in old_h['rows'] if r['lmax']==30 and r['u']==point['u'] and r['offset']==point['offset'])
        horizon.append(dict(u=point['u'],offset=point['offset'],old_rr=old_point['signed_rr'],dense_rr=point['signed_rr']))
    cache = read('sgb-angular-density-cache-v1/report.json')
    assert cache['holdout_arrays_identical']
    summary = {}
    for name,row,ext in (('old',old,old_ext),('dense',new,new_ext)):
        summary[name] = dict(condition=row['condition'],rank=row['rank'],
                             interior_scaled=row['test_frame_r4_max'],corner_scaled=row['corner_frame_r4_max'],
                             corrected_exterior_scaled=ext['max_corrected_scaled'])
    paths += [Path(__file__),ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(summary=summary,horizon=horizon,training_counts=[1152,len(cache['train'])],
                  max_relative_precision_step_difference=float(max(errors)),
                  scope='Angular training24->36 only; fixed radial26/angular30 and numeric weights, shared cached and fresh corrected holdouts. Numeric tensor components, not physical observables.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Density comparison replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
