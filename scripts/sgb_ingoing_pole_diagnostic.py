"""Precision and window checks for apparent poles of a fixed numerical residual."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp

from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'data/derived/sgb-ingoing-extended-scan-v1'
OUT = BASE/'pole-diagnostic.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = [BASE/f'report-{d}.json' for d in (70,90)]
    low,high = [json.loads(p.read_text()) for p in paths]
    assert low['hashes']==high['hashes']
    assert len(low['rows'])==len(high['rows'])==33
    fits,summary = [],[]
    with mp.workdps(70):
        errors = []
        for first,second in zip(low['rows'],high['rows']):
            assert (first['u'],first['offset'])==(second['u'],second['offset'])
            for key in ('signed_rr','metric_rr','source_rr'):
                a,b = mp.mpf(first[key]),mp.mpf(second[key])
                errors.append(abs(a-b)/max(abs(b),mp.mpf('1e-30')))
        assert max(errors)<mp.mpf('1e-25')
        for u in (.3,.97,.998):
            rows = [r for r in high['rows'] if r['u']==u]
            for start in (0,2,4,5):
                selected = rows[start:start+6]
                eps = [mp.mpf(str(r['offset'])) for r in selected]
                tau = max(eps)
                y = mp.matrix([e*e*mp.mpf(r['signed_rr']) for e,r in zip(eps,selected)])
                for degree in (3,4):
                    matrix = mp.matrix([[(e/tau)**j for j in range(degree+1)] for e in eps])
                    coef,resnorm = mp.qr_solve(matrix,y)
                    predict = lambda e: mp.fsum(coef[j]*(e/tau)**j for j in range(degree+1))/e**2
                    holdout = []
                    for r in rows[start+6:]:
                        e = mp.mpf(str(r['offset']))
                        actual = mp.mpf(r['signed_rr'])
                        holdout.append(dict(offset=float(e),relative_error=float(abs(predict(e)-actual)/max(abs(actual),mp.mpf('1e-30')))))
                    fits.append(dict(u=u,degree=degree,offset_max=float(max(eps)),offset_min=float(min(eps)),
                                     c_minus2=float(coef[0]),c_minus1=float(coef[1]/tau),
                                     constant=float(coef[2]/tau**2),scaled_fit_residual=float(resnorm),
                                     finer_holdouts=holdout))
            summary.append(dict(u=u,samples=[{k:r[k] for k in ('offset','signed_rr','metric_rr','source_rr','epsilon_squared_rr')} for r in rows]))
        precision_error = float(max(errors))
    paths += [Path(__file__),ROOT/'scripts/sgb_ingoing_extended_scan.py',ROOT/'scripts/sgb_rotating_clustered.py']
    report = dict(max_relative_precision_step_difference=precision_error,window_fits=fits,signed_samples=summary,
                  model='Fit epsilon^2*R_rr as polynomial of epsilon/tau; degrees3/4, six points, shifted windows and finer holdouts.',
                  scope='Diagnostic of fixed binary64 numerical fit only; no proof of poles of exact solution, no physical invariant or new physics. Saved horizon differs from exact Kerr root by about6.3e-17.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Pole diagnostic replay passed')
    else:
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(max_relative_precision_step_difference=precision_error,window_fits=fits),indent=2))


if __name__=='__main__':
    main()
