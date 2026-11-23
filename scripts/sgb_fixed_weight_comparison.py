"""Compare degree-dependent and fixed numeric component-weight experiments."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'data/derived/sgb-fixed-weight-angular-v1'
OUT = BASE/'comparison.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = []
    def read(relative):
        path = ROOT/relative
        paths.append(path)
        return json.loads(path.read_text())
    fixed = read('data/derived/sgb-fixed-weight-angular-v1/report.json')
    original = read('data/derived/sgb-corrected-angular-sequence-v1/report.json')
    old_horizon = read('data/derived/sgb-corrected-angular-horizon-v1/report-110.json')
    low = read('data/derived/sgb-fixed-weight-horizon-v1/report-90.json')
    high = read('data/derived/sgb-fixed-weight-horizon-v1/report-110.json')
    assert low['hashes']==high['hashes']
    assert len(low['rows'])==len(high['rows'])==18
    errors = []
    with mp.workdps(80):
        for a,b in zip(low['rows'],high['rows']):
            assert (a['lmax'],a['u'],a['offset'])==(b['lmax'],b['u'],b['offset'])
            for key in ('signed_rr','metric_rr','source_rr'):
                x,y = mp.mpf(a[key]),mp.mpf(b[key])
                errors.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
        assert max(errors)<mp.mpf('1e-30')
    reference = fixed['rows'][1]['component_norms']
    rows = []
    for new,old in zip(fixed['rows'],original['rows']):
        assert new['lmax']==old['lmax']
        assert new['component_norms']==reference
        ell = new['lmax']
        ext_old = read(f'data/derived/sgb-corrected-angular-exterior-v1/degree-{ell}.json')
        ext_new = read(f'data/derived/sgb-fixed-weight-exterior-v1/degree-{ell}.json')
        assert [(r['x'],r['u']) for r in ext_old['rows']]==[(r['x'],r['u']) for r in ext_new['rows']]
        ratio = np.array(new['native_component_norms'])/np.array(reference)
        normalized_ratio = ratio/ratio[0]
        horizon = lambda report: max(r['ingoing_covariant']['value'] for r in report['rows'] if r['lmax']==ell and r['offset']==1e-10)
        rows.append(dict(lmax=ell,native_norm_ratios_to_reference=ratio.tolist(),
                         relative_component_norm_ratios=normalized_ratio.tolist(),
                         old_corrected_exterior=ext_old['max_corrected_scaled'],
                         fixed_corrected_exterior=ext_new['max_corrected_scaled'],
                         old_corrected_horizon=horizon(old_horizon),fixed_corrected_horizon=horizon(high),
                         max_coefficient_change=float(np.max(abs(np.array(new['coefficients'])-np.array(old['coefficients'])))),
                         old_corner=old['corner_frame_r4_max'],fixed_corner=new['corner_frame_r4_max']))
    paths += [Path(__file__),ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(rows=rows,max_relative_precision_step_difference=float(max(errors)),
                  scope='One-factor numeric component-weight control, same cache/boundaries/rank cutoff and corrected holdouts. Column equilibration still degree-specific. No physical qualification or convergence certificate.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Fixed-weight comparison replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='hashes'},indent=2))


if __name__=='__main__':
    main()
