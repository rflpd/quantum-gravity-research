"""Nonuniform source-overlapping lapse contraction; covariance held fixed."""
import argparse
import json
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_radial_source_contraction import grid, finite_part

OUT = ROOT/'data/derived/holographic-bulk-nonuniform-source-contraction-v1/report.json'


def setup(source, size, length):
    dy = length/size
    y = np.arange(size)*dy-length/2
    q = 2*np.pi*fftfreq(size, dy)
    _, centers, weights = source_grid(source, 2*source)
    centers = -np.abs(centers)
    phases = np.exp(-1j*(centers[:, None]+length/2)*q)
    F = np.exp(-y*y/(2*.5**2))
    return dy, y, q, weights, phases, F


def heat_tangent(q, phases, F, dy, order):
    time = .16**2/2
    nodes, weights = leggauss(order)
    tangent = np.zeros_like(phases)
    for node, weight in zip(nodes, weights):
        t = time*(node+1)/2
        evolved = phases*np.exp(-t*q*q)
        field = ifft(evolved, axis=1).real/dy
        first = ifft(1j*q*evolved, axis=1).real/dy
        second = ifft(-q*q*evolved, axis=1).real/dy
        # Exact weak half-density derivative on this periodic spectral grid.
        varied = -.5*F*second
        varied -= .5*ifft(-q*q*fft(F*field, axis=1), axis=1).real
        varied -= ifft(1j*q*fft(F*first, axis=1), axis=1).real
        tangent += time*weight/2*np.exp(-(time-t)*q*q)*fft(varied, axis=1)
    return ifft(tangent, axis=1).real


def calculate(config):
    source, size, length, time_order, k_order = config
    dy, y, q, sw, phases, F = setup(source, size, length)
    chi = cap_filter(y)
    f = chi*ifft(phases*np.exp(-.16**2*q*q/2), axis=1).real/dy
    tangent = chi*heat_tangent(q, phases, F, dy, time_order)
    k, wk = grid((0., 1., 48.), (max(12, k_order//4), k_order))
    p = np.hypot(k[:, None], q[None, :])
    epsilon = .04
    # Full x Fourier integral, before the two reflected cap factor.
    multiplier = (wk*np.exp(-.16**2*k*k))@finite_part(p, epsilon)/np.pi
    identity = 1/(2*np.sqrt(np.pi)*.16)
    Cf = ifft(multiplier*fft(f, axis=1), axis=1).real
    weighted = sw[:, None]*dy
    heat_fp = float(4*np.sum(weighted*tangent*Cf))
    endpoint_fp = float(2*np.sum(weighted*F*f*Cf))
    heat_contact = float(4*np.pi/epsilon*identity*np.sum(weighted*tangent*f))
    endpoint_contact = float(2*np.pi/epsilon*identity*np.sum(weighted*F*f*f))
    return dict(config=list(config), heat_finite=heat_fp, endpoint_finite=endpoint_fp,
                explicit_finite=heat_fp+endpoint_fp, heat_contact=heat_contact,
                endpoint_contact=endpoint_contact,
                contact_covariance=-endpoint_contact, contact_reference=heat_contact,
                contact_total=(heat_contact+endpoint_contact)-endpoint_contact-heat_contact)


def finite_metric_control():
    dy, y, q, sw, phases, F = setup(4, 65, 10.)
    D = ifft(1j*q[:, None]*fft(np.eye(len(y)), axis=0), axis=0).real
    chi = cap_filter(y)
    initial = ifft(phases, axis=1).real/dy
    time = .16**2/2
    base = chi*ifft(phases*np.exp(-time*q*q), axis=1).real/dy
    tangent = chi*heat_tangent(q, phases, F, dy, 24)
    # A positive radial covariance at one spatial momentum, same grid.
    C = np.pi/.04/(1+.04*np.hypot(.7, q))**2
    Cbase = ifft(C*fft(base, axis=1), axis=1).real
    predicted = dy*np.sum(sw[:, None]*(2*tangent*Cbase+F*base*Cbase))
    def exact(epsilon):
        invU = np.exp(-epsilon*F/2)
        operator = invU[:, None]*((D*np.exp(-epsilon*F)[None, :])@D)*invU[None, :]
        profile = np.exp(epsilon*F/2)*chi*(expm(time*operator)@initial.T).T
        contraction = ifft(C*fft(profile, axis=1), axis=1).real
        return dy*np.sum(sw[:, None]*profile*contraction)
    step = 1e-5
    measured = (exact(step)-exact(-step))/(2*step)
    return dict(predicted=float(predicted), measured=float(measured),
                relative_error=float(abs(measured/predicted-1)))


def make_report():
    configs = [(16, 513, 10., 16, 64), (24, 513, 10., 16, 64),
               (16, 769, 10., 16, 64), (16, 1077, 14., 16, 64),
               (16, 513, 10., 24, 96)]
    runs = [calculate(c) for c in configs]
    baseline = runs[0]['explicit_finite']
    changes = [abs(r['explicit_finite']/baseline-1) for r in runs]
    control = finite_metric_control()
    gates = dict(refinements=max(changes)<1e-3,
                 finite_metric=control['relative_error']<1e-6,
                 endpoint_nonzero=min(abs(r['endpoint_finite']/r['explicit_finite']) for r in runs)>.01,
                 contact=max(abs(r['contact_total']) for r in runs)<1e-10)
    paths = ['scripts/holographic_bulk_nonuniform_source_contraction.py',
             'scripts/holographic_bulk_radial_source_contraction.py',
             'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_nonuniform_source_contraction.py',
             'docs/holographic_bulk_nonuniform_source_contraction_protocol_20261014.md']
    return dict(runs=runs, changes=changes, finite_metric_control=control, gates=gates,
                all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
                scope='Explicit nonuniform preparation contraction only; physical finite covariance variation missing.')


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
        raise SystemExit('Nonuniform source gates failed; report retained')
