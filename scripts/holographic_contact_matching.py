#!/usr/bin/env python3
"""One-datum contact diagnostic, not a refit of the minimal gravitational model."""

import argparse
from functools import lru_cache
import json
import math

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln, loggamma
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_contact_sources as sources
from holographic_moving_fourpoint import verify_report

OUT = ROOT/'data/derived/holographic-contact-matching-v2/report.json'
ARGUMENT = ROOT/'docs/holographic_contact_matching_argument_20261001.md'


def validate(D, coupling):
    if not math.isfinite(D) or D <= 1 or not math.isfinite(coupling):
        raise ValueError('Require D>1 and finite coupling')


def radial_shift(D, coupling):
    validate(D,coupling)
    value,error = quad(lambda y:y**(2*D-2)/(4*math.pi),0,1,
                       epsabs=1e-13,epsrel=1e-13)
    return coupling*value/2, abs(coupling)*error/2


def oscillator_shift(D, coupling, linear=0., constant=0., size=10):
    validate(D,coupling)
    if not isinstance(size,int) or size < 7:
        raise ValueError('Require oscillator size>=7')
    a = np.diag(np.sqrt(np.arange(1,size)),1)
    x = a+a.T
    radial_integral = 1/(4*math.pi*(2*D-1))
    operator = coupling*radial_integral*(x@x@x@x)/24
    operator += linear*(a.T@a)+constant*np.eye(size)
    energies = np.diag(operator)
    return float(energies[2]-2*energies[1]+energies[0])


def mellin_constant(D, coupling):
    validate(D,coupling)
    if coupling == 0:
        return 0.
    logarithm = (math.log(abs(coupling))+gammaln(2*D-1)
                 -math.log(8*math.pi)-4*gammaln(D))
    try:
        magnitude = math.exp(logarithm)
    except OverflowError as error:
        raise ArithmeticError('Contact constant outside floating range') from error
    if not math.isfinite(magnitude) or magnitude == 0:
        raise ArithmeticError('Contact constant outside floating range')
    return -math.copysign(magnitude,coupling)


def barnes_moment(D):
    validate(D,1.)
    with mp.workdps(40):
        d = mp.mpf(D)
        value = mp.quad(lambda y:abs(mp.gamma(d/2+1j*y))**4/mp.pi,
                        [0,1,4,10,mp.inf])
        return float(value)


@lru_cache(maxsize=4)
def contact_kernel(D=1.5, step=.04, cutoff=10., contour=.25):
    validate(D,1.)
    if (not all(math.isfinite(v) for v in (step,cutoff,contour))
            or min(step,cutoff,contour)<=0 or 2*contour>=D):
        raise ValueError('Require positive grid with 0<2c<D')
    n = math.ceil(cutoff/step)
    frequencies = step*np.arange(-n,n+1)
    a = contour+1j*frequencies
    base = np.exp(2*(loggamma(a[:,None])+loggamma(a[None,:])
                     +loggamma(D-a[:,None]-a[None,:])))
    return frequencies,base*step**2/(4*math.pi**2)


def contact(zp,zm,D=1.5,coupling=1.,step=.04,cutoff=10.,contour=.25):
    validate(D,coupling)
    if not all(math.isfinite(z) and 0<z<1 for z in (zp,zm)):
        raise ValueError('Require 0<z+,z-<1')
    u,v=zp*zm,(1-zp)*(1-zm)
    frequencies,base=contact_kernel(D,step,cutoff,contour)
    left=np.exp(1j*frequencies*math.log(u))
    right=np.exp(1j*frequencies*math.log(u/v))
    value=np.einsum('i,ij,j->',left,base,right)*u**(2*contour)*v**(-contour)
    if abs(value.imag)>1e-12*max(1,abs(value.real)):
        raise ArithmeticError('Contact inverse unexpectedly complex')
    return float(value.real)*mellin_constant(D,coupling)


def exact_diagnostic():
    D=sp.symbols('D',positive=True)
    minimal=-2*D**2*(8*D**2-2*D-7)/(4*D**2-1)
    formal=-4*D**2
    gap=sp.factor(formal-minimal)
    inferred=sp.factor(gap*8*sp.pi*(2*D-1))
    at=lambda expression:str(sp.simplify(expression.subs(D,sp.Rational(3,2))))
    remove=-48*sp.pi*D**2
    removal_shift=remove/(8*sp.pi*(2*D-1))
    return dict(gap=str(gap),lambda_match=str(inferred),
                D_3_2=dict(K_minimal=at(minimal),K_formal=at(formal),
                           delta_K=at(gap),lambda_match=at(inferred),
                           gamma_minimal=at(sp.Rational(3,2)*minimal),
                           gamma_matched=at(sp.Rational(3,2)*formal),
                           entropy_log_change=at(-gap/70),
                           moving_slope_change=at(sp.Rational(8,35)*gap),
                           remove_all_regular_lambda=at(remove),
                           remove_all_regular_K=at(minimal+removal_shift)),
                match_identity=str(sp.simplify(minimal+inferred/(8*sp.pi*(2*D-1))-formal)))


def build():
    source_records=sources.sources()
    rows=[]
    for D in (1.2,1.5,2.5):
        barnes=barnes_moment(D)
        for coupling in (1.,-2.,-72*math.pi):
            radial,error=radial_shift(D,coupling)
            oscillator=oscillator_shift(D,coupling)
            mellin=-mellin_constant(D,coupling)*barnes
            expected=coupling/(8*math.pi*(2*D-1))
            if max(abs(x/expected-1) for x in (radial,oscillator,mellin))>2e-11:
                raise AssertionError('Independent contact normalizations disagree')
            rows.append(dict(D=D,coupling=coupling,radial=radial,oscillator=oscillator,
                             barnes=barnes,mellin_projection=mellin,expected=expected,
                             radial_quadrature_error_estimate=error))
    crossing=[]
    for zp,zm in ((.1,.1),(.1,.3),(.3,.4)):
        value=contact(zp,zm)
        transformed=(zp*zm/((1-zp)*(1-zm)))**1.5*contact(1-zp,1-zm)
        shifted=contact(zp,zm,contour=.35)
        relative=max(abs(x/value-1) for x in (transformed,shifted,contact(zm,zp)))
        if relative>2e-9:
            raise AssertionError('Contact crossing or contour check failed')
        crossing.append(dict(zp=zp,zm=zm,value=value,crossed=transformed,
                             shifted_contour=shifted,relative_difference=relative))
    return dict(rows=rows,crossing_checks=crossing,exact=exact_diagnostic(),sources=source_records,
                argument_sha256=sha(ARGUMENT),script_sha256=sha(ROOT/'scripts/holographic_contact_matching.py'),
                baseline_binding_report_sha256=sha(ROOT/'data/derived/holographic-radial-binding-v1/report.json'),
                scope='Physical phi4 contact response and one-datum model discriminator only',
                inferred_coupling_is_a_fit_to_one_datum=True,baseline_action_changed=False,
                full_VMFT_completion_identified=False,contact_present_in_compared_paper_established=False,
                numerical_error_certified=False,stable_UV_completion_established=False,
                new_physics_established=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()),result)
        print('Contact diagnostic replay NUMERICAL')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['exact'],indent=2))
    print('Baseline unchanged; one-datum fit is not a physical completion')


if __name__=='__main__':
    main()
