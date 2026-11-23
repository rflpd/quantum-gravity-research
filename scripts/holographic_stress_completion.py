#!/usr/bin/env python3
"""Stress-block comparison and a tracked Euclidean monodromy diagnostic."""

import argparse
from fractions import Fraction as Q
import json
import math

import numpy as np

from entropy_remainder_bounds import ROOT, sha
import holographic_fourpoint_entropy as static
import holographic_mellin_inverse as mellin
import holographic_moving_interaction as moving
import holographic_scalar_finite as finite
from holographic_moving_fourpoint import verify_report


D=1.5
OUT=ROOT/'data/derived/holographic-stress-completion-v1/report.json'
ARGUMENT=ROOT/'docs/holographic_stress_completion_argument_20261001.md'


def block_scalar_part(z):
    if not math.isfinite(z) or not 0<z<1:
        raise ValueError('Require 0<z<1')
    a=4*D*D*(-(1+z)/(1-z)**4+2*z-1)
    b=4*D*D*(-2/(1-z)**3-(2*z-1)*math.log1p(-z)-2)
    return a*math.log(z)+b


def block_sum_diagonal(z):
    return static.stress_connected_G(z)+z**3*block_scalar_part(z)


def euclidean_block_sum(z,logs):
    z=np.asarray(z,dtype=complex)
    if np.any(z==0) or np.any(z==1) or len(logs)!=3:
        raise ValueError('Avoid singularities and provide three continued logarithms')
    direct,crossed,third=logs
    u,v=abs(z)**2,abs(1-z)**2
    k_direct=6*((1-2/z)*direct-2)
    k_crossed=6*(-(1+z)/(1-z)*crossed-2)
    k_third=6*((2*z-1)*third-2)
    # Conjugating the continued holomorphic block keeps the opposite chiral bank.
    return 2*D*D/3*np.real(k_direct+(u/v)**D*k_crossed+u**D*k_third)


def predicted_monodromy(z):
    if not math.isfinite(z.real) or not math.isfinite(z.imag) or z==0 or z==1:
        raise ValueError('Finite nonsingular Euclidean starting point required')
    u=abs(z)**2
    return float((8j*math.pi*D*D*(z-z.conjugate())*(1/u-u**D)).real)


def loop(radius=.5,points=512,orientation=1,reset_branches=False):
    if (not math.isfinite(radius) or not 0<radius<=.8
            or not isinstance(points,int) or points<128 or orientation not in (-1,1)):
        raise ValueError('Diagnostic domain: 0<radius<=.8, integer points>=128, orientation +/-1')
    theta=math.pi/2+orientation*np.linspace(0,2*math.pi,points+1)
    z=1+radius*np.exp(1j*theta)
    z[-1]=z[0]
    arguments=(1-z,z,-z/(1-z))
    logs=[]
    windings=[]
    for value in arguments:
        phase=np.angle(value)
        if not reset_branches:
            phase=np.unwrap(phase)
        logs.append(np.log(abs(value))+1j*phase)
        windings.append(float((phase[-1]-phase[0])/(2*math.pi)))
    values=euclidean_block_sum(z,logs)
    prediction=orientation*predicted_monodromy(z[0])
    actual=float(values[-1]-values[0])
    return dict(radius=radius,points=points,orientation=orientation,
                reset_branches=reset_branches,windings=windings,
                start=float(values[0]),end=float(values[-1]),
                change=actual,prediction=prediction,error=actual-prediction)


def check_loop(row):
    expected=[row['orientation'],0,-row['orientation']]
    if (row['reset_branches'] or not np.allclose(row['windings'],expected,rtol=0,atol=1e-12)
            or not math.isclose(row['change'],row['prediction'],rel_tol=1e-11,abs_tol=1e-11)):
        raise AssertionError('Continued Euclidean monodromy check failed')


def shifted_certificate():
    certificate=finite.certificate(64,256)
    a=certificate['a1']
    return finite.encode((Q(a['lower'])+36,Q(a['upper'])+36))


def build():
    rows=[]
    for z in (.03,.01,.003,.001,.0003,.0001):
        full=moving.exchange(z,z,**mellin.REFINED)['total']
        blocks=block_sum_diagonal(z)
        rows.append(dict(z=z,full=full,block_sum=blocks,remainder=full-blocks,
                         completion_finite_estimate=(full-blocks)/z**3-9*math.log(z),
                         block_finite_estimate=block_scalar_part(z)+18*math.log(z)))
    loops=[loop(radius,n,orientation) for radius in (.2,.5,.8)
           for n in (256,512) for orientation in (1,-1)]
    for row in loops:
        check_loop(row)
    wrong=loop(reset_branches=True)
    try:
        check_loop(wrong)
    except AssertionError:
        pass
    else:
        raise AssertionError('Branch-reset negative control was accepted')
    return dict(rows=rows,loops=loops,branch_reset_negative_control=wrong,
                K_block_sum='-9',a1_block_sum='-36',completion_delta_K='9/2',
                completion_delta_a1=shifted_certificate(),
                exact_monodromy='8*pi*i*D^2*(z-conj(z))*(1/U-U^D)',
                positive_example='18*pi*(5*sqrt(5)/8-4/5)',
                argument_sha256=sha(ARGUMENT),
                hashes={str(p.relative_to(ROOT)):sha(p) for p in (
                    ROOT/'scripts/holographic_stress_completion.py',
                    ROOT/'scripts/holographic_moving_interaction.py',
                    ROOT/'scripts/holographic_mellin_inverse.py',finite.OUT)},
                scope='Explicit stress-block sum and its difference from the previously derived full exchange',
                block_sum_single_valued=False,
                block_sum_identified_with_entire_VMFT=False,
                completion_unique_from_monodromy=False,
                completion_is_independent_derivation_of_full_exchange=False,
                formal_lowest_two_data_reproduced=True,
                numerical_loop_errors_certified=False,
                finite_G_remainder_controlled=False,
                publication_error_established=False,novelty_established=False)


def verify(old,new):
    if old['completion_delta_a1']!=new['completion_delta_a1']:
        raise AssertionError('Exact shifted coefficient certificate changed')
    verify_report(old,new)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=build()
    if args.verify:
        verify(json.loads(OUT.read_text()),result)
        print('Stress completion report replay: exact certificate, numerical diagnostics')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print('Block-only sum reproduces K=-9, a1=-36 but fails Euclidean single-valuedness')
    print('Largest loop diagnostic discrepancy:',max(abs(row['error']) for row in result['loops']))
    print('Not an identification of full VMFT or a new physical theory')


if __name__=='__main__':
    main()
