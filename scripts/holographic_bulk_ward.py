#!/usr/bin/env python3
"""Complete continued TT kernel contracted with the actual scalar source leg."""

import argparse
import json

import mpmath as mp
import numpy as np
from scipy.special import hyp2f1

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report
import holographic_bulk_causal as causal
import holographic_bulk_inverse as inverse

OUT = ROOT/'data/derived/holographic-bulk-ward-v1/report.json'
EXTERNAL = (0., 2.4, -.35)
SOURCE = (.8, .2)
BOUNDS = ((0., .8), (1.2, 1.9), (-.6, .5))
REGULATORS = ((.4, .3), (.2, .15))
POINTS = ((.2, 1.35, -.3), (.55, 1.65, .25))
ORDERS = (12, 20, 32)
RECEIPTS = {
    'data/raw/holographic-bulk-ward-v1/1201.0463v4.pdf':
        '8389c8b07a1a72d36349e34708d33f6361e2fca61c1d51f0229f85724227ad89',
    'data/derived/holographic-bulk-ward-v1/1201.0463v4.txt':
        '2a2592b517844715529dc0beca12f8c15a283271e384e9b8b8d53577690704f0',
    'data/raw/holographic-bulk-ward-v1/gr-qc-9403028v1.pdf':
        'eecd25f574d73e7db0e89961db003feccf8de4e413d715a0670f426d4b5b7e7c',
    'data/derived/holographic-bulk-ward-v1/gr-qc-9403028v1.txt':
        'f0d8579ac7d2d8bc5f3926777706ba706aab28d44b1a1b4a6331264d4b8f5b68',
}


def source_receipts():
    for path, expected in RECEIPTS.items():
        if sha(ROOT/path) != expected:
            raise ValueError('Current-convention primary source mismatch: '+path)
    return dict(receipts=dict(RECEIPTS), retrieved='2026-10-04',
                urls=['https://arxiv.org/pdf/1201.0463v4', 'https://arxiv.org/pdf/gr-qc/9403028v1'])


def outer(a, b):
    return a[..., :, None]*b[..., None, :]


def metric(r):
    return np.stack((-(r*r-1), 1/(r*r-1), r*r), axis=-1)


def connection(r):
    a = r*r-1
    return {(0, 0, 1): r/a, (0, 1, 0): r/a, (1, 0, 0): r*a,
            (1, 1, 1): -r/a, (1, 2, 2): -r*a,
            (2, 1, 2): 1/r, (2, 2, 1): 1/r}


def hypergeometric(a, b, c, x, stable):
    direct = hyp2f1(a, b, c, 1-x)
    if not stable:
        return direct
    mask = (np.abs(1-x) > 1) & (np.abs(1-1/x) < 1)
    if not np.any(mask):
        return direct
    result = np.array(direct)
    result[mask] = x[mask]**(-a)*hyp2f1(a, c-b, c, 1-1/x[mask])
    return result


def coefficients(x, stable=True):
    x = np.asarray(x, dtype=complex)
    base = 3/(32*np.pi)*x**(-2.5)*(x-1)**(-.5)
    logp = -2.5/x-.5/(x-1)
    logpp = 2.5/x**2+.5/(x-1)**2
    g = base*(2*x-3)-3/(10*np.pi)*hypergeometric(2, 4, 3.5, x, stable)
    gp = base*(2+(2*x-3)*logp)+3/(10*np.pi)*8/3.5*hypergeometric(3, 5, 4.5, x, stable)
    gpp = base*(4*logp+(2*x-3)*(logp**2+logpp)) \
        -3/(10*np.pi)*120/(3.5*4.5)*hypergeometric(4, 6, 5.5, x, stable)
    d = x*(x-1)
    g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
    g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
    return (g1, 4*g5-3*g4, g3, g4, g5)


