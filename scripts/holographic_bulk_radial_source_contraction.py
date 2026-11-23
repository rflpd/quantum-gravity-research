"""Actual-source uniform metric contraction with explicit radial covariance."""
import argparse
import json
import numpy as np
from scipy.special import erfcx
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP, cap_filter

OUT = ROOT/'data/derived/holographic-bulk-radial-source-contraction-v1/report.json'


def covariance(k, epsilon):
    return np.pi/epsilon/(1+epsilon*k)**2


def finite_part(k, epsilon):
    return -np.pi*k*(2+epsilon*k)/(1+epsilon*k)**2


def grid(edges, orders):
    nodes, weights = [], []
    for low, high, order in zip(edges[:-1], edges[1:], orders):
        x, w = leggauss(order)
        nodes.extend(low+(x+1)*(high-low)/2)
        weights.extend(w*(high-low)/2)
    return np.array(nodes), np.array(weights)


def power(q, ell, source, transition):
    _, b, sw = source_grid(source, 2*source)
    b = -np.abs(b)
    a = (-GAP-b)/ell
    full = np.exp(-1j*q[:, None]*b-.5*ell**2*q[:, None]**2)
    tail = .5*np.exp(-a*a/2+1j*q[:, None]*GAP)*erfcx((a+1j*ell*q[:, None])/np.sqrt(2))
    y, w = grid((-GAP, -GAP/2), (transition,))
    gaussian = np.exp(-(y[:, None]-b)**2/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
    h = full-tail+(np.exp(-1j*q[:, None]*y)*(w*cap_filter(y)))@gaussian
    return abs(h)**2@sw


def calculate(fine=False):
    source = 64 if fine else 48
    q, wq = grid((0., 1., 16., 48., 128.), (24, 80, 80, 80) if fine else (16, 64, 64, 64))
    k, wk = grid((0., 1., 48.), (32, 128) if fine else (24, 96))
    p = np.hypot(k[:, None], q[None, :])
    # Both caps and both even momentum halves: factor eight.
    weights = 8*np.outer(wk, wq)/(2*np.pi)**2
    step = 1e-4
    ell = .16
    spectra = []
    for sigma in (-step, 0., step):
        length = ell*np.exp(-sigma)
        spectra.append(np.exp(-length**2*k[:, None]**2)*power(q, length, source, 192 if fine else 128))
    low, base, high = spectra
    heat_spectrum = (high-low)/(2*step)
    def trace(spectrum, operator):
        return float(np.sum(weights*spectrum*operator))
    heat_identity = trace(heat_spectrum, 1.)
    rows = []
    for epsilon in (.08, .04, .02):
        C = covariance(p, epsilon)
        Cp = finite_part(p, epsilon)
        scale_derivative = 2*np.pi*p/(1+epsilon*p)**3
        T = trace(base, C)
        heat = trace(heat_spectrum, C)
        explicit = heat+2*T
        cov_response = trace(base, scale_derivative)-2*T
        contact = np.pi/epsilon*heat_identity
        response = -(trace(heat_spectrum, Cp)+trace(base, scale_derivative))/np.sqrt(2)
        finite = -(trace(high, finite_part(np.exp(-step)*p, epsilon))-
                   trace(low, finite_part(np.exp(step)*p, epsilon)))/(2*step*np.sqrt(2))
        assembled = -(explicit+cov_response-contact)/np.sqrt(2)
        rows.append(dict(epsilon=epsilon, trace=T, explicit_source=explicit,
                         covariance_response=cov_response, contact_reference=contact,
                         response=response, exact_family_difference=finite,
                         split_error=abs(assembled-response),
                         derivative_relative_error=abs(finite/response-1),
                         omitted_covariance_relative_error=abs((-(explicit-contact)/np.sqrt(2))/response-1)))
    limiting = -(trace(heat_spectrum, -2*np.pi*p)+trace(base, 2*np.pi*p))/np.sqrt(2)
    return dict(fine=fine, rows=rows, finite_part_limit=limiting)


def make_report():
    runs = [calculate(False), calculate(True)]
    changes = [abs(a['response']/b['response']-1) for a, b in zip(runs[0]['rows'], runs[1]['rows'])]
    spectral_errors = []
    for epsilon in (.08, .02):
        for k in (0., .7, 12.):
            integrand = lambda t: (1. if k == 0 and t == 0 else t*t/(t*t+(epsilon*k)**2))/(1+t*t)**2
            measured = 4/epsilon*quad(integrand, 0., np.inf, epsabs=1e-12, epsrel=1e-12)[0]
            spectral_errors.append(abs(measured/covariance(k, epsilon)-1))
    gates = dict(spectral=max(spectral_errors)<1e-10,
                 resolution=max(changes)<1e-5,
                 metric_derivative=max(r['derivative_relative_error'] for run in runs for r in run['rows'])<1e-6,
                 split=max(r['split_error'] for run in runs for r in run['rows'])<1e-9,
                 covariance_negative=min(r['omitted_covariance_relative_error'] for run in runs for r in run['rows'])>.01)
    gates = {key: bool(value) for key, value in gates.items()}
    paths = ['scripts/holographic_bulk_radial_source_contraction.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_radial_source_contraction.py',
             'docs/holographic_bulk_radial_source_contraction_protocol_20261014.md']
    return dict(runs=runs, resolution_changes=changes, spectral_errors=spectral_errors,
                gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Actual-source uniform contraction with fixed radial smear; not general boundary forcing.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Radial contraction gates failed; report retained')
