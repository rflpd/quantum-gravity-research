#!/usr/bin/env python3
"""Reference geometry and scalar/half-density variation controls."""

import argparse
import json
import numpy as np
from scipy.linalg import expm,expm_frechet

import holographic_bulk_heat_wall as heat_wall
from entropy_remainder_bounds import ROOT,sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-reference-v1/report.json'


def make_report():
    derivatives,h,field,j = heat_wall.periodic_data()
    lap,_ = heat_wall.laplacian(0.,derivatives,h)
    trace = np.trace(h,axis1=1,axis2=2)
    w = np.diag(trace/4)
    dl = -w@lap-lap@w+sum(derivatives[i]@np.diag(trace*int(i==m)/2-h[:,i,m])@derivatives[m]
                         for i in range(2) for m in range(2))
    heat,dheat = expm_frechet(.3**2*lap/2,.3**2*dl/2)
    scalar_dheat = dheat-w@heat+heat@w
    smoothed = heat@field
    scalar_volume = np.dot(trace*j,smoothed**2)/(2*np.sqrt(2))
    scalar_heat = 2*np.dot(j*smoothed,scalar_dheat@field)/np.sqrt(2)
    half_volume = 2*np.dot(j*smoothed,heat@w@field)/np.sqrt(2)
    half_heat = 2*np.dot(j*smoothed,dheat@field)/np.sqrt(2)
    split_error = abs((scalar_volume+scalar_heat)/(half_volume+half_heat)-1)
    identity = np.eye(lap.shape[0])
    k = 3*identity-lap
    c = np.linalg.inv(k)
    a = heat@np.diag(j)@heat
    da = dheat@np.diag(j)@heat+heat@np.diag(j)@dheat
    dc = c@dl@c
    reference = float(np.trace(a@c))
    fixed_target = -float(np.trace(da@c+a@dc))/np.sqrt(2)
    covariance_target = -np.sqrt(2)*c@a@c

    def log_partition(metric_step,coupling,moving):
        operator,_ = heat_wall.laplacian(metric_step,derivatives,h)
        kernel = 3*identity-operator
        smoothing = expm(.3**2*operator/2)
        source = smoothing@np.diag(j)@smoothing
        ref = np.trace(source@np.linalg.inv(kernel)) if moving else reference
        sign,logdet = np.linalg.slogdet(kernel+np.sqrt(2)*coupling*source)
        base_sign,base_logdet = np.linalg.slogdet(kernel)
        if sign<=0 or base_sign<=0:
            raise ValueError('Gaussian precision must be positive')
        return float((base_logdet-logdet)/2+coupling*ref/np.sqrt(2))

    rows = []
    for step in (.001,.0005):
        row = dict(step=step)
        for moving,label in ((False,'fixed'),(True,'moving')):
            values = [log_partition(s*step,t*step,moving) for s,t in ((1,1),(1,-1),(-1,1),(-1,-1))]
            finite = (values[0]-values[1]-values[2]+values[3])/(4*step**2)
            row[label] = dict(values=values,mixed_derivative=finite,
                relative_error=float(abs((finite-(0 if moving else fixed_target))/fixed_target)))
        covariance = (np.linalg.inv(k+np.sqrt(2)*step*a)-np.linalg.inv(k-np.sqrt(2)*step*a))/(2*step)
        row['covariance_error'] = float(np.linalg.norm(covariance-covariance_target)/np.linalg.norm(covariance_target))
        rows.append(row)
    gates = dict(representation_split=bool(split_error<1e-12),
        fixed_reference=abs(fixed_target)>1e-6 and rows[1]['fixed']['relative_error']<1e-4,
        moving_reference=rows[1]['moving']['relative_error']<1e-4,
        covariance=rows[1]['covariance_error']<1e-6)
    gates = {key:bool(value) for key,value in gates.items()}
    paths = ['scripts/holographic_bulk_heat_reference.py','scripts/holographic_bulk_heat_wall.py',
             'scripts/holographic_report_replay.py','scripts/entropy_remainder_bounds.py',
             'docs/holographic_bulk_heat_reference_protocol_20261012.md',
             'data/derived/holographic-bulk-heat-wall-v1/report.json']
    return dict(scalar_volume=float(scalar_volume),scalar_heat=float(scalar_heat),
        half_density_volume=float(half_volume),half_density_heat=float(half_heat),
        scalar_heat_omission=float(abs(scalar_heat/(scalar_volume+scalar_heat))),
        split_error=float(split_error),fixed_target=fixed_target,moving_target=0.,
        reference=reference,rows=rows,gates=gates,all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},postproduction=True,
        scope='Finite Gaussian reference distinction; not selection of the physical gravitational reference or vanishing canonical stress.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full heat-reference replay matches')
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