def bitensor(coeffs, zeta, dx, dy, mixed, gx, gy, leg):
    norm = np.sqrt(zeta*zeta-1)
    nx, ny = dx/norm[..., None], dy/norm[..., None]
    parallel = -mixed+outer(dx, dy)/(1+zeta)[..., None, None]
    i, j = leg
    pi, pj = parallel[..., i, :], parallel[..., j, :]
    xij = gx[i] if i == j else 0.
    yiyj = nx[..., i]*nx[..., j]
    yy = gy[..., :, None]*np.eye(3)
    structures = (xij*yy, yiyj[..., None, None]*outer(ny, ny),
                  outer(pi, pj)+outer(pj, pi),
                  xij*outer(ny, ny)+yiyj[..., None, None]*yy,
                  nx[..., j, None, None]*(outer(pi, ny)+outer(ny, pi))
                  +nx[..., i, None, None]*(outer(pj, ny)+outer(ny, pj)))
    return sum(c[..., None, None]*structure for c, structure in zip(coeffs, structures))


def kernel(point, epsilon, leg=(1, 1)):
    t, r, y = np.broadcast_arrays(*map(np.asarray, point))
    if epsilon <= 0 or not np.isfinite(epsilon) or np.any(r <= 1):
        raise ValueError('Require positive regulator and interior Rindler point')
    if any(i not in (0, 1, 2) for i in leg):
        raise ValueError('Require tensor indices 0,1,2')
    tx, rx, yx = EXTERNAL
    ax, ay = np.sqrt(rx*rx-1), np.sqrt(r*r-1)
    q, v = tx-t-1j*epsilon, yx-y
    cq, sq, cv, sv = np.cosh(q), np.sinh(q), np.cosh(v), np.sinh(v)
    zeta = rx*r*cv-ax*ay*cq
    dx = np.stack((-ax*ay*sq, r*cv-rx/ax*ay*cq, rx*r*sv), axis=-1)
    dy = np.stack((ax*ay*sq, rx*cv-ax*r/ay*cq, -rx*r*sv), axis=-1)
    zero = np.zeros_like(zeta)
    mixed = np.stack((np.stack((ax*ay*cq, -ax*r/ay*sq, zero), axis=-1),
                      np.stack((rx/ax*ay*sq, cv-rx*r/(ax*ay)*cq, -r*sv), axis=-1),
                      np.stack((zero, rx*sv, -rx*r*cv), axis=-1)), axis=-2)
    return bitensor(coefficients((1+zeta)/2), zeta, dx, dy, mixed,
                    metric(np.asarray(rx)), metric(r), leg)


def causal_kernel(point, epsilon, leg=(1, 1)):
    return -2*kernel(point, epsilon, leg).imag


def scalar_jet(point, epsilon):
    t, r, y = np.broadcast_arrays(*map(np.asarray, point))
    if epsilon <= 0 or not np.isfinite(epsilon) or np.any(r <= 1):
        raise ValueError('Require positive regulator and interior Rindler point')
    s, ys = SOURCE
    a = np.sqrt(r*r-1)
    q, v = t-s-1j*epsilon, y-ys
    cq, sq, cv, sv = np.cosh(q), np.sinh(q), np.cosh(v), np.sinh(v)
    denominator = 2*r*cv-2*a*cq
    d = np.stack((-2*a*sq, 2*cv-2*r/a*cq, 2*r*sv), axis=-1)
    zero = np.zeros_like(denominator)
    dd = np.stack((np.stack((-2*a*cq, -2*r/a*sq, zero), axis=-1),
                   np.stack((-2*r/a*sq, 2/a**3*cq, 2*sv), axis=-1),
                   np.stack((zero, 2*sv, 2*r*cv), axis=-1)), axis=-2)
    f = denominator**(-3)
    df = -3*denominator[..., None]**(-4)*d
    h = 12*denominator[..., None, None]**(-5)*outer(d, d) \
        -3*denominator[..., None, None]**(-4)*dd
    for (c, i, j), value in connection(r).items():
        h[..., i, j] -= value*df[..., c]
    h -= metric(r)[..., :, None]*np.eye(3)*f[..., None, None]
    return f, df, h


def causal_jet(point, epsilon):
    return tuple(-2*value.imag for value in scalar_jet(point, epsilon))


