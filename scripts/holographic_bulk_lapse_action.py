"""Independent Christoffel and unreduced-action gauge-collar benchmark."""
import argparse
from functools import lru_cache
import json

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-lapse-action-v1/report.json'


@lru_cache(maxsize=1)
def symbolic_checks():
    z, x, y = coords = sp.symbols('z x y', positive=True)
    a, b, n = [sp.Function(k)(z) for k in ('a', 'b', 'N')]
    metric = sp.diag(n*n, sp.exp(2*a), sp.exp(2*b))/z**2
    inv = metric.inv()
    connection = [[[sp.simplify(sum(inv[k, l]*(
        sp.diff(metric[l, j], coords[i])+sp.diff(metric[l, i], coords[j])
        -sp.diff(metric[i, j], coords[l])) for l in range(3))/2)
        for j in range(3)] for i in range(3)] for k in range(3)]
    ricci = sp.Matrix(3, 3, lambda i, j: sp.simplify(sum(
        sp.diff(connection[k][i][j], coords[k])-sp.diff(connection[k][i][k], coords[j])
        +sum(connection[k][k][l]*connection[l][i][j]
             -connection[k][j][l]*connection[l][i][k] for l in range(3))
        for k in range(3))))
    scalar = sp.simplify(sp.trace(inv*ricci))
    ap, bp, np = sp.diff(a, z), sp.diff(b, z), sp.diff(n, z)
    expected = (-6+4*z*(ap+bp)-2*z*z*(sp.diff(a+b, z, 2)
                +ap*ap+bp*bp+ap*bp))/n**2+(2*z*z*(ap+bp)-4*z)*np/n**3
    normal = [-z/n, 0, 0]
    extrinsic = sp.simplify(sum(sp.diff(normal[i], coords[i])
        +sum(connection[i][i][j]*normal[j] for j in range(3)) for i in range(3)))
    k = (2-z*(ap+bp))/n
    area = sp.exp(a+b)/z**2
    adm = sp.exp(a+b)/z**3*(2*n+(2-2*z*(ap+bp)+2*z*z*ap*bp)/n)
    eh = n*sp.exp(a+b)*(scalar+2)/z**3
    return dict(curvature=sp.simplify(scalar-expected)==0,
                outward_extrinsic=sp.simplify(extrinsic-k)==0,
                eh_ghy_reduction=sp.simplify(eh-adm-2*sp.diff(area*k, z))==0)


def fields(z, width, boundary_value, epsilon, eta, include_lapse):
    u = (z-mp.mpf('.2'))/width
    A = -(1-u)**3/width
    Ap = 3*(1-u)**2/width**2
    App = -6*(1-u)/width**3
    f = (boundary_value+u)*(1-u)**3
    fp = ((1-u)**3-3*(boundary_value+u)*(1-u)**2)/width
    fpp = (-6*(1-u)**2+6*(boundary_value+u)*(1-u))/width**2
    n = 1-epsilon*z*Ap if include_lapse else mp.mpf(1)
    np = -epsilon*(Ap+z*App) if include_lapse else mp.mpf(0)
    return (epsilon*A+eta*f, epsilon*A, epsilon*Ap+eta*fp,
            epsilon*Ap, 2*epsilon*App+eta*fpp, n, np)


def action(width, boundary_value, epsilon, eta, include_lapse=True, adm=False):
    wall, upper = mp.mpf('.2'), mp.mpf('.2')+width

    def bulk(z):
        a, b, ap, bp, abpp, n, np = fields(z, width, boundary_value, epsilon, eta, include_lapse)
        if n <= 0:
            raise ValueError('Nonpositive lapse')
        if adm:
            return mp.exp(a+b)/z**3*(2*n+(2-2*z*(ap+bp)+2*z*z*ap*bp)/n)
        scalar = (-6+4*z*(ap+bp)-2*z*z*(abpp+ap*ap+bp*bp+ap*bp))/n**2
        scalar += (2*z*z*(ap+bp)-4*z)*np/n**3
        return n*mp.exp(a+b)*(scalar+2)/z**3

    def k_area(z):
        a, b, ap, bp, _, n, _ = fields(z, width, boundary_value, epsilon, eta, include_lapse)
        return mp.exp(a+b)*(2-z*(ap+bp))/(z*z*n)

    a, b, *_ = fields(wall, width, boundary_value, epsilon, eta, include_lapse)
    ct = mp.exp(a+b)/(8*mp.pi*wall**2)
    return -mp.quad(bulk, [wall, upper])/(16*mp.pi)+ct + (
        0 if adm else (k_area(upper)-k_area(wall))/(8*mp.pi))


def mixed(width, boundary_value, step, include_lapse):
    values = [action(width, boundary_value, i*step, j*step, include_lapse)
              for i, j in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
    return (values[0]-values[1]-values[2]+values[3])/(4*step**2)


def make_report():
    with mp.workdps(50):
        rows = []
        for width in map(mp.mpf, ('.4', '.2', '.1')):
            for boundary_value in (0, 1):
                def omission(z):
                    u = (z-mp.mpf('.2'))/width
                    Ap = 3*(1-u)**2/width**2
                    fp = ((1-u)**3-3*(boundary_value+u)*(1-u)**2)/width
                    return -Ap*fp/(8*mp.pi*z)
                predicted = mp.quad(omission, [mp.mpf('.2'), mp.mpf('.2')+width])
                samples = [dict(step=float(h), hessian=float(mixed(width, boundary_value, h, True)))
                           for h in map(mp.mpf, ('1e-5', '5e-6', '2.5e-6'))]
                control = mixed(width, boundary_value, mp.mpf('2.5e-6'), False)
                raw = action(width, boundary_value, mp.mpf('.0001'), mp.mpf('-.0002'))
                reduced = action(width, boundary_value, mp.mpf('.0001'), mp.mpf('-.0002'), adm=True)
                baseline = action(width, boundary_value, 0, 0)
                rows.append(dict(width=float(width), boundary_value=boundary_value,
                    samples=samples, omitted_lapse=float(control), omission_prediction=float(predicted),
                    omission_relative_error=float(abs(control/predicted-1)),
                    action_reduction_error=float(abs(raw-reduced)),
                    baseline_error=float(abs(baseline-1/(8*mp.pi*(mp.mpf('.2')+width)**2)))))
        symbolic = symbolic_checks()
        gates = dict(symbolic=all(symbolic.values()),
            zero_hessian=max(abs(r['samples'][-1]['hessian']) for r in rows)<1e-5,
            refinement=all(abs(b['hessian'])<abs(a['hessian'])/2 or
                max(abs(a['hessian']), abs(b['hessian']))<1e-30
                for r in rows for a, b in zip(r['samples'], r['samples'][1:])),
            unreduced_adm_agreement=max(r['action_reduction_error'] for r in rows)<1e-40,
            baseline=max(r['baseline_error'] for r in rows)<1e-40,
            missing_lapse_detected=min(abs(r['omitted_lapse']) for r in rows)>1e-4,
            missing_lapse_prediction=max(r['omission_relative_error'] for r in rows)<1e-5)
        paths = ['docs/holographic_bulk_lapse_action_protocol_20261013.md',
                 'scripts/holographic_bulk_lapse_action.py', 'tests/test_holographic_bulk_lapse_action.py',
                 'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
        return dict(symbolic=symbolic, rows=rows, gates=gates, all_gates_pass=all(gates.values()),
                    provenance={p: sha(ROOT/p) for p in paths},
                    scope='Homogeneous action benchmark; not actual-source weak limit or QES entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full lapse-action replay matches')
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
