#!/usr/bin/env python3
"""Classical NS5 tensor-sector reduction and interaction-source qualification."""

import argparse
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import urllib.request

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/ns5-tensor-interaction-v1'
OUT = ROOT / 'data/derived/ns5-tensor-interaction-v1/report.json'
PROTOCOL = ROOT / 'docs/ns5_tensor_interaction_protocol_20260930.md'
PREVIOUS = ROOT / 'data/derived/cigar-channel-constraint-v1/report.json'
PREVIOUS_SHA = '81c4bd95b2bcc546ab98933729661e4269e076fd38a0d702c67f763ff011e547'
REDUCTION = ROOT / 'data/raw/cigar-channel-constraint-v1/hep-th_9207016v1.pdf'
REDUCTION_SHA = '0a224226d1cba0776906a52e4c78432fbb13d6d64478a7aaed0033ad2c9cc910'
SOURCE_IDS = ('hep-th/0107111v2', '1407.7511v1')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    if sha(PREVIOUS) != PREVIOUS_SHA or sha(REDUCTION) != REDUCTION_SHA:
        raise ValueError('Pinned prior evidence changed')
    records = []
    for source in SOURCE_IDS:
        filename = source.replace('/', '_')
        path, receipt = RAW / (filename+'.pdf'), RAW / (filename+'.json')
        url = 'https://arxiv.org/pdf/'+source
        if fetch and not path.exists():
            with urllib.request.urlopen(url, timeout=60) as response:
                data, resolved = response.read(5*1024**2+1), response.url
            if not data.startswith(b'%PDF') or len(data) > 5*1024**2:
                raise ValueError('Unexpected PDF payload')
            RAW.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
            record = dict(url=url, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                          retrieved_utc=datetime.now(timezone.utc).isoformat())
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
            raise ValueError('Source receipt mismatch')
        records.append(record)
    return dict(previous_sha256=PREVIOUS_SHA, reduction_sha256=REDUCTION_SHA, archived=records)


def clean(value):
    return sp.simplify(sp.trigsimp(value))


def diagonal_geometry(diagonal, coordinates):
    """Direct coordinate definition, independent of warped-product identities."""
    n = len(diagonal)
    gamma = {}
    for i in range(n):
        for j in range(n):
            for k in range(n):
                value = ((sp.diff(diagonal[i], coordinates[j]) if i == k else 0)
                         +(sp.diff(diagonal[i], coordinates[k]) if i == j else 0)
                         -(sp.diff(diagonal[j], coordinates[i]) if j == k else 0))/(2*diagonal[i])
                if value != 0:
                    gamma[i, j, k] = sp.simplify(value)
    connection = lambda i, j, k: gamma.get((i, j, k), sp.Integer(0))
    ricci = []
    for i in range(n):
        component = sum(sp.diff(connection(j, i, i), coordinates[j])
                        -sp.diff(connection(j, i, j), coordinates[i])
                        +sum(connection(j, i, i)*connection(k, j, k)
                             -connection(k, i, j)*connection(j, i, k) for k in range(n))
                        for j in range(n))
        ricci.append(component)
    scalar = clean(sum(value/metric for value, metric in zip(ricci, diagonal)))
    return scalar, ricci, connection


def selection_rule():
    q = sp.symbols('q', real=True)
    rotation = sp.Matrix([[0, -1], [1, 0]])
    generator = sp.diag(1, -1)
    metric = sp.diag(sp.exp(q), sp.exp(-q))
    return dict(proper_rotation=rotation.det() == 1,
                generator_flip=rotation*generator*rotation.T == -generator,
                metric_flip=rotation*metric*rotation.T == metric.subs(q, -q),
                odd_cubic_trace=str(sp.trace(generator**3)),
                even_quartic_trace=str(sp.trace(generator**4)),
                assumptions=['Zero flat-brane momenta and rotation-invariant background/state.',
                             'Every external tensor has the same chosen polarization.',
                             'Does not forbid mixed polarizations, q*q*metric, or even-point amplitudes.'])


