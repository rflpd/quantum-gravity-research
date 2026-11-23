"""Curved Weyl probe: actual source heat, covariance and contact alternatives."""
import argparse
import json
import numpy as np
from scipy.fft import fft, ifft
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_nonuniform_source_contraction as base

OUT = ROOT/'data/derived/holographic-bulk-curved-source-assembly-v1/report.json'


def heat_parts(q, phases, sigma, dy, order):
    time = .16**2/2
    nodes, weights = leggauss(order)
    U0, U1 = np.zeros_like(phases), np.zeros_like(phases)
    for node, weight in zip(nodes, weights):
        t = time*(node+1)/2
        frequency = phases*np.exp(-t*q*q)
        field = ifft(frequency, axis=1).real/dy
        second = ifft(-q*q*frequency, axis=1).real/dy
        multiplication = sigma*field
        varied = -sigma*second-ifft(-q*q*fft(multiplication, axis=1), axis=1).real
        propagator = time*weight/2*np.exp(-(time-t)*q*q)
        U0 += propagator*fft(varied, axis=1)
        U1 += propagator*fft(multiplication, axis=1)
    return ifft(U0, axis=1).real, ifft(U1, axis=1).real


def covariance_quadratic(f, df, frequency, sigma, q, R, J):
    radial = ifft(R*frequency, axis=1).real
    second = ifft(q*q*J*frequency, axis=1).real
    first = ifft(1j*q*J*frequency, axis=1).real
    return sigma*(f*radial+f*second-df*first)


def calculate(config):
    source, size, length, order, k_order = config
    dy, y, q, sw, phases, sigma = base.setup(source, size, length)
    chi = base.cap_filter(y)
    f = chi*ifft(phases*np.exp(-.16**2*q*q/2), axis=1).real/dy
    frequency = fft(f, axis=1)
    df = ifft(1j*q*frequency, axis=1).real
    U0, U1 = heat_parts(q, phases, sigma, dy, order)
    U0, U1 = chi*U0, chi*U1
    k, wk = base.grid((0., 1., 48.), (max(12, k_order//4), k_order))
    p = np.hypot(k[:, None], q[None, :])
    transverse = wk*np.exp(-.16**2*k*k)/np.pi
    weighted = sw[:, None]*dy
    rows = []
    for epsilon in (.01, .005, 0.):
        C = -2*np.pi*p if epsilon == 0 else base.finite_part(p, epsilon)
        R = np.pi*p/(1+epsilon*p)**3
        J = np.pi*epsilon*((epsilon*p)**2+4*epsilon*p+7)/(4*(1+epsilon*p)**4)
        Ceff, C2eff = transverse@C, (transverse*k*k)@C
        Reff, Jeff = transverse@R, transverse@J
        Cf = ifft(Ceff*frequency, axis=1).real
        C2f = ifft(C2eff*frequency, axis=1).real
        heat0 = float(4*np.sum(weighted*U0*Cf))
        heat2 = float(8*np.sum(weighted*U1*C2f))
        covariance = float(4*np.sum(weighted*covariance_quadratic(f, df, frequency, sigma, q, Reff, Jeff)))
        sigmapp = (y*y/.5**4-1/.5**2)*sigma
        curvature_reference = float(-4*(7*np.pi*epsilon/8)/(2*np.sqrt(np.pi)*.16)*
                                    np.sum(weighted*sigmapp*f*f))
        rows.append(dict(epsilon=epsilon, heat_y=heat0, heat_x=heat2,
                         covariance=covariance, curvature_reference=curvature_reference,
                         identity_only_W1=-(heat0+heat2+covariance)/np.sqrt(2),
                         curvature_completed_W1=-(heat0+heat2+covariance-curvature_reference)/np.sqrt(2)))
    return dict(config=list(config), rows=rows)


def make_report():
    configs = [(16,513,10.,16,64), (24,513,10.,16,64),
               (16,769,10.,16,64), (16,1077,14.,16,64), (16,513,10.,24,96)]
    runs = [calculate(c) for c in configs]
    changes = [max(abs(row['identity_only_W1']/reference['identity_only_W1']-1)
                   for row,reference in zip(run['rows'],runs[0]['rows'])) for run in runs]
    gates = dict(refinements=max(changes)<1e-3,
                 local_term_retained=all(abs(r['curvature_reference'])>1e-6 for run in runs for r in run['rows'] if r['epsilon']>0))
    gates = {key: bool(value) for key,value in gates.items()}
    paths = ['scripts/holographic_bulk_curved_source_assembly.py',
             'scripts/holographic_bulk_nonuniform_source_contraction.py',
             'scripts/holographic_bulk_radial_source_contraction.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_curved_source_assembly.py',
             'docs/holographic_bulk_curved_source_assembly_protocol_20261014.md']
    return dict(runs=runs, changes=changes, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Formal exponential surrogate for curved collar transport; local reference alternatives not selected.')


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
        raise SystemExit('Curved assembly gates failed; report retained')
