"""Actual-source coefficient of the partial radial collar logarithm."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ndtr

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-log-v1/report.json'


def integrate(config):
    source,order = config
    ell = .16
    x,eta,weights = source_grid(source,2*source)
    y = -np.abs(eta)
    nodes,gw = leggauss(order)
    gy = -GAP+(nodes+1)*GAP/4
    gw = gw*GAP/4*cap_filter(gy)**4
    filtered,unfiltered = 0.,0.
    for start in range(0,len(x),16):
        xx,yy,ww = x[start:start+16,None],y[start:start+16,None],weights[start:start+16,None]
        mean = (yy+y)/2
        base = ww*weights*np.exp(-((xx-x)**2+(yy-y)**2)/(2*ell*ell))
        H = ndtr(2*(-GAP-mean)/ell)
        for point,weight in zip(gy,gw):
            H += weight*2/(np.sqrt(2*np.pi)*ell)*np.exp(-2*(point-mean)**2/ell**2)
        filtered += float(np.sum(base*H))
        unfiltered += float(np.sum(base))
    return dict(config=list(config),coefficient_per_G=filtered/(4*ell**6),
                unfiltered_same_cap_per_G=unfiltered/(4*ell**6),
                integral_A_squared=filtered/(16*np.pi**3*ell**6))


def make_report():
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,[(16,64),(24,64),(32,64),(24,96)]))
    values = [r['coefficient_per_G'] for r in runs]
    changes = dict(source_coarse=abs(values[0]/values[1]-1),source_fine=abs(values[2]/values[1]-1),
                   transition=abs(values[3]/values[1]-1))
    gates = dict(source_refinement=max(changes['source_coarse'],changes['source_fine'])<1e-3,
                 transition=changes['transition']<1e-8,
                 positive_bounded=all(0<r['coefficient_per_G']<=r['unfiltered_same_cap_per_G'] for r in runs))
    paths = ['scripts/holographic_bulk_cap_log.py','tests/test_holographic_bulk_cap_log.py',
             'docs/holographic_bulk_cap_log_protocol_20261014.md',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
             'data/derived/holographic-bulk-cap-collar-v1/report.json']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                scope='Partial reduced radial action log, not full effective action or entropy.',
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full collar logarithm replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
