#!/usr/bin/env python3
"""Actual source finite point-split stress and boundary-layer controls."""

import argparse
from functools import lru_cache
import json

import numpy as np
from scipy.integrate import quad
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-point-split-v1/report.json'
CONFIGS = ((80,128),(128,256))


def plane_source(w):
    w = np.asarray(w,complex)
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        zc = (1j+w)/(1j-w)
        s = abs(np.log(abs(zc)))-.5
        omega = 2*abs(zc)/abs(1+zc)**2
    result = np.zeros(w.shape)
    mask = np.isfinite(s)&np.isfinite(omega)&(s>0)&(s<2)
    sm = s[mask]
    result[mask] = omega[mask]*np.exp(-sm-1/sm-1/(2-sm))/(2*np.pi)
    return result


def kernel_jet(point,b):
    z,x,y = np.asarray(point,float)
    if z<=0 or not np.all(np.isfinite(point)):
        raise ValueError('Require finite Euclidean point with z>0')
    offset = np.array([x-b.real,y-b.imag])
    den = z*z+np.dot(offset,offset)
    k = (z/den)**1.5/np.sqrt(2*np.pi)
    n = np.array([1/z-2*z/den,-2*offset[0]/den,-2*offset[1]/den])
    return k,1.5*k*n


def stress(point,b,epsilon,angle=0.):
    if not np.isfinite(epsilon) or epsilon<0:
        raise ValueError('Require finite epsilon>=0')
    delta = epsilon*np.exp(1j*angle)/2
    kp,dp = kernel_jet(point,b+delta)
    km,dm = kernel_jet(point,b-delta)
    z = point[0]
    return (np.outer(dp,dm)+np.outer(dm,dp)
        -np.eye(3)/z**2*(z*z*np.dot(dp,dm)-.75*kp*km))/np.sqrt(2)


def trace_closed(point,b,epsilon,angle=0.):
    z,x,y = point
    delta = epsilon*np.exp(1j*angle)/2
    plus = z*z+abs(x+1j*y-b-delta)**2
    minus = z*z+abs(x+1j*y-b+delta)**2
    return 9*z**5*epsilon**2/(4*np.pi*np.sqrt(2)*(plus*minus)**2.5)


@lru_cache(maxsize=4)
def polar_rule(nrad,nangle):
    q,w = np.polynomial.legendre.leggauss(nrad)
    t,tw = (q+1)/2,w/2
    radius = t/(1-t)
    theta = 2*np.pi*np.arange(nangle)/nangle
    points = radius[:,None]*np.exp(1j*theta[None,:])
    weights = tw[:,None]*radius[:,None]/(1-t[:,None])**2*(2*np.pi/nangle)
    return points,weights


def chi_parameter(lam):
    integral,error = quad(lambda u:(u*(1-u))**1.5/(1+lam*lam*u*(1-u))**4,
        0.,1.,epsabs=1e-14,epsrel=1e-12)
    factor = 24*lam*lam/(np.pi*np.sqrt(2))
    return factor*integral,factor*error


def chi_polar(lam,nrad,nangle,z=None,center=None):
    v,w = polar_rule(nrad,nangle)
    den = (1+abs(v+lam/2)**2)*(1+abs(v-lam/2)**2)
    source = 1. if z is None else plane_source(center+z*v)/plane_source(center)
    return float(9*lam*lam/(4*np.pi*np.sqrt(2))*np.sum(w*source/den**2.5))


def ward_identity():
    w,a,b,h = sp.symbols('w a b h')
    direct = h/(w-a)**2+h/(w-b)**2-2*h/((w-a)*(a-b))+2*h/((w-b)*(a-b))
    closed = h*(a-b)**2/((w-a)**2*(w-b)**2)
    return dict(residual=str(sp.factor(direct-closed)),exact=sp.factor(direct-closed)==0)


def ward_average(epsilon,order):
    theta = 2*np.pi*np.arange(order)/order
    delta = epsilon*np.exp(1j*theta)
    w = .7+.4j
    value = .75*delta**2/((w-delta/2)**2*(w+delta/2)**2)*epsilon**-3
    return np.mean(value)


