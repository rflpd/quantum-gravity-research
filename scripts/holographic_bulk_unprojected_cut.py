#!/usr/bin/env python3
"""Unprojected initial matter commutator; not the complete physical contour."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing

import numpy as np
from scipy.fft import ifft2
from scipy.special import eval_jacobi

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
import holographic_bulk_fock_constraints as fock
from holographic_bulk_initial_commutator import boundary_map
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-unprojected-cut-v1/report.json'
CUTOFFS = (256, 512, 768, 1024)
SHELLS = ((0, 0), (1, 0), (0, 2), (2, 1), (3, 4), (8, 3))
MOMENTS = ((0, 0), (2, 0), (0, 2), (10, 3), (32, 17), (128, 0))
LD, CD = np.longdouble, np.clongdouble
PI = np.arccos(LD(-1))
_COEFFICIENTS = None


def cutoff_check(last):
    if isinstance(last, bool) or not isinstance(last, int) or not 0 <= last <= 4096:
        raise ValueError('Require an integer cutoff0to4096')


def bump(value, center, width):
    u = (np.asarray(value, dtype=LD)-LD(center))/LD(width)
    result = np.zeros_like(u)
    mask = abs(u) < 1
    result[mask] = np.exp(1-1/(1-u[mask]**2))
    return result


def chiral_moments(order, last, workers=1):
    cutoff_check(last)
    if (isinstance(order, bool) or not isinstance(order, int)
            or order <= 2*last or order < 32 or not 1 <= workers <= 28):
        raise ValueError('Require a resolved grid and1to28 workers')
    u = -PI/2+PI*np.arange(order, dtype=LD)/order
    tangent, cosine = np.tan(u), np.cos(u)
    density = np.zeros((order, order), dtype=CD)
    for start in range(0, order, 64):
        sl = slice(start, start+64)
        s = (tangent[sl, None]+tangent[None, :])/2
        b = (tangent[sl, None]-tangent[None, :])/2
        weight = 4*cosine[sl, None]*cosine[None, :]*bump(s, '1', '.3')*bump(b, '2', '.3')
        density[sl] = weight*np.exp(3j*(u[sl, None]+u[None, :]))
    transformed = ifft2(density, workers=workers, overwrite_x=True)
    parity = (-1)**np.arange(last+1)
    # The u Fourier index is Q, while the v index is P. Keep the origin phase.
    return (PI**2*parity[:, None]*parity[None, :]
            *transformed[:last+1, :last+1].T).copy()


def direct_moment(p, q, order=512):
    x, w = np.polynomial.legendre.leggauss(order)
    s, b = 1+.3*x[:, None], 2+.3*x[None, :]
    time, angle, omega = boundary_map(s, b)
    weight = .09*w[:, None]*w[None, :]*bump(s, '1', '.3')*bump(b, '2', '.3')/omega**3
    return np.sum(weight*np.exp(1j*((3+p+q)*time-(p-q)*angle)))


def basis(r, last):
    """Yield n and weighted Jacobi radial jets for ell=0..last-n."""
    cutoff_check(last)
    if not np.isfinite(r) or r <= 0:
        raise ValueError('Require finite positive radius')
    r = LD(r)
    ell = np.arange(last+1, dtype=LD)
    a, x = 1+r*r, (1-r*r)/(1+r*r)
    dx, ddx = -4*r/a**2, -4/a**2+16*r*r/a**3
    pref = np.exp(ell*np.log(r/np.sqrt(a))-LD('1.5')*np.log(a))
    p0, p1 = pref, pref*(ell-2+(ell+4)*x)/2
    d0, d1 = np.zeros_like(ell), pref*(ell+4)/2
    e0, e1 = np.zeros_like(ell), np.zeros_like(ell)
    l1 = ell/r-(ell+3)*r/a
    l2 = -ell/r**2-(ell+3)*(1-r*r)/a**2
    for n in range(last+1):
        if n == 0:
            p, dp, ddp = p0, d0, e0
        elif n == 1:
            p, dp, ddp = p1, d1, e1
        else:
            den = 2*n*(n+ell+2)*(2*n+ell)
            aa = (2*n+ell+1)*((2*n+ell+2)*(2*n+ell)*x+ell**2-4)/den
            da = (2*n+ell+1)*(2*n+ell+2)*(2*n+ell)/den
            bb = 2*(n+ell-1)*(n+1)*(2*n+ell+2)/den
            p, dp, ddp = aa*p1-bb*p0, aa*d1+da*p1-bb*d0, aa*e1+2*da*d1-bb*e0
            p0, p1, d0, d1, e0, e1 = p1, p, d1, dp, e1, ddp
        m = n+ell
        weight = (-1)**n*(m+1)*(m+2)/2
        sl = slice(None, last-n+1)
        yield n, (weight*p)[sl], (weight*(l1*p+dx*dp))[sl], (
            weight*((l1*l1+l2)*p+(2*l1*dx+ddx)*dp+dx*dx*ddp))[sl]


def tensor_from_jet(r, j):
    value, dt, dr, dp, dtt, dtr, dtp, drr, drp, dpp = j
    a = 1+r*r
    h = np.zeros((3, 3), dtype=np.asarray(j).dtype)
    h[0, 0] = dtt-r*a*dr+a*value
    h[0, 1] = h[1, 0] = dtr-r/a*dt
    h[0, 2] = h[2, 0] = dtp
    h[1, 1] = drr+r/a*dr-value/a
    h[1, 2] = h[2, 1] = drp-dp/r
    h[2, 2] = dpp+r*a*dr-r*r*value
    return np.concatenate((np.asarray(j[:4]), h.ravel()))


def spectral(r, phi, coeff, cutoffs, t=0., diagonal_only=False):
    cutoffs = tuple(cutoffs)
    if not cutoffs or any(n < 0 or n >= len(coeff) for n in cutoffs):
        raise ValueError('Require cutoffs inside the coefficient square')
    if coeff.ndim != 2 or coeff.shape[0] != coeff.shape[1]:
        raise ValueError('Require a square coefficient array')
    result = np.zeros((len(cutoffs), 10), dtype=CD)
    for n, radial, dr, drr in basis(r, max(cutoffs)):
        ell = np.arange(len(radial))
        energy = 3+2*n+ell
        for sign in (1, -1):
            selected = coeff[n+ell, n] if sign == 1 else coeff[n, n+ell]
            weight = selected*np.exp(1j*(LD(sign)*ell*LD(phi)-energy*LD(t)))
            if sign == -1:
                weight[0] = 0
            if diagonal_only:
                weight[1:] = 0
            ft, fp = -1j*energy, 1j*sign*ell
            jet = weight*np.stack((radial, ft*radial, dr, fp*radial,
                ft*ft*radial, ft*dr, ft*fp*radial, drr, fp*dr, fp*fp*radial))
            for row, last in enumerate(cutoffs):
                if last >= n:
                    result[row] += np.sum(jet[:, :last-n+1], axis=1, dtype=CD)
    return [tensor_from_jet(LD(r), -2*np.imag(row)) for row in result]


def exact(r, phi, order=768):
    a = 1+r*r
    root, c, s = np.sqrt(a), np.cos(phi), np.sin(phi)
    d = root+r*c
    value, gradient, h = probe.plane_jet((0., 1/d, r*s/d), order)
    jac = np.zeros((3, 3))
    jac[0, 0] = root/d
    jac[1, 1], jac[1, 2] = -(r/root+c)/d**2, r*s/d**2
    jac[2, 1], jac[2, 2] = s/(root*d**2), r*c/d+r*r*s*s/d**2
    return np.concatenate(([value], jac.T@gradient, (jac.T@h@jac).ravel()))


def original_fold(rho, y):
    z = np.exp(y)/rho
    x = z*np.sqrt(rho*rho-1)
    return float(np.hypot(1-z*z-x*x, 2*x)/(2*z)), float(np.arctan2(2*x, 1-z*z-x*x))


def single_jet(p, q, r, t, phi):
    n, ell = min(p, q), abs(p-q)
    a, x = 1+r*r, (1-r*r)/(1+r*r)
    dx, ddx = -4*r/a**2, -4/a**2+16*r*r/a**3
    poly = eval_jacobi(n, ell, 2, x)
    dp = (n+ell+3)/2*eval_jacobi(n-1, ell+1, 3, x) if n else 0.
    ddp = (n+ell+3)*(n+ell+4)/4*eval_jacobi(n-2, ell+2, 4, x) if n > 1 else 0.
    pref = (-1)**n*(max(p, q)+1)*(max(p, q)+2)/2*r**ell*a**(-(ell+3)/2)
    l1, l2 = ell/r-(ell+3)*r/a, -ell/r**2-(ell+3)*(1-r*r)/a**2
    v, vr = pref*poly, pref*(l1*poly+dx*dp)
    vrr = pref*((l1*l1+l2)*poly+(2*l1*dx+ddx)*dp+dx*dx*ddp)
    ft, fp = -1j*(3+p+q), 1j*(p-q)
    return np.exp(ft*t+fp*phi)*np.array([v, ft*v, vr, fp*v,
        ft*ft*v, ft*vr, ft*fp*v, vrr, fp*vr, fp*fp*v])


def relative(actual, expected):
    actual, expected = np.asarray(actual), np.asarray(expected)
    return float(np.linalg.norm(actual-expected)/max(LD('1e-10'), np.linalg.norm(expected)))


def errors(actual, expected):
    return dict(scalar=relative(actual[:1], expected[:1]),
        gradient=relative(actual[1:4], expected[1:4]), tensor=relative(actual[4:], expected[4:]),
        absolute=float(np.max(abs(np.asarray(actual)-expected))))


def shell_control(p_total, q_total, r=.8, t=.17, phi=.31):
    p, q, c = fock.mode_grid(max(p_total, q_total))
    p, q, c = (a[:p_total+1, :q_total+1] for a in (p, q, c))
    u, ur = fock.radial_modes(p, q, r)
    v, vr = fock.radial_modes(p_total-p, q_total-q, r)
    du = np.stack((-1j*(1.5+p+q)*u, ur, 1j*(p-q)*u), axis=-1)
    dv = np.stack((-1j*(1.5+p_total+q_total-p-q)*v, vr,
                   1j*(p_total-q_total-p+q)*v), axis=-1)
    g = np.array([-(1+r*r), 1/(1+r*r), r*r])
    contraction = np.sum(du*dv/g, axis=-1)-.75*u*v
    stress = (du[..., :, None]*dv[..., None, :]+dv[..., :, None]*du[..., None, :])/2
    stress -= np.diag(g)*contraction[..., None, None]/2
    weights = c*c[::-1, ::-1]*np.exp(-1j*(3+p_total+q_total)*t+1j*(p_total-q_total)*phi)
    actual = np.sum(weights[..., None, None]*stress, axis=(0, 1))
    expected = 3*tensor_from_jet(r, single_jet(p_total, q_total, r, t, phi))[4:].reshape(3, 3)/(32*np.pi)
    return dict(p=p_total, q=q_total, relative_error=relative(actual, expected))


def as_list(array):
    return np.asarray(array, dtype=float).tolist()


def case(point):
    name, r, phi = point
    low, fine = _COEFFICIENTS
    reference = exact(r, phi)
    values = spectral(r, phi, fine, CUTOFFS)
    full = values[-1]
    projected = spectral(r, phi, fine, (CUTOFFS[-1],), diagonal_only=True)[0]
    h = np.asarray(full[4:]).reshape(3, 3)
    a = 1+r*r
    trace = -h[0, 0]/a+a*h[1, 1]+h[2, 2]/r**2
    return dict(name=name, r=r, phi=phi, reference=as_list(reference),
        modes=[dict(last=n, values=as_list(v), errors=errors(v, reference)) for n, v in zip(CUTOFFS, values)],
        refinements=dict(modes=errors(values[-2], full),
            fft=errors(spectral(r, phi, low, (CUTOFFS[-1],))[0], full),
            exact_source=errors(exact(r, phi, 512), reference)),
        negative_controls=dict(angular_projection=errors(projected, reference),
            reversed_sign=errors(-full, reference)),
        trace_absolute=float(abs(trace)),
        matter_constraint=as_list(3*h[0]/(16*PI*np.sqrt(LD(2)))),
        required_metric_constraint_per_g=as_list(3*h[0]/(2*np.sqrt(LD(2)))),
        particular_metric_per_g=as_list(3*h/np.sqrt(LD(2))))


def make_report(workers=28):
    global _COEFFICIENTS
    if not 1 <= workers <= 28:
        raise ValueError('Require1to28workers')
    coefficients = []
    for n in (4096, 8192):
        print(f'Computing chiral FFT {n}x{n}', flush=True)
        coefficients.append(chiral_moments(n, CUTOFFS[-1], workers))
    _COEFFICIENTS = tuple(coefficients)
    points = [(f'fold_{rho}_{y}', *original_fold(rho, y))
              for rho, y in ((1.8, .4), (1.95, .5), (2.1, .6))]
    points += [('global_5_2', 5., 2.), ('prearrival', .2, 2.)]
    with ProcessPoolExecutor(max_workers=min(workers, len(points)),
                             mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(case, points))
    moment_rows = []
    for p, q in MOMENTS:
        direct, coarse = direct_moment(p, q), direct_moment(p, q, 256)
        value = coefficients[-1][p, q]
        moment_rows.append(dict(p=p, q=q, fft=[float(value.real), float(value.imag)],
            direct=[float(direct.real), float(direct.imag)],
            relative_error=relative(value, direct), direct_refinement=relative(coarse, direct)))
    shells = [shell_control(p, q) for p, q in SHELLS]

    def accepted(row, err):
        return (err['absolute'] < 1e-8 if row['name'] == 'prearrival'
                else max(err[k] for k in ('scalar', 'gradient', 'tensor')) < 1e-5)

    nonzero = [r for r in rows if r['name'] != 'prearrival']
    gates = dict(pair_shell_identity=all(r['relative_error'] < 1e-10 for r in shells),
        moments=all(max(r['relative_error'], r['direct_refinement']) < 1e-7 for r in moment_rows),
        full_advanced_response=all(accepted(r, r['modes'][-1]['errors']) for r in rows),
        mode_refinement=all(accepted(r, r['refinements']['modes']) for r in rows),
        fft_refinement=all(accepted(r, r['refinements']['fft']) for r in rows),
        exact_source_refinement=all(accepted(r, r['refinements']['exact_source']) for r in rows),
        original_fold_source=all(np.linalg.norm(r['matter_constraint']) > 1e-8 for r in rows[:3]),
        projection_negative_control=all(r['negative_controls']['angular_projection']['tensor'] > .01 for r in nonzero),
        sign_negative_control=all(r['negative_controls']['reversed_sign']['tensor'] > 1.9 for r in nonzero),
        trace=all(r['trace_absolute'] < 1e-7 for r in rows))
    paths = ['scripts/holographic_bulk_unprojected_cut.py', 'tests/test_holographic_bulk_unprojected_cut.py',
        'docs/holographic_bulk_unprojected_cut_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_fock_constraints.py',
        'scripts/holographic_bulk_initial_commutator.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-unprojected-cut-v1', coordinates='global(t,r,phi), initial t=0',
        packed_order='q,q_t,q_r,q_phi,Htt,Htr,Htphi,Hrt,Hrr,Hrphi,Hphit,Hphir,Hphiphi',
        rows=rows, moments=moment_rows, shells=shells, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        numerics=dict(fft_orders=[4096, 8192], cutoffs=list(CUTOFFS), fft_workers=workers,
            mantissa_bits=np.finfo(LD).nmant, source_orders=[512, 768]),
        scope=dict(actual_unprojected_source=True, particular_sourced_representative=True,
            complete_constrained_operator=False, complete_physical_contour=False,
            selected_diagram_complete=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=28)
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full unprojected cut replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()
