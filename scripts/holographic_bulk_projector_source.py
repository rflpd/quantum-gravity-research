#!/usr/bin/env python3
"""Independent probe refinement using replay-regenerated finite cap jets."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

import holographic_bulk_projector_pairing as base
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-projector-source-v1/report.json'
BASE_REPORT = ROOT/'data/derived/holographic-bulk-projector-pairing-v1/report.json'
CAP_CONFIG = (10,18,96)
STEP = .001


def cache_block(task):
    points,axis = task
    result = []
    for point in points:
        if axis < 0:
            a = base.cap_response(point,*CAP_CONFIG)
            da,q = np.zeros((3,3,3),complex),np.zeros((3,3),complex)
        else:
            a,da,q = base.operator_jet(lambda p:base.cap_response(p,*CAP_CONFIG),point,STEP)
        result.append(np.concatenate((a.ravel(),da.ravel(),q.ravel())))
    return np.asarray(result)


def prepare_cache(order,pool):
    groups,tasks = [],[]
    for axis,side in [(-1,0)]+[(a,s) for a in range(3) for s in (0,1)]:
        points,weights = base.fold.domain_nodes(base.probe.BOX,order,None if axis < 0 else (axis,side))
        chunk = 32 if axis < 0 else 8
        start = len(tasks)
        tasks.extend((points[i:i+chunk],axis) for i in range(0,len(points),chunk))
        groups.append((axis,side,points,weights,start,len(tasks)))
    outputs = list(pool.map(cache_block,tasks,chunksize=1))
    return [(axis,side,points,weights,np.concatenate(outputs[start:stop]))
            for axis,side,points,weights,start,stop in groups]


def evaluate_block(task):
    axis,points,weights,fields,source_order = task
    total = np.zeros(3,complex)
    for point,weight,field in zip(points,weights,fields):
        a,da,q = field[:9].reshape(3,3),field[9:36].reshape(3,3,3),field[36:].reshape(3,3)
        inv = 1/base.fold.ward.metric(np.asarray(point[1]))
        if axis < 0:
            h = base.probe.rindler_jet(tuple(point),source_order)[2]
            total[0] += weight*point[1]*np.sum(a*h*inv[:,None]*inv[None,:])
        else:
            _,gradient,h,dh = base.probe_jet(point,source_order)
            current = base.green_current(a,da,h,dh,inv)
            total += weight*point[1]*np.array([np.dot(a[axis]*inv[axis]*inv,gradient),
                current[axis],np.dot(q[axis]*inv[axis]*inv,gradient)])
    return total


def evaluate(cache,order,source_order,pool):
    groups,tasks = [],[]
    for axis,side,points,weights,fields in cache:
        chunk = 32 if axis < 0 else 8
        start = len(tasks)
        tasks.extend((axis,points[i:i+chunk],weights[i:i+chunk],fields[i:i+chunk],source_order)
                     for i in range(0,len(points),chunk))
        groups.append((axis,side,start,len(tasks)))
    outputs = list(pool.map(evaluate_block,tasks,chunksize=1))
    faces = {}
    for axis,side,start,stop in groups:
        total = np.sum(outputs[start:stop],axis=0)
        if axis < 0:
            volume = total[0]
        else:
            faces[f'{axis}:{side}'] = total
    summed = np.sum(list(faces.values()),axis=0)
    scale = max(abs(volume),abs(summed[0]),1e-20)
    return dict(order=order,source_order=source_order,volume=base.packed(volume),
        face_sums=base.packed(summed),faces={k:base.packed(v) for k,v in faces.items()},
        absolute_face_sum=base.packed(np.sum(np.abs(list(faces.values())),axis=0)),
        errors=dict(stokes=float(abs(volume-summed[0])/scale),
                    green=float(abs(summed[0]-summed[1]-summed[2])/scale)),
        projector_fraction=float(abs(summed[2])/scale),
        omission=float(abs(summed[0]-summed[1])/scale),
        diagram_over_G=base.packed(-9/(64*np.pi)*volume))


def differences(a,b,scale):
    aggregate = float(max(abs(base.unpack(a['volume'])-base.unpack(b['volume'])),
        np.max(abs(base.unpack(a['face_sums'])-base.unpack(b['face_sums']))))/scale)
    faces = {key:(np.abs(base.unpack(a['faces'][key])-base.unpack(b['faces'][key]))/scale).tolist()
             for key in a['faces']}
    return dict(aggregate=aggregate,faces=faces,max_face=max(max(v) for v in faces.values()))


def make_report(workers=16):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for order,sources in ((20,(1024,)),(28,(384,512,768,1024))):
            cache = prepare_cache(order,pool)
            print('cap cache regenerated; fold order',order,flush=True)
            for source in sources:
                row = evaluate(cache,order,source,pool)
                rows.append(row)
                print('fold/probe',order,source,'errors',row['errors'],flush=True)
    finest = rows[-1]
    scale = max(abs(base.unpack(finest['volume'])),abs(base.unpack(finest['face_sums'])[0]),1e-20)
    changes = dict(fold=differences(rows[0],finest,scale),probe=differences(rows[-2],finest,scale),
        base=differences(json.loads(BASE_REPORT.read_text())['rows'][-1],rows[1],scale))
    uncertainty = max(finest['errors'].values())
    uncertainty = max(uncertainty,*(changes[k]['aggregate'] for k in ('fold','probe')),
                      *(changes[k]['max_face'] for k in ('fold','probe')))
    gates = dict(original_stokes=finest['errors']['stokes'] < 1e-4,
        original_green=finest['errors']['green'] < 1e-4,
        independent_probe=max(changes['probe']['aggregate'],changes['probe']['max_face']) < 1e-4,
        fold_refinement=max(changes['fold']['aggregate'],changes['fold']['max_face']) < 1e-4,
        cached_base_match=max(changes['base']['aggregate'],changes['base']['max_face']) < 1e-8,
        projector_resolved=finest['projector_fraction'] > 10*uncertainty and finest['omission'] > 10*uncertainty,
        all_faces=all(len(row['faces']) == 6 for row in rows))
    paths = ['scripts/holographic_bulk_projector_source.py','tests/test_holographic_bulk_projector_source.py',
        'docs/holographic_bulk_projector_source_protocol_20261009.md',
        'scripts/holographic_bulk_projector_pairing.py','scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-projector-pairing-v1/report.json']
    return dict(schema='holographic-bulk-projector-source-v1',rows=rows,refinements=changes,
        observed_relative_uncertainty=uncertainty,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},cap_config=list(CAP_CONFIG),step=STEP,
        scope=dict(independent_probe_quadrature=True,regenerated_cap_cache=True,
            finite_original_contour=True,prepared_source_error_separately_bounded=False,
            removed_cutoffs=False,second_advanced_defect=False,selected_entropy=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--workers',type=int,default=16)
    args = parser.parse_args()
    report = make_report(args.workers)
    payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full independent probe-source replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
