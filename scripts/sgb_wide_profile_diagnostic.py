"""Precision, reflection and finite-offset plateau checks for the wider scan."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'data/derived/sgb-ingoing-wide-profile-v1'
OUT = BASE/'diagnostic.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = [BASE/f'report-{d}.json' for d in (90,110)]
    low,high = [json.loads(p.read_text()) for p in paths]
    assert low['hashes']==high['hashes']
    assert len(low['rows'])==len(high['rows'])==32
    precision,parity,rows = [],[],[]
    with mp.workdps(80):
        for a,b in zip(low['rows'],high['rows']):
            assert (a['u'],a['offset'])==(b['u'],b['offset'])
            for name in ('signed_rr','metric_rr','source_rr'):
                x,y = mp.mpf(a[name]),mp.mpf(b[name])
                precision.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
        assert max(precision)<mp.mpf('1e-30')
        for offset in (1e-6,1e-8,1e-10,1e-12):
            pair = [next(r for r in high['rows'] if r['u']==u and r['offset']==offset) for u in (.463,-.463)]
            signs = (1,1,-1,1)
            error = max(abs(mp.mpf(pair[0]['ingoing_matrix'][i][j])-signs[i]*signs[j]*mp.mpf(pair[1]['ingoing_matrix'][i][j])) for i in range(4) for j in range(4))
            scale = max(abs(mp.mpf(v)) for row in pair[0]['ingoing_matrix'] for v in row)
            parity.append(float(error/max(scale,mp.mpf('1e-40'))))
        assert max(parity)<1e-12
        for u in sorted(set(r['u'] for r in high['rows'])):
            selected = sorted((r for r in high['rows'] if r['u']==u),key=lambda r:-r['offset'])
            before,after = selected[-2:]
            b,a = mp.mpf(before['signed_rr']),mp.mpf(after['signed_rr'])
            rows.append(dict(u=u,finest_rr=float(a),finest_component_max=after['ingoing_covariant'],
                             relative_last_rr_change=float(abs(a-b)/max(abs(a),mp.mpf('1e-40'))),
                             last_effective_growth_power=float(mp.log(abs(a/b))/mp.log(100)),
                             samples=[dict(offset=r['offset'],rr=r['signed_rr'],component_max=r['ingoing_covariant']) for r in selected]))
    paths += [Path(__file__),ROOT/'scripts/sgb_ingoing_wide_profile.py',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,max_relative_precision_step_difference=float(max(precision)),
                  max_reflection_relative_error=max(parity),
                  max_last_rr_relative_change=max(r['relative_last_rr_change'] for r in rows),
                  max_finest_component=max(r['finest_component_max']['value'] for r in rows),
                  scope='Finite-offset scan at eight angles including one reflection pair. Effective growth power is descriptive, not proof of a horizon limit. Full matrices saved at binary64 output precision; signed rr also saved as 50-digit strings.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Wide diagnostic replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','hashes')},indent=2))
    print(json.dumps([{k:v for k,v in r.items() if k!='samples'} for r in rows],indent=2))


if __name__=='__main__':
    main()
