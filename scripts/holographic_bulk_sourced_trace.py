"""Trace sourced action with separate scalar and gravity endpoints."""
import argparse
import json

import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_normal_anisotropic import angles
import holographic_bulk_normal_jet as uniform
import holographic_bulk_trace_finite as scalar

OUT = ROOT/'data/derived/holographic-bulk-sourced-trace-v1/report.json'


def angular_difference(radius, p, beta, wall, cutoff, kind, order=96):
    if p == 0:
        return 0.
    c, _, weights = angles(order)
    rp = np.sqrt(radius**2+p*p/4+radius*p*c)
    rm = np.sqrt(radius**2+p*p/4-radius*p*c)
    Q = rp+rm
    shape = p*p*(1-(2*radius*c/Q)**2)/2
    product_shift = shape-p*p/4
    d = 2*shape/(Q+2*radius)
    q0, q = 2*radius+beta, Q+beta
    eps = 0. if kind == 'heat' else cutoff
    exponential = np.exp(-eps*q0)
    if kind == 'endpoint':
        lr = -eps*d-np.log1p(d/(2*radius))
        return float(np.dot(weights, exponential*(radius*np.expm1(lr)
                          +product_shift/radius*np.exp(lr))))
    if kind == 'scalar_endpoint':
        return float(np.dot(weights, exponential*np.expm1(-eps*d)))
    if kind not in ('heat','radial'):
        raise ValueError('Unknown kind')

    def kinetic(base, lr):
        return base*(2*product_shift*np.exp(lr)+2*radius**2*np.expm1(lr))

    first = kinetic(exponential/q0**2, -eps*d-2*np.log1p(d/q0))
    second = kinetic(exponential/(2*radius*q0),
                     -eps*d-np.log1p(d/(2*radius))-np.log1p(d/q0))
    x = q0*(wall+eps)
    de = scalar.e1_difference(x, d*(wall+eps))
    e0 = uniform.scaled_e1(x)
    de_cut = exponential*(np.expm1(-eps*d)*e0+np.exp(-eps*d)*de)
    inverse_cut = exponential*(np.expm1(-eps*d)/q0-np.exp(-eps*d)*d/(q0*q))
    return float(np.dot(weights, first-beta*eps*second-(1+beta*wall)*de_cut+beta*inverse_cut))


def pairing(cutoff,p,beta,wall,kind,order=96):
    if min(cutoff,beta,wall)<=0 or p<0 or kind not in ('heat','radial','endpoint','scalar_endpoint'):
        raise ValueError('Invalid input')
    end=10. if kind=='heat' else 40.
    edges=sorted(set([0.,cutoff*p/2,cutoff*p,cutoff*beta,cutoff/wall,.1,1.,5.,end]))
    if edges[-1]!=end:
        raise ValueError('Outside frozen domain')
    def integrand(t):
        return t*angular_difference(t/cutoff,p,beta,wall,cutoff,kind,order)*(
            np.exp(-t*t) if kind=='heat' else 1.)
    value=sum(quad(integrand,a,b,epsabs=1e-12*cutoff**2,epsrel=1e-10)[0]
              for a,b in zip(edges[:-1],edges[1:]))/(2*np.pi*cutoff**2)
    if kind=='endpoint':
        return float(cutoff*value)
    if kind=='scalar_endpoint':
        return float(cutoff*value/(wall+cutoff))
    if kind=='heat':
        exponent=-cutoff**2*p*p/4
        zero=1/(8*np.pi*cutoff**2)+uniform.trace_residual(cutoff,wall,beta)
        value=np.exp(exponent)*value+np.expm1(exponent)*zero
    return float(value+p*p*np.log(1/cutoff)/(32*np.pi))


def trace_tail(z,wall,Q,product):
    return 16*np.pi**2/np.sqrt(2)*np.exp(-Q*(z-wall))*(4*product*z/Q**2+4*product/Q**3-2/Q)


def trace_derivative(z,wall,Q,product):
    return 16*np.pi**2/np.sqrt(2)*np.exp(-Q*(z-wall))*(-4*product*z/Q+2)


def radial_metric(wall,Q,product,beta):
    # t=(Q+beta)*s; evaluate the metric-derivative action before radial IBP.
    q=Q+beta
    return quad(lambda t: np.exp(-t)*(1-beta*t/q)*(2*product/Q-1/(wall+t/q))/q,
                0.,np.inf,epsabs=1e-12,epsrel=1e-12)[0]


