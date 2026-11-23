"""Fresh residuals of decimal-preserved recovery-only parameters."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch
import mpmath as mp
import numpy as np
import sgb_factored_fit_probes as exterior
from sgb_factored_infinity import jets
from sgb_native_horizon import profiles,correction,quantities
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-mp-recovery-v1'


def horizon(digits):
    params = json.loads((OUT/'report.json').read_text())['rows'][0]['parameters']
    scalar = next(r for r in json.loads(exterior.SCALAR.read_text())['results'] if r['a']==.85)
    ells = sorted(map(int,scalar['coefficients128']))
    sc = np.array([scalar['coefficients128'][str(ell)] for ell in ells]).T
    fn = exterior.metric_function()
    mapping,_ = exterior.local_maps()
    rows,checks = [],[]
    with mp.workdps(digits):
        a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        evaluate = lambda r,u:jets(params,26,30,p/r,u,p)
        for us in ('.137','.731','.9999'):
            u = mp.mpf(us)
            data = profiles(evaluate,a,root,u)
            h = [v+w for v,w in zip(evaluate(root,u),correction(data,root,root))]
            q = quantities(h,a,root,u)
            assert max(abs(q[0]),abs(q[1]-data[3][1]),abs(q[2]-data[3][2]))<mp.mpf('1e-65')
            for offset in ('1e-8','1e-10'):
                r = root+mp.mpf(offset)
                bg = list(map(mp.mpf,fn(a,r,u)))
                g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
                delta,sigma = r*r-2*r+a*a,r*r+a*a*u*u
                J = mp.eye(4)
                J[0,1],J[3,1],J[2,2] = -(r*r+a*a)/delta,-a/delta,-mp.sqrt(1-u*u)
                exact = mp.matrix(4)
                exact[0,0] = -(1-2*r/sigma)
                exact[0,1] = exact[1,0] = 1
                exact[0,3] = exact[3,0] = -2*a*r*(1-u*u)/sigma
                exact[1,3] = exact[3,1] = -a*(1-u*u)
                exact[2,2] = sigma
                exact[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)
                assert max(abs(v) for v in J.T*g*J-exact)<mp.mpf('1e-50')
                source,_,_ = exterior.source_at(fn,a,r,u,exterior.spectral_jets(sc,ells,p/r,u,p))
                m = np.asarray(mapping(a,r,u),dtype=object)
                values = [v+w for v,w in zip(evaluate(r,u),correction(data,root,r))]
                h = [mp.fsum(mp.mpf(m[k,t])*values[t] for t in range(24)) for k in range(112)]
                step = mp.power(10,-digits//2)
                ricci = exterior.mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                residual = mp.matrix([[mp.im(ricci[i,j])/step-source[i,j] for j in range(4)] for i in range(4)])
                cov = residual*g
                ingoing = J.T*cov*J
                check = max(abs(v) for v in (J.T**-1)*ingoing*(J**-1)-cov)
                assert check<mp.mpf('1e-50')
                checks.append(float(check))
                rows.append(dict(u=float(u),offset=float(offset),signed_rr=mp.nstr(ingoing[1,1],40),ingoing_max=float(max(abs(v) for v in ingoing))))
                print(f'Recovery horizon {digits} u={us} offset={offset}',flush=True)
    paths = [OUT/'report.json',exterior.SCALAR]+[ROOT/'scripts'/f'{name}.py' for name in
        ('sgb_factored_fit_probes','sgb_factored_infinity','sgb_native_horizon','sgb_spectral_precision_audit',
         'sgb_rotating_pilot','sgb_kerr_source','sgb_source_precision_audit','sgb_operator_precision_audit',
         'sgb_nullness_profile','sgb_kappa_profile','sgb_omega_profile','sgb_rotating_clustered')]
    return dict(digits=digits,rows=rows,max_roundtrip=max(checks),hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Native decimal recovered parameters, diagnostic horizon corrections, finite true-root offsets. Not invariant convergence or a refit.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode',choices=('exterior','horizon'),required=True)
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if args.mode=='exterior':
        with patch.object(exterior,'FIT',OUT/'report.json'):
            report = exterior.compute(args.digits)
    else:
        report = horizon(args.digits)
    report['hashes'][str(Path(__file__).relative_to(ROOT))] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['variant'] = 'Recovery only;70digit strings, fixed double solve'
    path = OUT/f'{args.mode}-{args.digits}.json'
    if args.verify:
        compare(json.loads(path.read_text()),report)
        print('Recovery probe replay passed')
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
