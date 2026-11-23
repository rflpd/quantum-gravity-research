#!/usr/bin/env python3
"""Full TT metric radial boundary coefficient and causal moments."""

import argparse
from functools import lru_cache
import json

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_global import raw_coefficients
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-metric-boundary-v1/report.json'


def combinations(z,b):
    b1,b2,b3,b4,b5=b
    return (b1+z*z*b4,z*z*b2+2*b3+b4+4*z*b5,
        z*b4,b4,-4*z*b2-8*b5,b2,z*z*b2-2*b3+b4,
        z*b2,z*z*b2+2*b3+b4-4*z*b5,-4*z*b2+8*b5)


@lru_cache(maxsize=1)
def functions():
    z,r,l=sp.symbols('Z r l')
    g=(3*(z-2)/((z+1)**2*r)-3*(z*z+2)/r**4+9*z*l/r**5)/(4*sp.pi)
    derivative=lambda f:sp.diff(f,z)+z/r*sp.diff(f,r)+sp.diff(f,l)/r
    b=raw_coefficients(z,g,2*derivative(g),4*derivative(derivative(g)))
    return sp.lambdify((z,r,l),b,'mpmath',cse=True)


def coefficients(z):
    root=mp.sqrt(z-1)*mp.sqrt(z+1)
    return functions()(z,root,mp.log(z+root))


@lru_cache(maxsize=1)
def asymptotic():
    z,w=sp.symbols('Z w',positive=True)
    g=(-3/z**3+(sp.Rational(9,4)*sp.log(2*z)+sp.Rational(21,8))/z**4
        -9/z**5+(sp.Rational(45,8)*sp.log(2*z)+sp.Rational(219,32))/z**6
        -sp.Rational(135,8)/z**7
        +(sp.Rational(315,32)*sp.log(2*z)+sp.Rational(1563,128))/z**8)/sp.pi
    b=raw_coefficients(z,g,2*sp.diff(g,z),4*sp.diff(g,z,2))
    rows=[]
    # Powers multiply their invariant families in the exact radial tensor.
    prefactors=(-2,-4,-1,0,-3,-2,-2,-1,0,1)
    names=('G0','P0','G1','G2','P1','P2','cross0','cross1','radial0','radial1')
    for name,power,f in zip(names,prefactors,combinations(z,b)):
        expansion=sp.expand(f.subs(z,1/w))
        terms=[(n,sp.simplify(expansion.coeff(w,n))) for n in range(9)]
        n,coefficient=next((n,c) for n,c in terms if c!=0)
        rows.append(dict(name=name,prefactor=power,leading_power=n,
                         leading_coefficient=str(coefficient),total_order=n+power))
    c,pa,pb,gab=sp.symbols('c pa pb gab',positive=True)
    f=(2*c)**-3
    h=sp.diff(f,c,2)*pa*pb+(c*sp.diff(f,c)-f)*gab
    residual=sp.simplify((3*pa*pb-gab*c*c)/(sp.pi*c**5)-2*h/sp.pi)
    return dict(families=rows,boundary_hessian_identity=str(residual))


def moment_tail(kind,n,radius):
    if kind=='G':
        integrand=lambda u:3*(-1)**n*(4+u*u)*u**(2-n)/(8*(1-u*u)**mp.mpf('3.5'))
    else:
        integrand=lambda u:-15*(-1)**n*(4+3*u*u)*u**(4-n)/(8*(1-u*u)**mp.mpf('4.5'))
    return mp.quad(integrand,[0,1/radius])


def moments(radius):
    @lru_cache(maxsize=4096)
    def at(theta):
        z=radius*mp.exp(1j*theta)
        return z,combinations(z,coefficients(z))[:2]
    rows=[]
    for index,(kind,degree,target) in enumerate((('G',2,2),('P',4,-6))):
        for n in range(degree+1):
            contour=-mp.quad(lambda angle:at(angle)[0]**(n+1)*at(angle)[1][index],
                             [-mp.pi,-mp.pi/2,0,mp.pi/2,mp.pi])
            tail=moment_tail(kind,n,radius)
            exact=target if n==degree else 0
            rows.append(dict(kind=kind,n=n,radius=float(radius),contour=float(mp.re(contour)),
                tail=float(tail),complete=float(mp.re(contour+tail)),
                absolute_error=float(abs(contour+tail-exact))))
    return rows