def legendre(order, bounds):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    lo, hi = bounds
    return lo+(hi-lo)*(nodes+1)/2, weights*(hi-lo)/2


def grid(order, face=None):
    axes = [j for j in range(3) if face is None or j != face[0]]
    nw = [legendre(order, BOUNDS[j]) for j in axes]
    nodes = np.meshgrid(*(row[0] for row in nw), indexing='ij')
    weights = np.prod(np.array(np.meshgrid(*(row[1] for row in nw), indexing='ij')), axis=0)
    points = []
    n = 0
    for j in range(3):
        if j in axes:
            points.append(nodes[n])
            n += 1
        else:
            points.append(np.full_like(weights, BOUNDS[j][face[1]]))
    return points, weights


def raised_kernel(point, epsilon):
    inverse_metric = 1/metric(point[1])
    return causal_kernel(point, epsilon)*outer(inverse_metric, inverse_metric)


def slab_integrals(order, epsilon_g, epsilon_f):
    point, weights = grid(order)
    raised = raised_kernel(point, epsilon_g)
    h = causal_jet(point, epsilon_f)[2]
    bulk = np.sum(weights*point[1]*np.sum(raised*h, axis=(-2, -1)))
    faces = {}
    for axis, name in enumerate(('time', 'radial', 'transverse')):
        for side, label in enumerate(('lower', 'upper')):
            point, weights = grid(order, (axis, side))
            raised = raised_kernel(point, epsilon_g)
            df = causal_jet(point, epsilon_f)[1]
            density = point[1]*np.sum(raised[..., axis, :]*df, axis=-1)
            faces[name+'_'+label] = float((2*side-1)*np.sum(weights*density))
    boundary = sum(faces.values())
    temporal = faces['time_lower']+faces['time_upper']
    return dict(order=order, bulk=float(bulk), faces=faces, boundary=boundary,
                relative_error=float(abs(bulk-boundary)/abs(bulk)),
                omitted_time_relative_error=float(abs(temporal)/abs(bulk)),
                reversed_time_relative_error=float(abs(2*temporal)/abs(bulk)))


def high_precision_kernel(point, epsilon, leg):
    with mp.workdps(50):
        xx = list(map(mp.mpf, EXTERNAL))
        yy = list(map(mp.mpf, point))
        ee = mp.mpf(epsilon)

        def invariant(*coords):
            tx, rx, yx, t, r, y = coords
            return rx*r*mp.cosh(yx-y)-mp.sqrt(rx*rx-1)*mp.sqrt(r*r-1)*mp.cosh(tx-t-1j*ee)

        coords = xx+yy
        zeta = invariant(*coords)
        dx = mp.matrix([causal.derivative(invariant, coords, j) for j in range(3)])
        dy = mp.matrix([causal.derivative(invariant, coords, j+3) for j in range(3)])
        mixed = mp.matrix([[causal.derivative(invariant, coords, i, j+3)
                            for j in range(3)] for i in range(3)])
        x = (1+zeta)/2
        gf = lambda x: causal.continued_g(mp.acosh(2*x-1))
        g, gp, gpp = (mp.diff(gf, x, j) for j in range(3))
        d = x*(x-1)
        g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
        g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
        g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
        g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
        nx, ny = dx/mp.sqrt(zeta*zeta-1), dy/mp.sqrt(zeta*zeta-1)
        parallel = -mixed+dx*dy.T/(1+zeta)
        i, j = leg
        pi, pj = parallel[i, :].T, parallel[j, :].T
        rx, r = xx[1], yy[1]
        gx = (-(rx*rx-1), 1/(rx*rx-1), rx*rx)
        gy = mp.diag([-(r*r-1), 1/(r*r-1), r*r])
        xij = gx[i] if i == j else mp.mpf(0)
        structures = (xij*gy, nx[i]*nx[j]*(ny*ny.T), pi*pj.T+pj*pi.T,
                      xij*ny*ny.T+nx[i]*nx[j]*gy,
                      nx[j]*(pi*ny.T+ny*pi.T)+nx[i]*(pj*ny.T+ny*pj.T))
        result = mp.zeros(3)
        for c, structure in zip((g1, 4*g5-3*g4, g3, g4, g5), structures):
            result += c*structure
        return np.array(result.tolist(), dtype=complex)


