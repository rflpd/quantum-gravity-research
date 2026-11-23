#!/usr/bin/env python3
"""Unfitted finite entropy coefficient from the complete lowest scalar data."""

import argparse
from fractions import Fraction as Q
import json
import math

from entropy_remainder_bounds import ROOT, sha
import holographic_entropy_series as series
import holographic_scalar_finite as scalar
import holographic_scalar_remainder as remainder
from holographic_moving_fourpoint import verify_report


OUT=ROOT/'data/derived/holographic-entropy-finite-v1/report.json'
PROTOCOL=ROOT/'docs/holographic_entropy_finite_protocol_20261001.md'
SETTINGS=dict(count=1024,step=.03,cutoff=12.,contour=.25)


def coefficients():
    certificate=scalar.certificate(64,256)
    a=certificate['a1']
    bounds=(Q(a['lower'])/280+Q(2941,58800),
            Q(a['upper'])/280+Q(2941,58800))
    formal=Q(-437,14700)
    return dict(theta6_constant=scalar.encode(bounds),
                formal_theta6_constant=str(formal),
                difference_from_formal=scalar.encode((bounds[0]-formal,bounds[1]-formal)),
                theta6_log='-9/140',entropy_theta6_log='9/140',
                entropy_theta6_constant=scalar.encode((-bounds[1],-bounds[0])),
                entropy_contact_invariant_gap=scalar.encode((
                    -Q(certificate['gap']['upper'])/280,-Q(certificate['gap']['lower'])/280)))


def amplitude_prediction(power):
    if not isinstance(power,int) or power<4:
        raise ValueError('Use integer n>=4, A=2^(-n)<=1/16')
    A=Q(1,2**power)
    a=scalar.certificate(64,256)['a1']
    _,ln2=scalar.constants()
    scale=9*power-18
    bracket=(Q(a['lower'])+scale*ln2[0]+Q(957,70),
             Q(a['upper'])+scale*ln2[1]+Q(957,70))
    fixed=Q(2,5)*A*A+Q(12,35)*A**3
    low,high=(fixed+Q(8,35)*A**3*b for b in bracket)
    return dict(power=power,A=str(A),Qsmall=scalar.encode((low,high)),
                omitted_stress_tail_bound=str(Q(32,105)*A**4/(1-A)))


def diagnostics(power):
    prediction=amplitude_prediction(power)
    A=float(Q(prediction['A']))
    angle=math.asin(math.sqrt(A))
    default=series.entropy_series(angle)
    full=series.entropy_series(angle,**SETTINGS)
    refined=series.entropy_series(angle,terms=64,pole_terms=80,**SETTINGS)
    bound=series.bounds(angle,**SETTINGS)
    tails=series.series_tail_bounds(angle,**{k:v for k,v in SETTINGS.items() if k!='count'})
    covered=bound['covered_error_bound']+sum(tails.values())
    low,high=(float(Q(prediction['Qsmall'][key])) for key in ('lower','upper'))
    theta=2*angle
    estimate=(full['Q1']-theta**4/40+9*theta**6*math.log(theta)/140)/theta**6
    exact_A=Q(prediction['A'])
    analytic=remainder.projected(exact_A)
    higher=remainder.projected(exact_A,dps=90)
    for key in ('scalar_remainder_bound','total_remainder_bound','stress_tail_bound'):
        if not math.isclose(float(analytic[key]),float(higher[key]),rel_tol=1e-13,abs_tol=0):
            raise AssertionError('Remainder evaluation changed with working precision')
    scalar_error=float(analytic['scalar_remainder_bound'])
    total_error=float(analytic['total_remainder_bound'])
    diagnostic_low=low-scalar_error
    diagnostic_high=high+total_error
    if not diagnostic_low-covered<=full['Q1']<=diagnostic_high+covered:
        raise AssertionError('Full-series value outside analytic remainder diagnostic')
    return dict(**prediction,half_angle=angle,Q1=full['Q1'],default_series_Q1=default['Q1'],
                grid_refinement_difference=abs(full['Q1']-default['Q1']),
                refined_series_Q1=refined['Q1'],
                series_refinement_difference=abs(refined['Q1']-full['Q1']),
                covered_exact_arithmetic_numerical_error=covered,
                difference_from_Qsmall_midpoint=full['Q1']-(low+high)/2,
                theta6_constant_estimate=estimate,
                remainder_constants={k:float(v) for k,v in analytic['constants'].items()},
                remainder_components={k:float(v) for k,v in analytic['components'].items()},
                scalar_remainder_bound=scalar_error,total_remainder_bound=total_error,
                diagnostic_Q1_lower=diagnostic_low,diagnostic_Q1_upper=diagnostic_high,
                remainder_to_full_ratio=total_error/abs(full['Q1']),
                normalized_remainder_bound=total_error/theta**6)


def build():
    prior=json.loads(scalar.OUT.read_text())
    if prior['refined_certificate']!=scalar.certificate(64,256):
        raise AssertionError('Frozen upstream scalar certificate differs')
    return dict(coefficients=coefficients(),rows=[diagnostics(n) for n in (6,8,10,12)],
                numerical_settings=SETTINGS,
                protocol_sha256=sha(PROTOCOL),
                hashes={str(p.relative_to(ROOT)):sha(p) for p in (
                    ROOT/'scripts/holographic_entropy_finite.py',
                    ROOT/'scripts/holographic_entropy_series.py',
                    ROOT/'scripts/holographic_mellin_inverse.py',
                    ROOT/'scripts/holographic_mellin_error_budget.py',
                    ROOT/'scripts/holographic_scalar_finite.py',
                    ROOT/'scripts/holographic_scalar_remainder.py',
                    ROOT/'docs/holographic_scalar_remainder_bound_20261001.md',scalar.OUT)},
                scope='Static fixed-D=1.5 coefficient of G in the affine-mixture quadratic relative entropy',
                finite_coefficient_is_fitted=False,
                finite_coefficient_interval_exact_rational=True,
                small_interval_remainder_analytic_bound=True,
                remainder_bound_values_outward_rounded=False,
                independent_gravitational_derivation=False,
                floating_entropy_values_certified=False,
                physical_higher_G_remainder_bounded=False,
                interacting_epsilon_remainder_bounded=False,novelty_established=False)


def verify(old,new):
    if old['coefficients']!=new['coefficients']:
        raise AssertionError('Exact finite coefficient certificate changed')
    for a,b in zip(old['rows'],new['rows']):
        for key in ('A','Qsmall','omitted_stress_tail_bound'):
            if a[key]!=b[key]:
                raise AssertionError('Exact amplitude data changed')
        for key in ('scalar_remainder_bound','total_remainder_bound','normalized_remainder_bound',
                    'covered_exact_arithmetic_numerical_error'):
            if not math.isclose(a[key],b[key],rel_tol=2e-12,abs_tol=0):
                raise AssertionError('Analytic bound evaluation changed')
        for key in a['remainder_components']:
            if not math.isclose(a['remainder_components'][key],b['remainder_components'][key],
                                rel_tol=2e-12,abs_tol=0):
                raise AssertionError('Remainder component changed')
    verify_report(old,new)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=build()
    if args.verify:
        verify(json.loads(OUT.read_text()),result)
        print('Finite entropy replay: exact coefficients, numerical full-series diagnostics')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    row=result['coefficients']['theta6_constant']
    print('Q1 theta6 constant:',row['decimal_lower'],row['decimal_upper'])
    print('Not an independent full-gravity calculation or finite-G remainder')


if __name__=='__main__':
    main()
