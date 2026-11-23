"""Complete finite-part contraction for a declared flat lapse pullback family."""
import argparse
import json
import numpy as np
from scipy.special import erf
from scipy.fft import fft, ifft

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_nonuniform_source_contraction as explicit
from holographic_bulk_heat_preparation import GAP, cap_filter

OUT = ROOT/'data/derived/holographic-bulk-lapse-pullback-contraction-v1/report.json'


def primitive(y):
    return .5*np.sqrt(np.pi/2)*erf(y/(np.sqrt(2)*.5))


def cap_derivative(y):
    t = (-y-GAP/2)/(GAP/2)
    inside = (t>0)&(t<1)
    safe = np.where(inside, t, .5)
    chi = cap_filter(y)
    return np.where(inside, -2/GAP*chi*(1-chi)*(1/safe**2+1/(1-safe)**2), 0.)


def calculate(config):
    source, size, length, time_order, k_order = config
    dy, y, q, sw, phases, F = explicit.setup(source, size, length)
    _, centers, _ = explicit.source_grid(source, 2*source)
    centers = -np.abs(centers)
    chi = cap_filter(y)
    gaussian = ifft(phases*np.exp(-.16**2*q*q/2), axis=1).real/dy
    f = chi*gaussian
    df = ifft(1j*q*fft(f, axis=1), axis=1).real
    dbf = chi*ifft(-1j*q*phases*np.exp(-.16**2*q*q/2), axis=1).real/dy
    tangent = chi*explicit.heat_tangent(q, phases, F, dy, time_order)
    k, wk = explicit.grid((0., 1., 48.), (max(12, k_order//4), k_order))
    multiplier = (wk*np.exp(-.16**2*k*k))@explicit.finite_part(np.hypot(k[:, None], q), .04)/np.pi
    Cf = ifft(multiplier*fft(f, axis=1), axis=1).real
    weighted = sw[:, None]*dy
    preparation = float(2*np.sum(weighted*(2*tangent+F*f)*Cf))
    covariance = float(-4*np.sum(weighted*(primitive(y)*df+F*f)*Cf))
    source_transport = float(2*np.sum(weighted*(
        np.exp(-centers[:, None]**2/(2*.5**2))*f+
        2*primitive(centers)[:, None]*dbf-
        2*primitive(y)*cap_derivative(y)*gaussian)*Cf))
    total = preparation+covariance
    return dict(config=list(config), preparation=preparation, covariance=covariance,
                total=total, source_transport=source_transport,
                balance_relative=abs(total/source_transport-1),
                W1_response=-total/np.sqrt(2))


def make_report():
    runs = [calculate(c) for c in ((16, 513, 10., 16, 64),
                                   (24, 769, 10., 24, 96),
                                   (24, 1077, 14., 24, 96))]
    gates = dict(balance=max(r['balance_relative'] for r in runs)<1e-3,
                 refinement=max(abs(r['total']/runs[-1]['total']-1) for r in runs)<1e-3)
    paths = ['scripts/holographic_bulk_lapse_pullback_contraction.py',
             'scripts/holographic_bulk_nonuniform_source_contraction.py',
             'scripts/holographic_bulk_radial_source_contraction.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_lapse_pullback_contraction.py',
             'docs/holographic_bulk_lapse_pullback_contraction_protocol_20261014.md']
    return dict(runs=runs, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Flat pulled-back product-AdS family only; no generic metric covariance or gravity inverse.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Pullback contraction gates failed; report retained')