@lru_cache(maxsize=1)
def reduction():
    t, r, chi, theta, psi = sp.symbols('t r chi theta psi', real=True)
    flat = sp.symbols('y0:5', real=True)
    length = sp.symbols('L', positive=True)
    a = sp.Function('A')(r)
    q, sigma, lam, phi = [sp.Function(name)(t, r) for name in ('q', 'sigma', 'lambda', 'phi')]
    coordinates = (t, r, *flat, chi, theta, psi)
    brane = [sp.exp(2*lam+q), sp.exp(2*lam-q)]+[sp.exp(2*lam)]*3
    sphere = [length**2*sp.exp(2*sigma), length**2*sp.exp(2*sigma)*sp.sin(chi)**2,
              length**2*sp.exp(2*sigma)*sp.sin(chi)**2*sp.sin(theta)**2]
    scalar, _, _ = diagonal_geometry([-a, sp.Integer(1), *brane, *sphere], coordinates)

    def dot(first, second):
        return -sp.diff(first, t)*sp.diff(second, t)/a+sp.diff(first, r)*sp.diff(second, r)

    def box(field):
        return -sp.diff(field, t, 2)/a+sp.diff(field, r, 2)+sp.diff(a, r)*sp.diff(field, r)/(2*a)

    base = -sp.diff(a, r, 2)/a+sp.diff(a, r)**2/(2*a*a)
    warped = (base+6*sp.exp(-2*sigma)/length**2-6*box(sigma)-10*box(lam)
              -12*dot(sigma, sigma)-30*dot(lam, lam)-30*dot(sigma, lam)-dot(q, q)/2)
    h_component = 2*length**2*sp.sin(chi)**2*sp.sin(theta)
    h_squared = clean(6*h_component**2/sp.prod(sphere))
    flux_expected = 24*sp.exp(-6*sigma)/length**2
    full_phi = phi+sp.Rational(3, 2)*sigma+sp.Rational(5, 2)*lam
    bulk = scalar+4*dot(full_phi, full_phi)-h_squared/12
    potential = (6*sp.exp(-2*sigma)-2*sp.exp(-6*sigma))/length**2
    expected = base+4*dot(phi, phi)-3*dot(sigma, sigma)-5*dot(lam, lam)-dot(q, q)/2+potential
    # Weighted divergence divided by the common exp(-2phi) measure.
    boundary = -6*box(sigma)-10*box(lam)+12*dot(phi, sigma)+20*dot(phi, lam)
    volume = sp.exp(5*lam+3*sigma)
    measure_error = clean(volume*sp.exp(-2*full_phi)-sp.exp(-2*phi))
    s = sp.symbols('sigma0', real=True)
    v = (6*sp.exp(-2*s)-2*sp.exp(-6*s))/length**2
    residuals = dict(direct_ricci=clean(scalar-warped), flux_norm=clean(h_squared-flux_expected),
                     shifted_measure=measure_error, reduced_action=clean(bulk-expected-boundary),
                     sphere_stationarity=sp.diff(v, s).subs(s, 0),
                     brane_volume_source=sp.diff(v, sp.symbols('lambda0')),
                     radius_mass=clean(-sp.diff(v, s, 2).subs(s, 0)/6-8/length**2))
    return dict(residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                reduced_lagrangian=str(expected), boundary_divergence=str(boundary),
                flux_squared=str(h_squared), potential_at_radius=str(v.subs(s, 0)),
                potential_second_derivative=str(sp.diff(v, s, 2).subs(s, 0)),
                breathing_mass_squared=str(8/length**2),
                qualification='Classical two-derivative singlet truncation; omitted sectors require stated symmetry restrictions')


def background_check():
    t, r = sp.symbols('t r', real=True)
    length = sp.symbols('L', positive=True)
    diagonal = [-length**2*sp.tanh(r)**2, length**2]
    scalar, ricci, connection = diagonal_geometry(diagonal, (t, r))
    phi = -sp.log(sp.cosh(r))
    metric_errors = []
    for a, coord in enumerate((t, r)):
        hessian = sp.diff(phi, coord, 2)-sum(connection(c, a, a)*sp.diff(phi, cc) for c, cc in enumerate((t, r)))
        metric_errors.append(clean(ricci[a]+2*hessian))
    gradient = sp.diff(phi, r)**2/length**2
    laplacian = sp.diff(sp.tanh(r)*sp.diff(phi, r), r)/(length**2*sp.tanh(r))
    dilaton = clean(scalar+4*laplacian-4*gradient+4/length**2)
    return dict(metric_residuals=[str(value) for value in metric_errors],
                dilaton_residual=str(dilaton), all_zero=all(value == 0 for value in metric_errors+[dilaton]))


