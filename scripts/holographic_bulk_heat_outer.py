"""Finite heat-source boundary constraints and the large-z radial metric tail."""

import argparse
import json

import numpy as np
from scipy.integrate import quad_vec

import holographic_bulk_metric as prepared
from holographic_bulk_normal_anisotropic import angles
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-outer-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_heat_outer_protocol_20261013.md'


def mode_data(radius, p, cosine, wall):
    ux, uy2 = radius*cosine, radius**2*(1-cosine**2)
    r = np.sqrt(radius**2+p*p/4+radius*p*cosine)
    s = np.sqrt(radius**2+p*p/4-radius*p*cosine)
    total = r+s
    d = radius**2-p*p/4
    # Exact identities avoid subtracting r*s and d at high loop momentum.
    weight = .5-2*ux**2/total**2
    difference = p*p*weight
    flux = 2*ux**2/total-total/2
    half_initial = np.array([.5-wall*total/2+wall**2*difference-wall*flux,
                             .5+wall*flux])
    b0 = np.array([-difference-2*(ux**2-p*p/4), -difference-2*uy2])
    radial_a = -(b0/total+1/(2*wall))
    j2 = wall**2/total+2*wall/total**2+2/total**3
    c2 = half_initial/wall+radial_a
    c0 = -wall*half_initial+b0*j2+wall/2+1/total
    sigma = wall*weight-2*ux**2/total**3
    return c2, c0, sigma, radial_a, b0, total


def coefficients(p, wall, ell, order=96, depth=None):
    if p < 0 or min(wall, ell) <= 0 or not np.all(np.isfinite([p, wall, ell])):
        raise ValueError('Require finite p>=0 and positive wall, ell')
    cosine, _, weights = angles(order)

    def integrand(t):
        c2, c0, sigma, radial_a, b0, total = mode_data(t/ell, p, cosine, wall)
        if depth is None:
            values = np.vstack((c2, c0, sigma, radial_a[1]))
        else:
            values = -np.exp(-total*(depth-wall))*(
                b0*(2*depth/total**2+2/total**3)+1/total)
        return t*np.exp(-t*t)*(values@weights)

    edges = sorted(set([0., ell*p/2, ell*p, .1, 1., 5., 10.]
                       +([ell/depth] if depth is not None else [])))
    if edges[-1] != 10.:
        raise ValueError('Outside frozen integration domain')
    value = None
    error = 0.
    for lo, hi in zip(edges[:-1], edges[1:]):
        part, estimate = quad_vec(integrand, lo, hi, epsabs=1e-11, epsrel=1e-10)
        value = part if value is None else value+part
        error += estimate
    factor = 8*np.pi/np.sqrt(2)*np.exp(-ell*ell*p*p/4)/ell**2
    return value*factor, float(error*factor)


def source_fourier(vector, ns, nphi):
    b, eta, weights = prepared.source_grid(ns, nphi)
    px, py = vector
    return sum(np.dot(weights, np.exp(-1j*(px*b+sign*py*eta))) for sign in (-1, 1))


def make_report():
    rows = []
    for p, ell in [(p, ell) for p in (.5, 1., 2.) for ell in (.16, .08)]+[(1., .04)]:
        fine, error = coefficients(p, .04, ell)
        low, _ = coefficients(p, .04, ell, order=64)
        c2, c0 = fine[:2], fine[2:4]
        scale = np.linalg.norm(c2)+np.linalg.norm(c0)
        remainder = []
        for multiple in (8., 16.):
            depth = .04+multiple/p
            value, estimate = coefficients(p, .04, ell, depth=depth)
            remainder.append(dict(depth=depth, value=value.tolist(), quadrature_estimate=estimate,
                relative_norm=float(np.linalg.norm(value)/(depth**2*np.linalg.norm(c2)+np.linalg.norm(c0)))))
        rows.append(dict(p=p, ell=ell, wall=.04, c2=c2.tolist(), c0=c0.tolist(),
            sigma=float(fine[4]), quadrature_estimate=error,
            angular_refinement=float(np.linalg.norm(fine-low)/np.linalg.norm(fine)),
            constraint_error=float(max(abs(c2[1]), abs(c0[1]+2*c2[0]/p**2))/scale),
            sigma_error=float(abs(c2[0]/p**2/fine[4]-1)),
            omitted_initial_error=float(abs(fine[5])/(np.linalg.norm(c2)+1e-30)),
            remainder=remainder))
    source = []
    for vector in ((.5, 0.), (1., 0.), (0., 1.), (1., 1.)):
        low, fine = [source_fourier(vector, *grid) for grid in ((64, 128), (96, 192))]
        p = np.linalg.norm(vector)
        value, _ = coefficients(p, .04, .08)
        source.append(dict(vector=list(vector), Jhat=[float(fine.real), float(fine.imag)],
            refinement=float(abs(low-fine)/max(abs(fine), 1e-30)),
            actual_sigma=[float((value[4]*fine).real), float((value[4]*fine).imag)]))
    zero = []
    for ell in (.16, .08, .04):
        value, _ = coefficients(0., .04, ell)
        predicted = np.pi/np.sqrt(2)*(.04/ell**2-np.sqrt(np.pi)/(2*ell))
        zero.append(dict(ell=ell, sigma=float(value[4]), prediction=float(predicted),
                         relative_error=float(abs(value[4]/predicted-1))))
    gates = dict(angular_refinement=max(r['angular_refinement'] for r in rows)<1e-6,
        outer_constraints=max(r['constraint_error'] for r in rows)<1e-8,
        reduced_coefficient=max(r['sigma_error'] for r in rows)<1e-8,
        decaying_remainder=all(r['remainder'][1]['relative_norm']<min(1e-4,r['remainder'][0]['relative_norm']) for r in rows),
        actual_source=max(r['refinement'] for r in source)<1e-7,
        zero_momentum=max(r['relative_error'] for r in zero)<1e-9,
        initial_data_required=min(r['omitted_initial_error'] for r in rows)>1e-3)
    paths = [PROTOCOL, 'scripts/holographic_bulk_heat_outer.py',
             'tests/test_holographic_bulk_heat_outer.py', 'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_normal_anisotropic.py',
             'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(rows=rows, actual_source=source, zero_momentum=zero,
                gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Fixed nonzero momentum outer coordinate tail; not global gauge admissibility or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full heat-source outer metric replay matches')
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
