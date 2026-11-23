"""Actual regulated ket stress at a nonzero smooth scalar join profile."""
import argparse
import json
import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_heat_preparation import GAP, cap_filter
from holographic_bulk_metric import source_grid
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-profile-stress-v1/report.json'


def profile(point, a=.7, t=.8):
    z, x, y = point
    value, gradient = 0., np.zeros(3)
    for sign in (1., -1.):
        displacement = np.array([z-sign*a, x, y-t])
        radius2 = displacement@displacement
        value += sign/radius2**.5/(4*np.pi)
        gradient -= sign*displacement/radius2**1.5/(4*np.pi)
    physical_gradient = np.sqrt(z)*gradient
    physical_gradient[0] += value/(2*np.sqrt(z))
    return np.sqrt(z)*value, physical_gradient


def boundary_mean(sx, sy, a=.7, t=.8):
    return a/np.sqrt(2*np.pi)/(a*a+sx*sx+(sy-t)**2)**1.5


def conditional_leg(point, sx, sy):
    z, x, y = point
    value = np.zeros(np.broadcast_shapes(sx.shape, sy.shape))
    gradient = np.zeros(value.shape+(3,))
    for sign in (1., -1.):
        dy = y-sign*sy
        dx = x-sx
        radius2 = z*z+dx*dx+dy*dy
        leg = z**1.5/np.sqrt(2*np.pi)/radius2**1.5
        value += sign*leg
        gradient[..., 0] += sign*leg*(1.5/z-3*z/radius2)
        gradient[..., 1] += sign*leg*(-3*dx/radius2)
        gradient[..., 2] += sign*leg*(-3*dy/radius2)
    return value, gradient


def smeared(point, bx, by, ell, order):
    hn, hw = hermgauss(order)
    ln, lw = leggauss(order)
    sx = bx[:, None, None]+np.sqrt(2)*ell*hn[None, None, :]
    # Plateau Gaussian standardized to a bounded ten-sigma interval.
    upper = np.minimum(10., (-GAP-by)/ell)
    v = -10+(ln[None, :]+1)*(upper[:, None]+10)/2
    sy0 = by[:, None]+ell*v
    wy0 = lw[None, :]*(upper[:, None]+10)/2*np.exp(-v*v/2)/np.sqrt(2*np.pi)
    sy1 = np.broadcast_to(-GAP+(ln[None, :]+1)*GAP/4, sy0.shape)
    wy1 = lw[None, :]*GAP/4*cap_filter(sy1)*np.exp(-((sy1-by[:, None])/ell)**2/2)/(np.sqrt(2*np.pi)*ell)
    sy = np.concatenate([sy0, sy1], axis=1)[..., None]
    weights = np.concatenate([wy0, wy1], axis=1)[..., None]*hw[None, None, :]/np.sqrt(np.pi)
    value, gradient = conditional_leg(point, sx, sy)
    mean = boundary_mean(sx, sy)
    return (np.sum(weights*value, axis=(1, 2)),
            np.sum(weights[..., None]*gradient, axis=(1, 2)),
            np.sum(weights*mean, axis=(1, 2)))


def polarized(f, df, g, dg, z):
    product = (df[..., :, None]*dg[..., None, :]+dg[..., :, None]*df[..., None, :])/2
    scalar = (z*z*np.sum(df*dg, axis=-1)-.75*f*g)/2/z**2
    return product-scalar[..., None, None]*np.eye(3)


def evaluate(point, source, order):
    bx, eta, sw = source_grid(source, 2*source)
    by = -np.abs(eta)
    u, du = profile(point)
    fluctuation, cross = np.zeros((3, 3)), np.zeros((3, 3))
    join_residual = 0.
    for start in range(0, len(bx), 32):
        stop = min(start+32, len(bx))
        L, dL, mean = smeared(point, bx[start:stop], by[start:stop], .16, order)
        weights = sw[start:stop, None, None]
        fluctuation += np.sum(weights*polarized(L, dL, L, dL, point[0]), axis=0)
        cross += np.sum(weights*2*mean[:, None, None]*polarized(L, dL, u, du, point[0]), axis=0)
        if point[2] == 0:
            join_residual = max(join_residual, float(np.max(np.abs(L))),
                                float(np.max(np.abs(dL[:, :2]))))
    return dict(point=list(point), source=source, order=order,
                fluctuation=(-np.sqrt(2)*fluctuation).tolist(),
                mean_cross=(-np.sqrt(2)*cross).tolist(),
                total=(-np.sqrt(2)*(fluctuation+cross)).tolist(),
                join_dirichlet_residual=join_residual)


def make_report():
    rows = []
    for point in ((.4, .2, -.3), (.4, .2, 0.)):
        runs = [evaluate(point, ns, order) for ns, order in ((32, 48), (48, 48), (48, 72))]
        fine = np.array(runs[-1]['total'])
        scale = np.linalg.norm(fine)
        changes = [float(np.linalg.norm(np.array(r['total'])-fine)/scale) for r in runs]
        cross = np.array(runs[-1]['mean_cross'])
        rows.append(dict(runs=runs, relative_changes=changes,
                         omitted_mean_relative_error=float(np.linalg.norm(cross)/scale)))
    join = rows[1]['runs'][-1]
    gates = dict(refinements=max(max(r['relative_changes']) for r in rows)<1e-4,
                 nonzero_mean=min(r['omitted_mean_relative_error'] for r in rows)>.01,
                 dirichlet=join['join_dirichlet_residual']<1e-13,
                 nonzero_join_flux=abs(join['mean_cross'][2][1])>1e-6)
    paths = ['scripts/holographic_bulk_cap_profile_stress.py',
             'tests/test_holographic_bulk_cap_profile_stress.py',
             'docs/holographic_bulk_cap_profile_stress_protocol_20261014.md',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Local conditional ket stress at fixed heat regulator, not sewn gravity or entropy.')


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
        raise SystemExit('Conditional profile gates failed; report retained')
