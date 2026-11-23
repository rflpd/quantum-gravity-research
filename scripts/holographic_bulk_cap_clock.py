"""Actual cap kernel response to the source-free gap clock variation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import i0e,i1e

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP
from holographic_bulk_cap_moment_stable import cap_leg_stable
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-clock-v1/report.json'


def integrate(config):
    radial,source,transition,cutoff = config
    ell,step = .16,1e-5
    _,eta,sw = source_grid(source,2*source)
    nodes,weights = leggauss(radial)
    edges = [0.,1.,2.,4.,8.,16.,32.,64.,128.,float(cutoff)]
    r = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a,b in zip(edges[:-1],edges[1:])])
    wr = np.concatenate([(b-a)*weights/2 for a,b in zip(edges[:-1],edges[1:])])
    source_moment = np.array([sw@(cap_leg_stable(-np.abs(eta),ell,E,transition)**2) for E in r])
    arg = ell*ell*r*r/2
    spectral = (i0e(arg)+i1e(arg))*source_moment
    trQ = float(wr@(r**3*spectral))
    def trCQ(c):
        return float(wr@(.5*r*r*spectral*np.exp(-2*c*r)))
    derivative = (trCQ(step)-trCQ(-step))/(2*step)
    M = float(sum(sw))
    d,U = GAP,float(cutoff)
    tail = M*np.exp(-d*U)*(U**3/d+3*U**2/d**2+6*U/d**3+6/d**4)
    return dict(config=list(config),TrQ=trQ,TrCQ=trCQ(0.),derivative=derivative,
                derivative_relative_error=abs(derivative+trQ)/trQ,
                tail_bound=float(tail),mass=M,trace_bound=6*M/d**4)


def make_report():
    configs = [(12,48,64,192),(16,64,96,192),(20,96,96,192),(16,64,128,192)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,configs))
    fine = np.array([runs[1]['TrQ'],runs[1]['TrCQ']])
    changes = [float(np.linalg.norm(np.array([r['TrQ'],r['TrCQ']])-fine)/np.linalg.norm(fine)) for r in runs]
    gates = dict(refinements=max(changes)<1e-6,
                 derivative=max(r['derivative_relative_error'] for r in runs)<1e-7,
                 tail=max(r['tail_bound']/r['TrQ'] for r in runs)<1e-8,
                 positive_bounded=all(0<r['TrQ']<=r['trace_bound'] for r in runs))
    paths = ['scripts/holographic_bulk_cap_clock.py','tests/test_holographic_bulk_cap_clock.py',
             'docs/holographic_bulk_cap_clock_protocol_20261014.md',
             'scripts/holographic_bulk_cap_moment_stable.py','scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py']
    return dict(runs=runs,relative_changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap clock replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
