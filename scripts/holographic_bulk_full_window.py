#!/usr/bin/env python3
"""Actual advanced source window and scalar conformal-boundary currents."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-full-window-v1/report.json'
GRIDS = ((.08,160,48,512), (.04,160,48,512), (.02,160,48,512),
         (.01,160,48,512), (.02,224,64,512), (.02,160,48,768))


@lru_cache(maxsize=16)
def rule(order):
    if order < 2:
        raise ValueError('Require quadrature order >=2')
    return np.polynomial.legendre.leggauss(order)


@lru_cache(maxsize=1)
def bump_functions():
    u = sp.Symbol('u')
    log_derivative = -2*u/(1-u*u)**2
    polynomial = sp.Integer(1)
    functions = []
    for _ in range(6):
        functions.append(sp.lambdify(u, polynomial, 'numpy'))
        polynomial = sp.factor(sp.diff(polynomial,u)+log_derivative*polynomial)
    return functions


def bump(value, center):
    u = (np.asarray(value,dtype=float)-center)/.3
    result = np.zeros(u.shape+(6,))
    mask = np.abs(u)<1
    v = u[mask]
    base = np.exp(1-1/(1-v*v))
    for n, function in enumerate(bump_functions()):
        result[...,n][mask] = base*function(v)/.3**n
    return result


def normal_jet(point, order=512):
    """H_zz and its ordinary t,z derivatives via source derivatives."""
    t,z,x = np.broadcast_arrays(*map(np.asarray,point))
    if np.any(z<=0) or any(np.any(~np.isfinite(v)) for v in (t,z,x)):
        raise ValueError('Require finite coordinates and positive depth')
    a,b = np.arcsinh((1.7-x)/z),np.arcsinh((2.3-x)/z)
    nodes,weights = rule(order)
    v = (a[...,None]+b[...,None])/2+(b-a)[...,None]*nodes/2
    r = z[...,None]*np.cosh(v)
    position = x[...,None]+z[...,None]*np.sinh(v)
    jt,jb = bump(t[...,None]+r,1.),bump(position,2.)
    j4 = jt[...,4]*jb[...,0]-2*jt[...,2]*jb[...,2]+jt[...,0]*jb[...,4]
    j5 = jt[...,5]*jb[...,0]-2*jt[...,3]*jb[...,2]+jt[...,1]*jb[...,4]
    integrate = lambda f: (b-a)/2*np.sum(weights*f,axis=-1)
    h = -np.pi*z/8*integrate(j4)
    ht = -np.pi*z/8*integrate(j5)
    hz = -np.pi/8*integrate(j4)-np.pi*z*z/8*integrate(j5/r-j4/(r*r))
    return h,ht,hz


def symbolic():
    u,z = sp.symbols('u z',positive=True)
    f = sp.Function('F')(u)
    # Box_boundary F=-4(F_u+u F_uu); derivatives commute with u.
    box_f = -4*(sp.diff(f,u)+u*sp.diff(f,u,2))
    box_squared = -4*(sp.diff(box_f,u)+u*sp.diff(box_f,u,2))
    q = -sp.pi*z**3*sp.diff(f,u,2).subs(u,z*z)
    h = sp.diff(q,z,2)+sp.diff(q,z)/z-q/z**2
    residual = sp.simplify(h+sp.pi*z/4*box_squared.subs(u,z*z))
    theta = sp.Symbol('theta',real=True)
    moments = []
    for nu in (1,2):
        moments.append(dict(nu=nu,values=[str(sp.integrate(sp.cos(nu*theta)*sp.cos(theta)**n,
                          (theta,0,sp.pi))) for n in range(nu+1)]))
    return dict(normal_radial_identity=str(residual),moments=moments)


def local_controls():
    rows = []
    for point in ((0.,.9,2.),(1.04,.05,2.07),(.8,.2,1.9)):
        h,ht,hz = normal_jet(point,768)
        direct = probe.plane_jet(point,1024)[2][1,1]
        derivatives = []
        for axis,expected in ((0,ht),(1,hz)):
            step=1e-5
            values=[]
            for shift in (-2,-1,1,2):
                p=list(point)
                p[axis]+=shift*step
                values.append(normal_jet(p,768)[0])
            numeric=(values[0]-8*values[1]+8*values[2]-values[3])/(12*step)
            derivatives.append(float(abs(numeric-expected)/max(abs(expected),1e-12)))
        rows.append(dict(point=list(point),stable=float(h),direct=float(direct),
            relative_error=float(abs(h-direct)/max(abs(direct),1e-12)),
            derivative_relative_errors=derivatives))
    return rows


def window_controls():
    rows=[]
    for point in ((0.,1.95,.5),(.3,3.,.6),(.6,8.,.7)):
        (t,z,x),_=probe.plane_coordinates(point)
        for boundary_x in (1.7,2.,2.3):
            radius=float(np.sqrt(z*z+(x-boundary_x)**2))
            for sign in (-1,1):
                s=float(t+sign*radius)
                if abs(s)>=boundary_x:
                    continue
                tb=float(np.arctanh(s/boundary_x))
                yb=float(np.log(np.sqrt(boundary_x**2-s*s)))
                gap=tb-point[0]
                residual=np.cosh(gap)-point[1]*np.cosh(point[2]-yb)/np.sqrt(point[1]**2-1)
                rows.append(dict(point=list(point),boundary=[s,boundary_x],future=sign==1,
                    gap=float(gap),minimum_gap=float(np.arctanh(1/point[1])),
                    null_residual=float(residual),selected=bool(gap>0)))
    # The temporal bump is symmetric around 1, so q_R(t)=q_A(2-t).
    late=(2.,.9,2.)
    advanced=float(probe.plane_jet(late,768)[0])
    retarded=float(probe.plane_jet((2-late[0],late[1],late[2]),768)[0])
    return dict(null_pairs=rows,late_point=list(late),advanced=advanced,
                global_commutator=advanced-retarded,upper_rindler_time=float(np.arctanh(13/17)))


def face_case(config):
    epsilon,xorder,angle_order,source_order=config
    (_,zx,xx),_=probe.plane_coordinates((0.,1.95,.5))
    xn,xw=rule(xorder)
    x=.4+1.6*(xn+1)
    xw=1.6*xw
    theta=np.pi*(np.arange(angle_order)+.5)/angle_order
    co=np.cos(theta)
    t=np.sqrt(zx*zx+epsilon*epsilon+(x[:,None]-xx)**2-2*zx*epsilon*co)
    xp=np.broadcast_to(x[:,None],t.shape).ravel()
    tp=t.ravel()
    values=[]
    for start in range(0,len(tp),128):
        sl=slice(start,start+128)
        values.append(np.stack(normal_jet((tp[sl],epsilon,xp[sl]),source_order),axis=-1))
    jet=np.concatenate(values).reshape(t.shape+(3,))
    h,ht,hz=np.moveaxis(jet,-1,0)
    tz=(epsilon-zx*co)/t
    base=h/t
    derivative=(hz+ht*tz)/t-h*tz/(t*t)
    weights=xw[:,None]*np.pi/angle_order
    integrals,faces=[],[]
    for nu in (1,2):
        harmonic=np.cos(nu*theta)
        integrals.append(float(-zx*epsilon/(2*np.pi)*np.sum(weights*harmonic*base)))
        faces.append(float(zx*epsilon*epsilon/(2*np.pi)*np.sum(weights*harmonic*derivative)))
    return dict(epsilon=epsilon,xorder=xorder,angle_order=angle_order,source_order=source_order,
        scalar_mass_squared=[0,3],integrals=integrals,faces=faces,
        bound_scaled=[float(abs(v)/(epsilon**power*(1+abs(np.log(epsilon)))))
                      for v,power in zip(faces,(3,4))])


def relative(a,b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(b),1e-15))


def make_report(workers):
    if not 1<=workers<=6:
        raise ValueError('Require 1 to 6 workers')
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows=list(pool.map(face_case,GRIDS))
    algebra,local,windows=symbolic(),local_controls(),window_controls()
    refinements=dict(vertex=relative(rows[2]['faces'],rows[4]['faces']),
                     source=relative(rows[2]['faces'],rows[5]['faces']))
    ratios=(np.abs(rows[3]['faces'])/np.abs(rows[2]['faces'])).tolist()
    gates=dict(radial_identity=algebra['normal_radial_identity']=='0',
        source_window=all(r['selected']==r['future'] and abs(r['gap'])>=r['minimum_gap']-1e-12
                         and abs(r['null_residual'])<1e-12 for r in windows['null_pairs']),
        global_commutator_negative_control=windows['advanced']==0 and abs(windows['global_commutator'])>1e-4,
        independent_normal_stress=all(r['relative_error']<1e-6 for r in local),
        stress_derivatives=all(max(r['derivative_relative_errors'])<1e-5 for r in local),
        moments=algebra['moments']==[dict(nu=1,values=['0','pi/2']),dict(nu=2,values=['0','0','pi/4'])],
        scalar_face_refinements=max(refinements.values())<1e-4,
        final_faces_decrease=all(r<1 for r in ratios))
    paths=['scripts/holographic_bulk_full_window.py','tests/test_holographic_bulk_full_window.py',
        'docs/holographic_bulk_full_window_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py','scripts/holographic_report_replay.py',
        'docs/holographic_bulk_causal_projector_review_20261004.md',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-full-window-v1',rows=rows,algebra=algebra,
        local_controls=local,window_controls=windows,refinements=refinements,final_halving_ratios=ratios,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(actual_combined_interior_source=True,scalar_boundary_currents=True,
            vector_boundary_current=False,full_tensor_normal_ward=False,physical_kernel_identified=False,
            selected_diagram=False,full_goal_complete=False,new_physics=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=6)
    args=parser.parse_args()
    report=make_report(args.workers)
    payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full source-window/scalar-boundary replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
