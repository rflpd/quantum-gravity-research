"""Sourced metric action and the surviving radial Green endpoint."""
import argparse
from functools import lru_cache
import json

import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_normal_anisotropic import angles
import holographic_bulk_anisotropic_finite as scalar
from holographic_bulk_heat_outer import source_fourier

OUT = ROOT/'data/derived/holographic-bulk-sourced-weak-v1/report.json'


def angular_kernel(radius, p, beta, cutoff, kind, order=96):
    """Subtract an exactly zero angular harmonic before loop integration."""
    if p == 0:
        return 0.
    c, harmonic, weights = angles(order)
    rp = np.sqrt(radius*radius+p*p/4+radius*p*c)
    rm = np.sqrt(radius*radius+p*p/4-radius*p*c)
    Q = rp+rm
    d = p*p*(1-(2*radius*c/Q)**2)/(Q+2*radius)
    q0 = 2*radius+beta
    damping = 0. if kind == 'heat' else cutoff

    def term(base, log_ratio):
        return np.dot(weights, base*(-2*radius*radius*harmonic*np.expm1(log_ratio)
                                    +p*p*np.exp(log_ratio)/2))

    exponential = np.exp(-damping*q0)
    if kind == 'endpoint':
        return float(term(exponential/(2*radius), -damping*d-np.log1p(d/(2*radius))))
    first = term(exponential/q0**2, -damping*d-2*np.log1p(d/q0))
    if kind == 'heat':
        return float(first)
    if kind != 'radial':
        raise ValueError('Unknown kernel')
    second = term(exponential/(2*radius*q0),
                  -damping*d-np.log1p(d/(2*radius))-np.log1p(d/q0))
    return float(first-beta*cutoff*second)


def pairing(cutoff, p, beta, kind, order=96):
    if cutoff <= 0 or p < 0 or beta <= 0:
        raise ValueError('Require positive cutoff,beta and nonnegative p')
    if kind not in ('heat', 'radial', 'endpoint'):
        raise ValueError('Unknown kernel')
    end = 10. if kind == 'heat' else 40.
    edges = sorted(set([0., cutoff*p/2, cutoff*p, cutoff*beta, .1, 1., 5., end]))
    if edges[-1] != end:
        raise ValueError('Outside frozen integration domain')
    def integrand(t):
        return t*angular_kernel(t/cutoff, p, beta, cutoff, kind, order)*(
            np.exp(-t*t) if kind == 'heat' else 1.)
    integral = sum(quad(integrand, lo, hi, epsabs=1e-12*cutoff**2, epsrel=1e-10)[0]
                   for lo, hi in zip(edges[:-1], edges[1:]))
    if kind == 'endpoint':
        return float(integral/(2*np.pi*cutoff))
    prefactor = np.exp(-cutoff*cutoff*p*p/4) if kind == 'heat' else 1.
    return float(prefactor*integral/(2*np.pi*cutoff**2)-3*p*p*np.log(1/cutoff)/(64*np.pi))


def metric_tail(z, wall, Q, numerator):
    return -16*np.pi**2/np.sqrt(2)*np.exp(-Q*(z-wall))*numerator*(2*z/Q**2+2/Q**3)


def metric_derivative(z, wall, Q, numerator):
    return 32*np.pi**2/np.sqrt(2)*np.exp(-Q*(z-wall))*numerator*z/Q


@lru_cache(maxsize=None)
def laguerre(order):
    return np.polynomial.laguerre.laggauss(order)


def radial_metric_pairing(wall, Q, numerator, beta, order=24):
    # Absorb both exponentials in the Laguerre weight; retain metric z/z.
    x, w = laguerre(order)
    s = x/(Q+beta)
    z = wall+s
    derivative_without_exp = 32*np.pi**2/np.sqrt(2)*numerator*z/Q
    return float(np.dot(w, (1-beta*s)*derivative_without_exp/(16*np.pi*z))
                 /((Q+beta)*np.sqrt(2)*np.pi))


