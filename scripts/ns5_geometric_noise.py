#!/usr/bin/env python3
"""Leading centered curvature/dilaton correlation induced by the linear field."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from functools import lru_cache
import json
from pathlib import Path
import urllib.request

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.linalg import eigh_tridiagonal
from scipy.special import expit
import sympy as sp

import ns5_exterior_state as exterior


ROOT = exterior.ROOT
OUT = ROOT / 'data/derived/ns5-geometric-noise-v1/report.json'
RAW = ROOT / 'data/raw/ns5-geometric-noise-v1'
PROTOCOL = ROOT / 'docs/ns5_geometric_noise_protocol_20260930.md'
PARENT_SHA = 'c0cc47b67d6ae6dfb1bdeb5d2ebd65c8a14ae848f2b2f0f1545f5aef32702b98'
BOXES = ((16, .02), (24, .02), (24, .01), (24, .005))
SHIFTS = (0., .1, .25, .5)
SOURCE_IDS = ('gr-qc/9808048v2', '0802.0658v1')
sha = exterior.sha


def sources(fetch=False):
    if sha(exterior.OUT) != PARENT_SHA:
        raise ValueError('Exterior state parent changed')
    previous = json.loads(exterior.OUT.read_text())
    if sha(Path(exterior.__file__)) != previous['script_sha256']:
        raise ValueError('Exterior state script changed')
    exterior.sources()
    records = []
    for source_id in SOURCE_IDS:
        name = source_id.replace('/', '_')
        path, receipt = RAW/(name+'.pdf'), RAW/(name+'.json')
        if fetch and not path.exists():
            url = 'https://arxiv.org/pdf/'+source_id
            with urllib.request.urlopen(url, timeout=60) as response:
                data, resolved = response.read(12*1024**2+1), response.url
            if not data.startswith(b'%PDF') or len(data) > 12*1024**2:
                raise ValueError('Unexpected source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                          retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if record['sha256'] != sha(path) or record['bytes'] != path.stat().st_size:
            raise ValueError('Source receipt mismatch')
        records.append(record)
    return records


def symbolic():
    t, x = sp.symbols('t x', real=True)
    X = sp.Function('X')(x)
    a, b = sp.Function('a')(t, x), sp.Function('b')(t, x)
    at, ax, bt, bx = sp.diff(a, t), sp.diff(a, x), sp.diff(b, t), sp.diff(b, x)
    Ttt = X*(at*bt+ax*bx)/2
    Ttx = X*(at*bx+ax*bt)/2
    replacements = {sp.diff(q, t, 2): sp.diff(q, x, 2)+sp.diff(X, x)*sp.diff(q, x)/X for q in (a, b)}
    residuals = dict(ward_t=(-sp.diff(Ttt, t)+sp.diff(Ttx, x)).subs(replacements),
                     ward_x=(-sp.diff(Ttx, t)+sp.diff(Ttt, x)
                             +sp.diff(X, x)*(-at*bt+ax*bx)/2).subs(replacements))
    z = sp.symbols('z', positive=True)
    dx = lambda value: 2*z*sp.diff(value, z)
    f, phi = z/(1+z), -sp.log(1+z)/2
    rho = sp.log(f)/2
    residuals['background_A'] = (-2*dx(dx(rho))+2*dx(dx(phi)))/f
    ruv, puv, qu, qv, r = sp.symbols('rho_uv phi_uv q_u q_v rho', real=True)
    geometric = 8*sp.exp(-2*r)*(ruv-puv)
    residuals['null_source_A'] = geometric.subs(ruv, puv-qu*qv/4)+2*sp.exp(-2*r)*qu*qv
    # A0 identically zero implies delta_xi(delta A)=Lie_xi(A0)=0.
    residuals['linear_gauge_variation'] = sp.diff(sp.simplify(residuals['background_A']), z)
    results = {key: str(sp.simplify(value)) for key, value in residuals.items()}
    return dict(residuals=results, all_zero=all(value == '0' for value in results.values()),
                omitted_dilaton_density_residual_at_x0=-.25,
                omitted_control='Static on-shell q_x=1/X: -d_t T_tx+d_x T_xx=-Xprime/(2X^2), x=0')


def bump(z):
    z = np.asarray(z)
    inside = abs(z) < 1
    safe = np.where(inside, z, 0.)
    return np.where(inside, np.exp(1-1/(1-safe*safe)), 0.)


@lru_cache(maxsize=1)
def bump_integral():
    return quad(lambda z: float(bump(z)), -1, 1, epsabs=1e-14, epsrel=1e-13)[0]


def quadrature(order, center):
    nodes, weights = leggauss(order)
    return center+.12*nodes, weights*bump(nodes)/bump_integral()


def fourier(omega, order):
    s, weights = quadrature(order, 0.)
    return np.cos(np.asarray(omega)[..., None]*s)@weights


def temporal_table(max_frequency):
    grid = np.arange(int(np.ceil(max_frequency/.125))+2)*.125
    values = fourier(grid, 192)
    lower = fourier(grid, 128)
    spline = CubicSpline(grid, values)
    trial = (np.arange(257)+.371)/257*max_frequency
    diagnostics = dict(temporal_order_error=float(max(abs(values-lower))),
                       interpolation_error=float(max(abs(spline(trial)-fourier(trial, 192)))))
    return spline, diagnostics


def eigensystem(B, dx):
    n = round(2*B/dx)
    if abs(n*dx-2*B) > 1e-10:
        raise ValueError('Spacing does not divide box')
    grid = np.linspace(-B, B, n+1)[1:-1]
    eigenvalues, vectors = eigh_tridiagonal(2/dx**2+exterior.potential(grid),
                                         np.full(len(grid)-1, -1/dx**2), lapack_driver='stemr')
    if eigenvalues[0] <= 0:
        raise ValueError('Nonpositive spectrum')
    # Keep only spatial rows needed by the new receiver and spline margin.
    local = (grid >= -.20-5*dx) & (grid <= .04+5*dx)
    return grid[local], np.sqrt(eigenvalues), vectors[local]/np.sqrt(dx)


def mode_profiles(grid, omega, vectors, order):
    x, weights = quadrature(order, -.08)
    spline = CubicSpline(grid, vectors, axis=0)
    phi, phix = spline(x), spline(x, 1)
    X, f = 1+np.exp(2*x), expit(2*x)
    factor = np.sqrt(2*X[:, None]*omega[None, :])
    return dict(x=x, weights=weights, h=phi/factor,
                hx=(phix-f[:, None]*phi)/factor,
                Z=float(weights@f), constant=float(weights.sum()))


def pair_sum(omega, modes, transform):
    h, hx, weights, Z = (modes[key] for key in ('h', 'hx', 'weights', 'Z'))
    correlations = np.zeros(len(SHIFTS), dtype=complex)
    bands = np.zeros(3)
    tail, spectral_first = 0., 0.
    for start in range(0, len(omega), 128):
        stop = min(start+128, len(omega))
        sums = omega[start:stop, None]+omega[None, :]
        spatial = ((hx[:, start:stop].T*weights)@hx
                   + omega[start:stop, None]*omega[None, :]*((h[:, start:stop].T*weights)@h))
        pair = spatial*transform(sums)/(2*Z)
        spectral = 2*abs(pair)**2
        for j, shift in enumerate(SHIFTS):
            correlations[j] += np.sum(spectral*np.exp(-1j*sums*shift))
        counts = (omega[start:stop, None] < 1).astype(int)+(omega[None, :] < 1).astype(int)
        for count in (0, 1, 2):
            bands[count] += np.sum(spectral[counts == count])
        tail += float(np.sum(spectral[sums > 160]))
        spectral_first += float(np.sum(spectral*sums))
    return dict(variance=float(correlations[0].real),
                correlations=[dict(shift=shift, real=float(c.real), imag=float(c.imag)) for shift, c in zip(SHIFTS, correlations)],
                subgap_mode_counts=bands.tolist(), above_pair_160=tail, first_spectral_moment=spectral_first)


def direct_wick(omega, modes, order):
    times, wt = quadrature(order, 0.)
    x, wx, h, hx, Z = (modes[key] for key in ('x', 'weights', 'h', 'hx', 'Z'))
    phase = np.exp(-1j*times[:, None]*omega[None, :])
    ft = (phase[:, None, :]*(-1j*omega[None, None, :])*h[None, :, :]).reshape(-1, len(omega))
    fx = (phase[:, None, :]*hx[None, :, :]).reshape(-1, len(omega))
    weights = (wt[:, None]*wx[None, :]).ravel()
    correlations, omitted = [], []
    for shift in SHIFTS:
        phase_shift = np.exp(-1j*omega*shift)
        Wtt = (ft*phase_shift)@ft.conj().T
        Wxx = (fx*phase_shift)@fx.conj().T
        Wtx = (ft*phase_shift)@fx.conj().T
        Wxt = (fx*phase_shift)@ft.conj().T
        integrand = (Wxx**2+Wtt**2-Wtx**2-Wxt**2)/(2*Z*Z)
        value = weights@integrand@weights
        negative = value+weights@(Wtx**2/(2*Z*Z))@weights
        correlations.append(dict(shift=shift, real=float(value.real), imag=float(value.imag)))
        omitted.append(dict(shift=shift, real=float(negative.real), imag=float(negative.imag)))
    return dict(correlations=correlations, omitted_cross_term=omitted)


def independent_fixture(grid, omega, vectors):
    mask = omega <= 8
    w, vec = omega[mask], vectors[:, mask]
    cases = []
    for order in (16, 24):
        modes = mode_profiles(grid, w, vec, order)
        pair = pair_sum(w, modes, lambda sums: fourier(sums, order))
        direct = direct_wick(w, modes, order)
        error = max(abs(complex(a['real']-b['real'], a['imag']-b['imag']))
                    for a, b in zip(pair['correlations'], direct['correlations']))/pair['variance']
        negative = max(abs(complex(a['real']-b['real'], a['imag']-b['imag']))
                       for a, b in zip(pair['correlations'], direct['omitted_cross_term']))/pair['variance']
        cases.append(dict(order=order, modes=len(w), pair=pair, direct=direct,
                          normalized_error=error, omitted_cross_normalized_error=negative))
    return cases


def box_case(case):
    B, dx = case
    grid, omega, vectors = eigensystem(B, dx)
    transform, transform_checks = temporal_table(2*omega[-1])
    rows = []
    for order in (48, 64):
        profiles = mode_profiles(grid, omega, vectors, order)
        rows.append(dict(order=order, Z=profiles['Z'], constant=profiles['constant'],
                         **pair_sum(omega, profiles, transform)))
    fixture = independent_fixture(grid, omega, vectors) if case == BOXES[0] else []
    result = dict(B=B, dx=dx, modes=len(omega), min_frequency=float(omega[0]),
                  max_frequency=float(omega[-1]), quadratures=rows, transform=transform_checks,
                  spatial_quadrature_error=exterior.relative(rows[0]['variance'], rows[1]['variance']),
                  independent_fixture=fixture)
    print('Geometric noise complete: B=%s dx=%s variance=%.12g' % (B, dx, rows[-1]['variance']), flush=True)
    return result


def calculate(workers):
    metadata, algebra = sources(), symbolic()
    if workers == 1:
        boxes = list(map(box_case, BOXES))
    else:
        with ProcessPoolExecutor(max_workers=min(workers, 4)) as pool:
            boxes = list(pool.map(box_case, BOXES))
    fine = boxes[-1]['quadratures'][-1]
    diagnostics = dict(dx_error=exterior.relative(boxes[-2]['quadratures'][-1]['variance'], fine['variance']),
                       box_error=exterior.relative(boxes[0]['quadratures'][-1]['variance'], boxes[1]['quadratures'][-1]['variance']),
                       tail_fraction=fine['above_pair_160']/fine['variance'])
    checks = dict(symbolic=algebra['all_zero'], positive_spectrum=all(b['min_frequency'] > 0 for b in boxes),
                  dx=diagnostics['dx_error'] < .02, box=diagnostics['box_error'] < .01,
                  spatial=all(b['spatial_quadrature_error'] < .005 for b in boxes),
                  temporal=all(b['transform']['temporal_order_error'] < 1e-9 for b in boxes),
                  interpolation=all(b['transform']['interpolation_error'] < 1e-9 for b in boxes),
                  tail=diagnostics['tail_fraction'] < .001,
                  independent_wick=all(c['normalized_error'] < 1e-9 for c in boxes[0]['independent_fixture']),
                  omitted_cross_detected=all(c['omitted_cross_normalized_error'] > 1e-3 for c in boxes[0]['independent_fixture']))
    corners_t = np.array([.26, .26, .50, .50])
    corners_x = np.array([-.20, .04, -.20, .04])
    u = np.sqrt(2)*np.log((np.exp(corners_t+corners_x)+1)/2)
    v = -np.sqrt(2)*np.log((np.exp(corners_x-corners_t)+1)/2)
    checks['inside_diamond'] = bool(min(u) > 0 and max(u) < .5 and min(v) > 0 and max(v) < .5)
    geometry = dict(t_support=[.26, .50], x_support=[-.20, .04],
                    u_range=[float(min(u)), float(max(u))], v_range=[float(min(v)), float(max(v))],
                    f_min=float(expit(-.40)), X_min=float(1+np.exp(-.40)))
    return dict(status='LEADING_INDUCED_GEOMETRIC_CORRELATION_NOT_FULL_QUANTUM_GRAVITY',
                sources=metadata, parent_sha256=PARENT_SHA, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                requested_workers=workers, symbolic=algebra, boxes=boxes, diagnostics=diagnostics, geometry=geometry,
                checks=checks, all_checks_pass=all(checks.values()),
                normalization='Var(G)=epsilon^2*reported_variance with L=1; epsilon=hbar/C',
                limitations=['A=R+2box(phi) is a mixed curvature/dilaton scalar, not R alone or black-hole mass.',
                             'Leading centered matter-induced correlation; no full interacting string state.',
                             'Local c-number counterterms cancel only for centered fluctuations at this order.',
                             'Temporal spectral relation is not a complete causal metric/dilaton susceptibility.',
                             'Independent Wick audit is band limited to E<=8 and shares spatial eigenfunctions.',
                             'Finite regulator convergence is not a rigorous continuum or string error bound.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=4, choices=range(1, 5))
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Geometric noise exact replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'diagnostics', 'geometry', 'symbolic')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Geometric noise gate failed; report retained')
