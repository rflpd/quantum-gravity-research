"""Common corrected horizon residual and field/derivative comparisons."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_nullness_profile import horizon_defect,correction_jets
from sgb_kappa_profile import slope_defect,slope_jets
from sgb_omega_profile import omega_profiles,omega_jets
from sgb_spectral_precision_audit import spectral_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FITS = ROOT/'data/derived/sgb-coefficient-radial-sequence-v1/report.json'
BASE = ROOT/'data/derived/sgb-coefficient-radial-horizon-v1'
OUT = BASE/'diagnostic.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    data = json.loads(FITS.read_text())
    scans = [json.loads((BASE/f'report-{d}.json').read_text()) for d in (90,110)]
    assert scans[0]['hashes']==scans[1]['hashes']
    assert len(scans[0]['rows'])==len(scans[1]['rows'])==18
    fields,horizon,precision = [],[],[]
    points = [(x,u) for x in ('.071','.283','.571','.813','.987','.9991') for u in ('.217','.887')]
    with mp.workdps(90):
        for a,b in zip(scans[0]['rows'],scans[1]['rows']):
            assert (a['n'],a['lmax'],a['u'],a['offset'])==(b['n'],b['lmax'],b['u'],b['offset'])
            for key in ('signed_rr','metric_rr','source_rr'):
                x,y = mp.mpf(a[key]),mp.mpf(b[key])
                precision.append(abs(x-y)/max(abs(y),mp.mpf('1e-40')))
        assert max(precision)<mp.mpf('1e-30')
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        for fit in data['rows']:
            n,lmax = fit['n'],fit['lmax']
            coeff = np.array(fit['coefficients']).reshape(4,n+1,lmax//2+1)
            cache = {}
            values = []
            for xs,us in points:
                x,u = mp.mpf(xs),mp.mpf(us)
                if us not in cache:
                    cache[us] = (horizon_defect(coeff,lmax,a,root,rp,u),slope_defect(coeff,lmax,a,root,rp,u),omega_profiles(coeff,lmax,a,root,rp,u))
                d,s,o = cache[us]
                r = rp/x
                correction = [v+w for v,w in zip(correction_jets(d,root,r),slope_jets(s,root,r))]+[mp.mpf(0)]*18
                correction = [v+w for v,w in zip(correction,omega_jets(o,root,r))]
                jets = [v for field in coeff for v in spectral_jets(field,range(0,lmax+1,2),x,u,rp)]
                values.append([float(v+w) for v,w in zip(jets,correction)])
            fields.append(dict(n=n,lmax=lmax,corrected_jets=values))
            selected = [r for r in scans[1]['rows'] if r['n']==n and r['lmax']==lmax and r['offset']==1e-10]
            horizon.append(dict(n=n,lmax=lmax,max_component=max(r['ingoing_covariant']['value'] for r in selected),
                                samples=[dict(u=r['u'],rr=r['signed_rr'],peak=r['ingoing_covariant']) for r in selected]))
    differences = []
    for first,second in zip(fields,fields[1:]):
        diff = abs(np.array(second['corrected_jets'])-np.array(first['corrected_jets'])).reshape(len(points),4,6)
        differences.append(dict(from_n=first['n'],to_n=second['n'],
                                max_value_r_u_rr_ru_uu=np.max(diff,axis=(0,1)).tolist(),
                                peak_locations=[dict(point=list(points[np.unravel_index(np.argmax(diff[:,:,j]),diff[:,:,j].shape)[0]]),
                                                     field=int(np.unravel_index(np.argmax(diff[:,:,j]),diff[:,:,j].shape)[1])) for j in range(6)]))
    paths = [Path(__file__),FITS]+[BASE/f'report-{d}.json' for d in (90,110)]+[ROOT/'scripts'/name for name in
        ('sgb_coefficient_radial_sequence.py','sgb_coefficient_radial_horizon.py','sgb_nullness_profile.py',
         'sgb_kappa_profile.py','sgb_omega_profile.py','sgb_spectral_precision_audit.py','sgb_rotating_clustered.py')]
    report = dict(horizon=horizon,field_differences=differences,fields=fields,points=[list(p) for p in points],
                  max_relative_precision_step_difference=float(max(precision)),
                  scope='Fixed angular30, radial22/26/30, same equations/cache/weights; corrected horizon probes and 12 exterior field/derivative probes. Not a global convergence certificate; coordinate derivatives, not invariant curvature errors.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Radial diagnostic replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('horizon','field_differences','max_relative_precision_step_difference')},indent=2))


if __name__=='__main__':
    main()

