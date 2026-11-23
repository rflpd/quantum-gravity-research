#!/usr/bin/env python3
"""Finite sourced Green identity for both original inverse-defined legs."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing

import numpy as np

import holographic_bulk_response_jets as controls
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

fixed,base = controls.fixed,controls.base
OUT = ROOT/'data/derived/holographic-bulk-two-leg-slab-v1/report.json'
EPS = .08
CAP = (10,18,96)
VARIANTS = ('reference','source','probe','stencil')


def encode(fields):
    return {key:base.packed(value) for key,value in zip(controls.NAMES,fields)}


def decode(fields):
    return tuple(base.unpack(fields[k]) for k in controls.NAMES)


def prepare():
    base.cap_data(*CAP)
    for order,probe in ((28,1024),(20,1024),(28,768)):
        for axis in range(3):
            for side in range(2):
                fixed.source_data(order,probe,(axis,side))


def node(task):
    order,axis,side,point,weight = task
    af = lambda p:base.cap_response(p,*CAP)
    rf = lambda p:fixed.boundary_response(p,EPS,28,1024)
    fields = dict(A=encode(base.operator_jet(af,point,.001)),
                  R=encode(base.operator_jet(rf,point,.001)))
    if order == 12:
        fields.update(A_stencil=encode(base.operator_jet(af,point,.002)),
            R_stencil=encode(base.operator_jet(rf,point,.002)),
            R_source=encode(base.operator_jet(lambda p:fixed.boundary_response(p,EPS,20,1024),point,.001)),
            R_probe=encode(base.operator_jet(lambda p:fixed.boundary_response(p,EPS,28,768),point,.001)))
    result = dict(point=list(point),axis=axis,side=side,weight=float(weight),fields=fields)
    if axis < 0:
        result['H'] = base.packed(base.probe.rindler_jet(tuple(point),1024)[2])
        if order == 12:
            result['H_probe'] = base.packed(base.probe.rindler_jet(tuple(point),768)[2])
    elif axis == 0 and side == 0:
        _,_,h,dh = base.probe_jet(point,1024)
        result.update(H=base.packed(h),dH=base.packed(dh))
        if order == 12:
            _,_,h,dh = base.probe_jet(point,768)
            result.update(H_probe=base.packed(h),dH_probe=base.packed(dh))
    return result


def selected(row,variant):
    akey = 'A_stencil' if variant == 'stencil' else 'A'
    rkey = 'R' if variant == 'reference' else 'R_'+variant
    return decode(row['fields'][akey]),decode(row['fields'][rkey])


def observables(row,variant):
    (a,da,qa),(r,dr,qr) = selected(row,variant)
    inv = 1/base.fold.ward.metric(np.asarray(row['point'][1]))
    raised = inv[:,None]*inv[None,:]
    values = np.zeros(5,complex)
    hkey,dhkey = ('H_probe','dH_probe') if variant == 'probe' else ('H','dH')
    if row['axis'] < 0:
        values[:3] = [np.sum(a*qr*raised),np.sum(r*qa*raised),
                       np.sum(a*base.unpack(row[hkey])*raised)]
    else:
        axis = row['axis']
        values[3] = base.green_current(a,da,r,dr,inv)[axis]
        if axis == 0 and row['side'] == 0:
            values[4] = base.green_current(a,da,base.unpack(row[hkey]),base.unpack(row[dhkey]),inv)[0]
    return row['weight']*row['point'][1]*values


def summarize(rows,variant):
    volume = np.zeros(3,complex)
    faces = {f'{a}:{s}':0j for a in range(3) for s in range(2)}
    initial_simple = 0j
    for row in rows:
        value = observables(row,variant)
        if row['axis'] < 0:
            volume += value[:3]
        else:
            faces[f"{row['axis']}:{row['side']}"] += value[3]
            initial_simple -= value[4]
    total = sum(faces.values())
    scale = max(abs(volume[0]),abs(volume[1]),abs(total),1e-20)
    initial = -faces['0:0']
    return dict(volumes=base.packed(volume),faces={k:base.packed(v) for k,v in faces.items()},
        face_sum=base.packed(total),scale=float(scale),
        closure=float(abs(total-volume[0]+volume[1])/scale),
        initial_current=base.packed(initial),initial_descendant=base.packed(initial_simple),
        initial_mismatch=base.packed(initial-initial_simple),
        exchange_over_G=base.packed(-9/(64*np.pi)*volume[2]),
        absolute_face_sum=float(sum(abs(v) for v in faces.values())))


def integral_difference(left,right):
    scale = right['scale']
    values = [float(np.max(abs(base.unpack(left['volumes'])-base.unpack(right['volumes'])))/scale),
              float(abs(base.unpack(left['face_sum'])-base.unpack(right['face_sum']))/scale)]
    faces = {k:float(abs(base.unpack(left['faces'][k])-base.unpack(right['faces'][k]))/scale)
             for k in right['faces']}
    values.extend(float(abs(base.unpack(left[k])-base.unpack(right[k]))/scale)
                  for k in ('initial_descendant','initial_mismatch') if k in right)
    return dict(aggregate=max(values),faces=faces,maximum=max(*values,*faces.values()))


def node_controls(rows):
    output = []
    for row in rows:
        fields = row['fields']
        changes = {name:controls.differences(fields['R_'+name],fields['R'])
                   for name in ('source','probe','stencil')}
        changes['A_stencil'] = controls.differences(fields['A_stencil'],fields['A'])
        tt = {key:controls.residuals(dict(point=row['point'],**value)) for key,value in fields.items()}
        output.append(dict(comparisons=changes,tt=tt))
    return output


def volume_spot(task):
    point = task
    face = encode(base.operator_jet(lambda p:fixed.boundary_response(p,EPS),point,.001))
    volume = encode(base.operator_jet(lambda p:fixed.response(p,EPS),point,.001))
    return dict(point=list(point),face=face,volume=volume,errors=controls.differences(volume,face))


def make_report(workers):
    prepare()
    print('Shared source and cap data regenerated',flush=True)
    records = {}
    # Explicit fork shares only freshly computed, read-only quadrature data.
    with ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context('fork')) as pool:
        for order in (8,12):
            tasks = []
            for axis,side in [(-1,0)]+[(a,s) for a in range(3) for s in range(2)]:
                points,weights = base.fold.domain_nodes(base.probe.BOX,order,None if axis<0 else (axis,side))
                tasks.extend((order,axis,side,p,w) for p,w in zip(points,weights))
            records[str(order)] = list(pool.map(node,tasks,chunksize=2))
            print('Observation order',order,'nodes',len(tasks),'complete',flush=True)
        # Actual volume and boundary quadrature nodes, selected without looking at errors.
        sample = [records['12'][i]['point'] for i in (0,12**3,12**3+12**2)]
        spots = list(pool.map(volume_spot,sample))
    summaries = {'8':dict(reference=summarize(records['8'],'reference')),
                 '12':{v:summarize(records['12'],v) for v in VARIANTS}}
    checks = node_controls(records['12'])
    coarse_tt = [{key:controls.residuals(dict(point=row['point'],**value))
                  for key,value in row['fields'].items()} for row in records['8']]
    reference = summaries['12']['reference']
    changes = {'observation':integral_difference(summaries['8']['reference'],reference)}
    changes.update({v:integral_difference(summaries['12'][v],reference) for v in VARIANTS[1:]})
    maxima = {key:max(v for c in checks for v in c['comparisons'][key].values())
              for key in ('source','probe','stencil','A_stencil')}
    ttmax = max(v for c in checks for r in c['tt'].values() for v in r.values())
    ttmax = max(ttmax,max(v for c in coarse_tt for r in c.values() for v in r.values()))
    spotmax = max(v for s in spots for v in s['errors'].values())
    gates = dict(green=reference['closure']<1e-4,
        integral_refinements=max(c['maximum'] for c in changes.values())<1e-4,
        node_source=maxima['source']<1e-4,node_probe=maxima['probe']<1e-4,
        node_stencil=max(maxima['stencil'],maxima['A_stencil'])<1e-4,
        node_tt=ttmax<1e-5,volume_route=spotmax<1e-4,
        all_faces=len(reference['faces'])==6)
    paths = ['scripts/holographic_bulk_two_leg_slab.py','tests/test_holographic_bulk_two_leg_slab.py',
        'docs/holographic_bulk_two_leg_slab_protocol_20261009.md',
        'scripts/holographic_bulk_response_jets.py','scripts/holographic_bulk_fixed_response.py',
        'scripts/holographic_bulk_projector_pairing.py','scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-response-jets-v1/report.json',
        'data/derived/holographic-bulk-projector-spatial-v1/report.json']
    exchange_reference = json.loads((ROOT/paths[-1]).read_text())['rows'][-1]['diagram_over_G']
    exchange_error = base.relative(base.unpack(reference['exchange_over_G']),base.unpack(exchange_reference))
    gates['exchange_check'] = exchange_error < 1e-4
    return dict(schema='holographic-bulk-two-leg-slab-v1',epsilon=EPS,nodes=records,
        summaries=summaries,node_checks=checks,coarse_tt=coarse_tt,node_maxima=maxima,tt_maximum=ttmax,
        volume_spots=spots,refinements=changes,exchange_reference=exchange_reference,
        exchange_relative_error=exchange_error,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(original_inverse_legs=True,finite_regulator=True,smaller_regulator_failed=True,
            removed_cutoffs=False,physical_entropy=False,state_map_complete=False,full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=32)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('Require 1 to 32 workers')
    report = make_report(args.workers)
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full two-leg slab replay passed')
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
