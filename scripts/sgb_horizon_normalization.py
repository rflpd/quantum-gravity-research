"""Symbolic metric derivation of the retained horizon-functional normalization."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s
import sgb_native_horizon as native
from sgb_nonpolynomial_qr import digest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-horizon-normalization-v1/report.json'
STATIC = ROOT/'data/derived/sgb-static-gauge-map-v1/report.json'


def calculate():
    r, a, u, R, z = s.symbols('r a u R z', real=True)
    h1, h2, h3, h4, d1, d2, d4 = s.symbols('h1 h2 h3 h4 d1 d2 d4', real=True)
    sigma, delta = r*r+a*a*u*u, r*r-2*r+a*a
    A = (r*r+a*a)*sigma+2*a*a*r*(1-u*u)
    tt = -(1-2*r/sigma)+z*h1
    tp = -2*a*r*(1-u*u)/sigma*(1+z*h2)
    pp = (1-u*u)*A/sigma*(1+z*h4)
    lapse = tp**2/pp-tt
    n0 = s.factor(lapse.subs(z, 0))
    n1 = s.factor(s.diff(lapse, z).subs(z, 0))
    K = 4*a*a*r*r*(1-u*u)/(sigma*A)
    assert s.cancel(n0-sigma*delta/A) == 0
    assert s.cancel(n1-(-h1+K*(2*h2-h4))) == 0
    omega0 = s.cancel((-tp/pp).subs(z, 0))
    omega1 = s.cancel(s.diff(-tp/pp, z).subs(z, 0))
    assert s.cancel(omega1-omega0*(h2-h4)) == 0

    def horizon(expr):
        numerator, denominator = s.fraction(s.cancel(expr.subs(r, R)))
        constraint = a*a-R*(2-R)
        return s.factor(s.cancel(s.rem(numerator, constraint, a)/s.rem(denominator, constraint, a)))

    n0prime = horizon(s.diff(n0, r))
    expected_prime = (R*R+a*a*u*u)*(R-1)/(2*R*R)
    assert horizon(n0prime-expected_prime) == 0
    kappa0 = (R-1)/(2*R)
    # kappa = 1/2 sqrt(N2_r * Delta_r / (Sigma*(1+z*H3))).
    # This uses a smooth fixed horizon and its constant angular-velocity generator.
    assert horizon(n0prime*(2*r-2)/(4*sigma)-kappa0**2) == 0
    assert horizon(omega0-a/(2*R)) == 0
    dn1 = s.diff(n1, r)+s.diff(n1, h1)*d1+s.diff(n1, h2)*d2+s.diff(n1, h4)*d4
    geometric_kappa1 = kappa0*(horizon(dn1)/n0prime-h3)/2
    native_kappa1 = (R-1)/(4*R)*((-d1+s.diff(K, r)*(2*h2-h4)+K*(2*d2-d4)).subs(r, R)/expected_prime-h3)
    assert horizon(geometric_kappa1-native_kappa1) == 0
    assert horizon(geometric_kappa1.subs({h1:0,h2:0,h3:0,h4:0,d1:0,d2:0,d4:0})) == 0
    # A radial-metric-only perturbation rejects a missing factor of two.
    probe = horizon(geometric_kappa1.subs({h1:0,h2:0,h3:1,h4:0,d1:0,d2:0,d4:0}))
    assert s.cancel(probe+kappa0/2) == 0 and s.cancel(probe+kappa0) != 0
    assert horizon(omega1-(h2-h4)) != 0

    raw = json.loads(STATIC.read_text())
    local_r = s.symbols('r', positive=True)
    H1 = s.sympify(raw['H1'], locals={'r':local_r})
    H3 = s.sympify(raw['H3'], locals={'r':local_r})
    static_result = s.factor(-(s.diff(H1,local_r).subs(local_r,2)+s.Rational(1,2)*H3.subs(local_r,2))/4)
    assert static_result == s.Rational(73,480) == s.sympify(raw['surface_gravity_correction'])
    with mp.workdps(100):
        field = [mp.mpf(0)]*24
        field[0] = mp.mpf(str(H1.subs(local_r,2)))
        def exact(v):
            num, den = s.fraction(v)
            return mp.mpf(int(num))/mp.mpf(int(den))
        field[1] = exact(s.diff(H1,local_r).subs(local_r,2))
        field[12] = field[18] = exact(H3.subs(local_r,2))
        measured = native.quantities(field, mp.mpf(0), mp.mpf(2), mp.mpf(0))
        assert abs(measured[1]-mp.mpf(73)/480) < mp.mpf('1e-95')
        static_native = mp.nstr(measured[1], 70)
        # Generic nonsingular rational rotating jets test the actual native routine.
        aa, rr, uu = mp.mpf(3)/5, mp.mpf(9)/5, mp.mpf(2)/7
        field = [mp.mpf(i+1)/37 for i in range(24)]
        observed = native.quantities(field, aa, rr, uu)
        subs = {a:s.Rational(3,5), R:s.Rational(9,5), u:s.Rational(2,7),
                h1:s.Rational(1,37),h2:s.Rational(7,37),h3:s.Rational(13,37),h4:s.Rational(19,37),
                d1:s.Rational(2,37),d2:s.Rational(8,37),d4:s.Rational(20,37)}
        predicted = exact(s.cancel(geometric_kappa1.subs(subs)))
        assert abs(observed[1]-predicted) < mp.mpf('1e-95')
    paths = (Path(__file__), Path(native.__file__), STATIC,
             ROOT/'scripts/sgb_static_gauge_map.py', ROOT/'scripts/sgb_rotating_pilot.py')
    return dict(passed=True, sympy=s.__version__,
                assumptions='M=1, time normalization unchanged, nonextremal positive-spin Kerr, fixed smooth null horizon, constant horizon-generator angular velocity. Algebraic jet control need not itself solve the boundary conditions.',
                lapse0=str(n0), lapse1=str(n1),
                kappa0='(R-1)/(2*R)', kappa1='kappa0/2*(d_r(lapse1)/d_r(lapse0)-H3)|R',
                omega0='a/(2*R)', omega1='omega0*(H2-H4)|R',
                static_kappa1=str(static_result), static_native=static_native,
                controls=['zero perturbation Kerr', 'exact static73/480', 'radial-only factor-two rejection',
                          'missing angular-velocity prefactor rejection', 'generic rational jets versus native implementation'],
                hashes={str(path.relative_to(ROOT)):digest(path) for path in paths},
                scope='Independent symbolic route to the same metric functionals, not independent physical solution validation or a residual-to-field-error bound. omega functional is fractional; native kappa is the additive coefficient under stated assumptions.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=False)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)


if __name__ == '__main__':
    main()
