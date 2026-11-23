"""Continuous planar-source convolution for the partial collar log."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

ANCHOR = ROOT/'data/derived/holographic-bulk-cap-log-v1/report.json'
OUT = ROOT/'data/derived/holographic-bulk-cap-log-continuous-v1/report.json'


def planar_density(x,y):
    w = np.asarray(x)+1j*np.asarray(y)
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        zc = (1j+w)/(1j-w)
        radius = np.abs(zc)
        st = -np.log(radius)-.5
        valid = (st>0)&(st<2)&np.isfinite(st)
        safe = np.where(valid,st,1.)
        omega = 2*radius/np.abs(1+zc)**2
        result = omega*np.exp(-safe-1/safe-1/(2-safe))/(2*np.pi)
    return np.where(valid,result,0.)


def integrate(config):
    source,order = config
    ell = .16
    x,y,weights = source_grid(source,2*source)
    nodes,gw = hermgauss(order)
    sx,sy = np.meshgrid(np.sqrt(2)*ell*nodes,np.sqrt(2)*ell*nodes,indexing='ij')
    measure = np.outer(gw,gw).ravel()/np.pi
    sx,sy = sx.ravel(),sy.ravel()
    total = 0.
    for start in range(0,len(x),32):
        average = planar_density(x[start:start+32,None]+sx,y[start:start+32,None]+sy)@measure
        total += float(weights[start:start+32]@average)
    return dict(config=list(config),unfiltered_per_G=np.pi*total/(2*ell**4))


def make_report():
    anchor = json.loads(ANCHOR.read_text())
    for path,digest in anchor['provenance'].items():
        if sha(ROOT/path)!=digest:
            raise ValueError('Anchor input changed: '+path)
    correction = [r['unfiltered_same_cap_per_G']-r['coefficient_per_G'] for r in anchor['runs']]
    chosen = correction[2]
    uncertainty = sum(abs(v-chosen) for i,v in enumerate(correction) if i!=2)
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,[(48,32),(64,48),(80,64),(64,64)]))
    values = [r['unfiltered_per_G']-chosen for r in runs]
    changes = [abs(v/values[1]-1) for v in values]
    gates = dict(refinements=max(changes)<1e-3,cap_correction=uncertainty/values[1]<1e-6,
                 positive=min(values)>0)
    paths = ['scripts/holographic_bulk_cap_log_continuous.py',
             'tests/test_holographic_bulk_cap_log_continuous.py',
             'docs/holographic_bulk_cap_log_continuous_protocol_20261014.md',
             str(ANCHOR.relative_to(ROOT)),'scripts/holographic_bulk_metric.py']
    return dict(runs=runs,corrected_coefficients_per_G=values,relative_changes=changes,
                cap_correction=chosen,cap_correction_empirical_error=uncertainty,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full continuous collar log replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
