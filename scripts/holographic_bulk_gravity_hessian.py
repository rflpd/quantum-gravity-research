"""Direct EH+GHY+area benchmark, independent of the sourced Einstein PDE."""

import argparse
from functools import lru_cache
import json

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-gravity-hessian-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_gravity_hessian_protocol_20261013.md'


@lru_cache(maxsize=1)
def symbolic_checks():
    z, x, y = coords = sp.symbols('z x y', positive=True)
    a, b = sp.Function('a')(z), sp.Function('b')(z)
    metric = sp.diag(1, sp.exp(2*a), sp.exp(2*b))/z**2
    inverse = metric.inv()
    connection = [[[sp.simplify(sum(inverse[k, l]*(
        sp.diff(metric[l, j], coords[i])+sp.diff(metric[l, i], coords[j])
        -sp.diff(metric[i, j], coords[l])) for l in range(3))/2)
        for j in range(3)] for i in range(3)] for k in range(3)]
    ricci = sp.Matrix(3, 3, lambda i, j: sp.simplify(sum(
        sp.diff(connection[k][i][j], coords[k])
        -sp.diff(connection[k][i][k], coords[j])
        +sum(connection[k][k][l]*connection[l][i][j]
             -connection[k][j][l]*connection[l][i][k] for l in range(3))
        for k in range(3))))
    scalar = sp.simplify(sp.trace(inverse*ricci))
    ap, bp = sp.diff(a, z), sp.diff(b, z)
    expected = -6+4*z*(ap+bp)-2*z*z*(sp.diff(a+b, z, 2)+ap*ap+bp*bp+ap*bp)
    area = sp.exp(a+b)/z**2
    extrinsic = 2-z*(ap+bp)
    adm = sp.exp(a+b)/z**3*(4-2*z*(ap+bp)+2*z*z*ap*bp)
    density = sp.exp(a+b)*(scalar+2)/z**3
    checks = dict(curvature=sp.simplify(scalar-expected)==0,
        gh_york_decomposition=sp.simplify(density-adm-2*sp.diff(area*extrinsic, z))==0,
        area_decomposition=sp.simplify(adm+2*sp.diff(area, z)
                                     -2*sp.exp(a+b)*ap*bp/z)==0)
    e, t = sp.symbols('e t')
    qa, qb, qc, va, vb, vc = sp.symbols('qa qb qc va vb vc')
    qp, vp = sp.Matrix([[qa, qb], [qb, qc]]), sp.Matrix([[va, vb], [vb, vc]])
    aprime = e*qp+t*vp
    c = sp.trace(qp)*sp.trace(vp)-sp.trace(qp*vp)
    checks['general_symmetric_kinetic_coefficient'] = sp.simplify(
        sp.diff(sp.trace(aprime)**2-sp.trace(aprime*aprime), e, t)-2*c)==0
    return checks


def profiles(name, z):
    s = z-mp.mpf('.2')
    taper = (1-s/mp.mpf('.8'))**3
    if name == 'trace':
        return s*taper, s*taper, s*s*taper, s*s*taper
    if name == 'tracefree':
        return s*taper, -s*taper, s**3*taper, -s**3*taper
    if name == 'boundary_value':
        return taper, mp.mpf('.3')*s*taper, mp.mpf('.7')*s*taper, -mp.mpf('.4')*s*s*taper
    raise ValueError('Unknown frozen profile')


def action(name, epsilon, eta, include_ghy=True):
    wall, top = mp.mpf('.2'), mp.mpf('1')

    def a(z):
        f, _, h, _ = profiles(name, z)
        return epsilon*f+eta*h

    def b(z):
        _, g, _, j = profiles(name, z)
        return epsilon*g+eta*j

    def bulk(z):
        ap, bp = mp.diff(a, z), mp.diff(b, z)
        scalar = -6+4*z*(ap+bp)-2*z*z*(mp.diff(a, z, 2)+mp.diff(b, z, 2)
                                      +ap*ap+bp*bp+ap*bp)
        return mp.exp(a(z)+b(z))*(scalar+2)/z**3

    def lower_oriented_k_area(z):
        return mp.exp(a(z)+b(z))*(2-z*(mp.diff(a, z)+mp.diff(b, z)))/z**2

    eh = -mp.quad(bulk, [wall, top])/(16*mp.pi)
    ghy = (lower_oriented_k_area(top)-lower_oriented_k_area(wall))/(8*mp.pi)
    ct = mp.exp(a(wall)+b(wall))/(8*mp.pi*wall**2)
    return eh+(ghy if include_ghy else 0)+ct


def hessian_prediction(name):
    def derivative(z, index):
        return mp.diff(lambda u: profiles(name, u)[index], z)
    return -mp.quad(lambda z: (derivative(z, 0)*derivative(z, 3)
                              +derivative(z, 1)*derivative(z, 2))/z,
                    [mp.mpf('.2'), 1])/(8*mp.pi)


def make_report():
    with mp.workdps(50):
        rows = []
        for name in ('trace', 'tracefree', 'boundary_value'):
            predicted = hessian_prediction(name)
            samples = []
            for step in map(mp.mpf, ('.001', '.0005', '.00025')):
                values = [action(name, i*step, j*step) for i, j in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
                actual = (values[0]-values[1]-values[2]+values[3])/(4*step*step)
                samples.append(dict(step=float(step), action_values=[str(v) for v in values],
                                    hessian=float(actual), relative_error=float(abs(actual/predicted-1))))
            rows.append(dict(profile=name, prediction=float(predicted), samples=samples))
        step = mp.mpf('.00025')
        first = (action('trace', step, 0)-action('trace', -step, 0))/(2*step)
        omitted = (action('trace', step, 0, False)-action('trace', -step, 0, False))/(2*step)
        omission_prediction = -2/(8*mp.pi*mp.mpf('.2'))
        symbolic = symbolic_checks()
        gates = dict(symbolic=all(symbolic.values()),
            hessian=max(r['samples'][-1]['relative_error'] for r in rows)<1e-6,
            step_refinement=all(r['samples'][2]['relative_error']<r['samples'][1]['relative_error']
                                <r['samples'][0]['relative_error'] for r in rows),
            dirichlet_first_variation=abs(first)<mp.mpf('1e-8'),
            missing_ghy_detected=abs(omitted)>mp.mpf('1e-3'),
            missing_ghy_prediction=abs(omitted-omission_prediction)<mp.mpf('1e-7'))
        paths = [PROTOCOL, 'scripts/holographic_bulk_gravity_hessian.py',
                 'tests/test_holographic_bulk_gravity_hessian.py',
                 'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
        return dict(symbolic=symbolic, rows=rows, gates=gates, all_gates_pass=all(gates.values()),
                    first_variation=float(first), without_ghy=float(omitted),
                    without_ghy_prediction=float(omission_prediction),
                    provenance={p: sha(ROOT/p) for p in paths},
                    scope='Pure gravitational radial action benchmark; not full scalar/source stationarity or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full direct gravitational Hessian replay matches')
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
