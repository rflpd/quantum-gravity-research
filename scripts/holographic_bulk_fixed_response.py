#!/usr/bin/env python3
"""Actual fixed-fold regulated causal TT response, without a time window."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import numpy as np

import holographic_bulk_projector_pairing as base
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-fixed-response-v1/report.json'
POINTS = ((0.,1.95,.5),(.06,1.95,.5),(.12,1.95,.5))
EPSILONS = (.12,.08,.04)


@lru_cache(maxsize=32)
def source_data(order, probe_order, face=None):
    points, weights = base.fold.domain_nodes(base.probe.BOX,order,face)
    parts = [base.probe.rindler_jet(tuple(points[start:start+128].T),probe_order)
             for start in range(0,len(points),128)]
    gradient = np.concatenate([part[1] for part in parts])
    hessian = np.concatenate([part[2] for part in parts])
    tensor = hessian if face is None else base.fold.face_tensor(gradient,face[0])
    inv = 1/base.fold.ward.metric(points[:,1])
    return points,tensor*inv[:,:,None]*inv[:,None,:]*(weights*points[:,1])[:,None,None]


def lower_contraction(point, points, tensor, epsilon):
    geometry = base.fold.join.invariant_geometry(tuple(points.T),epsilon,tuple(point))
    z,a,b,mixed,gx,gy = geometry
    coeff = base.fold.kernel.raw_coefficients(z,*base.fold.kernel.closed_derivatives((1+z)/2))
    trace = np.einsum('ni,nii->n',gy,tensor)
    tb = np.einsum('nij,nj->ni',tensor,b)
    btb = np.einsum('ni,ni->n',b,tb)
    mtb = np.einsum('nij,nj->ni',mixed,tb)
    cross = np.einsum('nia,nab,njb->nij',mixed,tensor,mixed,optimize=True)
    return ((coeff[0]*trace+coeff[3]*btb)[:,None,None]*np.diag(gx)
        +(coeff[1]*btb+coeff[3]*trace)[:,None,None]*a[:,:,None]*a[:,None,:]
        +2*coeff[2][:,None,None]*cross
        +2*coeff[4][:,None,None]*(a[:,:,None]*mtb[:,None,:]+mtb[:,:,None]*a[:,None,:]))


def response(point, epsilon, order=28, probe_order=1024, face=None):
    points,tensor = source_data(order,probe_order,face)
    # R0=-int U_C:H and U_C=-2 Im U_minus for the real source.
    return 2*np.imag(np.sum(lower_contraction(point,points,tensor,epsilon),axis=0))


def boundary_response(point,epsilon,order=28,probe_order=1024):
    return np.sum([response(point,epsilon,order,probe_order,(a,s))
                   for a in range(3) for s in (0,1)],axis=0)


def case(task):
    point,epsilon,order = task
    volume = response(point,epsilon,order)
    faces = {f'{a}:{s}':response(point,epsilon,order,face=(a,s))
             for a in range(3) for s in (0,1)}
    boundary = np.sum(list(faces.values()),axis=0)
    return dict(point=list(point),epsilon=epsilon,order=order,
        volume=base.packed(volume),boundary=base.packed(boundary),
        faces={k:base.packed(v) for k,v in faces.items()},
        stokes=base.relative(boundary,volume))


def control(epsilon):
    point = POINTS[1]
    function = lambda p:boundary_response(p,epsilon)
    value,cov,operator = base.operator_jet(function,point,.001)
    _,_,coarse = base.operator_jet(function,point,.002)
    inv = 1/base.fold.ward.metric(np.asarray(point[1]))
    trace = abs(np.sum(inv*np.diag(value)))
    divergence = np.einsum('a,aab->b',inv,cov)
    scale = max(np.linalg.norm(value),1e-20)
    return dict(epsilon=epsilon,value=base.packed(value),operator=base.packed(operator),
        coarse_operator=base.packed(coarse),trace=float(trace/scale),
        divergence=float(np.linalg.norm(divergence)/scale),
        operator_step=base.relative(coarse,operator),
        descendant_mismatch=base.relative(value,base.probe.rindler_jet(point,1024)[2]))


def make_report(workers):
    tasks = [(p,e,o) for e in EPSILONS for p in POINTS for o in (12,20,28)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(case,tasks))
        controls = list(pool.map(control,EPSILONS))
    refinements = [base.relative(base.unpack(rows[i+1]['volume']),base.unpack(rows[i+2]['volume']))
                   for i in range(0,len(rows),3)]
    gates = dict(source_stokes=max(r['stokes'] for r in rows if r['order']==28)<1e-4,
        source_quadrature=max(refinements)<1e-4,
        observation_trace=max(r['trace'] for r in controls)<1e-5,
        observation_divergence=max(r['divergence'] for r in controls)<1e-5,
        operator_step=max(r['operator_step'] for r in controls)<1e-4,
        all_faces=all(len(r['faces'])==6 for r in rows))
    paths = ['scripts/holographic_bulk_fixed_response.py',
        'tests/test_holographic_bulk_fixed_response.py',
        'docs/holographic_bulk_fixed_response_protocol_20261009.md',
        'scripts/holographic_bulk_projector_pairing.py','scripts/holographic_bulk_compact_pair.py',
        'scripts/holographic_bulk_join.py','scripts/holographic_bulk_global.py',
        'scripts/holographic_bulk_fold.py','scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-fixed-response-v1',rows=rows,controls=controls,
        refinements=refinements,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(actual_fixed_fold=True,advanced_window=False,causal_limit=False,
            integrated_two_leg_identity=False,entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=16)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('Require 1 to 32 workers')
    report = make_report(args.workers)
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full fixed-response replay passed')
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
