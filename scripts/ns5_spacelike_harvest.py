#!/usr/bin/env python3
"""Finite-domain geometric two-probe test with explicit causal defect."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import expit

import ns5_continuum_noise as continuum


ROOT = continuum.ROOT
parent = continuum.parent
sha = continuum.sha
OUT = ROOT/'data/derived/ns5-spacelike-harvest-v1/report.json'
MODES = OUT.with_name('fine_modes.npz')
PROTOCOL = ROOT/'docs/ns5_spacelike_harvest_protocol_20260930.md'
NUMERICS = ROOT/'docs/ns5_spacelike_harvest_numerics_20260930.md'
SOURCES = ROOT/'data/raw/ns5-spacelike-harvest-v1/sources.json'
PARENT_SHA = '5f2f673b1096bc7b8610a68e096651ce30dbebf059bd060c1d0de3f22f544f95'
CENTERS = (-.08, .52)
GAPS = ((0., 0.), (8., 8.), (16., 16.), (32., 32.), (8., 16.))
EDGES = np.r_[1., 2., 4., 8., np.arange(16., 321., 16.)]
CUTOFFS = (128., 192., 256., 320.)
ORDERS = ((24, 12), (36, 18))
H = .12
T0 = .38


def sources():
    if sha(continuum.OUT) != PARENT_SHA:
        raise ValueError('Continuum parent changed')
    report = json.loads(continuum.OUT.read_text())
    if sha(Path(continuum.__file__)) != report['script_sha256'] or sha(continuum.PROTOCOL) != report['protocol_sha256']:
        raise ValueError('Continuum implementation or protocol changed')
    continuum.sources()
    with np.load(continuum.MODES, allow_pickle=False) as data:
        if continuum.array_digest({k: data[k] for k in data.files}) != report['mode_payload_sha256']:
            raise ValueError('Continuum modes changed')
    records = json.loads(SOURCES.read_text())['records']
    for record in records:
        pdf = SOURCES.parent/(record['id']+'.pdf')
        txt = OUT.parent/(record['id']+'.txt')
        if sha(pdf) != record['sha256'] or pdf.stat().st_size != record['bytes'] or sha(txt) != record['text_sha256']:
            raise ValueError('Source receipt mismatch')
    return records


def energy_quadrature(orders):
    z, w = leggauss(orders[0])
    theta = (z+1)*np.pi/4
    energy, weight = [np.sin(theta)], [w*np.pi/4*np.cos(theta)]
    z, w = leggauss(orders[1])
    edges = np.sqrt(EDGES**2-1)
    for left, right in zip(edges[:-1], edges[1:]):
        p = (left+right)/2+(right-left)*z/2
        E = np.sqrt(1+p*p)
        energy.append(E)
        weight.append(w*(right-left)/2*p/E)
    return dict(energy=np.concatenate(energy), weight=np.concatenate(weight))


@lru_cache(maxsize=8)
def spatial_nodes(order, center):
    return parent.quadrature(order, center)


def radial_mode(case):
    E, B = case
    if E <= 0 or E == 1:
        raise ValueError('Invalid or threshold energy')
    def rhs(x, y):
        return y[1], (parent.exterior.potential(x)-E*E)*y[0]
    if E < 1:
        span, initial = (B, -B), [1., -np.sqrt(1-E*E)]
    else:
        a = np.exp(1j*E*B)
        span, initial = (-B, B), [a, -1j*E*a]
    sol = solve_ivp(rhs, span, initial, method='DOP853', rtol=1e-11,
                    atol=1e-13, max_step=.05, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    y, yp = sol.y[:, -1]
    meta = dict(E=E, B=B, nfev=sol.nfev)
    if E < 1:
        ain = .5*np.exp(1j*E*B)*(y-1j*yp/E)
        aout = .5*np.exp(-1j*E*B)*(y+1j*yp/E)
        meta['reflection_error'] = float(abs(abs(aout/ain)**2-1))
        momentum = np.array([E])
    else:
        p = np.sqrt(E*E-1)
        ain = .5*np.exp(1j*p*B)*(y+1j*yp/p)
        aout = .5*np.exp(-1j*p*B)*(y-1j*yp/p)
        trans = ain.conjugate()-aout.conjugate()*aout/ain
        meta['flux_error'] = float(max(abs(abs(aout/ain)**2+E/(p*abs(ain)**2)-1),
                                       abs(abs(aout/ain)**2+p/E*abs(trans)**2-1)))
        momentum = np.array([E, p])
    samples = {}
    for order in (64, 96):
        for j, center in enumerate(CENTERS):
            x, _ = spatial_nodes(order, center)
            y, yp = sol.sol(x)
            if E < 1:
                psi, psix = (y/ain)[None, :], (yp/ain)[None, :]
            else:
                psi = np.stack((y.conjugate()-aout.conjugate()/ain*y, y/ain))
                psix = np.stack((yp.conjugate()-aout.conjugate()/ain*yp, yp/ain))
            f, X = expit(2*x), 1+np.exp(2*x)
            norm = np.sqrt(4*np.pi*momentum[:, None]*X)
            samples['h_%d_%d' % (j, order)] = psi/norm
            samples['hx_%d_%d' % (j, order)] = (psix-f*psi)/norm
    if not all(np.isfinite(a).all() for a in samples.values()):
        raise ValueError('Nonfinite mode')
    meta['samples_sha256'] = continuum.array_digest(samples)
    return dict(metadata=meta, samples=samples)


def build_basis(q, B, lookup):
    records = [lookup[continuum.job_key(E, B)] for E in q['energy']]
    counts = np.where(q['energy'] < 1, 1, 2)
    result = dict(energy=np.repeat(q['energy'], counts), weight=np.repeat(q['weight'], counts),
                  channels=np.concatenate([np.array([0]) if n == 1 else np.array([1, 2]) for n in counts]))
    for key in records[0]['samples']:
        result[key] = np.concatenate([r['samples'][key] for r in records]).T
    for order in (64, 96):
        for j, center in enumerate(CENTERS):
            x, w = spatial_nodes(order, center)
            result['x_%d_%d' % (j, order)] = x
            result['spatial_weight_%d_%d' % (j, order)] = w
    return result


def vertex(E, h, hx, spatial_weight, Z):
    return ((hx.T*spatial_weight)@hx+E[:, None]*E[None, :]*((h.T*spatial_weight)@h))/(2*Z)


def vertices(basis, order):
    result, norms = [], []
    E, sw = basis['energy'], np.sqrt(basis['weight'])
    for j, center in enumerate(CENTERS):
        x, w = spatial_nodes(order, center)
        Z = float(w@expit(2*x))
        result.append(vertex(E, basis['h_%d_%d' % (j, order)]*sw,
                             basis['hx_%d_%d' % (j, order)]*sw, w, Z))
        norms.append(Z)
    return result, norms


def bump_density(s):
    return parent.bump(np.asarray(s)/H)/(H*parent.bump_integral())


@lru_cache(maxsize=32)
def triangle_weights(G, order):
    z, w = leggauss(order)
    u, wu = H*(z+1), H*w
    half = H-u/2
    s = half[:, None]*z
    F = half*np.sum(w*bump_density(s+u[:, None]/2)*bump_density(s-u[:, None]/2)*np.cos(G*s), axis=1)
    return u, wu*F


def triangle_transform(k, G, order):
    u, weights = triangle_weights(G, order)
    return np.exp(-1j*np.asarray(k)[..., None]*u)@weights


def kernel_tables():
    grid = np.arange(-128, 10369)*.0625
    transforms, diagnostics = {}, []
    trial = -4+(np.arange(97)+.317)/97*648
    for G in sorted({sum(pair) for pair in GAPS}):
        rows = {}
        for order in (128, 192):
            values = np.concatenate([triangle_transform(block, G, order) for block in np.array_split(grid, 32)])
            rows[order] = CubicSpline(grid, values, extrapolate=False)
        exact = triangle_transform(trial, G, 192)
        identity = parent.fourier(abs(G/2-trial), 192)*parent.fourier(abs(G/2+trial), 192)
        diagnostics.append(dict(G=G, interpolation=float(max(abs(rows[192](trial)-exact))),
                                order=float(max(abs(rows[128](trial)-exact))),
                                identity=float(max(abs(2*exact.real-identity)))))
        transforms[G] = rows
    grid_a = np.arange(11265)*.0625
    values = parent.fourier(grid_a, 192)
    ahat = CubicSpline(grid_a, values, extrapolate=False)
    trial_a = (np.arange(97)+.317)/97*704
    diagnostic_a = dict(interpolation=float(max(abs(ahat(trial_a)-parent.fourier(trial_a, 192)))),
                        order=float(max(abs(values-parent.fourier(grid_a, 128)))))
    return lambda v: ahat(abs(v)), transforms, dict(ordered=diagnostics, ahat=diagnostic_a)


def ordered_direct(omega, c, gaps, order=192):
    # A separate (t,t') triangle map checks the (u,s) transform and ordering sign.
    z, w = leggauss(order)
    t, wt = H*z, H*w*bump_density(H*z)
    half = (t+H)/2
    tp = (t-H)[:, None]/2+half[:, None]*z
    wp = half[:, None]*w*bump_density(tp)
    delta = t[:, None]-tp
    gA, gB = gaps
    integrand = (c*np.exp(1j*(gA*t[:, None]+gB*tp))
                 +c.conjugate()*np.exp(1j*(gA*tp+gB*t[:, None]))) * np.exp(-1j*omega*delta)
    return -2*np.exp(1j*(gA+gB)*T0)*np.sum(wt[:, None]*wp*integrand)


def e_minus(PA, PB, M):
    if PA < 0 or PB < 0:
        raise ValueError('Negative excitation probability')
    denom = PA+PB+np.hypot(PA-PB, 2*abs(M))
    return float(2*(PA*PB-abs(M)**2)/denom) if denom else 0.


def complex_record(z):
    return dict(real=float(z.real), imag=float(z.imag))


def unpack(z):
    return complex(z['real'], z['imag'])


def pair_response(E, vA, vB, gaps, ahat, kernel):
    s = E[:, None]+E[None, :]
    gA, gB = gaps
    G, d = gA+gB, gA-gB
    phase = np.exp(1j*G*T0)
    aP, aQ, bP, bQ = ahat(gA+s), ahat(gA-s), ahat(gB+s), ahat(gB-s)
    PA, QA = float(2*np.sum(abs(vA*aP)**2)), float(2*np.sum(abs(vA*aQ)**2))
    PB, QB = float(2*np.sum(abs(vB*bP)**2)), float(2*np.sum(abs(vB*bQ)**2))
    c = vA*vB.conjugate()
    AB = -2*phase*np.sum(c*aQ*bP)
    BA = -2*phase*np.sum(c.conjugate()*aP*bQ)
    sym = (AB+BA)/2
    ordered = -2*phase*np.sum(c*kernel(s-d/2)+c.conjugate()*kernel(s+d/2))
    scale = np.sqrt(PA*PB)
    if not scale > 0:
        raise ValueError('Degenerate normalization scale')
    return dict(gaps=list(gaps), P_A=PA, P_B=PB, Q_A=QA, Q_B=QB,
                M_AB=complex_record(AB), M_BA=complex_record(BA), M_sym=complex_record(sym),
                M_T=complex_record(ordered), causal_correction=complex_record(ordered-sym),
                scale=float(scale), ordering_defect=float(abs(AB-BA)/scale),
                causal_defect=float(abs(ordered-sym)/scale),
                gram_AB=float(abs(AB)**2/(QA*PB)), gram_BA=float(abs(BA)**2/(PA*QB)),
                e_minus_sym=e_minus(PA, PB, sym), e_minus_ordered=e_minus(PA, PB, ordered),
                witness_ratio_sym=float(abs(sym)/scale), witness_ratio_ordered=float(abs(ordered)/scale),
                negativity_sym=max(0., -e_minus(PA, PB, sym)),
                negativity_ordered=max(0., -e_minus(PA, PB, ordered)))


def classical_control():
    rho = np.zeros((4, 4), dtype=complex)
    for weight, a, b in ((.1, .1, .3), (.2, .8, -.4), (.3, -.7, -.2), (.4, .3, .9)):
        va, vb = [np.array([np.cos(t), -1j*np.sin(t)]) for t in (a, b)]
        state = np.kron(va, vb)
        rho += weight*np.outer(state, state.conjugate())
    pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    eig = np.linalg.eigvalsh(pt)
    return dict(trace=float(np.trace(rho).real), min_pt_eigenvalue=float(eig[0]),
                negativity=float(-eig[eig < 0].sum()))


def algebra_controls():
    time_rows = []
    c = .7+.2j
    for gaps in GAPS:
        G, d = sum(gaps), gaps[0]-gaps[1]
        for omega in (0., 7., 80., 300.):
            transformed = -2*np.exp(1j*G*T0)*(c*triangle_transform(omega-d/2, G, 192)
                                             +c.conjugate()*triangle_transform(omega+d/2, G, 192))
            direct = ordered_direct(omega, c, gaps)
            time_rows.append(dict(gaps=list(gaps), omega=omega, error=float(abs(direct-transformed))))
    eigen_rows = []
    for PA, PB, M in ((1., 4., 2.1j), (1., 4., 1.9), (0., 0., 0.), (1e-12, 4e-12, 2.1e-12)):
        matrix = np.array([[PB, complex(M).conjugate()], [M, PA]], dtype=complex)
        expected = np.linalg.eigvalsh(matrix)[0]
        eigen_rows.append(dict(P_A=PA, P_B=PB, M=complex_record(complex(M)),
                               e_minus=e_minus(PA, PB, M), error=float(abs(expected-e_minus(PA, PB, M)))))
    with np.load(continuum.MODES, allow_pickle=False) as data:
        E, sw = data['energy'], np.sqrt(data['weight'])
        x, wx = data['x_96'], data['spatial_weight_96']
        v = vertex(E, data['h_96']*sw, data['hx_96']*sw, wx, wx@expit(2*x))
        transform = continuum.tail.transform_tables()[0]
        value = float(2*np.sum(abs(v*transform(E[:, None]+E[None, :]))**2))
    expected = json.loads(continuum.OUT.read_text())['results'][1]['quadratures'][-1]['variance']
    return dict(time_ordering=time_rows, eigenvalues=eigen_rows, classical=classical_control(),
                parent_variance=value, parent_variance_relative_error=abs(value-expected)/expected)


def comparison(first, second):
    errors = {}
    for key in ('P_A', 'P_B', 'Q_A', 'Q_B', 'M_AB', 'M_BA', 'M_sym', 'M_T'):
        errors[key] = float(max(abs((unpack(a[key])-unpack(b[key])) if key.startswith('M_') else a[key]-b[key])/b['scale']
                                for a, b in zip(first, second)))
    return errors


def calculate(workers):
    records = sources()
    controls = algebra_controls()
    ahat, kernels, kernel_checks = kernel_tables()
    quadratures = [energy_quadrature(o) for o in ORDERS]
    requested = ((0, 16), (1, 16), (1, 12))
    jobs = {}
    for index, B in requested:
        for E in quadratures[index]['energy']:
            jobs[continuum.job_key(E, B)] = (float(E), B)
    rows = []
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(radial_mode, jobs.values()):
            rows.append(result)
            if len(rows) % 64 == 0 or len(rows) == len(jobs):
                print('Harvest radial modes: %d/%d' % (len(rows), len(jobs)), flush=True)
    lookup = {continuum.job_key(r['metadata']['E'], r['metadata']['B']): r for r in rows}
    results, archive = [], {}
    for index, B in requested:
        basis = build_basis(quadratures[index], B, lookup)
        if (index, B) == (1, 16):
            archive = basis
        configs = [(96, 192)]
        if (index, B) == (1, 16):
            configs.extend(((64, 192), (96, 128)))
        cached_vertices = {}
        for order, time_order in configs:
            if order not in cached_vertices:
                cached_vertices[order] = vertices(basis, order)
            vs, Zs = cached_vertices[order]
            for cutoff in CUTOFFS if (order, time_order) == (96, 192) else (320.,):
                mask = basis['energy'] < cutoff
                selected = [v[np.ix_(mask, mask)] for v in vs]
                E = basis['energy'][mask]
                response = [pair_response(E, *selected, gaps, ahat, kernels[sum(gaps)][time_order]) for gaps in GAPS]
                results.append(dict(orders=list(ORDERS[index]), B=B, spatial_order=order, time_order=time_order,
                                    cutoff=cutoff, modes=len(E), Z=Zs, responses=response))
                print('Harvest response: orders=%s B=%d space=%d time=%d cutoff=%g' % (ORDERS[index], B, order, time_order, cutoff), flush=True)
    def get(index, B, cutoff, space=96, time=192):
        return next(r['responses'] for r in results if r['orders'] == list(ORDERS[index]) and r['B'] == B
                    and r['cutoff'] == cutoff and r['spatial_order'] == space and r['time_order'] == time)
    refinements = dict(energy=[dict(cutoff=e, errors=comparison(get(0, 16, e), get(1, 16, e))) for e in CUTOFFS],
                       boundary=[dict(cutoff=e, errors=comparison(get(1, 12, e), get(1, 16, e))) for e in CUTOFFS],
                       spatial=comparison(get(1, 16, 320., space=64), get(1, 16, 320.)),
                       time=comparison(get(1, 16, 320., time=128), get(1, 16, 320.)),
                       cutoff=[dict(first=a, second=b, errors=comparison(get(1, 16, a), get(1, 16, b))) for a, b in zip(CUTOFFS[:-1], CUTOFFS[1:])])
    responses = [s for r in results for s in r['responses']]
    jacobian = []
    for q in quadratures:
        for cutoff in CUTOFFS:
            E, w = q['energy'], q['weight']
            mask = E < cutoff
            jacobian.append(max(abs(w[mask].sum()-cutoff)/cutoff,
                                abs(w[mask]@E[mask]-cutoff**2/2)/(cutoff**2/2)))
    diagnostics = dict(max_flux_error=max(r['metadata'].get('flux_error', 0.) for r in rows),
                       max_reflection_error=max(r['metadata'].get('reflection_error', 0.) for r in rows),
                       max_jacobian_error=max(jacobian),
                       max_ordering_defect=max(r['ordering_defect'] for r in responses),
                       max_causal_defect=max(r['causal_defect'] for r in responses),
                       max_gram_ratio=max(max(r['gram_AB'], r['gram_BA']) for r in responses),
                       exact_full_remainder_bound=None, finite_k_error_bound=None, perturbative_error_bound=None)
    checks = dict(parent_recovery=controls['parent_variance_relative_error'] < 1e-10,
                  time_algebra=max(r['error'] for r in controls['time_ordering']) < 1e-8,
                  eigenvalue_algebra=max(r['error'] for r in controls['eigenvalues']) < 1e-12,
                  classical_control=controls['classical']['min_pt_eigenvalue'] > -1e-12,
                  kernel=max([v for r in kernel_checks['ordered'] for k, v in r.items() if k != 'G']
                             +list(kernel_checks['ahat'].values())) < 1e-8,
                  flux=diagnostics['max_flux_error'] < 1e-7, reflection=diagnostics['max_reflection_error'] < 1e-10,
                  jacobians=diagnostics['max_jacobian_error'] < 1e-10,
                  positive_weights=all(np.all(q['weight'] > 0) for q in quadratures),
                  positive_noise=all(min(r[k] for k in ('P_A', 'P_B', 'Q_A', 'Q_B')) >= 0 for r in responses),
                  gram=diagnostics['max_gram_ratio'] <= 1+1e-10,
                  zero_gap=all(r['negativity_sym'] <= 1e-10*max(r['P_A'], r['P_B']) for r in responses if r['gaps'] == [0., 0.]),
                  energy=max(v for r in refinements['energy'] for v in r['errors'].values()) < .001,
                  boundary=max(v for r in refinements['boundary'] for v in r['errors'].values()) < 1e-5,
                  spatial=max(refinements['spatial'].values()) < 1e-5,
                  time=max(refinements['time'].values()) < 1e-5,
                  ordering=diagnostics['max_ordering_defect'] < .001,
                  causal=diagnostics['max_causal_defect'] < .001)
    report = dict(status='FINITE_DOMAIN_TWO_PROBE_QUALIFICATION_NOT_ENTANGLEMENT_DISCOVERY',
                  sources=records, source_manifest_sha256=sha(SOURCES), parent_sha256=PARENT_SHA,
                  script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL), numerics_sha256=sha(NUMERICS),
                  versions=dict(numpy=np.__version__, scipy=scipy.__version__), requested_workers=workers,
                  radial=[r['metadata'] for r in rows], mode_payload_sha256=continuum.array_digest(archive),
                  controls=controls, kernel_checks=kernel_checks, results=results, refinements=refinements,
                  diagnostics=diagnostics, checks={k: bool(v) for k, v in checks.items()},
                  all_checks_pass=bool(all(checks.values())), entanglement_claim=False,
                  limitations=['Finite spectral squares, no full exact or string remainder certificate.',
                               'Time-ordered cutoff artifact is explicitly retained, not a physical causal signal.',
                               'No guarantee that this retained field is a closed quantum NS5/string sector.',
                               'Idealized Killing-time probe coupling, not a constructed experiment.',
                               'Zero-gap and classical surrogate controls are known consistency checks.'])
    return report, archive


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, choices=range(1, 33), default=32)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report, archive = calculate(args.workers)
    if args.verify:
        if report != json.loads(OUT.read_text()):
            raise AssertionError('Harvest report replay differs')
        with np.load(MODES, allow_pickle=False) as stored:
            if set(stored.files) != set(archive) or any(not np.array_equal(stored[k], v) for k, v in archive.items()):
                raise AssertionError('Harvest mode replay differs')
        print('Exact report and mode payload replay passed', flush=True)
    else:
        with MODES.open('xb') as stream:
            np.savez_compressed(stream, **archive)
        with OUT.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('checks', 'diagnostics', 'refinements')}, indent=2), flush=True)
    if not report['all_checks_pass']:
        raise AssertionError('Harvest qualification gate failed; artifacts retained')
