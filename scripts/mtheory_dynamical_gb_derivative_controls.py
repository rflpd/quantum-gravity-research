"""Exact derivative-radion Gauss-Bonnet control on a flat 4+7 product."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-dynamical-gb-derivative-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_dynamical_gb_derivative_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    N = 11
    b, p, q, z = s.symbols('b p q z', positive=True)
    metric = s.diag(-z**-7, z**-7, z**-7, z**-7, *([z**2]*7))
    inverse = metric.inv()
    # dg[mu][i][j] and ddg[mu][nu][i][j] are represented with only the
    # time-dependent coordinate mu=0 nonzero at the chosen point.
    first = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    second = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        if i < 4:
            first[i][i] = metric[i, i]*(-7*b*p)
            second[i][i] = metric[i, i]*(-7*b*q + 49*b*b*p*p)
        else:
            first[i][i] = metric[i, i]*(2*b*p)
            second[i][i] = metric[i, i]*(2*b*q + 4*b*b*p*p)

    dmetric_inverse = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        dmetric_inverse[i][i] = -inverse[i, i]*first[i][i]*inverse[i, i]

    christoffel = [[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                   for _ in range(N)]
    dchristoffel = [[[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                     for _ in range(N)] for _ in range(N)]
    for aa in range(N):
        for bb in range(N):
            for cc in range(N):
                h = s.Integer(0)
                # Only derivatives with respect to coordinate 0 are nonzero.
                if bb == 0 and aa == cc:
                    h += first[cc][cc]
                if cc == 0 and aa == bb:
                    h += first[bb][bb]
                if aa == 0 and bb == cc:
                    h -= first[bb][bb]
                christoffel[aa][bb][cc] = s.factor(s.Rational(1, 2)*inverse[aa, aa]*h)
                # dGamma/dt; all spatial coordinate derivatives vanish.
                dh = s.Integer(0)
                if bb == 0 and aa == cc:
                    dh += second[cc][cc]
                if cc == 0 and aa == bb:
                    dh += second[bb][bb]
                if aa == 0 and bb == cc:
                    dh -= second[bb][bb]
                dchristoffel[0][aa][bb][cc] = s.factor(
                    s.Rational(1, 2)*(dmetric_inverse[aa][aa]*h
                                      + inverse[aa, aa]*dh))

    riemann = [[[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                for _ in range(N)] for _ in range(N)]
    for aa in range(N):
        for bb in range(N):
            for cc in range(N):
                for dd in range(N):
                    value = dchristoffel[cc][aa][dd][bb] if cc == 0 else 0
                    value -= dchristoffel[dd][aa][cc][bb] if dd == 0 else 0
                    for ee in range(N):
                        value += (christoffel[aa][cc][ee]*christoffel[ee][dd][bb]
                                  - christoffel[aa][dd][ee]*christoffel[ee][cc][bb])
                    riemann[aa][bb][cc][dd] = s.factor(value)

    ricci = [[sum(riemann[aa][bb][aa][dd] for aa in range(N))
              for dd in range(N)] for bb in range(N)]
    scalar = s.factor(sum(inverse[bb, dd]*ricci[bb][dd]
                           for bb in range(N) for dd in range(N)))
    ricci_square = s.Integer(0)
    kretschmann = s.Integer(0)
    for aa in range(N):
        for bb in range(N):
            ricci_square += ricci[aa][bb]**2*inverse[aa, aa]*inverse[bb, bb]
            for cc in range(N):
                for dd in range(N):
                    lowered = metric[aa, aa]*riemann[aa][bb][cc][dd]
                    kretschmann += (lowered*lowered*inverse[aa, aa]*inverse[bb, bb]
                                    *inverse[cc, cc]*inverse[dd, dd])
    gauss_bonnet = s.factor(kretschmann - 4*ricci_square + scalar*scalar)
    density = s.factor(z**-7*gauss_bonnet)
    expected_invariant = 63*b**3*p**2*z**14*(8*b*p**2 + 11*q)
    expected_density = 63*b**3*p**2*z**7*(8*b*p**2 + 11*q)
    assert s.simplify(gauss_bonnet - expected_invariant) == 0
    assert s.simplify(density - expected_density) == 0

    boundary = 231*b**3*z**7*p**3
    surviving = -1113*b**4*z**7*p**4
    # d/dt(z^7 p^3)=z^7(7b p^4+3p^2 q).
    total_derivative = s.diff(boundary, z)*b*z*p + s.diff(boundary, p)*q
    assert s.simplify(total_derivative + surviving - density) == 0

    result = dict(
        passed=True,
        geometry=dict(dimensions='4+7', einstein_frame='a=-7b/2', z='exp(b phi(t))',
                      jet='p=dot(phi), q=ddot(phi)'),
        exact=dict(
            GB11='63*b^3*p^2*z^14*(8*b*p^2+11*q)',
            sqrt_abs_G_times_GB11='63*b^3*z^7*p^2*(8*b*p^2+11*q)',
            boundary_term='d/dt[231*b^3*z^7*p^3]',
            surviving_term='-1113*b^4*z^7*p^4'
        ),
        decision=dict(
            derivative_terms_nonzero=True,
            boundary_removed_quartic_survives=True,
            implication='A dynamical radion reduction contains derivative self-interactions beyond the zero-gradient theta*GB4 term; the leading normalized scalar model is at most a restricted/linear control.'
        ),
        caveats=[
            'External 4D curvature was set to zero in this derivative control.',
            'Internal shape modes, fluxes and the complete 11D higher-curvature action are omitted.',
            'The quartic term is higher order in a small-field/slow-gradient expansion and is not automatically a leading-order contradiction.',
            'No Kerr metric or physical black-hole solution is evaluated here.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        sympy=s.__version__,
        scope='Exact local tensor control for derivative-radion GB terms on a flat product; not a full reduction.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
