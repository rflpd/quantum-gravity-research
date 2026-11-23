#!/usr/bin/env python3
"""Test the complete Euclidean TT kernel's scalar boundary contribution."""

import argparse
from functools import lru_cache
import json

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_moving_fourpoint import verify_report

OUT = ROOT/'data/derived/holographic-bulk-inverse-v1/report.json'
PDF = ROOT/'data/raw/holographic-bulk-inverse-v1/hep-th-9902042v1.pdf'
TEXT = ROOT/'data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt'
REVIEW = ROOT/'docs/holographic_bulk_inverse_projector_review_20261004.md'
RECEIPTS = {
    str(PDF.relative_to(ROOT)): 'ae3063c8071875e56f6879587cc07f4990da731c0feffa654adcc0db879fc50b',
    str(TEXT.relative_to(ROOT)): '4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de',
}
POINTS = (('1', '0', '0'), ('.8', '.3', '-.2'), ('1.2', '-.4', '.6'))
POWERS = (6, 10, 14, 18)


def positive(value):
    value = mp.mpf(value)
    if not mp.isfinite(value) or value <= 0:
        raise ValueError('Require a finite positive value')
    return value


def g_derivatives(x, omit_scalar=False):
    x = mp.mpf(x)
    if not mp.isfinite(x) or x <= 1:
        raise ValueError('Require separated Euclidean points, x>1')

    def rational(t):
        value = 3*(2*t-3)/(32*mp.pi*t**mp.mpf('2.5')*mp.sqrt(t-1))
        if omit_scalar:
            d = t*(t-1)
            value += 3*(8*d+3)/(64*mp.pi*d**mp.mpf('2.5'))
        return value

    return tuple(mp.diff(rational, x, order)-3/(10*mp.pi)*(-1)**order
                 *mp.rf(2, order)*mp.rf(4, order)/mp.rf(mp.mpf('3.5'), order)
                 *mp.hyp2f1(2+order, 4+order, mp.mpf('3.5')+order, 1-x)
                 for order in range(3))


def tensor_coefficients(x, omit_scalar=False, literal_g2=False):
    x = mp.mpf(x)
    g, gp, gpp = g_derivatives(x, omit_scalar)
    d = x*(x-1)
    g1 = (d*d*gpp+4*d*(2*x-1)*gp+(12*d+1)*g)/3
    g2 = -4*(x-1)**2*(x*x*gpp/12+5*x*gp/6+g)
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g4 = -4*d/3*(d*gpp/4+(2*x-1)*gp+3*g)
    g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
    if not literal_g2:
        g2 = 4*g5-3*g4
    return g1, g2, g3, g4, g5


def ode_controls(literal_g2=False):
    results = []
    for x in map(mp.mpf, ('1.2', '2', '5', '20')):
        g, gp, gpp = g_derivatives(x)
        d = x*(x-1)
        s0 = -3*(2*x-1)/(32*mp.pi*d**mp.mpf('2.5'))
        s1 = (8*d+3)/(32*mp.pi*d**mp.mpf('2.5'))
        lhs = -mp.mpf(2)/3*(x*(1-x)*gpp+mp.mpf('3.5')*(1-2*x)*gp-8*g)
        g1, g2, g3, g4, g5 = tensor_coefficients(x, literal_g2=literal_g2)
        scale = max(abs(v) for v in (g1, g2, g3, g4, g5))
        f = g5-g3
        fprime = mp.diff(lambda t: tensor_coefficients(t)[4]-tensor_coefficients(t)[2], x)
        a, c = (2*x-1)/(2*mp.sqrt(d)), -1/(2*mp.sqrt(d))
        transverse = (mp.sqrt(d)*fprime+3*a*f+mp.mpf('1.5')*c*g-2*c*g4,
                      mp.sqrt(d)*gp+3*a*g+6*c*f)
        results.append(dict(x=float(x), ode_error=float(abs(lhs-s0-s1)/max(abs(s0), abs(s1))),
                            trace_error=float(max(abs(g2-4*g5+3*g4),
                                                  abs(3*g1+2*g3+g4))/scale),
                            reconstruction_error=float(abs(2*g4-2*g3-g)/scale),
                            transverse_error=float(max(abs(v) for v in transverse)/scale)))
    return results


def outer(a, b):
    return a*b.T


