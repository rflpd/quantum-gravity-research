"""Corrected true-horizon residuals for old, factored and replay fits."""
import argparse
import hashlib
import json
from pathlib import Path
import mpmath as mp
import numpy as np
from sgb_native_horizon import quantities,profiles,correction
from sgb_factored_infinity import jets
from sgb_spectral_precision_audit import spectral_jets
from sgb_rotating_pilot import local_maps,INPUT as SCALAR
from sgb_kerr_source import metric_function
from sgb_source_precision_audit import source_at
from sgb_operator_precision_audit import mp_ricci
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT/'data/derived/sgb-factored-fit-v1'
OLD = ROOT/'data/derived/sgb-covered-radial-sequence-v1/degree-26.json'
OUT = ROOT/'data/derived/sgb-factored-horizon-residual-v1'


def compute(digits):
    original = json.loads((FIT/'report.json').read_text())['rows'][0]['parameters']
    replay = json.loads((FIT/'replay.json').read_text())['observed']['rows'][0]['parameters']
    old = np.array(json.loads(OLD.read_text())['rows'][0]['coefficients']).reshape(4,27,16)
    scalar = next(v for v in json.loads(SCALAR.read_text())['results'] if v['a']==.85)
    ells = sorted(map(int,scalar['coefficients128']))
    sc = np.array([scalar['coefficients128'][str(ell)] for ell in ells]).T
    fn = metric_function()
    mapping,_ = local_maps()
    rows,boundaries,checks = [],[],[]
    with mp.workdps(digits):
        a,p = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        evaluators = dict(old=lambda r,u:[v for f in old for v in spectral_jets(f,range(0,31,2),p/r,u,p)],
                          factored=lambda r,u:jets(original,26,30,p/r,u,p),
                          replay=lambda r,u:jets(replay,26,30,p/r,u,p))
        for us in ('.137','.731','.9999'):
            u = mp.mpf(us)
            cached = {}
            for name,evaluate in evaluators.items():
                data = profiles(evaluate,a,root,u)
                cached[name] = data
                h = evaluate(root,u)
                raw = quantities(h,a,root,u)
                fixed = quantities([v+w for v,w in zip(h,correction(data,root,root))],a,root,u)
                errors = [abs(fixed[0]),abs(fixed[1]-data[3][1]),abs(fixed[2]-data[3][2])]
                assert max(errors)<mp.mpf('1e-65')
                checks.append(float(max(errors)))
                boundaries.append(dict(arm=name,u=float(u),null=mp.nstr(raw[0],40),kappa_variation=mp.nstr(raw[1]-data[3][1],40),omega_difference_variation=mp.nstr(raw[2]-data[3][2],40),
                                       null_jets=[mp.nstr(v,40) for v in data[0]],slope_jets=[mp.nstr(v,40) for v in data[1]]))
            for offset in ('1e-8','1e-10'):
                r = root+mp.mpf(offset)
                bg = list(map(mp.mpf,fn(a,r,u)))
                g = mp.matrix([[bg[4*i+j] for j in range(4)] for i in range(4)])
                sigma,delta = r*r+a*a*u*u,r*r-2*r+a*a
                sine2 = 1-u*u
                J = mp.eye(4)
                J[0,1],J[3,1],J[2,2] = -(r*r+a*a)/delta,-a/delta,-mp.sqrt(sine2)
                exact = mp.matrix(4)
                exact[0,0] = -(1-2*r/sigma)
                exact[0,1] = exact[1,0] = 1
                exact[0,3] = exact[3,0] = -2*a*r*sine2/sigma
                exact[1,3] = exact[3,1] = -a*sine2
                exact[2,2] = sigma
                exact[3,3] = sine2*(r*r+a*a+2*a*a*r*sine2/sigma)
                assert max(abs(v) for v in J.T*g*J-exact)<mp.mpf('1e-50')
                source,_,_ = source_at(fn,a,r,u,spectral_jets(sc,ells,p/r,u,p))
                matrix = np.asarray(mapping(a,r,u),dtype=object)
                for name,evaluate in evaluators.items():
                    values = evaluate(r,u)
                    values = [v+w for v,w in zip(values,correction(cached[name],root,r))]
                    h = [mp.fsum(mp.mpf(matrix[k,t])*values[t] for t in range(24)) for k in range(112)]
                    step = mp.power(10,-digits//2)
                    ricci = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    residual = mp.matrix([[mp.im(ricci[i,j])/step-source[i,j] for j in range(4)] for i in range(4)])
                    covariant = residual*g
                    ingoing = J.T*covariant*J
                    roundtrip = max(abs(v) for v in (J.T**-1)*ingoing*(J**-1)-covariant)
                    trace_error = abs(sum(residual[i,i] for i in range(4))-sum((ingoing*(exact**-1))[i,i] for i in range(4)))
                    assert max(roundtrip,trace_error)<mp.mpf('1e-50')
                    checks.append(float(max(roundtrip,trace_error)))
                    rows.append(dict(arm=name,u=float(u),offset=float(offset),signed_rr=mp.nstr(ingoing[1,1],40),ingoing_max=float(max(abs(v) for v in ingoing))))
                    print(f'digits={digits} u={us} offset={offset} {name} done',flush=True)
    paths = [Path(__file__),FIT/'report.json',FIT/'replay.json',OLD,SCALAR]+[ROOT/'scripts'/f'{name}.py' for name in
        ('sgb_native_horizon','sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_pilot','sgb_kerr_source','sgb_source_precision_audit',
         'sgb_operator_precision_audit','sgb_rotating_clustered','sgb_nullness_profile','sgb_kappa_profile','sgb_omega_profile')]
    return dict(digits=digits,rows=rows,boundaries=boundaries,max_check=max(checks),hashes={str(v.relative_to(ROOT)):hashlib.sha256(v.read_bytes()).hexdigest() for v in paths},
                scope='Native jets, true root, analytic diagnostic corrections, finite offsets. No coefficient expansion or refit. Same-code precision checks; chart components, not invariant convergence.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute(args.digits)
    out = OUT/f'report-{args.digits}.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Native horizon residual replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=True)
        with out.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
