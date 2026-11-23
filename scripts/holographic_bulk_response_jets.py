#!/usr/bin/env python3
"""Independent source, derivative and volume/face controls for fixed R0."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

import holographic_bulk_fixed_response as fixed
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

base = fixed.base
OUT = ROOT/'data/derived/holographic-bulk-response-jets-v1/report.json'
CONFIGS = ((28,1024,.001,False),(20,1024,.001,False),
           (28,768,.001,False),(28,1024,.002,False),(28,1024,.001,True))
NAMES = ('value','first','operator')


def points():
    center = np.mean(np.asarray(base.probe.BOX),axis=1)
    result = [('center',tuple(center))]
    for axis in range(3):
        for side in range(2):
            point = center.copy()
            point[axis] = base.probe.BOX[axis][side]
            result.append((f'{axis}:{side}',tuple(point)))
    return result


def evaluate(task):
    label,point,epsilon,config = task
    order,probe_order,step,volume = config
    route = fixed.response if volume else fixed.boundary_response
    fields = base.operator_jet(lambda p:route(p,epsilon,order,probe_order),point,step)
    return dict(label=label,point=list(point),epsilon=epsilon,config=list(config),
                **{key:base.packed(value) for key,value in zip(NAMES,fields)})


def differences(row,reference):
    return {key:base.relative(base.unpack(row[key]),base.unpack(reference[key])) for key in NAMES}


def residuals(row):
    value,first = (base.unpack(row[k]) for k in ('value','first'))
    inv = 1/base.fold.ward.metric(np.asarray(row['point'][1]))
    scale = max(np.linalg.norm(value),1e-20)
    return dict(trace=float(abs(np.sum(inv*np.diag(value)))/scale),
        divergence=float(np.linalg.norm(np.einsum('a,aab->b',inv,first))/scale))


def make_report(workers):
    tasks = [(label,point,e,c) for e in fixed.EPSILONS for label,point in points() for c in CONFIGS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(evaluate,tasks))
    checks = []
    labels = ('source_integration','probe_source','stencil','volume_face')
    for i in range(0,len(rows),len(CONFIGS)):
        reference = rows[i]
        checks.append(dict(label=reference['label'],epsilon=reference['epsilon'],
            comparisons={label:differences(rows[i+j],reference) for j,label in enumerate(labels,1)},
            residuals=residuals(reference)))
    maxima = {label:max(value for check in checks for value in check['comparisons'][label].values())
              for label in labels}
    maxima.update({key:max(c['residuals'][key] for c in checks) for key in ('trace','divergence')})
    gates = {key:value < (1e-5 if key in ('trace','divergence') else 1e-4)
             for key,value in maxima.items()}
    paths = ['scripts/holographic_bulk_response_jets.py','tests/test_holographic_bulk_response_jets.py',
        'docs/holographic_bulk_response_jets_protocol_20261009.md',
        'scripts/holographic_bulk_fixed_response.py','scripts/holographic_bulk_projector_pairing.py',
        'data/derived/holographic-bulk-fixed-response-v1/report.json']
    return dict(schema='holographic-bulk-response-jets-v1',rows=rows,checks=checks,maxima=maxima,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(saved_first_jets=True,finite_sample_controls=True,uniform_slab_bound=False,
            integrated_identity=False,causal_limit=False,entropy=False,full_goal_complete=False))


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
        print('Full response-jets replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report,handle,indent=2,sort_keys=True)
            handle.write('\n')
    print(json.dumps(dict(maxima=report['maxima'],gates=report['gates']),indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
