#!/usr/bin/env python3
"""Separate constant-mode control of the Gaussian reference distinction."""

import argparse
import json
import numpy as np
from scipy.linalg import expm,expm_frechet

import holographic_bulk_heat_wall as heat_wall
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-reference-nondegenerate-v1/report.json'


def make_report():
    derivatives,h,_,j = heat_wall.periodic_data()
    h = h+.2*np.eye(2)
    lap,_ = heat_wall.laplacian(0.,derivatives,h)
    tr = np.trace(h,axis1=1,axis2=2)
    w = np.diag(tr/4)
    dl = -w@lap-lap@w+sum(derivatives[i]@np.diag(tr*int(i==m)/2-h[:,i,m])@derivatives[m]
                         for i in range(2) for m in range(2))
    heat,dheat = expm_frechet(.045*lap,.045*dl)
    identity = np.eye(lap.shape[0])
    k = 3*identity-lap
    c = np.linalg.inv(k)
    a = heat@np.diag(j)@heat
    da = dheat@np.diag(j)@heat+heat@np.diag(j)@dheat
    reference = float(np.trace(a@c))
    target = float(-np.trace(da@c+a@c@dl@c)/np.sqrt(2))
    covariance_target = -np.sqrt(2)*c@a@c

    def logz(t,coupling,moving):
        operator,_ = heat_wall.laplacian(t,derivatives,h)
        kernel = 3*identity-operator
        smoothing = expm(.045*operator)
        source = smoothing@np.diag(j)@smoothing
        ref = np.trace(source@np.linalg.inv(kernel)) if moving else reference
        sign,value = np.linalg.slogdet(kernel+np.sqrt(2)*coupling*source)
        base_sign,base = np.linalg.slogdet(kernel)
        if min(sign,base_sign)<=0:
            raise ValueError('Invalid precision')
        return float((base-value)/2+coupling*ref/np.sqrt(2))

    rows = []
    for step in (.001,.0005):
        row = dict(step=step)
        for moving,label in ((False,'fixed'),(True,'moving')):
            values = [logz(s*step,t*step,moving) for s,t in ((1,1),(1,-1),(-1,1),(-1,-1))]
            finite = (values[0]-values[1]-values[2]+values[3])/(4*step**2)
            row[label] = dict(values=values,mixed_derivative=finite,
                relative_error=abs((finite-(0 if moving else target))/target))
        tangent = (np.linalg.inv(k+np.sqrt(2)*step*a)-np.linalg.inv(k-np.sqrt(2)*step*a))/(2*step)
        row['covariance_error'] = float(np.linalg.norm(tangent-covariance_target)/np.linalg.norm(covariance_target))
        rows.append(row)
    gates = dict(discriminating_target=abs(target)>1e-6,
        fixed_reference=rows[1]['fixed']['relative_error']<1e-4,
        moving_reference=rows[1]['moving']['relative_error']<1e-4,
        covariance=rows[1]['covariance_error']<1e-6)
    paths = ['scripts/holographic_bulk_heat_reference_nondegenerate.py','scripts/holographic_bulk_heat_wall.py',
             'scripts/holographic_report_replay.py','scripts/entropy_remainder_bounds.py',
             'docs/holographic_bulk_heat_reference_nondegenerate_protocol_20261012.md',
             'data/derived/holographic-bulk-heat-reference-v1/report.json']
    return dict(constant_metric_component=.2,fixed_target=target,moving_target=0.,reference=reference,
        rows=rows,gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Separate nondegenerate finite Gaussian control; original failed diagnostic retained; physical reference unselected.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full nondegenerate reference replay matches')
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
