#!/usr/bin/env python3
"""Same-probe geometric correlation from the full-line elliptic resolvent."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
from scipy.special import expit, k0, k1

import ns5_spacelike_harvest as harvest


ROOT = harvest.ROOT
OUT = ROOT/'data/derived/ns5-spacelike-resolvent-v1/report.json'
ARRAYS = OUT.with_name('elliptic_samples.npz')
PROTOCOL = ROOT/'docs/ns5_spacelike_resolvent_numerics_20260930.md'
METHOD = ROOT/'docs/ns5_spacelike_resolvent_next_20260930.md'
PARENT_SHA = 'f9c064f35c71ed0e4147a28927ed493f1a1fdc7bb78ebe05d91fd38a7e4fd5fd'
EDGES = (0., .25, .5, 1., 2., 4., 8., 16., 32., 64., 128., 192., 256.)
X0 = .22
sha = harvest.sha


def sources():
    if sha(harvest.OUT) != PARENT_SHA:
        raise ValueError('Two-probe parent changed')
    report = json.loads(harvest.OUT.read_text())
    for path, key in ((Path(harvest.__file__), 'script_sha256'),
                      (harvest.PROTOCOL, 'protocol_sha256'), (harvest.NUMERICS, 'numerics_sha256')):
        if sha(path) != report[key]:
            raise ValueError('Parent implementation or protocol changed')
    harvest.sources()
    return report


def quadrature(order, cutoff=256.):
    if cutoff not in EDGES or cutoff <= 0:
        raise ValueError('Cutoff must be a positive panel boundary')
    z, w = leggauss(order)
    nodes, weights = [], []
    for a, b in zip(EDGES[:-1], EDGES[1:]):
        if b > cutoff:
            break
        nodes.append((a+b)/2+(b-a)*z/2)
        weights.append((b-a)*w/2)
    return np.concatenate(nodes), np.concatenate(weights)


def elliptic(zeta, B=16., rtol=1e-11, mass=None, points=None):
    if zeta < 0 or (mass is not None and mass <= 0):
        raise ValueError('Require nonnegative zeta and positive reference mass')
    if points is None:
        points = {order: tuple(harvest.spatial_nodes(order, c)[0] for c in harvest.CENTERS)
                  for order in (64, 96)}
    for x, y in points.values():
        if not (-B < np.min(x) <= np.max(x) < X0 < np.min(y) <= np.max(y) < B):
            raise ValueError('Receiver points must straddle the reference point inside the domain')
    def rhs(x, state):
        f = expit(2*x)
        V = 2*f-f*f if mass is None else mass*mass
        r, log_amplitude = state
        return V+zeta*zeta-r*r, r
    left_rate = zeta if mass is None else np.hypot(zeta, mass)
    right_rate = -np.hypot(zeta, 1. if mass is None else mass)
    sols = [solve_ivp(rhs, (start, X0), [rate, 0.], method='DOP853',
                      rtol=rtol, atol=rtol*.01, max_step=.05, dense_output=True)
            for start, rate in ((-B, left_rate), (B, right_rate))]
    if not all(sol.success for sol in sols):
        raise RuntimeError('Elliptic radial integration failed')
    L, R = sols
    denom = L.y[0, -1]-R.y[0, -1]
    if denom <= 0 or not np.isfinite(denom):
        raise ValueError('Nonpositive Green function denominator')
    arrays, bound_errors, free_ratios = {}, [], []
    for order, (x, y) in points.items():
        rl, ll = L.sol(x)
        rr, lr = R.sol(y)
        Xl, Xr = (1+np.exp(2*x), 1+np.exp(2*y)) if mass is None else (np.ones_like(x), np.ones_like(y))
        fl, fr = (expit(2*x), expit(2*y)) if mass is None else (np.zeros_like(x), np.zeros_like(y))
        al = np.exp(ll-L.y[1, -1])/np.sqrt(Xl)
        ar = np.exp(lr-R.y[1, -1])/np.sqrt(Xr)
        arrays.update({f'left_{order}': al, f'right_{order}': ar,
                       f'dleft_{order}': rl-fl, f'dright_{order}': rr-fr})
        if mass is None:
            high = np.hypot(zeta, 1.)
            bound_errors.extend((np.max(zeta-rl), np.max(rl-high),
                                 np.max(-high-rr), np.max(rr+zeta)))
            if zeta > 0:
                log_ratio = (ll-L.y[1, -1])[:, None]+(lr-R.y[1, -1])[None, :]
                log_ratio += zeta*(y[None, :]-x[:, None])+np.log(2*zeta/denom)
                free_ratios.append(float(np.exp(log_ratio.max())))
    if not all(np.isfinite(a).all() for a in arrays.values()):
        raise ValueError('Nonfinite elliptic sample')
    arrays['denominator'] = np.asarray(denom)
    metadata = dict(zeta=float(zeta), B=B, rtol=rtol, mass=mass,
                    nfev=sum(sol.nfev for sol in sols),
                    jump_residual=float(abs((R.y[0, -1]-L.y[0, -1])/denom+1)),
                    invariant_violation=float(max([0.]+bound_errors)),
                    max_free_ratio=max(free_ratios, default=0.),
                    positive=bool(all(np.all(a > 0) for k, a in arrays.items()
                                      if k.startswith(('left_', 'right_')))),
                    payload_sha256=harvest.continuum.array_digest(arrays))
    return dict(metadata=metadata, arrays=arrays)


def radial_job(case):
    return elliptic(*case)


def green_matrix(row, order):
    a = row['arrays']
    return np.outer(a[f'left_{order}'], a[f'right_{order}'])/a['denominator']


def covariance(zeta, weight, green, dl, dr, times):
    # Derivatives are with respect to each event, with t = t_A - t_B.
    times = np.asarray(times)
    c = np.cosh(times[:, None]*zeta)*weight/np.pi
    s = np.sinh(times[:, None]*zeta)*weight*zeta/np.pi
    shape = (len(times),)+green.shape[1:]
    integrate = lambda kernel, array: (kernel@array.reshape(len(zeta), -1)).reshape(shape)
    return dict(W=integrate(c, green),
                xx=integrate(c, green*dl[:, :, None]*dr[:, None, :]),
                tt=-integrate(c*zeta*zeta, green),
                tx=integrate(s, green*dr[:, None, :]),
                xt=-integrate(s, green*dl[:, :, None]))


def flat_exact(mass, distance, t):
    radius = np.sqrt(distance*distance-t*t)
    F = k0(mass*radius)/(2*np.pi)
    Fp = -mass*k1(mass*radius)/(2*np.pi)
    Fpp = mass*mass*F-Fp/radius
    mixed = -t*distance*(Fpp/radius**2-Fp/radius**3)
    return dict(W=float(F),
                xx=float(-Fpp*distance**2/radius**2-Fp*(1/radius-distance**2/radius**3)),
                tt=float(-Fpp*t*t/radius**2+Fp*(1/radius+t*t/radius**3)),
                tx=float(mixed), xt=float(mixed))


def controls():
    points = {1: (np.array([-.08]), np.array([.52]))}
    flat_radial, flat_time = [], []
    z, w = quadrature(24)
    for mass in (.7, 1.3):
        for zeta in (0., .3, 3., 30.):
            row = elliptic(zeta, mass=mass, points=points)
            p = np.hypot(zeta, mass)
            expected = np.exp(-p*.6)/(2*p)
            actual = green_matrix(row, 1)[0, 0]
            flat_radial.append(dict(mass=mass, zeta=zeta, relative_error=float(abs(actual/expected-1)),
                                    jump=row['metadata']['jump_residual']))
        p = np.hypot(z, mass)
        g = (np.exp(-p*.6)/(2*p))[:, None, None]
        times = np.array([0., .1, .23])
        actual = covariance(z, w, g, p[:, None], -p[:, None], times)
        for i, t in enumerate(times):
            expected = flat_exact(mass, .6, t)
            flat_time.append(dict(mass=mass, t=float(t),
                                  errors={k: float(abs(actual[k][i, 0, 0]-v)) for k, v in expected.items()}))
    points = {1: (np.array([-.20, -.08, .04]), np.array([.40, .64]))}
    zero = elliptic(0., points=points)
    G = green_matrix(zero, 1)
    expected = np.broadcast_to(np.logaddexp(0., -2*points[1][1])/2, G.shape)
    a = zero['arrays']
    return dict(flat_radial=flat_radial, flat_spacelike=flat_time,
                zero=dict(kernel_absolute_error=float(np.max(abs(G-expected))),
                          x_derivative_error=float(np.max(abs(G*a['dleft_1'][:, None]))),
                          y_derivative_error=float(np.max(abs(G*a['dright_1'][None, :]+1-expit(2*points[1][1])))),
                          mixed_derivative_error=float(np.max(abs(G*a['dleft_1'][:, None]*a['dright_1'][None, :]))),
                          jump=zero['metadata']['jump_residual']))


def tail_envelope(K):
    if K < 1:
        raise ValueError('Tail formula requires K>=1')
    xmin, ymin = harvest.CENTERS[0]-harvest.H, harvest.CENTERS[1]-harvest.H
    margin = ymin-(harvest.CENTERS[0]+harvest.H)-2*harvest.H
    C = 1/(2*np.pi*np.sqrt((1+np.exp(2*xmin))*(1+np.exp(2*ymin))))
    d = C*np.exp(-margin*K)*(K/margin+1/margin**2+(4+4/K)/margin)
    low = np.logaddexp(0., -2*ymin)/2*np.exp(2*harvest.H)*(np.sqrt(2)+1)**2/np.pi
    B = low+C*np.exp(-margin)*(1/margin+1/margin**2+8/margin)
    propagated = 4*(2*B*d+d*d)/(2*expit(2*xmin)*expit(2*ymin))
    return dict(K=K, margin=margin, C=float(C), derivative_tail=float(d),
                global_derivative_bound=float(B), M_tail=float(propagated))


def response(zeta, weight, rows, space=96, time=96):
    green = np.stack([green_matrix(row, space) for row in rows])
    dl = np.stack([row['arrays'][f'dleft_{space}'] for row in rows])
    dr = np.stack([row['arrays'][f'dright_{space}'] for row in rows])
    x, wx = harvest.spatial_nodes(space, harvest.CENTERS[0])
    y, wy = harvest.spatial_nodes(space, harvest.CENTERS[1])
    if y.min()-x.max() <= 2*harvest.H:
        raise ValueError('Cosh representation requires strict spacelike separation')
    ZA, ZB = float(wx@expit(2*x)), float(wy@expit(2*y))
    times, _ = harvest.triangle_weights(0., time)
    fields = covariance(zeta, weight, green, dl, dr, times)
    wick = fields['xx']**2+fields['tt']**2-fields['tx']**2-fields['xt']**2
    correlation = np.einsum('i,tij,j->t', wx, wick, wy)/(2*ZA*ZB)
    responses = []
    for gaps in harvest.GAPS:
        G, delta = sum(gaps), gaps[0]-gaps[1]
        u, weights = harvest.triangle_weights(G, time)
        if not np.array_equal(u, times):
            raise ValueError('Mismatching temporal nodes')
        amplitude = -2*np.sum(weights*np.cos(delta*u/2)*correlation)
        M = np.exp(1j*G*harvest.T0)*amplitude
        responses.append(dict(gaps=list(gaps), M=harvest.complex_record(M), phase_removed=float(amplitude)))
    return dict(responses=responses, Z=[ZA, ZB],
                max_derivative=float(max(np.max(abs(fields[k])) for k in ('xx', 'tt', 'tx', 'xt'))),
                min_cross=float(correlation.min()), max_cross=float(correlation.max()))


def calculate(workers):
    parent = sources()
    benchmark = controls()
    basis_configs = ((16, 16, 1e-11), (24, 16, 1e-11), (24, 12, 1e-11), (24, 16, 2e-12))
    jobs = [(float(z), B, tol) for order, B, tol in basis_configs for z in quadrature(order)[0]]
    print(f'Elliptic jobs: {len(jobs)}, workers: {workers}', flush=True)
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i, row in enumerate(pool.map(radial_job, jobs, chunksize=1), 1):
            rows.append(row)
            if i % 48 == 0 or i == len(jobs):
                print(f'Elliptic progress {i}/{len(jobs)}', flush=True)
    results, archive, offset = [], {}, 0
    for basis_id, (order, B, tol) in enumerate(basis_configs):
        z, w = quadrature(order)
        block = rows[offset:offset+len(z)]
        offset += len(z)
        archive[f'zeta_{basis_id}'], archive[f'weight_{basis_id}'] = z, w
        for k in block[0]['arrays']:
            archive[f'basis_{basis_id}_{k}'] = np.stack([r['arrays'][k] for r in block])
        settings = ((96, 96, 128.), (96, 96, 192.), (96, 96, 256.),
                    (64, 96, 256.), (96, 64, 256.)) if basis_id == 1 else ((96, 96, 256.),)
        for space, time, cutoff in settings:
            mask = z < cutoff
            result = response(z[mask], w[mask], [r for r, keep in zip(block, mask) if keep], space, time)
            result.update(basis=basis_id, order=order, B=B, rtol=tol, space=space, time=time, cutoff=cutoff)
            results.append(result)
            print(f'Resolvent response: basis={basis_id} space={space} time={time} cutoff={cutoff}', flush=True)
    def get(basis=1, space=96, time=96, cutoff=256.):
        return next(r for r in results if (r['basis'], r['space'], r['time'], r['cutoff']) == (basis, space, time, cutoff))
    primary = get()
    def difference(other):
        return [float(abs(harvest.unpack(a['M'])-harvest.unpack(b['M'])))
                for a, b in zip(primary['responses'], other['responses'])]
    refinements = dict(zeta=difference(get(basis=0)), boundary=difference(get(basis=2)),
                       ode=difference(get(basis=3)), spatial=difference(get(space=64)),
                       time=difference(get(time=64)), cutoff192=difference(get(cutoff=192.)),
                       cutoff128=difference(get(cutoff=128.)))
    spectral = next(r for r in parent['results'] if r['orders'] == [36, 18] and r['B'] == 16
                    and r['spatial_order'] == 96 and r['time_order'] == 192 and r['cutoff'] == 320.)
    comparisons = []
    for a, b in zip(primary['responses'], spectral['responses']):
        M = harvest.unpack(a['M'])
        comparisons.append(dict(gaps=a['gaps'], M=a['M'], spectral_M_sym=b['M_sym'],
                                absolute_difference=float(abs(M-harvest.unpack(b['M_sym']))),
                                P_A_partial=b['P_A'], P_B_partial=b['P_B'],
                                ratio_to_partial_noise=float(abs(M)/np.sqrt(b['P_A']*b['P_B'])),
                                e_minus_partial_noise=harvest.e_minus(b['P_A'], b['P_B'], M)))
    tails = [tail_envelope(K) for K in (128., 192., 256.)]
    checks = dict(flat_radial=max(r['relative_error'] for r in benchmark['flat_radial']) < 1e-9,
                  flat_spacelike=max(v for r in benchmark['flat_spacelike'] for v in r['errors'].values()) < 1e-8,
                  zero=max(benchmark['zero'].values()) < 1e-9,
                  positivity=all(r['metadata']['positive'] for r in rows),
                  jump=max(r['metadata']['jump_residual'] for r in rows) < 1e-12,
                  invariant=max(r['metadata']['invariant_violation'] for r in rows) < 1e-9,
                  free_comparison=max(r['metadata']['max_free_ratio'] for r in rows) <= 1+1e-9,
                  derivative_envelope=max(r['max_derivative'] for r in results) <= tails[-1]['global_derivative_bound'],
                  cutoff=max(refinements['cutoff192']) <= tails[1]['M_tail']+1e-7,
                  tail=tails[-1]['M_tail'] < 1e-9,
                  spectral_compatibility=max(r['absolute_difference'] for r in comparisons) < 1e-3)
    checks.update({k: max(refinements[k]) < 1e-7 for k in ('zeta', 'boundary', 'ode', 'spatial', 'time')})
    return dict(status='RETAINED_FIELD_SPACELIKE_RESOLVENT_NOT_FULL_STRING_PREDICTION',
                script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL), method_sha256=sha(METHOD),
                parent_sha256=PARENT_SHA, parent_script_sha256=sha(Path(harvest.__file__)),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__), workers=workers,
                radial=[r['metadata'] for r in rows], benchmarks=benchmark, results=results,
                refinements=refinements, spectral_comparisons=comparisons, analytic_tails=tails,
                array_payload_sha256=harvest.continuum.array_digest(archive),
                checks={k: bool(v) for k, v in checks.items()}, all_checks_pass=bool(all(checks.values())),
                entanglement_claim=False, interval_certified_numerics=False,
                finite_k_error_bound=None, perturbative_error_bound=None,
                limitations=['Analytic tail bound is for the exact retained full-line field, not all numerical error.',
                             'Finite-band local noise is positive but numerical error is not interval certified.',
                             'No closed full NS5 quantum sector or finite-k/string error bound.',
                             'No experimental apparatus, quantum-gravity discovery, or many-worlds inference.']), archive


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, choices=range(1, 33), default=32)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify and (OUT.exists() or ARRAYS.exists()):
        raise FileExistsError('Original resolvent artifacts already exist')
    report, arrays = calculate(args.workers)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if args.verify:
        old = json.loads(OUT.read_text())
        with np.load(ARRAYS, allow_pickle=False) as expected:
            exact_arrays = set(expected.files) == set(arrays) and all(np.array_equal(expected[k], v) for k, v in arrays.items())
        if report != old or not exact_arrays:
            # Retain a failed replay instead of destroying the evidence.
            with OUT.with_name('failed_replay_report.json').open('x') as stream:
                stream.write(json.dumps(report, indent=2)+'\n')
            with OUT.with_name('failed_replay_samples.npz').open('xb') as stream:
                np.savez_compressed(stream, **arrays)
            raise AssertionError('Exact resolvent replay failed; diagnostic payload retained')
        print('Exact report and array replay passed', flush=True)
    else:
        with ARRAYS.open('xb') as stream:
            np.savez_compressed(stream, **arrays)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('checks', 'refinements', 'spectral_comparisons', 'analytic_tails')}, indent=2), flush=True)
    if not report['all_checks_pass']:
        raise AssertionError('Resolvent qualification failed; artifacts retained')


if __name__ == '__main__':
    main()