def kernel_radial_leg(point, cutoff, omit_scalar=False, literal_g2=False, leg=(0, 0)):
    z, xx, yy = map(mp.mpf, point)
    positive(z)
    e = positive(cutoff)
    if not all(mp.isfinite(v) for v in (xx, yy)):
        raise ValueError('Require finite observation coordinates')
    rr = xx*xx+yy*yy
    ch = (z*z+e*e+rr)/(2*z*e)
    if ch <= 1:
        raise ValueError('Coincident points are outside this boundary test')
    sh = mp.sqrt(ch*ch-1)
    cx = mp.matrix([(z*z-e*e-rr)/(2*z*z*e), xx/(z*e), yy/(z*e)])
    cy = mp.matrix([(e*e-z*z-rr)/(2*z*e*e), -xx/(z*e), -yy/(z*e)])
    cxy = mp.matrix([[-(z*z+e*e-rr)/(2*z*z*e*e), xx/(z*z*e), yy/(z*z*e)],
                     [-xx/(z*e*e), -1/(z*e), 0], [-yy/(z*e*e), 0, -1/(z*e)]])
    nx, ny = cx/sh, cy/sh
    parallel = -cxy+outer(cx, cy)/(1+ch)
    gx = mp.eye(3)/z**2
    c, d = leg
    if c not in (0, 1, 2) or d not in (0, 1, 2):
        raise ValueError('Tensor leg indices must be 0,1,2')
    gy = mp.mpf(int(c == d))/e**2
    pc, pd = parallel[:, c], parallel[:, d]
    tensors = (gx*gy, outer(nx, nx)*ny[c]*ny[d], outer(pc, pd)+outer(pd, pc),
               gx*ny[c]*ny[d]+outer(nx, nx)*gy,
               (outer(pc, nx)+outer(nx, pc))*ny[d]
               +(outer(pd, nx)+outer(nx, pd))*ny[c])
    coeffs = tensor_coefficients((1+ch)/2, omit_scalar, literal_g2)
    result = mp.zeros(3)
    for coefficient, tensor in zip(coeffs, tensors):
        result += coefficient*tensor
    return result


def expected_radial_coefficient(point):
    z, xx, yy = map(mp.mpf, point)
    positive(z)
    r2 = z*z+xx*xx+yy*yy
    f = (z/r2)**3
    n = mp.matrix([1/z-2*z/r2, -2*xx/r2, -2*yy/r2])
    return 2/mp.pi*4*f*(3*outer(n, n)-mp.eye(3)/z**2)


def frobenius(matrix):
    return mp.sqrt(sum(abs(v)**2 for v in matrix))


def propagator_controls(literal_g2=False):
    rows = []
    for point in POINTS:
        target = expected_radial_coefficient(point)
        scale = frobenius(target)
        series = []
        for power in POWERS:
            e = mp.mpf(2)**(-power)
            value = kernel_radial_leg(point, e, literal_g2=literal_g2)/e
            mixed = kernel_radial_leg(point, e, literal_g2=literal_g2, leg=(0, 1))
            series.append(dict(power=power, relative_error=float(frobenius(value-target)/scale),
                               mixed_leg_norm=float(frobenius(mixed))))
        e = mp.mpf(2)**(-POWERS[-1])
        fine = kernel_radial_leg(point, e, literal_g2=literal_g2)/e
        omitted = kernel_radial_leg(point, e, omit_scalar=True, literal_g2=literal_g2)/e
        with mp.workdps(90):
            high = kernel_radial_leg(point, e, literal_g2=literal_g2)/e
            precision_error = float(frobenius(fine-high)/frobenius(high))
        rows.append(dict(point=list(point), cutoffs=series,
                         target=[[float(target[i, j]) for j in range(3)] for i in range(3)],
                         fine=[[float(fine[i, j]) for j in range(3)] for i in range(3)],
                         precision_error=precision_error,
                         omitted_scalar_relative_error=float(frobenius(omitted-target)/scale)))
    return rows


def fourier_data(z, k):
    z, k = positive(z), positive(k)
    q, a = k*z, mp.pi*k*k/4
    k0, k1, k2 = (mp.besselk(n, q) for n in (0, 1, 2))
    f = a*z*k2
    fp = -a*(k2+q*k1)
    hzz = a*k*k*z*k0
    hzx = -1j*a*k*k*z*k1
    hyy = a*k*k1
    hxx = -hzz-hyy
    return f, fp, (hzz, hzx, hxx, hyy)


def norm_integrand(z, k):
    _, _, (hzz, hzx, hxx, hyy) = fourier_data(z, k)
    return z*(hzz*hzz+2*abs(hzx)**2+hxx*hxx+hyy*hyy)


def norm_boundary(z, k):
    f, fp, (hzz, _, _, _) = fourier_data(z, k)
    return -z*(hzz*fp+k*k*f*(fp+f/z))


@lru_cache(maxsize=1)
def norm_controls():
    with mp.workdps(50):
        rows = []
        for k in map(mp.mpf, ('.5', '1', '2')):
            for e in map(mp.mpf, ('.05', '.02')):
                r = mp.mpf(4)
                integral = mp.quad(lambda z: norm_integrand(z, k), [e, .2, 1, r])
                boundary = norm_boundary(e, k)-norm_boundary(r, k)
                rows.append(dict(k=float(k), cutoff=float(e), integral=float(integral),
                                 boundary=float(boundary), relative_error=float(abs(integral/boundary-1))))
        logs = []
        for k in map(mp.mpf, ('.5', '1', '2')):
            coefficient = mp.pi**2*k**4/8
            errors = [float(abs(z*norm_integrand(z, k)/coefficient-1))
                      for z in map(mp.mpf, ('1e-3', '1e-4', '1e-5'))]
            logs.append(dict(k=float(k), coefficient=float(coefficient), relative_errors=errors))
    return dict(integral_checks=rows, logarithm_checks=logs)


