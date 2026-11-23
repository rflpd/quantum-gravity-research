#!/usr/bin/env python3
"""Source-geometry panels for the actual noncompact modular weight."""

import argparse
import json

import numpy as np

import holographic_bulk_modular_source as source
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-modular-panels-v1/report.json'
LEVELS = (0.,.5,1.,1.5,2.)


def level_roots(y,level):
    a = source.cap.join.prepared.BALL
    radius = np.exp(-.5-level)
    c = (1-radius**2)*(a*a-1)
    s = -2*a*(1+radius**2)
    rhs = (1-radius**2)*(1+a*a)*np.cosh(y)
    amplitude = np.hypot(c,s)
    if abs(rhs)>amplitude:
        return []
    phase = np.arctan2(s,c)
    angle = np.arccos(np.clip(rhs/amplitude,-1,1))
    return list(np.mod([phase-angle,phase+angle],2*np.pi))


def rule(y,order,levels=LEVELS):
    roots = [r for level in levels for r in level_roots(y,level)]
    edges = sorted(set([0.,np.pi,2*np.pi]+roots+[2*np.pi-r for r in roots]))
    return source.cap.join.composite_nodes(order,edges)


def weight(u,y,order=32,levels=LEVELS):
    tau,w = rule(y,order,levels)
    return np.sum(w*source.source(tau,y)*source.kernel(np.asarray(u)[...,None],tau),axis=-1)


def geometry_errors():
    a = source.cap.join.prepared.BALL
    result = []
    for y in (0.,.3,.8):
        for level in LEVELS:
            for tau in level_roots(y,level):
                q = np.exp(y+1j*tau)
                z = ((a-1j)-q*(a+1j))/(q*(a-1j)-(a+1j))
                result.append(dict(y=y,level=level,tau=float(tau),
                                   error=float(abs(abs(z)-np.exp(-.5-level)))))
    return result


def make_report():
    rows,sums = [],[]
    oldpath = ROOT/'data/derived/holographic-bulk-modular-source-v1/report.json'
    old = json.loads(oldpath.read_text())
    for previous in old['source_rows']:
        y,u = previous['y'],previous['u']
        values = [weight(u,y,n) for n in (12,20,32)]
        rows.append(dict(y=y,u=u,values=[source.pair(v) for v in values],
            refinement=source.relative(values[1],values[2]),
            partition=source.relative(weight(u,y,32,(0.,1.,2.)),values[2]),
            original_change=source.relative(complex(*previous['values'][-1]),values[2]),
            reality=float(abs(values[2].imag)/max(abs(values[2]),1e-20)),
            evenness=source.relative(weight(-u,y),values[2])))
    for y in (0.,.3,.8):
        tau,w = rule(y,32)
        weights = w*source.source(tau,y)
        u,uw = source.cap.ward.legendre(192,(-12,12))
        interior = np.dot(uw,weight(u,y))
        zm,zp = np.exp(-12-1j*tau),np.exp(-12+1j*tau)
        tail = np.sum(weights*(zm/(1-zm)+zp/(1-zp)))
        mass = float(np.sum(weights))
        sums.append(dict(y=y,mass=mass,interior=source.pair(interior),tail=source.pair(tail),
            tail_bound=float(2*mass/np.expm1(12)),relative_error=float(abs(interior+tail+mass)/mass)))
    geometry = geometry_errors()
    gates = dict(geometry=max(r['error'] for r in geometry)<1e-12,
        refinement=max(r['refinement'] for r in rows)<1e-5,
        partition=max(r['partition'] for r in rows)<1e-5,
        real_even=max(max(r['reality'],r['evenness']) for r in rows)<1e-10,
        sum_rule=max(r['relative_error'] for r in sums)<1e-9)
    paths = ['scripts/holographic_bulk_modular_panels.py','tests/test_holographic_bulk_modular_panels.py',
        'docs/holographic_bulk_modular_panels_protocol_20261009.md','scripts/holographic_bulk_modular_source.py',
        str(oldpath.relative_to(ROOT))]
    return dict(schema='holographic-bulk-modular-panels-v1',rows=rows,geometry=geometry,sum_rules=sums,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(original_failure_retained=True,actual_source=True,bulk_contraction=False,
            qes_surface=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full exact-support modular replay passed')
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