def local_controls():
    coefficients_checks = []
    with mp.workdps(50):
        for x in ('1.2', '2', '5'):
            expected = np.array(inverse.tensor_coefficients(mp.mpf(x)), dtype=complex)
            actual = np.array(coefficients(float(x)))
            direct = np.array(coefficients(float(x), stable=False))
            coefficients_checks.append(dict(x=x, relative_error=float(np.linalg.norm(actual-expected)/np.linalg.norm(expected)),
                                            original_direct_relative_error=float(np.linalg.norm(direct-expected)/np.linalg.norm(expected))))
    rows = []
    for point in POINTS:
        for eg, ef in REGULATORS:
            for leg in ((0, 0), (0, 1), (1, 1)):
                k = kernel(point, eg, leg)
                high = high_precision_kernel(point, eg, leg)
                inv = 1/metric(np.asarray(point[1]))
                trace = np.sum(inv*np.diag(k))
                gamma = connection(point[1])
                div = np.zeros(3, dtype=complex)
                step = 1e-5
                for c in range(3):
                    pp, pm = list(point), list(point)
                    pp[c] += step
                    pm[c] -= step
                    derivative = (kernel(pp, eg, leg)-kernel(pm, eg, leg))/(2*step)
                    for d in range(3):
                        div[d] += inv[c]*(derivative[c, d]
                            -sum(gamma.get((e, c, c), 0)*k[e, d]
                                 +gamma.get((e, c, d), 0)*k[c, e] for e in range(3)))
                f, df, h = scalar_jet(point, ef)
                rows.append(dict(point=list(point), regulators=[eg, ef], external_leg=list(leg),
                                 kernel_norm=float(np.linalg.norm(k)),
                                 high_precision_relative_error=float(np.linalg.norm(k-high)/np.linalg.norm(high)),
                                 trace_relative_error=float(abs(trace)/np.linalg.norm(k)),
                                 divergence_relative_error=float(np.linalg.norm(div)/np.linalg.norm(k)),
                                 scalar_equation_relative_error=float(abs(np.sum(inv*np.diag(h)))/abs(f))))
    return dict(euclidean_coefficients=coefficients_checks, local=rows)


def covariant_tensor_jet(function, coords):
    tensor = function(*coords)
    gamma = connection(coords[1])
    derivatives = []
    for d in range(3):
        derivatives.append(mp.matrix([[causal.derivative(lambda *x: function(*x)[a, b], coords, d)
            -sum(gamma.get((c, d, a), 0)*tensor[c, b]
                 +gamma.get((c, d, b), 0)*tensor[a, c] for c in range(3))
            for b in range(3)] for a in range(3)]))
    return tensor, derivatives


def ordered_currents(a, da, b, db, inv):
    full, raw, improvement = [], [], []
    for c in range(3):
        def p_contract(a, da, b, db):
            return sum(inv[c]*inv[i]*inv[j]*(a[i, j]*db[j][c, i]
                       -a[i, j]*db[c][i, j]/2-a[c, i]*db[i][j, j]/2
                       -a[i, i]*db[j][c, j]/2+a[i, i]*db[c][j, j]/2)
                       for i in range(3) for j in range(3))

        full.append(p_contract(a, da, b, db)-p_contract(b, db, a, da))
        raw.append(sum(inv[c]*inv[i]*inv[j]*(a[i, j]*db[c][i, j]-b[i, j]*da[c][i, j])
                       for i in range(3) for j in range(3)))
        improvement.append(sum(inv[c]*inv[d]*inv[f]*(da[d][d, f]*b[c, f]
            +a[d, f]*db[d][c, f]-db[d][d, f]*a[c, f]-b[d, f]*da[d][c, f])
            for d in range(3) for f in range(3)))
    return mp.matrix(full), mp.matrix(raw), mp.matrix(improvement)