def scalar_controls():
    rows = []
    for z, k in ((mp.mpf('.3'), mp.mpf('.5')), (mp.mpf('.7'), mp.mpf(2))):
        f = lambda zz: mp.pi*k*k*zz*mp.besselk(2, k*zz)/4
        value, fp, (hzz, hzx, hxx, hyy) = fourier_data(z, k)
        fpp = mp.diff(f, z, 2)
        equation = z*z*(fpp-k*k*value)-z*fp-3*value
        components = (fpp+fp/z-value/z**2-hzz,
                      1j*k*(fp+value/z)-hzx,
                      -k*k*value-fp/z-value/z**2-hxx,
                      -fp/z-value/z**2-hyy)
        rows.append(dict(z=float(z), k=float(k), equation_error=float(abs(equation)),
                         derivative_error=float(abs(mp.diff(f, z)-fp)),
                         component_error=float(max(abs(v) for v in components))))
    return rows


def projector_scalar_controls():
    rows = []
    for r in map(mp.mpf, ('.4', '1', '2')):
        green = lambda t: mp.exp(-2*t)/(4*mp.pi*mp.sinh(t))
        derived = -mp.mpf(3)/4*(mp.diff(green, r, 4)-2*mp.diff(green, r, 2)+green(r))
        x = (1+mp.cosh(r))/2
        d = x*(x-1)
        printed = -3*(8*d+3)/(64*mp.pi*d**mp.mpf('2.5'))
        rows.append(dict(r=float(r), relative_error=float(abs(derived/printed-1))))
    return rows


def make_report():
    for name, digest in RECEIPTS.items():
        if sha(ROOT/name) != digest:
            raise ValueError('Primary receipt mismatch: '+name)
    with mp.workdps(60):
        ode = ode_controls()
        propagator = propagator_controls()
        scalar = scalar_controls()
        projector_scalar = projector_scalar_controls()
        literal = dict(ode=ode_controls(literal_g2=True),
                       propagator=propagator_controls(literal_g2=True))
    norms = norm_controls()
    gates = dict(
        propagator_ode=all(r['ode_error'] < 1e-40 for r in ode),
        propagator_trace=all(r['trace_error'] < 1e-40 for r in ode),
        propagator_reconstruction=all(r['reconstruction_error'] < 1e-40 for r in ode),
        propagator_transverse=all(r['transverse_error'] < 1e-40 for r in ode),
        scalar_projector_identified=all(r['relative_error'] < 1e-40 for r in projector_scalar),
        radial_coefficient=all(r['cutoffs'][-1]['relative_error'] < 1e-3 for r in propagator),
        radial_convergence=all(all(a['relative_error'] > b['relative_error']
            for a, b in zip(r['cutoffs'], r['cutoffs'][1:])) for r in propagator),
        precision=all(r['precision_error'] < 1e-25 for r in propagator),
        mixed_leg_vanishes=all(r['cutoffs'][-1]['mixed_leg_norm'] <
                              r['cutoffs'][-2]['mixed_leg_norm']/2 for r in propagator),
        omitted_scalar_rejected=all(r['omitted_scalar_relative_error'] > .1 for r in propagator),
        scalar_equation=all(r['equation_error'] < 1e-40 for r in scalar),
        scalar_components=all(max(r['derivative_error'], r['component_error']) < 1e-40 for r in scalar),
        norm_boundary=all(r['relative_error'] < 1e-20 for r in norms['integral_checks']),
        norm_logarithm=all(r['relative_errors'][-1] < 1e-6 for r in norms['logarithm_checks']),
        printed_formula_rejected=all(r['trace_error'] > .1 for r in literal['ode']),
    )
    inputs = [ROOT/'docs/holographic_bulk_inverse_protocol_20261004.md', REVIEW,
              ROOT/'docs/holographic_bulk_inverse_argument_20261004.md',
              ROOT/'scripts/holographic_bulk_inverse.py', ROOT/'tests/test_holographic_bulk_inverse.py',
              ROOT/'data/derived/holographic-bulk-metric-v1/report.json']
    return dict(schema='holographic-bulk-inverse-v1',
                source=dict(url='https://arxiv.org/pdf/hep-th/9902042v1', receipts=RECEIPTS),
                provenance={str(p.relative_to(ROOT)): sha(p) for p in inputs},
                conventions=dict(L='-Box-2', E='L/2', paper='L G2=P2',
                                 canonical_covariance='32pi G G2', vertex='1/2'),
                ode=ode, propagator=propagator, scalar=scalar, norm=norms,
                projector_scalar=projector_scalar,
                retained_literal_failure=literal,
                gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(full_bitensor_test=True, boundary_coefficient_test=True,
                           euclidean_bulk_convolution_in_declared_scheme=True,
                           extra_finite_source_metric_vertex_assumed_absent=True,
                           causal_fold=False, selected_diagram=False, hw_charge=False,
                           full_interacting_renormalization=False, full_order_G=False,
                           certified_rounding=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), report)
        print('Inverse report replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Frozen inverse check failed; report retained')


if __name__ == '__main__':
    main()