def vertex_and_ward():
    a = sp.symbols('A', positive=True)
    epsilon, h00, h01, h11, delta_phi, v0, v1 = sp.symbols('epsilon h00 h01 h11 delta_phi v0 v1', real=True)
    metric = sp.diag(-a, 1)
    h = sp.Matrix([[h00, h01], [h01, h11]])
    perturbed = metric+epsilon*h
    gradient = sp.Matrix([v0, v1])
    density = -sp.sqrt(-perturbed.det())*sp.exp(-2*epsilon*delta_phi)*(gradient.T*perturbed.inv()*gradient)[0]/2
    actual = clean(sp.diff(density, epsilon).subs(epsilon, 0)/sp.sqrt(a))
    inverse = metric.inv()
    h_up = inverse*h*inverse
    expected = (gradient.T*(h_up-sp.trace(inverse*h)*inverse/2+2*delta_phi*inverse)*gradient)[0]/2
    t, r = sp.symbols('t r', real=True)
    af = sp.Function('A')(r)
    q, phi = sp.Function('q')(t, r), sp.Function('phi')(t, r)
    coords = (t, r)
    inv = sp.diag(-1/af, 1)
    base_metric = sp.diag(-af, 1)
    dq = sp.Matrix([sp.diff(q, x) for x in coords])
    raised = inv*dq
    w = sp.exp(-2*phi)
    kinetic = (dq.T*raised)[0]
    mixed = w*(raised*dq.T-sp.eye(2)*kinetic/2)
    contravariant = w*(raised*raised.T-inv*kinetic/2)
    eom = sum(sp.diff(sp.sqrt(af)*w*raised[i], x) for i, x in enumerate(coords))/sp.sqrt(af)
    j_phi = w*kinetic
    residuals = []
    for b, coord in enumerate(coords):
        divergence = sum(sp.diff(sp.sqrt(af)*mixed[i, b], x) for i, x in enumerate(coords))/sp.sqrt(af)
        divergence -= sum(sp.diff(base_metric[i, j], coord)*contravariant[i, j] for i in range(2) for j in range(2))/2
        residuals.append(clean(divergence-j_phi*sp.diff(phi, coord)-eom*sp.diff(q, coord)))
    b = sp.symbols('b', positive=True)
    counter_q, counter_phi = sp.exp(2*b*r), b*r
    counter_eom = sp.diff(sp.exp(-2*counter_phi)*sp.diff(counter_q, r), r)
    omitted_source = clean(sp.exp(-2*counter_phi)*sp.diff(counter_q, r)**2*sp.diff(counter_phi, r))
    error = clean(actual-expected)
    return dict(vertex=str(actual), vertex_error=str(error),
                ward_residuals=[str(value) for value in residuals],
                counterexample_eom=str(counter_eom), omitted_dilaton_source=str(omitted_source),
                omitted_source_at_b1_r0=str(omitted_source.subs({b: 1, r: 0})),
                all_zero=error == 0 and all(value == 0 for value in residuals) and counter_eom == 0)


def calculate():
    metadata = sources()
    selection, reduced, background, vertex = selection_rule(), reduction(), background_check(), vertex_and_ward()
    checks = dict(selection=all(selection[key] for key in ('proper_rotation', 'generator_flip', 'metric_flip')),
                  odd_even=selection['odd_cubic_trace'] == '0' and selection['even_quartic_trace'] == '2',
                  reduction=reduced['all_zero'], background=background['all_zero'],
                  vertex_and_ward=vertex['all_zero'], missing_source_control=vertex['omitted_source_at_b1_r0'] == '4')
    return dict(status='CLASSICAL_NS5_TENSOR_INTERACTION_STRUCTURE_NOT_FOUR_POINT_AMPLITUDE',
                script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                sympy_version=sp.__version__, sources=metadata, selection=selection,
                reduction=reduced, background=background, vertex=vertex, checks=checks,
                all_checks_pass=all(checks.values()),
                limitations=['No full alpha-prime corrected or interacting worldsheet amplitude.',
                             'No gauge-fixed coupled propagator, boundary action or connected four-point result.',
                             'Truncation restricted to translation-invariant flat directions and sphere singlets with fixed magnetic flux.',
                             'Large k and small tip coupling do not alone bound all local collision energies.',
                             'No entanglement prediction, global-state preparation, thermal-stability or many-worlds claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved tensor interaction report differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: result[key] for key in ('checks', 'selection', 'background', 'vertex')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Interaction qualification failed; report retained')
