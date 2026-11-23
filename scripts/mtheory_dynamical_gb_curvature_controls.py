"""Exact curvature-plus-derivative radion Gauss-Bonnet control."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-dynamical-gb-curvature-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_dynamical_gb_curvature_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    N = 11
    b, p, q, z, H = s.symbols('b p q z H', positive=True)
    metric = s.diag(-z**-7, *([z**-7]*3), *([z**2]*7))
    inverse = metric.inv()
    first = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    second = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        if i == 0:
            first[i][i] = metric[i, i]*(-7*b*p)
            second[i][i] = metric[i, i]*(-7*b*q + 49*b*b*p*p)
        elif i < 4:
            first[i][i] = metric[i, i]*(2*H - 7*b*p)
            second[i][i] = metric[i, i]*((2*H - 7*b*p)**2 - 7*b*q)
        else:
            first[i][i] = metric[i, i]*(2*b*p)
            second[i][i] = metric[i, i]*(2*b*q + 4*b*b*p*p)

    inverse_first = [[s.Integer(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        inverse_first[i][i] = -inverse[i, i]*first[i][i]*inverse[i, i]

    christoffel = [[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                   for _ in range(N)]
    dchristoffel = [[[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                     for _ in range(N)] for _ in range(N)]
    for aa in range(N):
        for bb in range(N):
            for cc in range(N):
                h = s.Integer(0)
                if bb == 0 and aa == cc:
                    h += first[cc][cc]
                if cc == 0 and aa == bb:
                    h += first[bb][bb]
                if aa == 0 and bb == cc:
                    h -= first[bb][bb]
                christoffel[aa][bb][cc] = s.factor(s.Rational(1, 2)*inverse[aa, aa]*h)
                dh = s.Integer(0)
                if bb == 0 and aa == cc:
                    dh += second[cc][cc]
                if cc == 0 and aa == bb:
                    dh += second[bb][bb]
                if aa == 0 and bb == cc:
                    dh -= second[bb][bb]
                dchristoffel[0][aa][bb][cc] = s.factor(
                    s.Rational(1, 2)*(inverse_first[aa][aa]*h
                                      + inverse[aa, aa]*dh))

    riemann = [[[[s.Integer(0) for _ in range(N)] for _ in range(N)]
                for _ in range(N)] for _ in range(N)]
    for aa in range(N):
        for bb in range(N):
            for cc in range(N):
                for dd in range(N):
                    value = dchristoffel[0][aa][dd][bb] if cc == 0 else 0
                    value -= dchristoffel[0][aa][cc][bb] if dd == 0 else 0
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
    expected_density = 3*z**7*(
        8*H**4 + 84*H**3*b*p - 154*H**2*b*b*p*p + 28*H**2*b*q
        - 441*H*b**3*p**3 - 252*H*b*b*p*q
        + 168*b**4*p**4 + 231*b**3*p*p*q)
    assert s.simplify(density - expected_density) == 0
    assert s.simplify(density.subs({p: 0, q: 0}) - 24*H**4*z**7) == 0

    boundary = z**7*(36*H**3 + 84*H**2*b*p - 378*H*b*b*p*p + 231*b**3*p**3)
    surviving = z**7*(24*H**4 - 1050*H**2*b*b*p*p
                      + 1323*H*b**3*p**3 - 1113*b**4*p**4)
    total_derivative = (s.diff(boundary, z)*b*z*p
                        + s.diff(boundary, p)*q)
    assert s.simplify(total_derivative + surviving - density) == 0

    result = dict(
        passed=True,
        geometry=dict(dimensions='4+7', external='de Sitter flat slicing at t=0',
                      einstein_frame='a=-7b/2', z='exp(b phi(t))',
                      jet='p=dot(phi), q=ddot(phi)'),
        exact=dict(
            sqrt_abs_G_times_GB11='3*z^7*(8H^4 + 84H^3*b*p - 154H^2*b^2*p^2 + 28H^2*b*q - 441H*b^3*p^3 - 252H*b^2*p*q + 168*b^4*p^4 + 231*b^3*p^2*q)',
            zero_gradient='24*H^4*z^7 = z^7*GB4 for the unwarped 4D de Sitter sector',
            boundary_term='d/dt[z^7*(36H^3 + 84H^2*b*p - 378H*b^2*p^2 + 231b^3*p^3)]',
            surviving_term='z^7*(24H^4 - 1050H^2*b^2*p^2 + 1323H*b^3*p^3 - 1113b^4*p^4)'
        ),
        decision=dict(
            curvature_gradient_cross_terms_nonzero=True,
            boundary_removed_terms_survive=True,
            implication='Curvature and radion gradients generate additional local operators beyond exp(7b phi)*GB4; the normalized scalar model is only a restricted leading control.'
        ),
        caveats=[
            'The external curvature is a constant-H de Sitter jet, not Kerr.',
            'No spatial radion gradients, internal shape modes, fluxes or full R4 completion are included.',
            'This is a local tensor identity and does not by itself solve the reduced equations.',
            'No physical black-hole or observational claim is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        sympy=s.__version__,
        scope='Exact local curvature-plus-derivative GB control; not a Kerr reduction or full compactification.'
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
