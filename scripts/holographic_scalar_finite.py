#!/usr/bin/env python3
"""Residue-derived scalar OPE coefficient with an exact rational series enclosure."""

import argparse
from fractions import Fraction as Q
from functools import lru_cache
import json
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import hyp2f1

from entropy_remainder_bounds import ROOT, sha
import holographic_mellin_inverse as mellin
import holographic_moving_interaction as moving
from holographic_fourpoint_entropy import stress_connected_G
from holographic_moving_fourpoint import verify_report

OUT=ROOT/'data/derived/holographic-scalar-finite-v1/report.json'
ARGUMENT=ROOT/'docs/holographic_scalar_finite_argument_20261001.md'


def atan_bounds(denominator, terms):
    if not isinstance(denominator,int) or denominator<=1 or not isinstance(terms,int) or terms<1:
        raise ValueError('Require integer denominator>1 and positive term count')
    value=sum((Q((-1)**n,(2*n+1)*denominator**(2*n+1)) for n in range(terms)),Q(0))
    adjacent=value+Q((-1)**terms,(2*terms+1)*denominator**(2*terms+1))
    return min(value,adjacent),max(value,adjacent)


def constants(terms=24):
    a,b=atan_bounds(5,terms),atan_bounds(239,terms)
    pi=(16*a[0]-4*b[1],16*a[1]-4*b[0])
    log2=sum((Q(2,(2*n+1)*3**(2*n+1)) for n in range(terms)),Q(0))
    tail=Q(9,4*(2*terms+1)*3**(2*terms+1))
    return pi,(log2,log2+tail)


@lru_cache(maxsize=8)
def positive_sum(m_terms=32,k_terms=128):
    if (not all(isinstance(n,int) for n in (m_terms,k_terms))
            or m_terms<2 or k_terms<1):
        raise ValueError('Require integer M>=2, K>=1')
    h=[Q(1)]
    for k in range(k_terms-1):
        h.append(h[-1]*Q((2*k+3)**2,4*(k+1)*(k+4)))
    total,w=Q(0),Q(1)
    for m in range(1,m_terms):
        w*=Q((2*m-3)**2,4*m*(m+1))
        beta=Q(1,m)
        for k in range(k_terms):
            total+=w*h[k]*beta
            beta*=Q(k+1,m+k+1)
    tail=Q(8,27*(m_terms-1)**3)+Q(20,9*k_terms*k_terms)
    return total,total+tail


def decimal_outward(value,places,upper=False):
    if not isinstance(places,int) or places<0:
        raise ValueError('Nonnegative decimal places required')
    scale=10**places
    units=value.numerator*scale//value.denominator
    if upper and Q(units,scale)<value:
        units+=1
    sign='-' if units<0 else ''
    units=abs(units)
    if places==0:
        return sign+str(units)
    return sign+str(units//scale)+'.'+str(units%scale).zfill(places)


def encode(interval):
    low,high=interval
    if low>high:
        raise AssertionError('Reversed certificate interval')
    return dict(lower=str(low),upper=str(high),
                decimal_lower=decimal_outward(low,10),
                decimal_upper=decimal_outward(high,10,True))


def certificate(m_terms=32,k_terms=128,constant_terms=24):
    pi,log2=constants(constant_terms)
    B=positive_sum(m_terms,k_terms)
    coefficient=(Q(9,4)-Q(27,16)*B[1],Q(9,4)-Q(27,16)*B[0])
    if coefficient[0]<=0:
        raise ValueError('Use a sufficiently resolved positive rectangle')
    pi_term=(pi[0]*coefficient[0],pi[1]*coefficient[1])
    a1=(Q(33,8)+pi_term[0]-36*log2[1],Q(33,8)+pi_term[1]-36*log2[0])
    gap=(Q(141,8)+pi_term[0],Q(141,8)+pi_term[1])
    if not gap[0]>0:
        raise AssertionError('Certificate does not exclude zero invariant gap')
    return dict(m_terms=m_terms,k_terms=k_terms,constant_terms=constant_terms,
                B=encode(B),pi=encode(pi),log2=encode(log2),a1=encode(a1),gap=encode(gap),
                zero_gap_excluded=True,arithmetic='Exact Python Fraction; outward integer decimal conversion')


def integral_diagnostic(count=1024):
    if not isinstance(count,int) or count<2:
        raise ValueError('Require count>=2')
    weights=mellin.pole_weights(1.5,count)[1:]
    value,error=quad(lambda x:np.polynomial.polynomial.polyval(x,weights)
                      *hyp2f1(1.5,1.5,4,1-x),0,1,epsabs=2e-13,epsrel=2e-13,limit=250)
    L=math.pi**2/64-3*math.pi**2/256*value
    return dict(count=count,B=value,quadrature_error_estimate=error,L=L,
                a1=33/8+144*L/math.pi-36*math.log(2),
                invariant_gap=141/8+144*L/math.pi,
                spectral_tail_bound_L=math.pi/(96*(count-1)**3))


def build():
    exact=certificate()
    refined=certificate(64,256)
    numeric=integral_diagnostic()
    rows=[]
    for z in (.03,.01,.003,.001,.0003,.0001):
        value=moving.exchange(z,z,**mellin.REFINED)['total']
        scalar=(value-stress_connected_G(z))/z**3+9*math.log(z)
        rows.append(dict(z=z,F1=value,finite_scalar_estimate=scalar,
                         difference_from_integral=scalar-numeric['a1']))
    return dict(certificate=exact,refined_certificate=refined,integral_diagnostic=numeric,rows=rows,
                direct_finite_coefficient='-3/8',K_minimal='-9/2',
                formal_a1='-36',formal_K='-9',formal_invariant='9-72*log(2)',
                coarse_exact_gap_lower='505/24',coarse_exact_gap_upper='1383/56',
                argument_sha256=sha(ARGUMENT),script_sha256=sha(ROOT/'scripts/holographic_scalar_finite.py'),
                input_hashes={str(p.relative_to(ROOT)):sha(p) for p in (
                    ROOT/'scripts/holographic_mellin_inverse.py',
                    ROOT/'scripts/holographic_moving_interaction.py',
                    ROOT/'data/derived/holographic-contact-matching-v2/report.json')},
                scope='Fixed D=3/2 lowest-scalar finite OPE coefficient in the specified minimal tree EFT',
                coefficient_is_derived_not_fitted=True,coefficient_interval_uses_only_rational_arithmetic=True,
                one_nonderivative_contact_cannot_match_both_formal_data=True,
                full_VMFT_correlator_ruled_out_for_all_actions=False,
                closed_form_for_remaining_integral_proved=False,
                floating_diagnostics_certified=False,finite_G_remainder_controlled=False,
                publication_error_established=False,novelty_established=False)


def verify(old,new):
    for key in ('certificate','refined_certificate'):
        if old[key]!=new[key]:
            raise AssertionError('Exact rational certificate changed')
    verify_report(old,new)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=build()
    if args.verify:
        verify(json.loads(OUT.read_text()),result)
        print('Scalar finite coefficient replay: exact certificates, numerical diagnostics')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    for key in ('a1','gap'):
        row=result['refined_certificate'][key]
        print(key,row['decimal_lower'],row['decimal_upper'])
    print('One contact cannot match both formal data; not a full-theory or novelty claim')


if __name__=='__main__':
    main()
