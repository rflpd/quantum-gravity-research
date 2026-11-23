"""Direct minimal-stress volume test against the actual scalar join action."""
import argparse
import json
import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_cap_join_ward as ward
import holographic_bulk_cap_profile_stress as profile

OUT = ROOT/'data/derived/holographic-bulk-cap-volume-ward-v1/report.json'


def time_profile(y):
    t = np.clip((y+.3)/.2, 0., 1.)
    return 6*t**5-15*t**4+10*t**3, (30*t**4-60*t**3+30*t**2)/.2


def effective_leg(points, sx, sy, rho):
    z, x, y = points.T[:, :, None]
    value = np.zeros(len(points))
    gradient = np.zeros((len(points), 3))
    for sign in (1., -1.):
        dy, dx = y-sign*sy, x-sx
        radius = z*z+dx*dx+dy*dy
        leg = z**1.5/np.sqrt(2*np.pi)/radius**1.5
        value += sign*(leg@rho)
        gradient[:, 0] += sign*((leg*(1.5/z-3*z/radius))@rho)
        gradient[:, 1] += sign*((-3*leg*dx/radius)@rho)
        gradient[:, 2] += sign*((-3*leg*dy/radius)@rho)
    return value, gradient


def evaluate(order, density):
    sx, sy, rho = density
    z, wz = ward.grid(.2, .8, order)
    x, wx = ward.grid(-.6, .6, order)
    y0, wy0 = ward.grid(-.3, -.1, order)
    y1, wy1 = ward.grid(-.1, 0., order)
    y, wy = np.concatenate([y0, y1]), np.concatenate([wy0, wy1])
    Z, X, Y = np.meshgrid(z, x, y, indexing='ij')
    points = np.stack([Z.ravel(), X.ravel(), Y.ravel()], axis=1)
    weights = (wz[:, None, None]*wx[None, :, None]*wy[None, None, :]).ravel()
    terms, no_mass_terms = np.zeros(3), np.zeros(3)
    for start in range(0, len(points), 32):
        stop = min(start+32, len(points))
        p = points[start:stop]
        W, dW = effective_leg(p, sx, sy, rho)
        fields = [profile.profile(q) for q in p]
        u = np.array([f[0] for f in fields])
        du = np.array([f[1] for f in fields])
        zz, xx, yy = p.T
        cross = (dW*du[:, 1, None]+du*dW[:, 1, None])/2
        kinetic = cross.copy()
        kinetic[:, 1] -= np.sum(dW*du, axis=1)/2
        cross[:, 1] -= (np.sum(dW*du, axis=1)-.75*W*u/zz**2)/2
        a, b = (zz-.5)/.3, xx/.6
        v, vx = ward.vector(zz, xx)
        vz = -8*xx*a/.3*(1-a*a)**3*(1-b*b)**4
        h, hp = time_profile(yy)
        derivative = np.stack([h*vz, h*vx, hp*v], axis=1)
        factor = 2*np.sqrt(2)*weights[start:stop, None]/zz[:, None]
        terms += np.sum(factor*cross*derivative, axis=0)
        no_mass_terms += np.sum(factor*kinetic*derivative, axis=0)
    return dict(order=order, terms=terms.tolist(), value=float(sum(terms)),
                no_mass_value=float(sum(no_mass_terms)))


def make_report():
    density = ward.source_density(48, 72, 128)
    runs = [evaluate(n, density) for n in (12, 18, 24)]
    previous = json.loads(ward.OUT.read_text())
    target = -previous['runs'][-1]['scalar']
    for r in runs:
        r['relative_error'] = abs(r['value']/target-1)
        r['omitted_mass_relative_error'] = abs(r['no_mass_value']/target-1)
    gates = dict(finest_balance=runs[-1]['relative_error']<1e-5,
                 refinement=abs(runs[-1]['value']/runs[-2]['value']-1)<1e-5,
                 omitted_mass_detected=runs[-1]['omitted_mass_relative_error']>.001)
    paths = ['scripts/holographic_bulk_cap_volume_ward.py',
             'scripts/holographic_bulk_cap_join_ward.py',
             'scripts/holographic_bulk_cap_profile_stress.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_cap_volume_ward.py',
             'docs/holographic_bulk_cap_volume_ward_protocol_20261014.md',
             'data/derived/holographic-bulk-cap-join-ward-v1/report.json']
    return dict(runs=runs, target=target, gates=gates,
                all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Mean-cross minimal scalar stress volume pairing, not gravitational inverse or entropy.')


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
        raise SystemExit('Volume Ward gates failed; report retained')
