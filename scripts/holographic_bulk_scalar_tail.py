#!/usr/bin/env python3
"""Noninteger longitudinal scalar causal tail and distribution moments."""

import argparse
import json

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-scalar-tail-v1/report.json'


def tail_moment(nu,n,start=0):
    return (-1)**n*sum(mp.binomial(n,k)*mp.exp(-(nu-n+2*k)*start)/(nu-n+2*k)
                       for k in range(n+1))/2**n


def kernel(z,nu):
    if z>1:
        return mp.mpf(0)
    if z>-1:
        theta=mp.acos(z)
        return -mp.cos(nu*theta)/(2*mp.pi*mp.sin(theta))
    s=mp.acosh(-z)
    return mp.sin(mp.pi*nu)*mp.exp(-nu*s)/(2*mp.pi*mp.sinh(s))


def moments(nu):
    rows=[]
    for n in range(3):
        front=-mp.quad(lambda t:mp.cos(nu*t)*mp.cos(t)**n,[0,mp.pi])/(2*mp.pi)
        tail=mp.sin(mp.pi*nu)*tail_moment(nu,n)/(2*mp.pi)
        rows.append(dict(n=n,front=float(front),tail=float(tail),residual=float(front+tail)))
    return rows


def pairing(ell,nu):
    f=lambda x:mp.exp(-(x+mp.mpf('.5'))**2)
    coefficients=[mp.diff(f,0,n)/mp.factorial(n) for n in range(3)]
    polynomial=lambda x:sum(c*x**n for n,c in enumerate(coefficients))
    stop=mp.acosh(16/ell)
    partitions=[0,2,4,6,stop] if stop>6 else [0,stop]
    front=-mp.quad(lambda t:mp.cos(nu*t)*f(ell*mp.cos(t)),[0,mp.pi])
    tail=mp.sin(mp.pi*nu)*mp.quad(lambda s:mp.exp(-nu*s)*f(-ell*mp.cosh(s)),partitions)
    front_sub=-mp.quad(lambda t:mp.cos(nu*t)*(f(ell*mp.cos(t))-polynomial(ell*mp.cos(t))),[0,mp.pi])
    tail_sub=mp.sin(mp.pi*nu)*(mp.quad(lambda s:mp.exp(-nu*s)*
        (f(-ell*mp.cosh(s))-polynomial(-ell*mp.cosh(s))),partitions)
        -sum(c*ell**n*tail_moment(nu,n,stop) for n,c in enumerate(coefficients)))
    direct=ell*(front+tail)/(2*mp.pi)
    subtracted=ell*(front_sub+tail_sub)/(2*mp.pi)
    # Beyond D=-16 the omitted Gaussian is below exp(-15.5^2).
    tail_bound=ell*abs(mp.sin(mp.pi*nu))/(2*mp.pi)*mp.exp(-mp.mpf('15.5')**2-nu*stop)/nu
    return dict(ell=float(ell),direct=float(direct),subtracted=float(subtracted),
        relative_error=float(abs(direct-subtracted)/abs(direct)),
        scaled=float(direct/ell**(nu+1)),omitted_gaussian_bound=float(tail_bound))


def make_report():
    with mp.workdps(50):
        nu=mp.sqrt(5)
        moment_rows=moments(nu)
        banks=[]
        for value in ('-.6','.4','-1.2','-3'):
            z=mp.mpf(value)
            phase=-1j*mp.acos(z) if z>-1 else mp.acosh(-z)-1j*mp.pi
            d=phase+mp.mpf('1e-12')
            euclidean=mp.exp(-nu*d)/(4*mp.pi*mp.sinh(d))
            continued=(1j*(euclidean-mp.conj(euclidean))).real
            exact=kernel(z,nu)
            ode=(z*z-1)*mp.diff(lambda v:kernel(v,nu),z,2)+3*z*mp.diff(lambda v:kernel(v,nu),z)-4*exact
            banks.append(dict(z=float(z),continued=float(continued),exact=float(exact),
                relative_error=float(abs(continued/exact-1)),normalized_ode=float(abs(ode)/max(abs(exact),1))))
        pairs=[pairing(mp.mpf(v),nu) for v in ('.1','.05','.025','.0125')]
    gates=dict(three_zero_moments=max(abs(r['residual']) for r in moment_rows)<1e-40,
        causal_banks=all(r['relative_error']<1e-7 for r in banks),
        scalar_equation=all(r['normalized_ode']<1e-35 for r in banks),
        moment_subtracted_pairing=all(r['relative_error']<1e-25 for r in pairs),
        tail_required=abs(moment_rows[0]['front'])>1e-3)
    paths=['scripts/holographic_bulk_scalar_tail.py','tests/test_holographic_bulk_scalar_tail.py',
        'docs/holographic_bulk_scalar_tail_protocol_20261004.md','scripts/holographic_bulk_full_window.py',
        'docs/holographic_bulk_full_window_protocol_20261004.md',
        'data/derived/holographic-bulk-full-window-v1/report.json','scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-scalar-tail-v1',mass_squared=4,moments=moment_rows,
        banks=banks,pairings=pairs,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},scope=dict(noninteger_longitudinal_scalar=True,
            synthetic_smooth_test=True,actual_finite_face_qualified=False,direct_vector_kernel=False,
            full_tensor_normal_ward=False,physical_cut=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full longitudinal scalar tail replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
