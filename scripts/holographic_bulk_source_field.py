#!/usr/bin/env python3
"""Independent actual-source bulk field and causal-root modular check."""

import argparse
import json

import numpy as np

import holographic_bulk_modular_panels as panels
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

source = panels.source
join = source.cap.join
OUT = ROOT/'data/derived/holographic-bulk-source-field-v1/report.json'
POINTS = ((.06,1.95,.5),(.2,2.4,.35),(-.1,1.7,-.2))
CONFIGS = ((80,20),(128,20),(80,32),(128,32))


def geometry(point, yb):
    point = np.asarray(point,float)
    if point.shape != (3,) or not np.all(np.isfinite(point)) or point[1] <= 1:
        raise ValueError('Require finite (t,r,Y) with r>1')
    if np.any(~np.isfinite(yb)):
        raise ValueError('Require finite source Y')
    t,r,y = point
    root = np.sqrt(r*r-1)
    return t,r,y,root,2*r*np.cosh(y-yb),2*root


def kernel_jet(point, yb, tau):
    t,r,y,root,a,b = geometry(point,yb)
    theta = np.asarray(tau)-1j*t
    d = a-b*np.cos(theta)
    dt = -1j*b*np.sin(theta)
    dr = 2*np.cosh(y-yb)-2*r/root*np.cos(theta)
    dy = np.broadcast_to(2*r*np.sinh(y-yb),d.shape)
    return np.concatenate((d[...,None]**-3,
        -3*d[...,None]**-4*np.stack((dt,dr,dy),axis=-1)),axis=-1)


def weight_jet(u,tau):
    z = np.exp(-abs(u)+1j*np.where(u>=0,-tau,tau))
    w = z/(1-z)**2
    first = -np.where(u>=0,1.,-1.)*z*(1+z)/(1-z)**3
    second = z*(1+4*z+z*z)/(1-z)**4
    return w,first,second


def root_modular(point,yb,tau):
    t,r,y,_,a,b = geometry(point,yb)
    radius = 2*np.sqrt(1+r*r*np.sinh(y-yb)**2)
    ell = np.arccosh(a/b)
    plus = weight_jet(t+ell,tau)
    minus = weight_jet(t-ell,tau)
    return -np.pi*((plus[2]-minus[2])/radius**3
        -3*a*(plus[1]+minus[1])/radius**4
        +(plus[0]-minus[0])*(3*a*a/radius**5-1/radius**3))


def integrate(point,yorder,tauorder):
    limit = source.cap.support_bounds()['spatial_limit']
    ys,yws = source.cap.ward.legendre(yorder,(-limit,limit))
    result = np.zeros(5,complex)
    for yb,yw in zip(ys,yws):
        tau,tw = panels.rule(yb,tauorder)
        weights = yw*tw*source.source(tau,yb)
        result[:4] += np.sum(weights[:,None]*kernel_jet(point,yb,tau),axis=0)
        result[4] += np.dot(weights,root_modular(point,yb,tau))
    return result


def cylinder(point,order):
    value,gradient = join.source_jet(*point,order=order)
    return np.concatenate(([value],gradient,[2*np.pi*gradient[0]]))


def errors(a,b):
    return (abs(a-b)/np.maximum(abs(b),1e-20)).tolist()


def make_report():
    rows = []
    for point in POINTS:
        values = [integrate(point,*config) for config in CONFIGS]
        reference = cylinder(point,96)
        fine = values[-1]
        rows.append(dict(point=point,values=[[source.pair(v) for v in row] for row in values],
            cylinder=[source.pair(v) for v in reference],
            cylinder_refinement=errors(reference,cylinder(point,128)),
            agreement=errors(fine,reference),
            y_refinement=[errors(values[0],values[1]),errors(values[2],fine)],
            tau_refinement=[errors(values[0],values[2]),errors(values[1],fine)],
            root_identity=source.relative(fine[4],2*np.pi*fine[1]),
            relative_imaginary=(abs(fine.imag)/np.maximum(abs(fine),1e-20)).tolist()))
    zero = integrate((0.,1.95,.5),128,32)
    gates = dict(cylinder_refinement=max(max(r['cylinder_refinement']) for r in rows)<1e-5,
        field_and_root_agreement=max(max(r['agreement']) for r in rows)<1e-5,
        y_refinement=max(np.max(r['y_refinement']) for r in rows)<1e-5,
        tau_refinement=max(np.max(r['tau_refinement']) for r in rows)<1e-5,
        root_identity=max(r['root_identity'] for r in rows)<1e-5,
        reflection_zero=max(abs(zero[1]),abs(zero[4]))<1e-12)
    paths = ['scripts/holographic_bulk_source_field.py',
        'tests/test_holographic_bulk_source_field.py',
        'docs/holographic_bulk_source_field_protocol_20261009.md',
        'scripts/holographic_bulk_modular_panels.py','scripts/holographic_bulk_modular_source.py',
        'scripts/holographic_bulk_join.py','scripts/holographic_bulk_metric.py',
        'scripts/holographic_bulk_cap_exhaustion.py','scripts/holographic_bulk_ward.py']
    return dict(schema='holographic-bulk-source-field-v1',configs=CONFIGS,
        components=['F','partial_t_F','partial_r_F','partial_Y_F','q_modular'],
        rows=rows,reflection_zero=[source.pair(v) for v in zero],
        gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
        provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(fitted_normalization=False,physical_mixed_correlator=False,
            horizon_uniformity=False,entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full source-field replay matches')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
