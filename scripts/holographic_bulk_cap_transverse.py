"""Signed full transverse integral accompanying an analytic absolute bound."""
import argparse
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_cap_horizon import Horizon, BALL
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-transverse-v1/report.json'


def integrate(ell, order=24, source=24, heat=24):
    theta = np.pi*np.arange(1,order+1)/(order+1)
    u = np.cos(theta)
    weights = np.pi*np.sin(theta)**2/(order+1)
    values = []
    for v in u:
        y = np.arctanh(v)
        z0 = BALL*np.sqrt(1-v*v)
        values.append(2*Horizon(y,ell,source=source,order=heat).jet(0.)[1]/z0**3)
    return float(BALL**3*np.dot(weights,values))


def make_report():
    rows = []
    for ell in (.04,.02,.01):
        fine = integrate(ell)
        coarse = integrate(ell,order=16)
        rows.append(dict(ell=ell,integral=fine,quadrature_refinement=abs(fine-coarse)/abs(fine)))
    target = rows[1]['integral']
    source = abs(integrate(.02,source=32)-target)/abs(target)
    heat = abs(integrate(.02,heat=32)-target)/abs(target)
    samples = [dict(Y=y,scaled_endpoint=2*Horizon(y,.02).jet(0.)[1]/(.02**2*(BALL/np.cosh(y))**3)) for y in (0.,2.,4.,8.)]
    gates = dict(quadrature=max(r['quadrature_refinement'] for r in rows)<1e-4,
                 source_refinement=source<1e-4,heat_refinement=heat<1e-4,
                 cutoff_limit=abs(rows[-1]['integral'])<abs(rows[0]['integral']))
    paths = ['scripts/holographic_bulk_cap_transverse.py','scripts/holographic_bulk_cap_horizon.py',
             'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py',
             'docs/holographic_bulk_cap_transverse_protocol_20261013.md',
             'tests/test_holographic_bulk_cap_transverse.py']
    return dict(rows=rows,samples=samples,source_refinement=source,heat_refinement=heat,
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full transverse scalar replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
