"""Explicit cap constraint representative and independent differential check."""
import argparse
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_cap_trace import traces
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-constraint-v1/report.json'


def psi(point, ell, source=24, order=24):
    if ell == 0:
        return 0.
    t, z, x = point
    bx, eta, sw = source_grid(source, 2*source)
    by = -np.abs(eta)
    nodes, weights = hermgauss(order)
    nx, ny = np.meshgrid(nodes, nodes, indexing='ij')
    hw = np.outer(weights, weights).ravel()/np.pi
    dx, dy = np.sqrt(2)*ell*nx.ravel(), np.sqrt(2)*ell*ny.ravel()
    delta = []
    for start in range(0, len(bx), 128):
        ux = bx[start:start+128, None]+dx
        sy = by[start:start+128, None]+dy
        chi = cap_filter(sy)
        uy = np.where(chi > 0, sy, -GAP)
        D = z*z+(x-ux)**2+(1j*t-uy)**2
        L = (chi*(z/D)**1.5/np.sqrt(2*np.pi))@hw
        D0 = z*z+(x-bx[start:start+128])**2+(1j*t-by[start:start+128])**2
        K0 = (z/D0)**1.5/np.sqrt(2*np.pi)
        delta.extend(np.real((L-K0)*(L+K0)))
    return 2*np.pi*np.sqrt(2)*float(np.dot(sw, delta))


def wave(point, ell, step):
    p = np.array(point)
    center = psi(p, ell)
    second = []
    dz = 0.
    for axis in range(3):
        shift = np.zeros(3)
        shift[axis] = step
        plus, minus = psi(p+shift, ell), psi(p-shift, ell)
        second.append((plus-2*center+minus)/step**2)
        if axis == 1:
            dz = (plus-minus)/(2*step)
    z = p[1]
    return float(z*z*(-second[0]+second[1]+second[2])-z*dz-3*center)


def make_report():
    rows = []
    for point in ((0., .2, .1), (.15, .2, .1)):
        values = [psi(point, ell) for ell in (.04, .02, .01)]
        target = 4*np.pi*traces(point, .02, source=24, order=24)[0]
        residuals = [abs(wave(point, .02, h)-target)/abs(target) for h in (.0004, .0002)]
        rows.append(dict(point=list(point), values=values, target=target,
                         residuals=residuals, zero=psi(point, 0.),
                         source_refinement=abs(psi(point, .02, source=32)-values[1])/abs(values[1]),
                         heat_refinement=abs(psi(point, .02, order=32)-values[1])/abs(values[1])))
    gates = dict(constraint=all(r['residuals'][1] < .001 and r['residuals'][1] < r['residuals'][0] for r in rows),
                 refinement=all(max(r['source_refinement'], r['heat_refinement']) < 1e-4 for r in rows),
                 local_limit=all(abs(r['values'][-1]) < abs(r['values'][0]) for r in rows),
                 zero=all(r['zero'] == 0. for r in rows))
    paths = ['scripts/holographic_bulk_cap_constraint.py', 'scripts/holographic_bulk_cap_trace.py',
             'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_cap_constraint_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_constraint.py']
    return dict(rows=rows, gates={k: bool(v) for k, v in gates.items()},
                all_gates_pass=bool(all(gates.values())), provenance={p: sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full scalar constraint replay matches')
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
