#!/usr/bin/env python3
"""Original finite cap/fold integral versus Einstein and projector fluxes."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_fold as fold
import holographic_bulk_compact_pair as probe
import holographic_bulk_prepared_pairing as jets
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-projector-pairing-v1/report.json'
CONFIGS = ((12,8,14,256,64,.002), (20,8,14,256,64,.002),
           (28,8,14,256,64,.002), (28,10,18,256,64,.002),
           (28,10,18,384,96,.002), (28,10,18,384,96,.001))
LEGS = fold.join.LEGS


@lru_cache(maxsize=12)
def cap_data(order, time_order, source_order, volume=False):
    points, tensors = [], []
    faces = [None] if volume else [(i,s) for i in range(3) for s in (0,1)]
    for face in faces:
        p, w = fold.domain_nodes(fold.CAP, order, face, time_order)
        tau, r, y = p.T
        if volume:
            tensor = fold.join.source_hessian(-1j*tau, r, y, source_order)[2]
        else:
            grad = fold.join.source_jet(-1j*tau, r, y, source_order)[1]
            tensor = fold.face_tensor(grad, face[0])
            if face[0] == 0:
                tensor *= 1j
        inv = 1/fold.ward.metric(r)
        tensor *= inv[:, :, None]*inv[:, None, :]*(w*r)[:, None, None]
        points.append(p)
        tensors.append(tensor)
    return np.concatenate(points), np.concatenate(tensors)


def cap_response(point, cap_order=8, time_order=14, source_order=64, volume=False):
    p, tensor = cap_data(cap_order, time_order, source_order, volume)
    geo = fold.join.invariant_geometry((-1j*p[:,0],p[:,1],p[:,2]), 0,
                                       tuple(point), euclidean_cap=True)
    z, a, b, mixed, gx, gy = geo
    coeff = fold.kernel.raw_coefficients(z,*fold.kernel.closed_derivatives((1+z)/2))
    trace = np.einsum('ni,nii->n',gy,tensor)
    tb = np.einsum('nij,nj->ni',tensor,b)
    btb = np.einsum('ni,ni->n',b,tb)
    mtb = np.einsum('nij,nj->ni',mixed,tb)
    cross = np.einsum('nia,nab,njb->nij',mixed,tensor,mixed,optimize=True)
    aa = a[:,:,None]*a[:,None,:]
    metric = np.diag(gx)
    value = ((coeff[0]*trace+coeff[3]*btb)[:,None,None]*metric
        +(coeff[1]*btb+coeff[3]*trace)[:,None,None]*aa
        +2*coeff[2][:,None,None]*cross
        +2*coeff[4][:,None,None]*(a[:,:,None]*mtb[:,None,:]+mtb[:,:,None]*a[:,None,:]))
    return np.sum(value,axis=0)


def connection(r):
    gamma = np.zeros((3,3,3))
    for indices,value in fold.ward.connection(r).items():
        gamma[indices] = value
    derivative = np.zeros_like(gamma)
    a = r*r-1
    derivative[0,0,1] = derivative[0,1,0] = -(r*r+1)/a**2
    derivative[1,0,0] = 3*r*r-1
    derivative[1,1,1] = (r*r+1)/a**2
    derivative[1,2,2] = -(3*r*r-1)
    derivative[2,1,2] = derivative[2,2,1] = -1/r**2
    return gamma,derivative


def operator_jet(function, point, step):
    point = np.asarray(point,dtype=float)
    if step <= 0 or point.shape != (3,) or point[1]-2*step <= 1:
        raise ValueError('Require an interior three-coordinate stencil and positive step')
    value = function(point)
    first,second = [],[]
    for axis in range(3):
        shift = np.eye(3)[axis]*step
        minus2,minus,plus,plus2 = [function(point+k*shift) for k in (-2,-1,1,2)]
        first.append((minus2-8*minus+8*plus-plus2)/(12*step))
        second.append((-minus2+16*minus-30*value+16*plus-plus2)/(12*step**2))
    first,second = np.array(first),np.array(second)
    gamma,dgamma = connection(point[1])
    cov = first-np.einsum('kdi,kj->dij',gamma,value)-np.einsum('kdj,ik->dij',gamma,value)
    box = np.zeros((3,3),complex)
    inv = 1/fold.ward.metric(np.asarray(point[1]))
    for axis in range(3):
        g = gamma[:,axis,:]
        dg = dgamma[:,axis,:] if axis == 1 else np.zeros((3,3))
        twice = (second[axis]-dg.T@value-value@dg-g.T@first[axis]-first[axis]@g
                 -g.T@cov[axis]-cov[axis]@g-np.einsum('m,mij->ij',gamma[:,axis,axis],cov))
        box += inv[axis]*twice
    return value,cov,-box-2*value


def probe_jet(point, order):
    plane,jac = probe.plane_coordinates(tuple(point))
    scalar_jets = jets.probe_jets(plane[1],plane[2],order,time=plane[0])
    h,dh = jets.descendant(np.asarray(plane[1]),scalar_jets)
    return (scalar_jets[0],jac.T@scalar_jets[1],jac.T@h@jac,
            np.einsum('ck,ai,bj,cab->kij',jac,jac,jac,dh))


def green_current(a,da,b,db,inv):
    def p(c,a,db):
        return sum(inv[c]*inv[i]*inv[j]*(a[i,j]*db[j,c,i]-a[i,j]*db[c,i,j]/2
            -a[c,i]*db[i,j,j]/2-a[i,i]*db[j,c,j]/2+a[i,i]*db[c,j,j]/2)
            for i,j in product(range(3),repeat=2))
    return np.array([2*(p(c,a,db)-p(c,b,da)) for c in range(3)])


def block(task):
    config,axis,side,start,stop = task
    order,co,ct,po,so,step = config
    points,weights = fold.domain_nodes(probe.BOX,order,None if axis < 0 else (axis,side))
    total = np.zeros(3,complex)
    for point,weight in zip(points[start:stop],weights[start:stop]):
        inv = 1/fold.ward.metric(np.asarray(point[1]))
        if axis < 0:
            a = cap_response(point,co,ct,so)
            h = probe.rindler_jet(tuple(point),po)[2]
            total[0] += weight*point[1]*np.sum(a*h*inv[:,None]*inv[None,:])
        else:
            a,da,q = operator_jet(lambda p:cap_response(p,co,ct,so),point,step)
            _,gradient,h,dh = probe_jet(point,po)
            current = green_current(a,da,h,dh,inv)
            total += weight*point[1]*np.array([np.dot(a[axis]*inv[axis]*inv,gradient),
                current[axis],np.dot(q[axis]*inv[axis]*inv,gradient)])
    return total


def packed(value):
    return np.stack((np.real(value),np.imag(value)),axis=-1).tolist()


def unpack(value):
    a = np.asarray(value)
    return a[...,0]+1j*a[...,1]


def case(config,pool):
    tasks,groups = [],[]
    for axis,side in [(-1,0)]+[(a,s) for a in range(3) for s in (0,1)]:
        size = config[0]**(3 if axis < 0 else 2)
        begin = len(tasks)
        chunk = 32 if axis < 0 else 8
        tasks.extend((config,axis,side,start,min(start+chunk,size)) for start in range(0,size,chunk))
        groups.append((axis,side,begin,len(tasks)))
    outputs = list(pool.map(block,tasks,chunksize=1))
    faces = {}
    for axis,side,start,stop in groups:
        total = np.sum(outputs[start:stop],axis=0)
        if axis < 0:
            volume = total[0]
        else:
            faces[f'{axis}:{side}'] = total
    summed = np.sum(list(faces.values()),axis=0)
    scale = max(abs(volume),abs(summed[0]),1e-20)
    return dict(config=list(config),volume=packed(volume),face_sums=packed(summed),
        faces={k:packed(v) for k,v in faces.items()},
        errors=dict(stokes=float(abs(volume-summed[0])/scale),
                    green=float(abs(summed[0]-summed[1]-summed[2])/scale)),
        omission=float(abs(summed[0]-summed[1])/scale),projector_fraction=float(abs(summed[2])/scale),
        diagram_over_G=packed(-9/(64*np.pi)*volume))


def relative(a,b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(b),1e-20))


def controls():
    rows = []
    for point in ((.03,1.85,.44),(.07,1.95,.5),(.1,2.05,.56)):
        inv = 1/fold.ward.metric(np.asarray(point[1]))
        a0 = cap_response(point,10,18,96)
        av = cap_response(point,10,18,96,True)
        low = operator_jet(lambda p:cap_response(p,10,18,96),point,.004)
        mid = operator_jet(lambda p:cap_response(p,10,18,96),point,.002)
        high = operator_jet(lambda p:cap_response(p,10,18,96),point,.001)
        h,dh,q = high
        metric_field = lambda p:np.diag(fold.ward.metric(np.asarray(p[1])))
        target = metric_field(point)
        control_metric = operator_jet(metric_field,point,.001)[2]
        scalar_field = lambda p:fold.join.source_hessian(*p,96)[2]
        descendant = scalar_field(point)
        control_scalar = operator_jet(scalar_field,point,.001)[2]
        _,gradient,probe_h,probe_dh = probe_jet(point,384)
        old = probe.rindler_jet(point,384)
        rows.append(dict(point=list(point),cap_ward=relative(av,a0),
            derivative_coarse=relative(low[2],mid[2]),derivative=relative(mid[2],high[2]),
            metric_operator=relative(control_metric,-2*target),
            descendant_operator=relative(control_scalar,descendant),
            trace=float(abs(np.dot(inv,np.diag(h)))/max(np.linalg.norm(h),1e-20)),
            divergence=float(np.linalg.norm(np.einsum('i,iij->j',inv,dh))/max(np.linalg.norm(dh),1e-20)),
            probe_gradient=relative(gradient,old[1]),probe_hessian=relative(probe_h,old[2]),
            probe_codazzi=relative(probe_dh,np.swapaxes(probe_dh,0,1)),
            projector_norm=float(np.linalg.norm(q)),response_norm=float(np.linalg.norm(h))))
    return rows


def make_report(workers=32):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    checks = controls()
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for config in CONFIGS:
            row = case(config,pool)
            rows.append(row)
            print('config',config,'errors',row['errors'],flush=True)
    scale = max(abs(unpack(rows[-1]['volume'])),abs(unpack(rows[-1]['face_sums'])[0]),1e-20)
    changes = {}
    for name,i,j in (('fold',1,2),('cap',2,3),('source',3,4),('derivative',4,5)):
        a,b = rows[i],rows[j]
        changes[name] = float(max(abs(unpack(a['volume'])-unpack(b['volume'])),
            np.max(abs(unpack(a['face_sums'])-unpack(b['face_sums']))))/scale)
    gates = dict(cap_convolution=max(r['cap_ward'] for r in checks) < 1e-4,
        local_derivatives=max(r['derivative'] for r in checks) < 1e-4,
        operator_controls=max(max(r['metric_operator'],r['descendant_operator']) for r in checks) < 1e-5,
        tensor_controls=max(max(r[k] for k in ('trace','divergence','probe_gradient','probe_hessian','probe_codazzi')) for r in checks) < 1e-5,
        original_stokes=rows[-1]['errors']['stokes'] < 1e-4,
        original_green=rows[-1]['errors']['green'] < 1e-4,
        quadrature_refinements=max(changes[k] for k in ('fold','cap','source')) < 1e-4,
        derivative_refinement=changes['derivative'] < 1e-5,
        projector_required=rows[-1]['omission'] > 1e-4 and rows[-1]['projector_fraction'] > 1e-4,
        all_faces=all(len(r['faces']) == 6 for r in rows))
    paths = ['scripts/holographic_bulk_projector_pairing.py','tests/test_holographic_bulk_projector_pairing.py',
        'docs/holographic_bulk_projector_pairing_protocol_20261009.md',
        'scripts/holographic_bulk_fold.py','scripts/holographic_bulk_global.py','scripts/holographic_bulk_join.py',
        'scripts/holographic_bulk_ward.py','scripts/holographic_bulk_compact_pair.py',
        'scripts/holographic_bulk_prepared_pairing.py','scripts/holographic_report_replay.py',
        'docs/holographic_bulk_prepared_pairing_review_20261004.md']
    return dict(schema='holographic-bulk-projector-pairing-v1',checks=checks,rows=rows,
        refinements=changes,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        cap=[list(b) for b in fold.CAP],fold=[list(b) for b in probe.BOX],
        scope=dict(actual_cap_convolution=True,independent_operator_projector=True,
            finite_original_contour=True,removed_cutoffs=False,second_advanced_defect=False,
            physical_kernel_identified=False,selected_entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=32)
    parser.add_argument('--controls',action='store_true')
    args = parser.parse_args()
    if args.controls:
        print(json.dumps(controls(),indent=2))
        return
    report = make_report(args.workers)
    payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full original projector pairing replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