def bank_controls():
    rows=[]
    for value in (-2,-4):
        z=mp.mpf(value)
        actual=combinations(z+1j*mp.mpf('1e-12'),coefficients(z+1j*mp.mpf('1e-12')))[:2]
        expected=(-3*z*(4*z*z+1)/(8*(z*z-1)**mp.mpf('3.5')),
                  15*z*(4*z*z+3)/(8*(z*z-1)**mp.mpf('4.5')))
        for kind,v,target in zip(('G','P'),actual,expected):
            rows.append(dict(kind=kind,z=float(z),value=float(2*mp.im(v)),target=float(target),
                             relative_error=float(abs(2*mp.im(v)/target-1))))
    return rows


def radial_tensor(c,epsilon):
    gab,pa,pb,b,ba,bb=map(mp.mpf,('1','.3','-.4','.5','.1','-.2'))
    z=c/epsilon+b*epsilon
    b1,b2,b3,b4,b5=coefficients(z)
    p,q=pa/epsilon+ba*epsilon,pb/epsilon+bb*epsilon
    ma,mb=-pa/epsilon**2+ba,-pb/epsilon**2+bb
    source_z=-c/epsilon**2+b
    return (b1*gab/epsilon**2+b2*p*q*source_z**2+2*b3*ma*mb
            +b4*(gab*source_z**2+p*q/epsilon**2)+2*b5*source_z*(q*ma+p*mb))


def smooth_pair(epsilon,shift):
    f=lambda c:mp.exp(-(c+mp.mpf('.3'))**2)
    integrand=lambda x:f(x+1j*shift)*radial_tensor(x+1j*shift,epsilon)/epsilon
    value=2*mp.im(mp.quad(integrand,[-12,-3,-1,0,1,3,12]))
    target=mp.diff(f,0,2)-mp.mpf('.3')*mp.mpf('-.4')*mp.diff(f,0,4)/4
    return dict(epsilon=float(epsilon),shift=float(shift),value=float(value),target=float(target),
        relative_error=float(abs(value/target-1)),
        scaled_error=float(abs(value-target)/(epsilon*(1+abs(mp.log(epsilon))))))


def make_report():
    with mp.workdps(60):
        moment_rows=moments(mp.mpf(3))+moments(mp.mpf(5))
        banks=bank_controls()
        pairs=[smooth_pair(mp.mpf(e),mp.mpf('.3')) for e in ('.04','.02','.01','.005')]
        other=smooth_pair(mp.mpf('.01'),mp.mpf('.45'))
    algebra=asymptotic()
    shift_error=abs(pairs[2]['value']/other['value']-1)
    # Compare high-precision contours before float serialization too.
    with mp.workdps(60):
        def unrounded(shift):
            f=lambda c:mp.exp(-(c+mp.mpf('.3'))**2)
            return 2*mp.im(mp.quad(lambda x:f(x+1j*shift)*radial_tensor(x+1j*shift,mp.mpf('.01'))/
                                  mp.mpf('.01'),[-12,-3,-1,0,1,3,12]))
        shifted_relative=float(abs(unrounded(mp.mpf('.3'))/unrounded(mp.mpf('.45'))-1))
    gates=dict(boundary_hessian=algebra['boundary_hessian_identity']=='0',
        leading_coefficients=algebra['families'][0]['leading_power']==3
            and algebra['families'][0]['leading_coefficient']=='-1/pi'
            and algebra['families'][1]['leading_power']==5
            and algebra['families'][1]['leading_coefficient']=='3/pi',
        subleading_orders=all(r['total_order']>=2 for r in algebra['families'][2:]),
        complete_causal_moments=max(r['absolute_error'] for r in moment_rows)<1e-30,
        reflected_banks=max(r['relative_error'] for r in banks)<1e-7,
        contour_independence=shifted_relative<1e-25,
        smooth_boundary_approach=pairs[-1]['relative_error']<pairs[-2]['relative_error'])
    paths=['scripts/holographic_bulk_metric_boundary.py','tests/test_holographic_bulk_metric_boundary.py',
        'docs/holographic_bulk_metric_boundary_protocol_20261004.md','scripts/holographic_bulk_global.py',
        'scripts/holographic_report_replay.py','docs/holographic_bulk_join_review_20261004.md',
        'docs/holographic_bulk_global_review_20261004.md',
        'docs/holographic_bulk_full_window_source_derivation_20261004.md']
    return dict(schema='holographic-bulk-metric-boundary-v1',algebra=algebra,moments=moment_rows,
        bank_controls=banks,smooth_pairs=pairs,alternate_contour=other,
        contour_relative_error=shifted_relative,float_contour_relative_error=shift_error,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(full_frozen_tt_radial_kernel=True,synthetic_smooth_boundary_test=True,
            actual_cauchy_data_requires_analytic_review=True,physical_graviton_operator_identified=False,
            complete_prepared_pairing=False,selected_entropy=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full tensor metric boundary replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
