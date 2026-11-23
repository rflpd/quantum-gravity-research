#!/usr/bin/env python3
"""Continuum geometric receiver, retaining threshold and horizon channels."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
from scipy.special import expit
import sympy as sp

import ns5_noise_tail as tail


ROOT = tail.ROOT
OUT = ROOT / 'data/derived/ns5-continuum-noise-v1/report.json'
MODES = OUT.parent / 'fine_modes.npz'
PROTOCOL = ROOT / 'docs/ns5_continuum_noise_protocol_20260930.md'
PARENT_SHA = '83b28e33552949ff7f49e2101240e3b97b929a1c1011ddd0088298dce8d3da14'
EMAX = 256.
EDGES = np.array([1., 2., 4., 8., 16., 32., 64., 96., 128., 192., EMAX])
ORDERS = ((24, 12), (36, 18))
parent = tail.parent
sha = tail.sha


def sources():
    if sha(tail.OUT) != PARENT_SHA:
        raise ValueError('Tail audit parent changed')
    report = json.loads(tail.OUT.read_text())
    if sha(Path(tail.__file__)) != report['script_sha256']:
        raise ValueError('Tail audit script changed')
    return tail.sources()


def energy_quadrature(orders):
    sub, above = orders
    z, w = leggauss(sub)
    theta = (z+1)*np.pi/4
    energy, weight = list(np.sin(theta)), list(w*np.pi/4*np.cos(theta))
    sector = [0]*sub
    z, w = leggauss(above)
    edges = np.sqrt(EDGES**2-1)
    for a, b in zip(edges[:-1], edges[1:]):
        p = (a+b)/2+(b-a)*z/2
        E = np.sqrt(1+p*p)
        energy.extend(E)
        weight.extend(w*(b-a)/2*p/E)
        sector.extend([1]*above)
    energy, weight, sector = np.array(energy), np.array(weight), np.array(sector)
    errors = {}
    for band, target0, target1 in ((0, 1., .5), (1, EMAX-1, (EMAX**2-1)/2)):
        mask = sector == band
        errors[str(band)] = dict(constant=abs(float(weight[mask].sum())-target0)/target0,
                                 first_moment=abs(float(weight[mask]@energy[mask])-target1)/target1)
    return dict(orders=list(orders), energy=energy, weight=weight, sector=sector, jacobian_errors=errors)


def array_digest(arrays):
    digest = hashlib.sha256()
    for key in sorted(arrays):
        value = np.ascontiguousarray(arrays[key])
        digest.update(json.dumps([key, list(value.shape), value.dtype.str]).encode('ascii'))
        digest.update(value.tobytes())
    return digest.hexdigest()


def job_key(E, B):
    return '%s:%d' % (float(E).hex(), B)


def continuum_mode(case):
    E, B = case
    if E > 1:
        # The upstream helper prints per mode; the parent process reports bounded progress.
        with redirect_stdout(io.StringIO()):
            result = tail.radial_case((E, B))
        result['sector'] = 'above'
    elif 0 < E < 1:
        def rhs(x, y):
            return y[1], (parent.exterior.potential(x)-E*E)*y[0]
        sol = solve_ivp(rhs, (B, -B), [1., -np.sqrt(1-E*E)], method='DOP853',
                        rtol=1e-11, atol=1e-13, max_step=.05, dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        y, yp = sol.y[:, -1]
        incoming = .5*np.exp(1j*E*B)*(y-1j*yp/E)
        outgoing = .5*np.exp(-1j*E*B)*(y+1j*yp/E)
        samples = []
        for order in (64, 96):
            x, _ = parent.quadrature(order, -.08)
            y, yp = sol.sol(x)/incoming
            X, f = 1+np.exp(2*x), expit(2*x)
            norm = np.sqrt(4*np.pi*E*X)
            samples.append(dict(order=order, h=tail.pack((y/norm)[None, :]),
                                hx=tail.pack(((yp-f*y)/norm)[None, :])))
        result = dict(E=E, B=B, sector='subgap', nfev=sol.nfev,
                      reflection_error=float(abs(abs(outgoing/incoming)**2-1)), samples=samples)
    else:
        raise ValueError('Endpoint or invalid energy')
    arrays = {key+'_'+str(s['order']): tail.unpack(s[key]) for s in result['samples'] for key in ('h', 'hx')}
    if not all(np.isfinite(value).all() for value in arrays.values()):
        raise ValueError('Nonfinite mode samples')
    result['sample_sha256'] = array_digest(arrays)
    return result


def build_basis(quadrature, B, lookup, order):
    energy, weight, channels, h, hx = [], [], [], [], []
    for E, w, sector in zip(quadrature['energy'], quadrature['weight'], quadrature['sector']):
        result = lookup[job_key(E, B)]
        sample = next(s for s in result['samples'] if s['order'] == order)
        q, qx = tail.unpack(sample['h']), tail.unpack(sample['hx'])
        for channel in range(len(q)):
            energy.append(E)
            weight.append(w)
            channels.append(0 if sector == 0 else channel+1)
            h.append(q[channel])
            hx.append(qx[channel])
    x, spatial_weight = parent.quadrature(order, -.08)
    return dict(energy=np.array(energy), weight=np.array(weight), channels=np.array(channels, dtype=np.int32),
                h=np.array(h).T, hx=np.array(hx).T, x=x, spatial_weight=spatial_weight)


def integrate_basis(basis, transform):
    E, w = basis['energy'], basis['weight']
    h, hx = basis['h']*np.sqrt(w), basis['hx']*np.sqrt(w)
    spatial_weight = basis['spatial_weight']
    Z = float(spatial_weight@expit(2*basis['x']))
    result = parent.pair_sum(E, dict(h=h, hx=hx, weights=spatial_weight, Z=Z), transform)
    low = E < 16
    sums = E[low, None]+E[None, :]
    spatial = ((hx[:, low].T*spatial_weight)@hx
               +E[low, None]*E[None, :]*((h[:, low].T*spatial_weight)@h))
    pair = spatial*transform(sums)/(2*Z)
    # Low-low pairs cannot satisfy Omega>160, so the reflected half is disjoint.
    corner = float(4*np.sum(abs(pair[sums > 160])**2))
    return dict(Z=Z, modes=len(E), low_energy_tail_corner=corner,
                channel_counts=[int(sum(basis['channels'] == c)) for c in (0, 1, 2)], **result)


def outside_lower(omega):
    omega = np.asarray(omega)
    return np.minimum(omega, np.maximum(0, 2*EMAX-omega))


def outside_integral(orders, a_hat, bx_power, Z):
    outer, inner_order = orders
    z, w = leggauss(inner_order)
    rows = []
    for left, right in ((EMAX, 2*EMAX), (2*EMAX, 800.), (800., 1600.), (1600., 3200.)):
        edges = np.linspace(left, right, int(np.ceil((right-left)/16))+1)
        nodes, weights = leggauss(outer)
        mid, half = (edges[1:]+edges[:-1])/2, np.diff(edges)/2
        omega = (mid[:, None]+half[:, None]*nodes).ravel()
        weights = (half[:, None]*weights).ravel()
        lower = outside_lower(omega)
        delta = (omega[:, None]+lower[:, None])/2+(omega[:, None]-lower[:, None])*z/2
        density = (omega-lower)*np.sum(w*(omega[:, None]**2-delta**2)*bx_power(delta), axis=1)
        value = float(weights@(a_hat(omega)**2*density/(32*np.pi**2*Z**2)))
        rows.append(dict(left=left, right=right, value=value))
    return dict(outer_order=outer, inner_order=inner_order, bands=rows, total=sum(r['value'] for r in rows))


def calculate(workers):
    metadata = sources()
    quadratures = [energy_quadrature(orders) for orders in ORDERS]
    requested = [(0, 16), (1, 16), (1, 12)]
    cases = {}
    for index, B in requested:
        for E in quadratures[index]['energy']:
            cases[job_key(E, B)] = (float(E), B)
    values = list(cases.values())
    if workers == 1:
        rows = list(map(continuum_mode, values))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            rows = []
            for result in pool.map(continuum_mode, values):
                rows.append(result)
                if len(rows) % 32 == 0 or len(rows) == len(values):
                    print('Continuum modes complete: %d/%d' % (len(rows), len(values)), flush=True)
    lookup = {job_key(r['E'], r['B']): r for r in rows}
    a_hat, bx_power, transform_checks = tail.transform_tables()
    results, archive = [], {}
    for index, B in requested:
        integrated = []
        for order in (64, 96):
            basis = build_basis(quadratures[index], B, lookup, order)
            integrated.append(dict(order=order, **integrate_basis(basis, a_hat)))
            if (index, B) == (1, 16):
                for key in ('h', 'hx', 'x', 'spatial_weight'):
                    archive[key+'_'+str(order)] = basis[key]
                for key in ('energy', 'weight', 'channels'):
                    archive[key] = basis[key]
        results.append(dict(orders=list(ORDERS[index]), B=B, quadratures=integrated,
                            spatial_error=parent.exterior.relative(integrated[0]['variance'], integrated[1]['variance'])))
    fine = results[1]['quadratures'][-1]
    outside = [outside_integral(orders, a_hat, bx_power, fine['Z']) for orders in ((24, 192), (32, 256))]
    core_coarse, core_fine, core_boundary = [r['quadratures'][-1] for r in results]
    correlation_error = max(abs(complex(a['real']-b['real'], a['imag']-b['imag']))/fine['variance']
                            for a, b in zip(core_coarse['correlations'], core_fine['correlations']))
    tail_report = json.loads(tail.OUT.read_text())
    remainder = tail_report['parseval_bracket']['beyond_3200_bound']
    diagnostics = dict(energy_quadrature_error=parent.exterior.relative(core_coarse['variance'], fine['variance']),
                       radial_boundary_error=parent.exterior.relative(core_boundary['variance'], fine['variance']),
                       correlation_refinement_error=correlation_error,
                       outside_refinement_error=parent.exterior.relative(outside[0]['total'], outside[1]['total']),
                       hybrid_variance=fine['variance']+outside[-1]['total'],
                       leading_outside_fraction=outside[-1]['total']/(fine['variance']+outside[-1]['total']),
                       leading_beyond_3200_bound=remainder,
                       exact_full_remainder_bound=None)
    checks = dict(positive_weights=all(np.all(q['weight'] > 0) and np.all(q['energy'] > 0) for q in quadratures),
                  jacobians=max(value for q in quadratures for sector in q['jacobian_errors'].values() for value in sector.values()) < 1e-10,
                  channel_counts=all(r['quadratures'][-1]['channel_counts'] == [r['orders'][0], 10*r['orders'][1], 10*r['orders'][1]] for r in results),
                  subgap_reflection=max(r.get('reflection_error', 0) for r in rows) < 1e-10,
                  flux=max(max(r.get('flux_I_error', 0), r.get('flux_H_error', 0)) for r in rows) < 1e-7,
                  energy=diagnostics['energy_quadrature_error'] < .001,
                  boundary=diagnostics['radial_boundary_error'] < 1e-5,
                  spatial=max(r['spatial_error'] for r in results) < 1e-5,
                  correlations=correlation_error < .001,
                  outside=diagnostics['outside_refinement_error'] < .0001)
    summaries = [{key: value for key, value in r.items() if key != 'samples'} for r in rows]
    report = dict(status='CONTINUUM_FINITE_DOMAIN_PLUS_LEADING_REMAINDER_NOT_FULL_ERROR_CERTIFICATE',
                  sources=metadata, parent_sha256=PARENT_SHA, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                  versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__), requested_workers=workers,
                  Emax=EMAX, energy_panels=EDGES.tolist(),
                  jacobian_errors=[q['jacobian_errors'] for q in quadratures], radial=summaries, results=results,
                  transform_checks=transform_checks, exterior_leading=outside, diagnostics=diagnostics,
                  mode_payload_sha256=array_digest(archive), checks={k: bool(v) for k, v in checks.items()},
                  all_checks_pass=bool(all(checks.values())),
                  retained_modes='Unweighted continuum q amplitudes per dE; weight holds quadrature dE, not canonical discrete modes.',
                  limitations=['Exact radial equations on a finite spectral square, not the full infinite-domain covariance.',
                               'Exterior contribution and its Sobolev bound refer to the leading traveling-wave approximation.',
                               'Sharp Omega and corner diagnostics have separate quadrature sensitivity.',
                               'No full-theory remainder, finite-k string control or entanglement witness established.',
                               'Original 0.1% negligible-tail acceptance failure remains unchanged.'])
    return report, archive


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=32, choices=range(1, 33))
    args = parser.parse_args()
    result, archive = calculate(args.workers)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Continuum geometric report replay differs')
        with np.load(MODES, allow_pickle=False) as stored:
            if set(stored.files) != set(archive) or any(not np.array_equal(stored[key], value) for key, value in archive.items()):
                raise AssertionError('Continuum mode archive replay differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with MODES.open('xb') as stream:
            np.savez_compressed(stream, **archive)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'diagnostics', 'results', 'exterior_leading')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Continuum geometric gate failed; artifacts retained')