def current_controls():
    rows = []
    with mp.workdps(50):
        fa = lambda t, r, y: causal.euclidean_scalar(t+mp.mpf('.2'), r, y-mp.mpf('.1'), mp.mpf('.7'))
        fb = lambda t, r, y: causal.euclidean_scalar(t-mp.mpf('.3'), r, y+mp.mpf('.2'), mp.mpf('1.1'))
        af = lambda *x: causal.covariant_hessian_minus_metric(fa, x)
        bf = lambda *x: causal.covariant_hessian_minus_metric(fb, x)
        for point in POINTS:
            coords = list(map(mp.mpf, point))
            r = coords[1]
            diagonal = (-(r*r-1), 1/(r*r-1), r*r)
            inv = [1/g for g in diagonal]
            a, da = covariant_tensor_jet(af, coords)
            b, db = covariant_tensor_jet(bf, coords)
            full, raw, improvement = ordered_currents(a, da, b, db, inv)
            av, bv = fa(*coords), fb(*coords)
            adf = [causal.derivative(fa, coords, i) for i in range(3)]
            bdf = [causal.derivative(fb, coords, i) for i in range(3)]
            ca, cb = mp.diag([av*g for g in diagonal]), mp.diag([bv*g for g in diagonal])
            cda = [mp.diag([adf[d]*g for g in diagonal]) for d in range(3)]
            cdb = [mp.diag([bdf[d]*g for g in diagonal]) for d in range(3)]
            conformal = ordered_currents(ca, cda, cb, cdb, inv)[0]
            scalar = mp.matrix([inv[i]*(av*bdf[i]-bv*adf[i]) for i in range(3)])
            rows.append(dict(point=list(point), current_norm=float(mp.norm(full)),
                             full=[causal.pair(v) for v in full],
                             tt_identity_relative_error=float(mp.norm(full-improvement+raw/2)/mp.norm(full)),
                             omitted_improvement_relative_error=float(mp.norm(full+raw/2)/mp.norm(full)),
                             descendant_relative_error=float(mp.norm(improvement-raw)/mp.norm(raw)),
                             conformal_relative_error=float(mp.norm(conformal-scalar)/mp.norm(scalar))))
    return rows


