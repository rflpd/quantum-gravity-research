"""Actual-source asymptotic of the cap conformal constraint subtraction."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-boundary-v1/report.json'


def source_density(x, y):
    w = np.asarray(x)-1j*np.abs(y)
    c = (w+1j)/(1j-w)
    radius = np.abs(c)
    s = -np.log(np.maximum(radius, np.finfo(float).tiny))-.5
    inside = (s > 0) & (s < 2)
    safe = np.where(inside, s, 1.)
    omega = 2*radius/np.abs(1+c)**2
    j = np.exp(-safe-1/safe-1/(2-safe))
    return np.where(inside, omega*j/(2*np.pi), 0.)


def scaled_zero(point, z, order=128):
    nodes, weights = leggauss(order)
    v, wv = (nodes+1)/2, weights/2
    theta, wt = np.pi*(nodes+1), np.pi*weights
    r = z*np.sqrt(v/(1-v))
    x = point[0]+r[:, None]*np.cos(theta)
    y = point[1]+r[:, None]*np.sin(theta)
    return float(-np.sqrt(2)/(4*np.pi)*np.dot(wv*(1-v), source_density(x,y)@wt))


def make_report():
    mass = float(2*sum(source_grid(64,128)[2]))
    fine_mass = float(2*sum(source_grid(96,192)[2]))
    rows = []
    for point in ((0., -.5), (.1, -.5)):
        target = float(-np.sqrt(2)*source_density(*point)/4)
        samples = []
        for z in (.01, .005, .0025):
            value = scaled_zero(point,z)
            fine = scaled_zero(point,z,192)
            samples.append(dict(z=z, scaled_S0=value,
                                relative_error=abs(value-target)/abs(target),
                                refinement=abs(value-fine)/abs(target),
                                scaled_Sell_bound_estimate=np.sqrt(2)*z*z*mass/(2*np.pi*.12**4)))
        rows.append(dict(point=list(point), target=target, samples=samples))
    gates = dict(refinement=max(s['refinement'] for r in rows for s in r['samples'])<1e-4,
                 boundary_limit=all(r['samples'][-1]['relative_error']<.01 and
                                    r['samples'][-1]['relative_error']<r['samples'][0]['relative_error'] for r in rows),
                 mass_refinement=abs(mass-fine_mass)/fine_mass<1e-6)
    paths = ['scripts/holographic_bulk_cap_boundary.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_cap_boundary_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_boundary.py']
    return dict(rows=rows,mass=mass,mass_refinement=abs(mass-fine_mass)/fine_mass,
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap boundary replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
