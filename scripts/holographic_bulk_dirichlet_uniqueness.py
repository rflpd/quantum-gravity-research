"""Exact algebra supporting the finite-wall H1 homogeneous gauge quotient."""

import argparse
from functools import lru_cache
import json

import sympy as s

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-dirichlet-uniqueness-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_dirichlet_uniqueness_protocol_20261013.md'
ARGUMENT = 'docs/holographic_bulk_dirichlet_uniqueness_argument_20261013.md'


@lru_cache(maxsize=1)
def exact_checks():
    z, wall = s.symbols('z wall', positive=True)
    x, y, px, py = s.symbols('x y px py', real=True)
    coords = (z, x, y)
    phase = s.exp(s.I*(px*x+py*y))
    vector = s.Matrix([s.Function(name)(z)*phase for name in ('Z', 'X', 'Y')])
    metric = s.eye(3)/z**2
    lie = s.Matrix(3, 3, lambda i, j: s.simplify(sum(
        vector[k]*s.diff(metric[i, j], coords[k])
        +metric[k, j]*s.diff(vector[k], coords[i])
        +metric[i, k]*s.diff(vector[k], coords[j]) for k in range(3))))
    expected = s.Matrix([2*s.diff(vector[0], z)-2*vector[0]/z,
                         s.diff(vector[1], z)+s.diff(vector[0], x),
                         s.diff(vector[2], z)+s.diff(vector[0], y)])
    checks = dict(radial_lie=s.simplify(z*z*lie[0, :].T-expected)==s.zeros(3, 1))
    expected_tangent = s.Matrix(2, 2, lambda i, j:
        s.diff(vector[i+1], coords[j+1])+s.diff(vector[j+1], coords[i+1])
        -2*int(i==j)*vector[0]/z)
    checks['tangential_lie'] = s.simplify(z*z*lie[1:, 1:]-expected_tangent)==s.zeros(2)
    connection = [[[(-int(k==j)*int(i==0)-int(k==i)*int(j==0)
                     +int(i==j)*int(k==0))/z for j in range(3)]
                   for i in range(3)] for k in range(3)]
    covector = metric*vector
    first = s.Matrix(3, 3, lambda i,j: s.diff(covector[j],coords[i])
                     -sum(connection[k][i][j]*covector[k] for k in range(3)))

    def derivative(tensor, a, b, c):
        return (s.diff(tensor[b,c],coords[a])
                -sum(connection[k][a][b]*tensor[k,c]+connection[k][a][c]*tensor[b,k]
                     for k in range(3)))

    checks['killing_transport_hessian'] = all(s.simplify(
        derivative(first,a,b,c)-(derivative(lie,a,b,c)+derivative(lie,b,a,c)
                                -derivative(lie,c,a,b))/2
        -metric[a,b]*covector[c]+metric[a,c]*covector[b])==0
        for a in range(3) for b in range(3) for c in range(3))
    a, b, c = s.symbols('a b c')
    matrix = s.Matrix([[a, b], [b, c]])
    constraints = s.Matrix([a+c, px*a+py*b, px*b+py*c])
    checks['tt_constraint_determinant'] = s.simplify(constraints.jacobian([a,b,c]).det()-px*px-py*py)==0
    q = (z*z-wall*wall)*matrix
    d = -px*px*q[0,0]-2*px*py*q[0,1]-py*py*q[1,1]+(px*px+py*py)*s.trace(q)
    ezz = -s.diff(s.trace(q), z)/(2*z)-d/2
    checks['homogeneous_normal_constraint'] = s.simplify(ezz+s.trace(matrix)+d/2)==0
    checks['homogeneous_radial_evolution'] = s.simplify(q.diff(z,2)-q.diff(z)/z)==s.zeros(2)
    ar, ai, br, bi = s.symbols('ar ai br bi', real=True)
    u, p = s.Matrix([ar+s.I*ai, br+s.I*bi]), s.Matrix([px, py])
    conformal = s.I*(p*u.T+u*p.T-s.eye(2)*(p.T*u)[0])
    norm = s.trace(s.conjugate(conformal.T)*conformal)
    checks['complex_conformal_korn'] = s.simplify(norm-2*(px*px+py*py)*(ar*ar+ai*ai+br*br+bi*bi))==0
    primitive = s.Function('U')(z)
    boundary = -primitive**2/(4*z**4)
    checks['finite_interval_hardy'] = s.simplify(s.diff(boundary,z)
        +primitive*s.diff(primitive,z)/(2*z**4)-primitive**2/z**5)==0
    radial_norm = (z*z-wall*wall)**2/z**3
    checks['nondecaying_tt_norm_diverges'] = s.integrate(radial_norm, (z,wall,s.oo))==s.oo
    return checks


def hardy_rows():
    rows = []
    for radius in (2,8,64):
        r = s.Integer(radius)
        integral = s.log(r)/4-s.Rational(1,8)+1/(8*r*r)
        ratio = integral/s.log(r)
        rows.append(dict(radius=radius, integral=float(integral), forcing_norm=float(s.log(r)),
                         ratio=float(ratio), positive_gap=float(s.Rational(1,4)-ratio)))
    return rows


def make_report():
    checks, rows = exact_checks(), hardy_rows()
    gates = dict(exact_algebra=all(checks.values()),
        hardy_bound=all(0<r['ratio']<.25 for r in rows),
        hardy_sharpness_sequence=all(a['ratio']<b['ratio'] for a,b in zip(rows[:-1],rows[1:])))
    paths = [PROTOCOL, ARGUMENT, 'scripts/holographic_bulk_dirichlet_uniqueness.py',
             'tests/test_holographic_bulk_dirichlet_uniqueness.py',
             'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(exact_checks=checks, hardy_rows=rows, gates=gates, all_gates_pass=all(gates.values()),
        assumptions=['fixed zeta>0', 'same smooth interior forcing', 'tensor H1 differences',
                     'same induced wall data', 'plane Sobolev class excludes polynomial modes',
                     'quotient by wall-zero vector H1_0 with tensor-H1 Lie derivative'],
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Algebraic checks supporting the reviewed analytic gauge-quotient theorem; not physical charge/state selection.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full finite-wall homogeneous uniqueness replay matches')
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
