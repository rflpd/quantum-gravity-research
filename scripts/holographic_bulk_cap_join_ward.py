"""Actual-source scalar join Ward pairing under a compact spatial pullback."""
import argparse
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_cap_profile_stress as profile

OUT = ROOT/'data/derived/holographic-bulk-cap-join-ward-v1/report.json'


def grid(lo, hi, order):
    nodes, weights = leggauss(order)
    return lo+(nodes+1)*(hi-lo)/2, weights*(hi-lo)/2


def vector(z, x):
    a, b = (z-.5)/.3, x/.6
    bz, bx = (1-a*a)**4, (1-b*b)**4
    return x*bz*bx, bz*(bx-8*b*b*(1-b*b)**3)


def adjoint(z, x, sx, sy):
    radius2 = z*z+(x-sx)**2+sy*sy
    return -6*z*sy/np.sqrt(2*np.pi)/radius2**2.5


def source_density(ns, heat_order, boundary_order):
    bx, eta, sw = profile.source_grid(ns, 2*ns)
    by = -np.abs(eta)
    means = np.empty(len(bx))
    for start in range(0, len(bx), 32):
        stop = min(start+32, len(bx))
        means[start:stop] = profile.smeared((.4, .2, 0.), bx[start:stop],
                                           by[start:stop], .16, heat_order)[2]
    sx, wx = grid(-4., 4., boundary_order)
    sy0, wy0 = grid(-6., -profile.GAP, boundary_order)
    sy1, wy1 = grid(-profile.GAP, -profile.GAP/2, 32)
    sy, wy = np.concatenate([sy0, sy1]), np.concatenate([wy0, wy1])
    X, Y = np.meshgrid(sx, sy, indexing='ij')
    weight = np.outer(wx, wy).ravel()
    X, Y = X.ravel(), Y.ravel()
    rho = np.empty(len(X))
    for start in range(0, len(X), 128):
        stop = min(start+128, len(X))
        distance = (X[start:stop, None]-bx)**2+(Y[start:stop, None]-by)**2
        rho[start:stop] = np.exp(-distance/(2*.16**2))@(sw*means)/(2*np.pi*.16**2)
    return X, Y, weight*profile.cap_filter(Y)*rho


def evaluate(config):
    ns, heat, boundary, join = config
    sx, sy, rho = source_density(ns, heat, boundary)
    z, wz = grid(.2, .8, join)
    x, wx = grid(-.6, .6, join)
    Z, X = np.meshgrid(z, x, indexing='ij')
    weights = np.outer(wz, wx).ravel()
    Z, X = Z.ravel(), X.ravel()
    psi, psix = [], []
    for zz, xx in zip(Z, X):
        field, derivative = profile.profile((zz, xx, 0.))
        psi.append(field/np.sqrt(zz))
        psix.append(derivative[1]/np.sqrt(zz))
    psi, psix = np.array(psi), np.array(psix)
    v, dv = vector(Z, X)
    scalar, metric, omitted = 0., 0., 0.
    step = 1e-4
    for start in range(0, len(sx), 128):
        stop = min(start+128, len(sx))
        xx, yy = sx[start:stop, None], sy[start:stop, None]
        B = adjoint(Z, X, xx, yy)
        plus = adjoint(Z, X+step*v, xx, yy)
        minus = adjoint(Z, X-step*v, xx, yy)
        derivative = ((1+step*dv)*plus-(1-step*dv)*minus)/(2*step)
        scalar += np.dot(rho[start:stop], B@(weights*v*psix))
        metric += np.dot(rho[start:stop], derivative@(weights*psi))
        omitted += np.dot(rho[start:stop], ((plus-minus)/(2*step))@(weights*psi))
    scalar, metric, omitted = np.sqrt(2)*np.array([scalar, metric, omitted])
    return dict(config=list(config), scalar=float(scalar), metric=float(metric),
                balance_relative=float(abs(scalar+metric)/abs(scalar)),
                omitted_jacobian_relative=float(abs(scalar+omitted)/abs(scalar)))


def make_report():
    configs = [(32, 48, 96, 24), (48, 48, 96, 24),
               (48, 72, 128, 24), (48, 72, 128, 32)]
    runs = [evaluate(c) for c in configs]
    changes = [abs(r['scalar']/runs[-1]['scalar']-1) for r in runs]
    gates = dict(refinement=max(changes)<1e-5,
                 ward=max(r['balance_relative'] for r in runs)<1e-6,
                 jacobian_negative=min(r['omitted_jacobian_relative'] for r in runs)>.01,
                 nonzero=min(abs(r['scalar']) for r in runs)>1e-9)
    paths = ['scripts/holographic_bulk_cap_join_ward.py',
             'scripts/holographic_bulk_cap_profile_stress.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py',
             'tests/test_holographic_bulk_cap_join_ward.py',
             'docs/holographic_bulk_cap_join_ward_protocol_20261014.md']
    return dict(runs=runs, relative_changes=changes, gates=gates,
                all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Compact scalar boundary Ward pairing; not constructed gravitational momentum.')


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
        raise SystemExit('Ward gates failed; report retained')
