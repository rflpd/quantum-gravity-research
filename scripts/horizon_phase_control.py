#!/usr/bin/env python3
"""Phase-sensitive fixed-Rindler diagnostics, with a time-shift negative control."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request

import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma, zeta


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/horizon-phase-v1'
OUT = ROOT/'data/derived/horizon-phase-v1/report.json'
PROTOCOL = ROOT/'docs/horizon_phase_protocol_20260930.md'
SOURCES = {'phase': '1512.01554v1', 'time_shift': '1502.06692v1', 'worldsheet_route': '2104.07233v3'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    results = {}
    for name, version in SOURCES.items():
        path = RAW/(version+'.pdf')
        receipt = RAW/(version+'.json')
        if fetch and not path.exists():
            url = 'https://arxiv.org/pdf/'+version
            with urllib.request.urlopen(url, timeout=60) as response:
                content = response.read(8*1024*1024+1)
                resolved = response.url
            if not content.startswith(b'%PDF') or len(content)>8*1024*1024:
                raise ValueError('Unexpected primary source payload')
            RAW.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            receipt.write_text(json.dumps(dict(url=url, resolved_url=resolved,
                retrieved_utc=datetime.now(timezone.utc).isoformat(), bytes=len(content), sha256=sha(path)), indent=2)+'\n')
        metadata = json.loads(receipt.read_text())
        if sha(path)!=metadata['sha256'] or path.stat().st_size!=metadata['bytes']:
            raise ValueError('Source changed: '+version)
        results[name] = metadata
    return results


def string_phase(q, k):
    """Exact gamma phase after removing its linear low-frequency part."""
    x = q/k
    if abs(x)<.15:
        return float(sum(2*(-1)**(j+1)*zeta(2*j+1, 1)*x**(2*j+1)/(2*j+1) for j in range(1, 9)))
    return float(2*loggamma(1+1j*x).imag+2*np.euler_gamma*x)


def band_phase(q):
    x = (q-1)/.5
    return float(.4*np.exp(1-1/(1-x*x))) if abs(x)<1 else 0.


def integrate(function, maximum):
    points = [0., .15, .5, 1., 1.5, 2., 4., 8., 16., 24.]
    points = sorted(set([p for p in points if p<maximum]+[float(maximum)]))
    values = [quad(function, lo, hi, epsabs=1e-20, epsrel=3e-10, limit=200)
              for lo, hi in zip(points[:-1], points[1:])]
    return float(sum(v[0] for v in values)), float(sum(v[1] for v in values))


def kernels(phase, s, maximum=24.):
    def energy(q):
        return np.sin(phase(q)/2)**2/np.sinh(np.pi*q)**2

    def correlator(q):
        theta = phase(q)
        # This difference identity avoids cancellation when the phase is small.
        return -2*q*np.sin(theta/2)*np.sin(q*s+theta/2)/np.sinh(np.pi*q)

    b, be = integrate(energy, maximum)
    a, ae = integrate(correlator, maximum)
    btail = 2/(np.pi*np.expm1(2*np.pi*maximum))
    atail = 4*np.exp(-np.pi*maximum)*(maximum/np.pi+1/np.pi**2)/(1-np.exp(-2*np.pi*maximum))
    return dict(B=b, A=a, B_quad_error=be, A_quad_error=ae,
                B_tail_bound=float(btail), A_tail_bound=float(atail))


def vacuum_and_linear(s, alpha):
    integral, error = integrate(lambda q: q*np.cos(q*(s+alpha))/np.sinh(np.pi*q), 24.)
    expected = 1/(4*np.cosh((s+alpha)/2)**2)
    v1, v2 = -np.exp(s/2), np.exp(-s/2)
    kernel = integral/(4*np.pi*v1*v2)
    transformed = -np.exp(alpha)/(4*np.pi*(np.exp(alpha)*v1-v2)**2)
    naive = -1/(4*np.pi*(v1-v2)**2)
    return dict(s=s, alpha=alpha, integral=float(integral), analytic=float(expected),
                integral_error=abs(integral-expected), quad_error=error,
                pullback_error=float(abs(kernel-transformed)), naive_difference=float(kernel-naive))


def oscillator(q, theta, cutoff):
    z = np.exp(-np.pi*q)
    coefficients = z**np.arange(cutoff)*np.exp(1j*theta*np.arange(cutoff))
    coefficients /= np.linalg.norm(coefficients)
    state = np.diag(coefficients)
    left_lowered, right_raised = np.zeros_like(state), np.zeros_like(state)
    left_lowered[:-1, :] = np.sqrt(np.arange(1, cutoff))[:, None]*state[1:, :]
    right_raised[:, 1:] = np.sqrt(np.arange(1, cutoff))[None, :]*state[:, :-1]
    bstate = (left_lowered-z*right_raised)/np.sqrt(1-z*z)
    actual = float(np.vdot(bstate, bstate).real)
    expected = float(np.sin(theta/2)**2/np.sinh(np.pi*q)**2)
    return dict(q=q, theta=theta, cutoff=cutoff, occupation=actual,
                analytic=expected, error=abs(actual-expected))


def phase_closure(q, h, k, offset=0., slope=0.):
    def amplitude(x):
        return np.exp(1j*(string_phase(x, k)+offset+slope*x))
    return amplitude(q+h)*amplitude(q-h)/amplitude(q)**2


def calculate():
    metadata = sources()
    controls = [vacuum_and_linear(s, alpha) for s in (-2., -.4, 0., .8, 2.) for alpha in (-.7, .3, 1.1)]
    oscillators = [oscillator(q, theta, n) for q in (.3, .8, 1.7)
                   for theta in (0., .2, .7) for n in (16, 24)]
    rows = []
    for family in ('string', 'compact_band'):
        for k in ((5., 10., 20., 40.) if family=='string' else (None,)):
            phase = (lambda q: string_phase(q, k)) if family=='string' else band_phase
            for s in (-2., -.4, 0., .8, 2.):
                values = [kernels(phase, s, bound) for bound in (16., 24.)]
                rows.append(dict(family=family, k=k, s=s, cutoffs=[16, 24], values=values,
                                 B_change=abs(values[0]['B']-values[1]['B']),
                                 A_change=abs(values[0]['A']-values[1]['A'])))
    closures = []
    for k in (5., 10., 20., 40.):
        for q in (.5, 1., 2., 4.):
            original = phase_closure(q, .1, k)
            shifted = phase_closure(q, .1, k, -.2, .7)
            closures.append(dict(k=k, q=q, phase_second_difference=float(np.angle(original)),
                                 shift_error=float(abs(original-shifted))))
    b_limit = zeta(3, 1)**2/(378*np.pi)
    a_limit = -17*zeta(3, 1)**2/72
    asymptotic = []
    for row in rows:
        if row['family']=='string' and row['s']==0:
            k, result = row['k'], row['values'][-1]
            asymptotic.append(dict(k=k, k6B=k**6*result['B'], k6A=k**6*result['A'],
                relative_B_error=abs(k**6*result['B']/b_limit-1),
                relative_A_error=abs(k**6*result['A']/a_limit-1)))
    checks = dict(
        linear_pullback=max(max(x['integral_error'], x['pullback_error']) for x in controls)<1e-11,
        naive_linear_false_positive=max(abs(x['naive_difference']) for x in controls)>.001,
        oscillator=max(x['error'] for x in oscillators if x['cutoff']==24)<1e-11,
        kernel_refinement=all(row[field+'_change']<1e-16+1e-7*abs(row['values'][-1][field])
                              for row in rows for field in ('A', 'B')),
        affine_invariance=max(c['shift_error'] for c in closures)<1e-12,
        nontrivial_closure=min(c['phase_second_difference'] for c in closures)>0,
        large_k=asymptotic[-1]['relative_B_error']<.01 and asymptotic[-1]['relative_A_error']<.01,
        band_counterexample=all(row['values'][-1]['B']>0 and row['values'][-1]['A']<0
                                for row in rows if row['family']=='compact_band' and row['s']==0))
    return dict(status='PHASE_COHERENCE_AND_FIXED_BACKGROUND_REGULARITY_CONTROL',
                sources=metadata, script_sha256=sha(Path(__file__)), protocol_sha256=sha(PROTOCOL),
                numpy_version=np.__version__, linear_controls=controls, oscillators=oscillators,
                rows=rows, closures=closures, asymptotic=asymptotic,
                analytic_k6B=float(b_limit), analytic_k6A=float(a_limit),
                checks={key: bool(value) for key, value in checks.items()}, all_checks_pass=bool(all(checks.values())),
                limitations=['Local free chiral field and boost-diagonal state, not full string dynamics.',
                             'A nonzero subtraction is relative to fixed gluing; it is not an all-geometries singularity theorem.',
                             'Linear phase is explicitly removed by a coordinate pullback with the derivative Jacobian.',
                             'Exact reflection factor is imported; its identification with an entanglement phase is conditional.',
                             'No branch-count observable, experimental evidence or proof of many-worlds.',
                             'Worldsheet duality PDF archived as a next-route source, not reproduced.'])


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch-sources', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    sources(args.fetch_sources)
    result = calculate()
    if args.verify:
        if result!=json.loads(OUT.read_text()):
            raise AssertionError('Saved phase report differs')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        if OUT.exists():
            raise FileExistsError('Preserve the old report; use --verify')
        OUT.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('rows', 'oscillators', 'closures', 'linear_controls')}, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Phase gate failed; report retained')