def make_report():
    import holographic_bulk_surface as surface

    local = local_controls()
    currents = current_controls()
    charges = surface.controls()
    slabs = [dict(regulators=list(reg), checks=[slab_integrals(n, *reg) for n in ORDERS])
             for reg in REGULATORS]
    gates = dict(
        euclidean_coefficients=all(r['relative_error'] < 1e-9 for r in local['euclidean_coefficients']),
        independent_complete_tensor=all(r['high_precision_relative_error'] < 1e-8 for r in local['local']),
        nonzero_tensors=all(r['kernel_norm'] > 1e-8 for r in local['local']),
        trace=all(r['trace_relative_error'] < 1e-8 for r in local['local']),
        transverse=all(r['divergence_relative_error'] < 1e-8 for r in local['local']),
        scalar_equation=all(r['scalar_equation_relative_error'] < 1e-8 for r in local['local']),
        complete_slab_flux=all(r['checks'][-1]['relative_error'] < 1e-6 for r in slabs),
        slab_convergence=all(all(a['relative_error'] > b['relative_error']
            for a, b in zip(r['checks'], r['checks'][1:])) for r in slabs),
        time_faces_required=all(r['checks'][-1]['omitted_time_relative_error'] > 1e-6 for r in slabs),
        time_orientation_required=all(r['checks'][-1]['reversed_time_relative_error'] > 1e-6 for r in slabs),
        nonzero_flux=all(abs(r['checks'][-1]['boundary']) > 1e-8 for r in slabs),
        canonical_current=all(r['tt_identity_relative_error'] < 1e-30 for r in currents),
        current_nonzero=all(r['current_norm'] > 1e-8 for r in currents),
        improvement_required=all(r['omitted_improvement_relative_error'] > 1e-6 for r in currents),
        conformal_current=all(r['conformal_relative_error'] < 1e-30 for r in currents),
        descendant_current=all(r['descendant_relative_error'] < 1e-30 for r in currents),
        compact_source_jets=all(r['relative_error'] < 1e-10 and r['reflection_error'] < 1e-20
                               for r in charges['source_jets']),
        compact_source_charge=charges['charge_last_relative_change'] < 1e-5,
        charge_orientation=all(r['increasing_y_charge_over_G'] < 0 for r in charges['charge_grids']),
        charge_tails=abs(charges['tails'][-1]['increasing_y_charge_over_G']
                        /charges['tails'][-2]['increasing_y_charge_over_G']-1) < 1e-8,
        shell_full_current=charges['shells'][-1]['relative_error'] < 1e-6,
        shell_convergence=all(a['relative_error'] > b['relative_error']
                             for a, b in zip(charges['shells'], charges['shells'][1:])),
        shell_codazzi=all(r['max_codazzi_current_relative_error'] < 1e-8 for r in charges['shells']),
        source_scalar_equations=max(charges['scalar_equation_max_error'],
                                    charges['time_scalar_equation_max_error']) < 1e-12,
        inner_charge_limit=charges['inner_limit'][-1]['relative_error'] < .05
            and all(a['relative_error'] > b['relative_error']
                    for a, b in zip(charges['inner_limit'], charges['inner_limit'][1:])),
        outer_charge_decay=charges['outer_decay'][-1]['relative_norm'] < 1e-3
            and all(a['relative_norm'] > b['relative_norm']
                    for a, b in zip(charges['outer_decay'], charges['outer_decay'][1:])))
    paths = ['docs/holographic_bulk_ward_protocol_20261004.md',
             'docs/holographic_bulk_ward_argument_20261004.md',
             'docs/holographic_bulk_ward_review_20261004.md',
             'scripts/holographic_bulk_ward.py', 'tests/test_holographic_bulk_ward.py',
             'scripts/holographic_bulk_surface.py', 'tests/test_holographic_bulk_surface.py',
             'scripts/holographic_bulk_metric.py',
             'data/derived/holographic-bulk-metric-v1/report.json',
             'scripts/holographic_bulk_inverse.py', 'scripts/holographic_bulk_causal.py',
             'data/derived/holographic-bulk-causal-v1/report.json',
             'data/derived/holographic-bulk-inverse-v1/report.json']
    return dict(schema='holographic-bulk-ward-v1', provenance={p: sha(ROOT/p) for p in paths},
                primary_sources=source_receipts(),
                inputs=dict(external=EXTERNAL, source=SOURCE, bounds=BOUNDS, orders=ORDERS),
                conventions=dict(current='omega_P(A,B)=delta_B theta(A)-delta_A theta(B)',
                                 theta='(div h-grad tr h)/(16piG)',
                                 charge='fixed-vector delta Q_zeta-i_zeta theta',
                                 orientation='epsilon_t,r,Y=+r; inner slice boundary=-dY'),
                local_controls=local, currents=currents, slabs=slabs, gates=gates, all_gates_pass=all(gates.values()),
                bare_surface=charges,
                analytic_consequences=dict(
                    full_smooth_bare_current_over_G=-charges['charge_grids'][-1]['increasing_y_charge_over_G'],
                    basis='Reviewed omega_P=d chi plus uniform smooth-source boundary limits; decimal from charge quadrature',
                    unsplit_euclidean_exchange_is_selected_diagram=False),
                scope=dict(regulated_source_contraction=True, finite_interior_faces=True,
                           descendant_bare_EH_charge=True, descendant_finite_shell_current=True,
                           smooth_full_bare_current=True,
                           physical_canonical_jump=False, full_source_fold=False,
                           removed_contour_regulator=False, complete_renormalized_HW_charge=False,
                           selected_diagram=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), json.loads(json.dumps(report)))
        print('Source Ward report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(report, stream, indent=2, sort_keys=True)
            stream.write('\n')
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Frozen source Ward gate failed; report retained')


if __name__ == '__main__':
    main()
