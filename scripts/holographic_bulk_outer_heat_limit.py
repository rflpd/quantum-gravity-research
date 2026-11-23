"""Exact wall-first heat remainder and a joint-path boundary contact."""
import argparse
import json

import numpy as np
from scipy.integrate import quad_vec
from scipy.special import erfc, ive

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_normal_anisotropic import angles
from holographic_bulk_heat_outer_ir import subtracted_modes, PREDICTION, slopes

OUT=ROOT/'data/derived/holographic-bulk-outer-heat-limit-v1/report.json'


def elliptic(p,ell,order=96):
    if min(p,ell)<=0 or not np.all(np.isfinite([p,ell])):
        raise ValueError('Positive finite p and ell required')
    cosine,_,weights=angles(order)
    a=(p*ell)**2/4
    s=np.sqrt(a)
    c2=cosine*cosine
    m2=2*np.pi*np.dot(weights,c2*c2*np.exp(-a*c2))
    sub_m1=2*np.pi*np.dot(weights,c2*np.expm1(-a*(1+c2)))
    m0_minus_2m1=2*np.pi*ive(1,a/2)
    sigma=-np.sqrt(np.pi)/(2*np.sqrt(2)*ell)*sub_m1+p*np.pi*m2*erfc(s)/(4*np.sqrt(2))
    delta=p/np.sqrt(2)*(np.exp(-a)*m0_minus_2m1*np.sqrt(np.pi)/(2*s)
        +m2*((1.5+a)*np.pi*erfc(s)/2-np.exp(-a)*np.sqrt(np.pi)*s/2))
    return np.array([sigma,delta])


def polar(p,ell,order=96):
    cosine,_,weights=angles(order)
    def fn(t):
        return t*np.exp(-t*t)*(subtracted_modes(t/ell,p,cosine,0.)@weights)
    edges=sorted(set([0.,ell*p/2,ell*p,.1,1.,5.,10.]))
    value=np.zeros(2)
    for lo,hi in zip(edges[:-1],edges[1:]):
        result,_=quad_vec(fn,lo,hi,epsabs=1e-12*ell*ell*p,epsrel=1e-10)
        value+=result
    exponent=-ell*ell*p*p/4
    value*=8*np.pi/np.sqrt(2)*np.exp(exponent)/ell**2
    value[0]+=np.expm1(exponent)*(-np.pi*np.sqrt(np.pi)/(2*np.sqrt(2)*ell))
    return value


def make_report():
    rows=[]
    for p in [.5,1.,2.]:
        samples=[]
        for ell in [.08,.04,.02,.01,.003]:
            value=elliptic(p,ell)
            samples.append(dict(ell=ell,value=value.tolist(),
                relative_error=np.abs(value/(p*PREDICTION)-1).tolist(),
                angular_error=float(np.max(np.abs((value-elliptic(p,ell,64))/(p*PREDICTION))))))
        rows.append(dict(p=p,samples=samples))
    cross=[]
    for p in [.5,2.]:
        for ell in [.08,.01]:
            value,independent=elliptic(p,ell),polar(p,ell)
            cross.append(dict(p=p,ell=ell,elliptic=value.tolist(),polar=independent.tolist(),
                relative_error=float(np.max(np.abs((value-independent)/(p*PREDICTION))))))
    joint=[]
    c=.5
    shift=c*np.pi/np.sqrt(2)
    for ell in [.08,.04,.02,.01,.003]:
        p=1.
        value,_=slopes(p,c*ell**2,ell)
        remainder=p*value[0]+shift
        joint.append(dict(ell=ell,wall=c*ell**2,sigma_remainder=float(remainder),
            wall_first_difference=float(remainder-PREDICTION[0]),
            shifted_target_error=float(abs(remainder-PREDICTION[0]-shift)/shift)))
    gates=dict(elliptic_polar=max(r['relative_error'] for r in cross)<1e-7,
        angular=max(s['angular_error'] for r in rows for s in r['samples'])<1e-10,
        limit=max(max(r['samples'][-1]['relative_error']) for r in rows)<.005,
        convergence=all(all(b<a for a,b in zip(errors[:-1],errors[1:]))
            for r in rows for errors in zip(*(s['relative_error'] for s in r['samples']))),
        joint_contact=joint[-1]['shifted_target_error']<min(.02,joint[0]['shifted_target_error']))
    paths=['docs/holographic_bulk_outer_heat_limit_protocol_20261013.md',
        'scripts/holographic_bulk_outer_heat_limit.py','tests/test_holographic_bulk_outer_heat_limit.py',
        'scripts/holographic_bulk_heat_outer_ir.py','scripts/holographic_bulk_normal_anisotropic.py']
    return dict(rows=rows,cross=cross,joint=joint,joint_shift=float(shift),
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Wall-first outer coefficient limit; retained collar/physical charges not evaluated.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full outer heat-limit replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gate failure preserved')


if __name__=='__main__':
    main()
