#!/usr/bin/env python3
"""Quadratic action and conditional phase/entanglement consistency checks."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.linalg import block_diag
import sympy as sp

import superstring_probe_gate as probe


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/cigar-channel-constraint-v1'
OUT = ROOT / 'data/derived/cigar-channel-constraint-v1/report.json'
PROTOCOL = ROOT / 'docs/cigar_channel_constraint_protocol_20260930.md'
PREVIOUS = ROOT / 'data/derived/superstring-probe-v1/report.json'
PREVIOUS_SHA = '4865e6cca97d5c45e2eaf28471d39479bc386956bdf67f0be2f12083d757f881'
SOURCE_IDS = ('hep-th/9207016v1', '0802.0235v1', '1405.1097v3')
ENERGIES = np.array(probe.ENERGIES)
PACKET = np.full(4, .5)


def sources(fetch=False):
    if probe.sha(PREVIOUS) != PREVIOUS_SHA:
        raise ValueError('Previous probe report changed')
    records = []
    for source in SOURCE_IDS:
        filename = source.replace('/', '_')
        path, receipt = RAW / (filename+'.pdf'), RAW / (filename+'.json')
        url = 'https://arxiv.org/pdf/'+source
        if fetch and not path.exists():
            with urllib.request.urlopen(url, timeout=60) as response:
                data, resolved = response.read(5*1024**2+1), response.url
            if not data.startswith(b'%PDF') or len(data) > 5*1024**2:
                raise ValueError('Unexpected source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=probe.sha(path),
                          retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if probe.sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
            raise ValueError('Archived source changed')
        records.append(record)
    return dict(previous_sha256=PREVIOUS_SHA, archived=records)


def action_derivation():
    t, r, y, z = sp.symbols('t r y z', real=True)
    coords = (t, r, y, z)
    a, q = sp.Function('A')(r), sp.Function('q')(t, r)
    diagonal = (-a, sp.Integer(1), sp.exp(q), sp.exp(-q))
    gamma = {}
    for i in range(4):
        for j in range(4):
            for k in range(4):
                value = ((sp.diff(diagonal[i], coords[j]) if i == k else 0)
                         +(sp.diff(diagonal[i], coords[k]) if i == j else 0)
                         -(sp.diff(diagonal[j], coords[i]) if j == k else 0))/(2*diagonal[i])
                gamma[i, j, k] = sp.simplify(value)
    ricci = 0
    for i in range(4):
        component = sum(sp.diff(gamma[j, i, i], coords[j])-sp.diff(gamma[j, i, j], coords[i])
                        +sum(gamma[j, i, i]*gamma[k, j, k]-gamma[k, i, j]*gamma[j, i, k]
                             for k in range(4)) for j in range(4))
        ricci += component/diagonal[i]
    ricci = sp.simplify(ricci)
    base = -sp.diff(a, r, 2)/a+sp.diff(a, r)**2/(2*a*a)
    kinetic = (sp.diff(q, t)**2/a-sp.diff(q, r)**2)/2
    internal = sp.diag(sp.exp(q), sp.exp(-q))
    reduced = sum(sign*sp.trace(internal.inv().diff(coord)*internal.diff(coord))/4
                  for coord, sign in ((t, -1/a), (r, sp.Integer(1))))
    x = sp.symbols('x', real=True)
    u = sp.Function('u')(t, x)
    f = sp.exp(2*x)/(1+sp.exp(2*x))
    potential = 2*f-f*f
    raw = (sp.diff(u, t)**2-(sp.diff(u, x)-f*u)**2)/2
    canonical = (sp.diff(u, t)**2-sp.diff(u, x)**2-potential*u*u)/2
    v, e = sp.Function('v')(t, x), sp.symbols('E', real=True)
    wronskian = u*sp.diff(v, x)-sp.diff(u, x)*v
    flux = sp.diff(wronskian, x).subs({sp.diff(u, x, 2): (potential-e*e)*u,
                                     sp.diff(v, x, 2): (potential-e*e)*v})
    residuals = dict(ricci=sp.simplify(ricci-base-kinetic),
                     reduction=sp.simplify(reduced-kinetic),
                     determinant=sp.simplify(internal.det()-1),
                     canonical_boundary=sp.simplify(raw-canonical-sp.diff(f*u*u/2, x)),
                     flux=sp.simplify(flux),
                     potential_positive_identity=sp.simplify(1-potential-(1-f)**2))
    return dict(residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                ricci=str(ricci), kinetic=str(kinetic),
                scope='Two-derivative quadratic probe only; no interacting or global-state completion')


def complex_block(value):
    return np.array([[value.real, -value.imag], [value.imag, value.real]])


def omega(modes):
    return np.kron(np.eye(modes), np.array([[0., 1.], [-1., 0.]]))


def symplectic_spectrum(cov):
    values, vectors = np.linalg.eigh(cov)
    if values.min() <= 0:
        raise ValueError('Covariance must be positive definite')
    root = (vectors*np.sqrt(values))@vectors.T
    n = len(cov)//2
    return np.linalg.eigvalsh(1j*root@omega(n)@root)[n:]


def log_negativity(cov):
    transpose = np.eye(len(cov))
    transpose[1, 1] = -1
    eigenvalues = symplectic_spectrum(transpose@cov@transpose)
    return float(np.maximum(0, -np.log2(2*eigenvalues)).sum())


def input_covariance(squeezing, packet):
    packet = np.asarray(packet, dtype=float)
    if packet.ndim != 1 or not np.isclose(packet@packet, 1., atol=1e-13, rtol=0):
        raise ValueError('Require a normalized real packet')
    a, c = np.cosh(2*squeezing)/2, np.sinh(2*squeezing)/2
    cov = np.eye(2*(len(packet)+1))/2
    cov[:2, :2] = a*np.eye(2)
    cov[2:, 2:] += (a-.5)*np.kron(np.outer(packet, packet), np.eye(2))
    for i, value in enumerate(packet):
        block = c*value*np.diag([1., -1.])
        cov[:2, 2+2*i:4+2*i] = block
        cov[2+2*i:4+2*i, :2] = block
    return cov


def apply_channel(cov, reflection, occupation, environment_squeezing=0.):
    reflection, occupation = np.asarray(reflection), np.asarray(occupation)
    eta = abs(reflection)**2
    if (len(occupation) != len(reflection) or np.any(occupation < 0)
            or np.any(eta > 1+1e-14)):
        raise ValueError('Invalid passive channel parameters')
    x = block_diag(np.eye(2), *(complex_block(value) for value in reflection))
    noise = np.diag(np.exp([2*environment_squeezing, -2*environment_squeezing]))
    y = block_diag(np.zeros((2, 2)), *((1-power)*(n+.5)*noise for power, n in zip(eta, occupation)))
    return x@cov@x.T+y


def two_mode_negativity(eta, occupation, squeezing):
    a = np.cosh(2*squeezing)/2
    b = eta*a+(1-eta)*(occupation+.5)
    c = np.sqrt(eta)*np.sinh(2*squeezing)/2
    nu = (a+b-np.sqrt((a-b)**2+4*c*c))/2
    return float(max(0., -np.log2(2*nu)))


def detector_covariance(cov, packet):
    if not np.isclose(np.vdot(packet, packet), 1., atol=1e-13, rtol=0):
        raise ValueError('Detector packet must be normalized')
    projection = np.zeros((4, len(cov)))
    projection[:2, :2] = np.eye(2)
    for i, value in enumerate(packet):
        projection[2:, 2+2*i:4+2*i] = complex_block(value.conjugate())
    return projection@cov@projection.T


def closure_vector(energies):
    design = np.column_stack((np.ones(len(energies)), energies, probe.momentum(energies)))
    u, _, _ = np.linalg.svd(design, full_matrices=True)
    c = u[:, -1]
    if c[-1] < 0:
        c = -c
    return c, float(np.max(abs(c@design)))


def anomalous_correlations(cov):
    return np.array([.5*(cov[0, j]-cov[1, j+1]+1j*(cov[0, j+1]+cov[1, j]))
                     for j in range(2, len(cov), 2)])


def evaluate(k, squeezing, environment):
    reflection = np.array([probe.amplitudes(e)[0] for e in ENERGIES])
    eta = abs(reflection)**2
    theta = probe.phase(ENERGIES, k)
    occupations = dict(vacuum=np.zeros(4), hawking=1/np.expm1(2*np.pi*ENERGIES),
                       entanglement_breaking=eta/(1-eta)+.1)[environment]
    initial = input_covariance(squeezing, PACKET)
    geometric = apply_channel(initial, reflection, occupations)
    exact = apply_channel(initial, reflection*np.exp(1j*theta), occupations)
    rotation = block_diag(np.eye(2), *(complex_block(np.exp(1j*t)) for t in theta))
    c, null_error = closure_vector(ENERGIES)
    calibrated = anomalous_correlations(exact)/(reflection*PACKET*np.sinh(2*squeezing)/2)
    measured = float(c@np.unwrap(np.angle(calibrated)))
    expected = float(c@theta)
    reference = .3-.07*ENERGIES+.11*probe.momentum(ENERGIES)
    shifted = float(c@np.unwrap(np.angle(calibrated*np.exp(1j*reference))))
    receiver_contamination = float(c@np.unwrap(np.angle(calibrated*np.exp(.04j*c))))
    geometric_negativity, exact_negativity = log_negativity(geometric), log_negativity(exact)
    row = dict(k=k, squeezing=squeezing, environment=environment,
               covariance_rotation_error=float(np.max(abs(exact-rotation@geometric@rotation.T))),
               physicality_min_eigenvalue=float(np.linalg.eigvalsh(exact+.5j*omega(5)).min()),
               geometric_negativity=geometric_negativity, exact_negativity=exact_negativity,
               negativity_difference=abs(exact_negativity-geometric_negativity),
               phase_closure=measured, phase_closure_expected=expected,
               phase_closure_error=abs(measured-expected), reference_error=abs(shifted-measured),
               receiver_contamination=receiver_contamination-measured,
               reference_null_error=null_error)
    if environment == 'vacuum':
        eta_eff = float(np.dot(PACKET**2, eta))
        geometric_packet = reflection*PACKET/np.sqrt(eta_eff)
        exact_packet = geometric_packet*np.exp(1j*theta)
        fixed = detector_covariance(exact, geometric_packet)
        matched = detector_covariance(exact, exact_packet)
        eta_fixed = float(eta_eff*abs(np.dot(PACKET**2*eta/eta_eff, np.exp(1j*theta)))**2)
        eta_from_cov = float((np.trace(fixed[2:, 2:])/2-.5)/np.sinh(squeezing)**2)
        fixed_negativity, matched_negativity = log_negativity(fixed), log_negativity(matched)
        row['detector'] = dict(eta_eff=eta_eff, eta_fixed=eta_fixed, eta_from_covariance=eta_from_cov,
                               eta_error=abs(eta_fixed-eta_from_cov), fixed_negativity=fixed_negativity,
                               matched_negativity=matched_negativity,
                               full_mode_negativity=exact_negativity,
                               fixed_formula_error=abs(fixed_negativity-two_mode_negativity(eta_fixed, 0., squeezing)),
                               matched_formula_error=abs(matched_negativity-two_mode_negativity(eta_eff, 0., squeezing)),
                               matched_full_error=abs(matched_negativity-exact_negativity))
    return row


def calculate():
    metadata, action = sources(), action_derivation()
    rows = [evaluate(k, s, environment) for k in (2, 4, 8) for s in (.4, .8)
            for environment in ('vacuum', 'hawking', 'entanglement_breaking')]
    eta = float(probe.amplitudes(1.2)[1])
    threshold = eta/(1-eta)
    single = []
    initial = input_covariance(.8, [1.])
    for scale in (0., .5, 1., 2.):
        n = scale*threshold
        covariance = apply_channel(initial, [np.sqrt(eta)], [n])
        actual, expected = log_negativity(covariance), two_mode_negativity(eta, n, .8)
        single.append(dict(occupation=n, threshold_scale=scale, added_occupation=(1-eta)*n,
                           negativity=actual, analytic_negativity=expected, error=abs(actual-expected)))
    reflection = np.array([probe.amplitudes(e)[0] for e in ENERGIES])
    theta = probe.phase(ENERGIES, 4)
    rotation = block_diag(np.eye(2), *(complex_block(np.exp(1j*t)) for t in theta))
    initial = input_covariance(.8, PACKET)
    squeezed_geo = apply_channel(initial, reflection, np.zeros(4), .3)
    squeezed_exact = apply_channel(initial, reflection*np.exp(1j*theta), np.zeros(4), .3)
    squeezed_error = float(np.max(abs(squeezed_exact-rotation@squeezed_geo@rotation.T)))
    closure, null_error = closure_vector(ENERGIES)
    coherent = reflection*np.exp(1j*theta)*PACKET
    coherent_closure = float(closure@np.unwrap(np.angle(coherent/(reflection*PACKET))))
    detectors = [r['detector'] for r in rows if 'detector' in r]
    checks = dict(action=action['all_zero'],
                  physicality=min(r['physicality_min_eigenvalue'] for r in rows) >= -1e-11,
                  local_rotation=max(r['covariance_rotation_error'] for r in rows) < 1e-12,
                  entanglement_invariance=max(r['negativity_difference'] for r in rows) < 1e-10,
                  closure=max(r['phase_closure_error'] for r in rows) < 1e-11,
                  references=max(r['reference_error'] for r in rows) < 1e-11 and null_error < 1e-12,
                  detector_dispersion_degeneracy=max(abs(r['receiver_contamination']-.04) for r in rows) < 1e-11,
                  same_reflection_different_entanglement=all(r['exact_negativity'] > 1e-3 for r in rows if r['environment'] == 'vacuum') and all(r['exact_negativity'] < 1e-11 for r in rows if r['environment'] == 'entanglement_breaking'),
                  thermal_threshold=all(r['negativity'] > 1e-4 if r['threshold_scale'] < 1 else r['negativity'] < 1e-11 for r in single),
                  independent_two_mode=max(r['error'] for r in single) < 1e-11,
                  detector_projection=max(d['eta_error'] for d in detectors) < 1e-12,
                  detector_entanglement=max(max(d[key] for key in ('fixed_formula_error', 'matched_formula_error', 'matched_full_error')) for d in detectors) < 1e-10,
                  fixed_detector_loses=all(d['eta_fixed'] < d['eta_eff'] and d['fixed_negativity'] < d['matched_negativity'] for d in detectors),
                  broken_noise_assumption=squeezed_error > 1e-6,
                  classical_phase_control=abs(coherent_closure-float(closure@theta)) < 1e-12)
    return dict(status='CONDITIONAL_PHASE_LOCAL_UNITARY_CONSTRAINT_NOT_NEW_PHYSICS',
                sources=metadata, script_sha256=probe.sha(Path(__file__)),
                imported_probe_script_sha256=probe.sha(Path(probe.__file__)),
                protocol_sha256=probe.sha(PROTOCOL),
                versions=dict(numpy=np.__version__, scipy=scipy.__version__, sympy=sp.__version__),
                action=action, rows=rows, single_mode_threshold=single,
                closure_vector=closure.tolist(), coherent_phase_closure=coherent_closure,
                squeezed_environment=dict(rotation_failure=squeezed_error,
                                          geometric_negativity=log_negativity(squeezed_geo),
                                          exact_negativity=log_negativity(squeezed_exact)),
                checks={key: bool(value) for key, value in checks.items()}, all_checks_pass=bool(all(checks.values())),
                limitations=['Stationary quadratic probe action, not full interacting string dynamics.',
                             'Exact string phase inserted in a conditional independent thermal-port channel.',
                             'No constructed globally regular vacuum, stable NS5 equilibrium, or finite-time preparation.',
                             'Discrete modes are algebraic narrow-bin surrogates, not finite packets with proven durations.',
                             'Local phase-unwrapped closure assumes input and detector calibration apart from three offsets.',
                             'A phase-sensitive correlation is not itself proof of entanglement or quantum gravity.',
                             'No quantum capacity, empirical detection, or many-worlds interpretation established.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved channel report differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'closure_vector', 'single_mode_threshold', 'squeezed_environment')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Channel checks failed; report retained')
