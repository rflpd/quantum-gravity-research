"""E149. An all-spin obstruction for the E148 support, with arbitrary counts."""
import json
from math import comb
from pathlib import Path
from flint import arb as R, arb_poly as P, ctx
from einstein_common import roots, interpolate, divide
from einstein_thermal import key
from modular_integer_verify import decimal

SOURCE = Path(__file__).resolve().parents[1]/'data/derived/einstein/lift.json'


def bernstein(h, i):
    return R(sum((-1)**(h+l)*comb(2*h, 2*l)*comb(20-h, i-l)
                 for l in range(h+1) if 0 <= i-l <= 20-h))/comb(20, i)


def fixed(fs, j):
    t = P([0, 1])
    x = 2*j*j-t*t
    a, b = P([1]), x
    result = P()
    for f in fs:
        result += a*f
        a, b = b, 2*x*b-t**4*a
    return result


def verify():
    ts = roots(100)[4:]
    weights = json.loads(SOURCE.read_text())
    assert len(ts) == 45 and len(weights) == 66
    it = iter(map(decimal, weights))
    fs = [sum(next(it)*f for f in interpolate(ts, 2*h, 11-h)) for h in range(11)]
    p, a = 2*R.pi(), R(21)/4
    poly = [fixed(fs, j) for j in range(11)]
    vacuum = sum((-1)**(l+r)*(-p*(l+r)).exp()*poly[abs(l-r)](l+r-a)
                 for l in (0, 1) for r in (0, 1))
    assert vacuum > R('.0185')
    for k in key:
        for j in range(k//40+1):
            assert poly[j](R(k)/40) > 0
    u = P([R(1099)/100, 1])
    radial = [u**(2*h)*divide(f, ts)(u) for h, f in enumerate(fs)]
    for i in range(21):
        row = sum(bernstein(h, i)*f for h, f in enumerate(radial))
        assert row.degree() == 111 and all(x > 0 for x in row.coeffs())
    # Charge every other copy from 3 through 10.99 inclusive at the worst rate.
    cap = R(0)
    for j, f in enumerate(poly):
        for k in range(max(30, 10*j), 110):
            g = f(P([R(2*k+1)/20, R(1)/20]))
            loss = sum(abs(x) for x in g.coeffs()[1:])-g[0]
            upper = (loss*(-p*(R(k)/10+a)).exp()).upper()
            cap = max(cap, upper)
    assert 13*10**18*cap < R('.00076')
    assert vacuum > 3*10**20*cap
    print('vacuum', vacuum.str(10), 'per-copy cap', cap.str(10),
          'positive Bernstein coefficients', 21*112)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps = 510
    verify()