def make_report():
    rows, metric_rows, source_rows = [], [], []
    for p, beta in ((.5, 1.), (1., 3.), (2., 5.)):
        samples = []
        predicted_endpoint = 3*p*p/(64*np.pi)
        predicted_conversion = scalar.prediction(p)
        for cutoff in (1e-4, 1e-5, 1e-6, 3e-7):
            heat, raw, endpoint = [pairing(cutoff, p, beta, kind) for kind in ('heat', 'radial', 'endpoint')]
            scalar_radial = scalar.finite_value(cutoff, p, beta, 'radial')
            scalar_heat = scalar.finite_value(cutoff, p, beta, 'heat')
            samples.append(dict(cutoff=cutoff, heat=heat, raw_radial=raw,
                endpoint=endpoint, scalar_radial=scalar_radial,
                green_identity_error=abs(raw+endpoint-scalar_radial)/(p*p),
                heat_scalar_error=abs(heat-scalar_heat)/(p*p),
                endpoint_error=abs(endpoint-predicted_endpoint)/(p*p),
                raw_difference_error=abs(heat-raw-predicted_conversion-predicted_endpoint)/(p*p),
                corrected_difference_error=abs(heat-raw-endpoint-predicted_conversion)/(p*p)))
        fine = samples[-1]
        low = [pairing(3e-7, p, beta, kind, order=64) for kind in ('heat', 'radial', 'endpoint')]
        rows.append(dict(p=p, beta=beta, predicted_endpoint=predicted_endpoint,
            predicted_conversion=predicted_conversion, samples=samples,
            angular_refinement=max(abs(low[i]-fine[key]) for i, key in enumerate(('heat','raw_radial','endpoint')))/(p*p),
            last_step_change=max(abs((fine['heat']-fine['raw_radial'])-(samples[-2]['heat']-samples[-2]['raw_radial'])),
                                 abs(fine['endpoint']-samples[-2]['endpoint']))/(p*p)))
        lo, hi = [source_fourier((p, 0.), *grid) for grid in ((64,128),(96,192))]
        source_rows.append(dict(p=p, Jhat=[float(hi.real), float(hi.imag)],
            refinement=float(abs(lo-hi)/max(abs(hi),1e-30)),
            actual_endpoint_prediction=[float((hi*predicted_endpoint*np.sqrt(2)*np.pi).real),
                                        float((hi*predicted_endpoint*np.sqrt(2)*np.pi).imag)]))
        for wall in (.04,.2):
            for Q, numerator in ((.7, .3),(2.,-.4),(8.,1.2)):
                z = wall+.31
                h = 1e-5
                difference = (metric_tail(z+h,wall,Q,numerator)-metric_tail(z-h,wall,Q,numerator))/(2*h)
                exact = metric_derivative(z,wall,Q,numerator)
                integrated = radial_metric_pairing(wall,Q,numerator,beta)
                expected = numerator/(Q+beta)**2
                metric_rows.append(dict(wall=wall,Q=Q,beta=beta,
                    derivative_error=float(abs(difference/exact-1)),
                    radial_pairing_error=float(abs(integrated/expected-1))))
    gates = dict(metric_derivative=max(r['derivative_error'] for r in metric_rows)<1e-6,
        radial_metric_pairing=max(r['radial_pairing_error'] for r in metric_rows)<1e-10,
        green_identity=max(s['green_identity_error'] for r in rows for s in r['samples'])<1e-8,
        heat_scalar_agreement=max(s['heat_scalar_error'] for r in rows for s in r['samples'])<1e-8,
        endpoint_limit=max(r['samples'][-1]['endpoint_error'] for r in rows)<1e-6,
        raw_finite_part=max(r['samples'][-1]['raw_difference_error'] for r in rows)<1e-6,
        corrected_finite_part=max(r['samples'][-1]['corrected_difference_error'] for r in rows)<1e-6,
        angular_refinement=max(r['angular_refinement'] for r in rows)<1e-8,
        cutoff_refinement=max(r['last_step_change'] for r in rows)<1e-6,
        source_refinement=max(r['refinement'] for r in source_rows)<1e-6)
    paths = ['docs/holographic_bulk_sourced_weak_protocol_20261013.md',
             'scripts/holographic_bulk_sourced_weak.py','tests/test_holographic_bulk_sourced_weak.py',
             'scripts/holographic_bulk_anisotropic_finite.py', 'scripts/holographic_bulk_normal_anisotropic.py',
             'scripts/holographic_bulk_heat_outer.py','scripts/holographic_bulk_metric.py',
             'scripts/entropy_remainder_bounds.py','scripts/holographic_report_replay.py']
    return dict(rows=rows, metric_rows=metric_rows, source_rows=source_rows, gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Trace-free sourced weak-mode and endpoint check; not full actual-source distributional limit or QES.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full sourced weak-pairing replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()
