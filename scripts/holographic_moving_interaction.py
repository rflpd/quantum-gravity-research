#!/usr/bin/env python3
"""Full three-pairing tree exchange on the original moving-quench state map."""

import argparse
import json
import math

import mpmath as mp
import numpy as np

from entropy_remainder_bounds import ROOT, sha
import holographic_mellin_error_budget as budget
import holographic_mellin_inverse as mellin
import holographic_moving_fourpoint as mapping

OUT = ROOT/'data/derived/holographic-moving-interaction-v2/report.json'


def exchange(zp, zm, *, count=256, step=.05, cutoff=8., contour=.25):
    if not all(math.isfinite(z) and 0 < z < 1 for z in (zp, zm)):
        raise ValueError('Require 0<z+,z-<1')
    u, v, D = zp*zm, (1-zp)*(1-zm), 1.5

    def single(a, b):
        fixed = mellin.single_exchange(a, b, count=count, step=step,
                                      cutoff=cutoff, contour=contour)['fixed_contour']
        # The explicit pole subtracts nearly equal terms at v close to one.
        with mp.workdps(50):
            L = mp.log(b)
            pole = 2*D*D*(L/mp.tanh(L/2)-2) if L else mp.mpf(0)
        return fixed+float(pole)

    direct = single(u, v)
    crossed = (u/v)**D*single(v, u)
    third = u**D*single(1/u, v/u)
    return dict(direct=direct, crossed=crossed, third_pairing=third,
                total=direct+crossed+third)


def coefficient(plus, minus, nodes=64, **settings):
    mapping.static.validate_angle(plus)
    mapping.static.validate_angle(minus)
    if min(plus, minus) <= 0 or not isinstance(nodes, int) or nodes < 2:
        raise ValueError('Require positive angles and at least two nodes')
    x, w = np.polynomial.legendre.leggauss(nodes)
    x, w = (x+1)/2, w/2
    ap, am = math.sin(plus)**2, math.sin(minus)**2
    return float(sum(weight*exchange(ap*(1-point*point),am*(1-point*point),**settings)['total']
                     for point,weight in zip(x,w))/2)


def spatial_bound(ap, am, a, b):
    D = mp.mpf('1.5')
    W, V = ap*am, (1-ap)*(1-am)
    return (budget.moment(2*a+2*b)*W**(a+b)*V**(-b)
            +budget.moment(2*D-2*b)*W**(D-b)*V**(a+b-D)
            +budget.moment(2*D-2*a)*W**(D-a)*V**(-b))


def bounds(plus, minus, count=512, step=.04, cutoff=10., contour=.25, dps=60):
    # Reuse the independently tested scalar/grid domain validation.
    budget.bounds(plus,count,step,cutoff,contour,dps)
    mapping.static.validate_angle(minus)
    if minus <= 0:
        raise ValueError('Require positive angles')
    n = math.ceil(cutoff/step)
    with mp.workdps(dps):
        c, h = mp.mpf(contour), mp.mpf(step)
        ap, am = mp.sin(plus)**2, mp.sin(minus)**2

        def mesh(r):
            q = mp.exp(-2*mp.pi*r/h)
            rho = q/(1-q)
            term = lambda a,b:budget.absolute_kernel_bound(a,b)*spatial_bound(ap,am,a,b)
            axes = ((c-r,c),(c+r,c),(c,c-r),(c,c+r))
            corners = [(a,b) for a in (c-r,c+r) for b in (c-r,c+r)]
            return rho*mp.fsum(term(*p) for p in axes)+rho*rho*mp.fsum(term(*p) for p in corners)

        shifts = [min(c,mp.mpf('.5')-c)*mp.mpf(r) for r in ('.6','.72','.8','.88','.92','.96')]
        mesh_value, shift = min((mesh(r),r) for r in shifts)
        factor = spatial_bound(ap,am,c,c)
        tail = budget.lattice_tail_constant(h,n*h,c)*factor
        pole = (mp.gamma(mp.mpf('1.5')-2*c)**2*18/mp.gamma(mp.mpf('1.5'))**2
                *budget.gamma_moment(c)*budget.gamma_moment(c,2)/(16*(count-1)**4))*factor
        return dict(pole_bound=float(pole),mesh_bound=float(mesh_value),
                    frequency_tail_bound=float(tail),covered_error_bound=float(pole+mesh_value+tail),
                    selected_shift=float(shift),actual_cutoff=float(n*h))