def conservation(point,b,epsilon,step):
    point = np.array(point,float)
    z = point[0]
    tensor = stress(point,b,epsilon)
    gamma = [[[(-int(a==i)*int(j==0)-int(a==j)*int(i==0)
        +int(i==j)*int(a==0))/z for j in range(3)] for i in range(3)] for a in range(3)]
    result = np.zeros(3)
    for i in range(3):
        shift = np.eye(3)[i]*step
        derivative = (stress(point+shift,b,epsilon)-stress(point-shift,b,epsilon))/(2*step)
        for j in range(3):
            result[j] += z*z*(derivative[i,j]-sum(
                gamma[a][i][i]*tensor[a,j]+gamma[a][i][j]*tensor[i,a] for a in range(3)))
    return float(np.linalg.norm(result)/np.linalg.norm(tensor))


def make_report():
    rows = []
    for lam in (.25,.5,1.,2.,4.):
        reference,estimated_error = chi_parameter(lam)
        values = [chi_polar(lam,*config) for config in CONFIGS]
        rows.append(dict(lam=lam,parameter=reference,quad_error_estimate=estimated_error,
            polar=values,agreement=abs(values[-1]-reference)/reference,
            refinement=abs(values[0]-values[1])/reference))
    zc = np.exp(-1.5+1j*np.pi/3)
    center = 1j*(zc-1)/(zc+1)
    actual = []
    for lam in (.5,1.,2.):
        reference = chi_parameter(lam)[0]
        values = [chi_polar(lam,*CONFIGS[-1],z=z,center=center) for z in (.02,.01,.005)]
        coarse = chi_polar(lam,*CONFIGS[0],z=.005,center=center)
        actual.append(dict(lam=lam,z=[.02,.01,.005],values=values,
            relative_errors=[abs(v-reference)/reference for v in values],
            coarse_finest=coarse,refinement=abs(coarse-values[-1])/reference))
    wards = [dict(epsilon=e,values=[[float(v.real),float(v.imag)]
        for v in (ward_average(e,64),ward_average(e,128))]) for e in (.2,.1,.05)]
    cons = [dict(epsilon=e,steps=[conservation((.8,.2,-.3),.1-.1j,e,s)
        for s in (2e-5,1e-5)]) for e in (.04,.1,.2)]
    ward = ward_identity()
    gates = dict(parameter_polar=max(r['agreement'] for r in rows)<1e-5,
        polar_refinement=max(r['refinement'] for r in rows)<1e-5,
        actual_source_limit=max(r['relative_errors'][-1] for r in actual)<.02,
        actual_source_decreasing=all(r['relative_errors'][2]<r['relative_errors'][1]<r['relative_errors'][0]
            for r in actual),actual_refinement=max(r['refinement'] for r in actual)<1e-5,
        ward=ward['exact'] and max(abs(complex(*v)) for r in wards for v in r['values'])<1e-10,
        conservation=max(r['steps'][-1] for r in cons)<1e-7)
    gates = {name:bool(value) for name,value in gates.items()}
    paths = ['scripts/holographic_bulk_point_split.py','tests/test_holographic_bulk_point_split.py',
        'docs/holographic_bulk_point_split_protocol_20261009.md','scripts/holographic_report_replay.py',
        'scripts/entropy_remainder_bounds.py','scripts/holographic_bulk_metric.py']
    return dict(schema='holographic-bulk-point-split-v1',configs=[list(v) for v in CONFIGS],
        rows=rows,actual_source=actual,center=[float(center.real),float(center.imag)],
        center_source=float(plane_source(center)),ward_identity=ward,ward_rows=wards,
        conservation=cons,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(finite_split_TT=False,boundary_layer=True,
            full_distributional_metric_forcing=False,physical_domain_matched=False,
            entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full point-split replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report retained')


if __name__ == '__main__':
    main()