def make_report():
    rows,metric,uniform_rows=[],[],[]
    for p,beta,wall in ((.5,3.,.04),(1.,3.,.04),(2.,1.,.08)):
        samples=[]
        expected=scalar.prediction(p)
        endpoint_prediction=-p*p/(32*np.pi)
        for cutoff in (3e-5,3e-6,3e-7):
            heat,raw,endpoint,se=[pairing(cutoff,p,beta,wall,k)
                                  for k in ('heat','radial','endpoint','scalar_endpoint')]
            sr=scalar.finite_value(cutoff,p,beta,wall,'radial')
            sh=scalar.finite_value(cutoff,p,beta,wall,'heat')
            prefactor_omission=-np.expm1(-cutoff**2*p*p/4)*(
                1/(8*np.pi*cutoff**2)+uniform.trace_residual(cutoff,wall,beta))
            samples.append(dict(cutoff=cutoff,heat=heat,raw_radial=raw,net_endpoint=endpoint,
                scalar_endpoint=se,gravity_endpoint=endpoint-se,scalar_radial=sr,
                green_error=abs(raw+endpoint-sr)/(p*p),heat_scalar_error=abs(heat-sh)/(p*p),
                endpoint_error=abs(endpoint-endpoint_prediction)/(p*p),
                raw_conversion_error=abs(heat-raw-expected-endpoint_prediction)/(p*p),
                restored_conversion_error=abs(heat-raw-endpoint-expected)/(p*p),
                prefactor_control_error=abs(prefactor_omission/(p*p)-1/(32*np.pi))))
        low=[pairing(3e-7,p,beta,wall,k,64) for k in ('heat','radial','endpoint','scalar_endpoint')]
        fine=samples[-1]
        rows.append(dict(p=p,beta=beta,wall=wall,samples=samples,
            endpoint_prediction=endpoint_prediction,conversion_prediction=expected,
            angular_refinement=max(abs(low[i]-fine[key]) for i,key in enumerate(
                ('heat','raw_radial','net_endpoint','scalar_endpoint')))/(p*p),
            last_step_change=abs((fine['heat']-fine['raw_radial']-fine['net_endpoint'])-
                (samples[-2]['heat']-samples[-2]['raw_radial']-samples[-2]['net_endpoint']))/(p*p)))
        for Q,product in ((.7,.1),(2.,.8),(8.,12.)):
            z=wall+.31
            h=1e-5
            fd=(trace_tail(z+h,wall,Q,product)-trace_tail(z-h,wall,Q,product))/(2*h)
            exact=trace_derivative(z,wall,Q,product)
            direct=radial_metric(wall,Q,product,beta)
            expected_scalar=2*product/(Q+beta)**2-(1+beta*wall)*uniform.scaled_e1((Q+beta)*wall)+beta/(Q+beta)
            metric.append(dict(Q=Q,product=product,wall=wall,beta=beta,
                derivative_error=float(abs(fd-exact)/max(1.,abs(exact))),
                radial_error=float(abs(direct-expected_scalar)/max(1.,abs(expected_scalar)))))
        for eps in (.02,.1):
            hn=eps/(2*np.pi)*quad(lambda u:u*u*np.exp(-(2*u+beta)*eps),0,np.inf,epsabs=1e-10)[0]
            sn=eps/(2*np.pi*(wall+eps))*quad(lambda u:u*np.exp(-(2*u+beta)*eps),0,np.inf,epsabs=1e-10)[0]
            hp=np.exp(-beta*eps)/(8*np.pi*eps**2)
            sp=np.exp(-beta*eps)/(8*np.pi*eps*(wall+eps))
            uniform_rows.append(dict(epsilon=eps,beta=beta,wall=wall,net=hn,scalar=sn,
                net_prediction=hp,scalar_prediction=sp,error=float(max(abs(hn/hp-1),abs(sn/sp-1)))))
    gates=dict(metric_derivative=max(r['derivative_error'] for r in metric)<1e-6,
        radial_metric=max(r['radial_error'] for r in metric)<1e-10,
        uniform_endpoints=max(r['error'] for r in uniform_rows)<1e-10,
        green_identity=max(s['green_error'] for r in rows for s in r['samples'])<1e-7,
        heat_scalar=max(s['heat_scalar_error'] for r in rows for s in r['samples'])<1e-7,
        endpoint_limit=max(r['samples'][-1]['endpoint_error'] for r in rows)<3e-6,
        scalar_endpoint_vanishes=max(abs(r['samples'][-1]['scalar_endpoint'])/r['p']**2 for r in rows)<1e-6,
        raw_conversion=max(r['samples'][-1]['raw_conversion_error'] for r in rows)<3e-6,
        restored_conversion=max(r['samples'][-1]['restored_conversion_error'] for r in rows)<3e-6,
        angular_refinement=max(r['angular_refinement'] for r in rows)<1e-7,
        cutoff_refinement=max(r['last_step_change'] for r in rows)<3e-6,
        heat_prefactor_control=max(r['samples'][-1]['prefactor_control_error'] for r in rows)<1e-6)
    gates={key:bool(value) for key,value in gates.items()}
    paths=['docs/holographic_bulk_sourced_trace_protocol_20261013.md',
        'scripts/holographic_bulk_sourced_trace.py','tests/test_holographic_bulk_sourced_trace.py',
        'scripts/holographic_bulk_trace_finite.py','scripts/holographic_bulk_normal_jet.py',
        'scripts/holographic_bulk_normal_anisotropic.py','scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py']
    return dict(rows=rows,metric_rows=metric,uniform_rows=uniform_rows,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Trace-minus-uniform sourced action and endpoints; not complete uniform renormalization or QES.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full sourced trace replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload+'\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__=='__main__':
    main()