def build():
    frozen_map = json.loads(mapping.OUT.read_text())
    mapping.verify_report(frozen_map,mapping.build())
    rows, slopes = [], []
    for t,c in mapping.moving.SETTINGS:
        ray = []
        for radius in (.08,.04,.02):
            plus,minus = mapping.angles(t,c,radius)
            high = coefficient(plus,minus,**mellin.REFINED)
            low = coefficient(plus,minus,nodes=32,**mellin.REFINED)
            coarse = coefficient(plus,minus)
            stress = mapping.project(plus,minus,mapping.stress_connected)[0]
            W = (math.sin(plus)*math.sin(minus))**2
            error = bounds(plus,minus)
            row = dict(time=t,center=c,radius=radius,plus=plus,minus=minus,Q1=high,
                       nodes32=low,default_grid=coarse,
                       node_refinement_difference=abs(high-low),
                       mellin_refinement_difference=abs(high-coarse),
                       stress_Q1=stress,log_product=math.log(W),
                       normalized_scalar_part=(high-stress)/W**1.5,
                       normalized_covered_mellin_bound=error['covered_error_bound']/W**1.5,
                       **error,**mapping.prediction(t,c,radius))
            row['leading_stress_relative_difference']=high/row['stress_R4']-1
            if max(row['node_refinement_difference'],row['mellin_refinement_difference'])>1e-10:
                raise AssertionError('Moving interaction refinement not resolved')
            rows.append(row)
            ray.append(row)
        for a,b in zip(ray,ray[1:]):
            slope=(a['normalized_scalar_part']-b['normalized_scalar_part'])/(a['log_product']-b['log_product'])
            slopes.append(dict(time=t,center=c,radius=a['radius'],next_radius=b['radius'],
                               slope=slope,prediction=-36/35,difference=slope+36/35,
                               covered_mellin_slope_bound=(a['normalized_covered_mellin_bound']
                                 +b['normalized_covered_mellin_bound'])/abs(a['log_product']-b['log_product'])))
    checks = []
    for zp,zm in ((.03,.08),(.1,.3),(.3,.2)):
        value=exchange(zp,zm,**mellin.REFINED)['total']
        crossed=(zp*zm/((1-zp)*(1-zm)))**1.5*exchange(1-zp,1-zm,**mellin.REFINED)['total']
        shifted=exchange(zp,zm,contour=.3,**mellin.REFINED)['total']
        swapped=exchange(zm,zp,**mellin.REFINED)['total']
        checks.append(dict(plus=zp,minus=zm,value=value,crossing_error=abs(value-crossed),
                           contour_error=abs(value-shifted),chirality_error=abs(value-swapped)))
        if max(abs(value-x) for x in (crossed,shifted,swapped))>1e-9:
            raise AssertionError('Off-diagonal exchange invariance failed')
    return dict(rows=rows,slope_checks=slopes,correlator_checks=checks,
                mapping_report_sha256=sha(mapping.OUT),protocol_sha256=sha(mapping.PROTOCOL),
                hashes={str(p.relative_to(ROOT)):sha(p) for p in (
                    ROOT/'scripts/holographic_moving_interaction.py',
                    ROOT/'scripts/holographic_mellin_inverse.py',
                    ROOT/'scripts/holographic_mellin_error_budget.py')},
                settings=mellin.REFINED,nodes=64,
                scope='Coefficient of G epsilon^2 for original moving primary-quench mixture at fixed physical D=1.5',
                full_three_pairing_moving_correlator_evaluated=True,
                leading_stress_and_scalar_log_predictions_unfitted=True,
                entropy_coefficient_is_negative_Q1=True,
                exact_arithmetic_mellin_approximation_bounded=True,
                entropy_x_quadrature_bounded=False,floating_roundoff_bounded=False,
                slope_total_error_bounded=False,finite_G_remainder_bounded=False,
                interacting_epsilon_remainder_bounded=False,termwise_bulk_QES_computed=False,
                novelty_established=False)


def verify_report(old,new):
    mapping.verify_report(old,new)
    for key in ('rows','slope_checks'):
        for a,b in zip(old[key],new[key]):
            for field in a:
                if 'bound' in field and not math.isclose(a[field],b[field],rel_tol=2e-12,abs_tol=0):
                    raise AssertionError('Analytic bound changed: '+field)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    result=build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()),result)
        print('Moving interacting report replay NUMERICAL, not certified intervals')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    for row in result['slope_checks']:
        print(row['time'],row['center'],row['radius'],row['slope'],row['covered_mellin_slope_bound'])
    print('Final entropy quadrature, floating roundoff and physical higher orders NOT bounded')


if __name__=='__main__':
    main()
