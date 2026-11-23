#!/usr/bin/env python3
"""Conditional thermal-port information for a finite-band cigar phase probe."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np
import scipy
from scipy.special import loggamma, zeta


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/cigar-packet-information-v1'
OUT = ROOT / 'data/derived/cigar-packet-information-v1/report.json'
PROTOCOL = ROOT / 'docs/cigar_packet_information_protocol_20260930.md'
STRING_SOURCE = ROOT / 'data/raw/horizon-phase-v1/2104.07233v3.pdf'
STRING_SHA = '626d8199d697229af37dd00ee027b8bd3c6b63edaa4b02b9cd093435d84a1e81'
URL = 'https://arxiv.org/pdf/2608.18162v1'
BANDS = ((.1, .5), (.3, 1.), (.8, 1.8))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    if sha(STRING_SOURCE) != STRING_SHA:
        raise ValueError('Cigar source changed')
    path, receipt = RAW / '2608.18162v1.pdf', RAW / '2608.18162v1.json'
    if fetch and not path.exists():
        with urllib.request.urlopen(URL, timeout=60) as response:
            data = response.read(5*1024**2+1)
            resolved = response.url
        if not data.startswith(b'%PDF') or len(data) > 5*1024**2:
            raise ValueError('Unexpected source payload')
        RAW.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
        record = dict(url=URL, resolved_url=resolved, bytes=len(data), sha256=sha(path),
                      retrieved_utc=datetime.now(timezone.utc).isoformat())
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if sha(path) != record['sha256'] or path.stat().st_size != record['bytes']:
        raise ValueError('Channel source changed')
    return dict(cigar_sha256=STRING_SHA, channel_prior_art=record)


def mode(energy, k):
    energy = np.asarray(energy, dtype=float)
    if k <= 2 or np.any(energy <= 0):
        raise ValueError('Require k>2 and positive energy')
    p = energy*np.sqrt((k-2)/k)/2
    j = .5+1j*p
    h = 1-1/(4*(k-2))
    z = energy/np.sqrt(k*(k-2))
    perturbative = np.exp(2j*p*np.log(4)+loggamma(-2j*p)-loggamma(2j*p)
        +2*(loggamma(.5+1j*(p+energy/2))-loggamma(.5+1j*(energy/2-p))))
    factor = np.exp(loggamma(1-1j*z)-loggamma(1+1j*z))
    eta = (np.cosh(np.pi*(energy/2-p))/np.cosh(np.pi*(energy/2+p)))**2
    thermal = 1/np.expm1(2*np.pi*energy)
    return dict(p=p, h=h, z=z, R=perturbative*factor, factor=factor,
                eta=eta, thermal=thermal, on_shell=-j*(j-1)/(k-2)-energy**2/(4*k)+h)


def residual_phase(energy, k):
    """Subtract only the known affine gamma term, before nuisance projection."""
    z = np.asarray(energy, dtype=float)/np.sqrt(k*(k-2))
    result = -2*loggamma(1+1j*z).imag-2*np.euler_gamma*z
    small = np.abs(z) < .15
    series = sum(-2*(-1)**(m+1)*zeta(2*m+1, 1)*z**(2*m+1)/(2*m+1)
                 for m in range(1, 9))
    return np.where(small, series, result)


def packet(band, order):
    lo, hi = band
    if lo <= 0 or hi <= lo:
        raise ValueError('Packet needs ordered positive endpoints')
    x, weights = np.polynomial.legendre.leggauss(order)
    energy = (hi+lo)/2+(hi-lo)*x/2
    probability = weights*np.exp(-1/(1-x*x))*(hi-lo)/2
    probability /= probability.sum()
    return energy, probability


def project_affine(energy, weights, signal):
    total = weights.sum()
    mean = np.dot(weights, energy)/total
    scale = np.sqrt(np.dot(weights, (energy-mean)**2)/total)
    if not total > 0 or not scale > 0:
        raise ValueError('Projection requires positive weight and energy variance')
    design = np.column_stack((np.ones_like(energy), (energy-mean)/scale))
    coeff, _, _, _ = np.linalg.lstsq(np.sqrt(weights)[:, None]*design,
                                    np.sqrt(weights)*signal, rcond=None)
    residual = signal-design@coeff
    return dict(information=float(4*np.dot(weights, residual**2)),
                residual=residual, intercept=float(coeff[0]-coeff[1]*mean/scale),
                slope=float(coeff[1]/scale), total_weight=float(total))


def evaluate(k, band, order):
    energy, probability = packet(band, order)
    data = mode(energy, k)
    theta = residual_phase(energy, k)
    weight = probability*data['eta']/(2*data['thermal']+1)
    fitted = project_affine(energy, weight, theta)
    shifted = project_affine(energy, weight, theta+.3-.7*energy)
    raw = project_affine(energy, weight, -2*loggamma(1+1j*data['z']).imag)
    no_loss = project_affine(energy, probability/(2*data['thermal']+1), theta)
    no_thermal = project_affine(energy, probability*data['eta'], theta)
    info = fitted['information']
    n_out = data['eta']*data['thermal']+(1-data['eta'])*data['thermal']
    return dict(k=k, band=list(band), order=order, information_per_incident=info,
                reflected_fraction=float(np.dot(probability, data['eta'])),
                input_mean_energy=float(np.dot(probability, energy)),
                no_loss_information=no_loss['information'], no_thermal_information=no_thermal['information'],
                nuisance_intercept=fitted['intercept'], nuisance_slope=fitted['slope'],
                affine_invariance_relative_error=abs(shifted['information']/info-1),
                analytic_linear_removal_relative_error=abs(raw['information']/info-1),
                flux_error=float(np.max(np.abs(np.abs(data['R'])**2-data['eta']))),
                string_modulus_error=float(np.max(np.abs(np.abs(data['factor'])-1))),
                on_shell_error=float(np.max(np.abs(data['on_shell']-1))),
                equilibrium_error=float(np.max(np.abs(n_out-data['thermal']))),
                absorption_valid=bool(np.all((data['eta'] >= 0) & (data['eta'] <= 1))))


def fock_information(n, cutoff):
    ratio = n/(n+1)
    probabilities = ratio**np.arange(cutoff)
    probabilities /= probabilities.sum()
    lowering = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    generator = lowering.T-lowering
    density = np.diag(probabilities)
    derivative = generator@density-density@generator
    denominator = probabilities[:, None]+probabilities[None, :]
    terms = np.divide(2*np.abs(derivative)**2, denominator,
                      out=np.zeros_like(denominator), where=denominator > 0)
    expected = 4/(2*n+1)
    return dict(n=n, cutoff=cutoff, actual=float(terms.sum()), expected=expected,
                relative_error=float(abs(terms.sum()/expected-1)))


def calculate():
    metadata = sources()
    rows = [evaluate(k, band, order) for k in (4., 5., 8.) for band in BANDS for order in (128, 256)]
    refinements = [abs(rows[i]['information_per_incident']/rows[i+1]['information_per_incident']-1)
                   for i in range(0, len(rows), 2)]
    fock = [fock_information(n, cutoff) for n in (0., .1, 1., 2.) for cutoff in (48, 96)]
    energy, prob = packet(BANDS[1], 256)
    limit_weight = prob/np.cosh(np.pi*energy)**2*np.tanh(np.pi*energy)
    cubic = project_affine(energy, limit_weight, energy**3)['information']/4
    coefficient = 16*zeta(3, 1)**2*cubic/9
    large_k = []
    for k in (80., 160., 320.):
        row = evaluate(k, BANDS[1], 256)
        scaled = k**6*row['information_per_incident']
        large_k.append(dict(k=k, scaled_information=scaled, coefficient=float(coefficient),
                            relative_error=abs(scaled/coefficient-1)))
    discrete = []
    for energies in (np.array([.2, .8]), np.array([.2, .5, .8])):
        weights = np.ones(len(energies))/len(energies)
        fit = project_affine(energies, weights, residual_phase(energies, 5.))
        discrete.append(dict(energies=energies.tolist(), information=fit['information']))
    density = np.diag([.2, .3, .5]).astype(complex)
    phases = np.diag(np.exp(1j*residual_phase(np.array([.2, .5, .8]), 5.)))
    diagonal_error = float(np.max(np.abs(phases@density@phases.conj().T-density)))
    central = [dict(k=k, internal_c=24-6/(k-2), internal_h=1-1/(4*(k-2)),
                    total_c=2+6/(k-2)+24-6/(k-2)) for k in (4, 5, 8)]
    checks = dict(
        flux_and_shell=max(row[key] for row in rows for key in
                           ('flux_error', 'string_modulus_error', 'on_shell_error', 'equilibrium_error')) < 1e-11,
        absorption=all(row['absorption_valid'] for row in rows),
        refinement=max(refinements) < 1e-6,
        nuisance=max(row['affine_invariance_relative_error'] for row in rows) < 1e-7,
        linear_reference=max(row['analytic_linear_removal_relative_error'] for row in rows) < 1e-7,
        fock=max(row['relative_error'] for row in fock if row['cutoff'] == 96) < 1e-11,
        noise_and_loss=all(row['information_per_incident'] <= row[key]*(1+1e-12)
                           for row in rows for key in ('no_loss_information', 'no_thermal_information')),
        two_frequencies=discrete[0]['information'] < 1e-28,
        three_frequencies=discrete[1]['information'] > 1e-10,
        dephased=diagonal_error < 1e-14,
        asymptotic=large_k[-1]['relative_error'] < .05,
        central_charge=all(abs(row['total_c']-26) < 1e-12 for row in central),
    )
    return dict(status='CONDITIONAL_CIGAR_THERMAL_PORT_PHASE_INFORMATION', sources=metadata,
                script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                numpy_version=np.__version__, scipy_version=scipy.__version__, rows=rows,
                refinements=refinements, fock=fock, large_k=large_k,
                discrete=discrete, dephased_error=diagonal_error, central_charge=central,
                checks={key: bool(value) for key, value in checks.items()},
                all_checks_pass=bool(all(checks.values())),
                limitations=['Exact amplitude embedded in an assumed passive Gaussian probe channel.',
                             'Exterior equilibrium port data, not a constructed global string HH state.',
                             'Bosonic background instability and missing detector/backreaction model.',
                             'Local statistical interpolation, not a family of consistent deformed CFTs.',
                             'Per incident excess quanta; reference apparatus and timing resources excluded.',
                             'Large-k continuation lacks the explicit free-boson internal completion used at k=4,5,8.',
                             'No novel-physics, empirical discovery or many-worlds claim.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-source', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    sources(args.fetch_source)
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Saved packet information differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('rows', 'fock')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Packet gate failed; receipt retained')
