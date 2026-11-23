"""Finite-cap canonical trace: direct derivatives versus pair moments."""
import argparse
import json

import numpy as np
from numpy.polynomial.hermite import hermgauss

from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import source_grid
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT / 'data/derived/holographic-bulk-cap-trace-v1/report.json'


def traces(point, ell, source=32, order=32):
    t, z, x = point
    bx, eta, sw = source_grid(source, 2*source)
    by = -np.abs(eta)
    nodes, weights = hermgauss(order)
    nx, ny = np.meshgrid(nodes, nodes, indexing='ij')
    hw = np.outer(weights, weights).ravel()/np.pi
    dx, dy = np.sqrt(2)*ell*nx.ravel(), np.sqrt(2)*ell*ny.ravel()
    direct, paired = [], []
    for start in range(0, len(bx), 128):
        ux = bx[start:start+128, None]+dx
        sy = by[start:start+128, None]+dy
        chi = cap_filter(sy)
        uy = np.where(chi > 0, sy, -GAP)
        D = z*z+(x-ux)**2+(1j*t-uy)**2
        K = chi*(z/D)**1.5/np.sqrt(2*np.pi)
        L = K@hw
        Lt = (-3j*(1j*t-uy)*K/D)@hw
        Lz = ((1.5/z-3*z/D)*K)@hw
        Lx = (-3*(x-ux)*K/D)@hw
        direct.extend(-.5*z*z*(-Lt*Lt+Lz*Lz+Lx*Lx)+1.125*L*L)
        V = K/D
        M0, Mx, My = V@hw, (ux*V)@hw, (uy*V)@hw
        M2 = ((ux*ux+uy*uy)*V)@hw
        paired.extend(4.5*z*z*(M0*M2-Mx*Mx-My*My))
    return [-2*np.sqrt(2)*float(np.dot(sw, np.real(v))) for v in (direct, paired)]


def make_report():
    rows = []
    for point in ((0., .2, .1), (.15, .2, .1)):
        samples = []
        for ell in (.04, .02, .01):
            a, b = traces(point, ell)
            coarse = traces(point, ell, source=24)[0]
            heat = traces(point, ell, order=24)[0]
            samples.append(dict(ell=ell, direct=a, paired=b,
                                identity_error=abs(a-b),
                                source_error=abs(a-coarse), heat_error=abs(a-heat)))
        rows.append(dict(point=list(point), zero=traces(point, 0., order=1), samples=samples))
    gates = dict(
        identity=max(s['identity_error'] for r in rows for s in r['samples']) < 1e-11,
        zero=max(abs(v) for r in rows for v in r['zero']) < 1e-11,
        refinement=all(max(max(s['source_error'], s['heat_error']) for s in r['samples'])
                       < 1e-4*max(abs(s['direct']) for s in r['samples']) for r in rows),
        resolved_trace=all(abs(r['samples'][0]['direct']) > 1e-9 and
                           abs(r['samples'][-1]['direct']) < abs(r['samples'][0]['direct']) for r in rows))
    paths = ['scripts/holographic_bulk_cap_trace.py',
             'docs/holographic_bulk_cap_trace_protocol_20261013.md',
             'scripts/holographic_bulk_heat_preparation.py', 'scripts/holographic_bulk_metric.py']
    return dict(rows=rows, gates={k: bool(v) for k, v in gates.items()}, all_gates_pass=bool(all(gates.values())),
                provenance={p: sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full cap trace replay matches')
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
