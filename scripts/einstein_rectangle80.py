"""Check a dyadic crossing example and a robust obstruction to extending it."""
from fractions import Fraction
from pathlib import Path
import json
from math import isqrt
from flint import arb as R, ctx

ROOT = Path(__file__).resolve().parents[1] / 'data/derived/einstein'
FILE = ROOT / 'rectangle80.json'
SQUARE = ROOT / 'rectangle80-square.json'
DEN = 4**80


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def load(path=FILE):
    items = json.loads(path.read_text())
    require(len(items) == 406, 'population shape')
    out = []
    seen = set()
    for tick, j, count in items:
        require(type(j) is int and type(tick) is str and type(count) is str
                and tick.isdecimal() and count.isdecimal(), 'integer input')
        e, m = int(tick), int(count)
        require(0 <= j and max(11*DEN//4, j*DEN) <= e <= 160*DEN, 'support')
        require(m > 0 and (not j or m % 2 == 0), 'pairing')
        require((e, j) not in seen, 'duplicate')
        seen.add((e, j))
        out.append((R(e)/DEN, j, m))
    require(sum(m for _, _, m in out) <= 2**(66+14*80), 'copy cap')
    return out


def vacuum():
    return [(-R(21)/4, 0, 1), (-R(17)/4, 1, -2), (-R(13)/4, 0, 1)]


def trace(terms):
    p = 2*R.pi()
    width = 1 + max(j for _, j, _ in terms)

    def evaluate(x, y):
        cos = [(2*j*x).cos_pi() for j in range(width)]
        return sum(w*cos[j]*(-p*t*y).exp() for t, j, w in terms)
    return evaluate


def heat(rows):
    P = trace(rows)
    caps = [(R(3)/4, 2**66)] + [(R(1)/m, 2*m*2**(48*m)) for m in range(2,83)]
    ratios = []
    for h, cap in caps:
        value = P(R(0), h)
        # A dyadic midpoint gives a rational center for each test.
        require(value.rad() < R(1)/4 and value < cap, 'heat')
        ratios.append((value/cap).upper())
    return max(ratios)


def grid(rows):
    H = trace(vacuum()+rows)

    def defect(x, y):
        d = x*x+y*y
        return (H(x,y)-H(-x/d,y/d)/d.sqrt())/2**44

    def root(i, n):
        return (R(2*i+1)/(2*n)).cos_pi()

    n = 80
    errors = []
    for i in range(n//2):  # Reflection in x is exact for paired spins.
        for j in range(n):
            value = defect(root(i,n)/10, 1+root(j,n)/20)
            require(value.rad() < R(2**26)/4**n, 'precision')
            errors.append(abs(value).upper())
    worst = max(errors)
    require(worst < R('4.75e-41') and worst*4**n < 3*2**26, '80 grid')
    # Same levels at n=82 have ticks multiplied by 16.
    fail = abs(defect(root(0,82)/10, 1+root(0,82)/20))
    require(fail*4**82 > 5*2**26, '82 holdout')
    half = defect(R(0),R(1)/2)*2**44/(2*H(R(0),R(2)))
    require(R('-.028') < half < R('-.0279'), 'half height')
    return worst, fail, half


def rectangle_limit():
    # Interpolate the actual residual without adding artificial rounding noise.
    n = 80
    norm = 1 + isqrt(2*n-2)
    def tail(rho):
        return Fraction(4*2**25, (rho-1)*rho**(n-1))
    return tail(4) + norm*tail(5) + norm**2*Fraction('4.75e-41')


def obstruction(rows, epsilon, path=SQUARE):
    require(0 <= epsilon < 1, 'radius')
    p, g = 2*R.pi(), R(11)/4
    box = R(0, epsilon.upper())
    kept = [(t+box, j, m*(1-epsilon)) for t,j,m in rows if t < R(31)/2]
    require(len(kept) == 186, 'prefix')
    terms = vacuum()+kept
    H = trace(terms)
    cap = (-sum(m*(2*p*t-1)*(-p*t).exp() for t,j,m in terms)/(2*p*g-1)).upper()
    require(cap > 0, 'derivative budget')

    def remainder(z):
        # Lowering the height bounds a positive thermal sum from above.
        z = z.lower()
        if z >= 1:
            return cap*(-p*g*(z-1)).exp()
        upper = (H(R(0),1/z)+cap*(-p*g*(1/z-1)).exp())/z-H(R(0),z)
        return upper.upper()

    v = json.loads(path.read_text())
    require(len(v) == 29 and all(type(c) is int for c in v), 'square')
    coeff = [0]*57
    for i, u in enumerate(v):
        for j, w in enumerate(v):
            coeff[i+j] += u*w

    def charge(t):
        z = (-p*t/100).exp()
        value = R(0)
        for c in reversed(v):
            value = z*value+c
        return z**29*value**2

    # Only |J|=5 contributes to residue +5 among the retained groups.
    require(all(j < 91 for _, j, _ in kept), 'aliases')
    known = sum(w*charge(t)/2 for t,j,w in kept if j == 5)
    image, error = R(0), R(0)
    for k, c in enumerate(coeff):
        y = R(29+k)/100
        for i in range(49):
            x = R(i)/96
            d = y*y+x*x
            weight = R(c)*(1 if i in (0,48) else 2)/(96*d.sqrt())
            image += weight*(10*x).cos_pi()*H(-x/d,y/d)
            bound = remainder(y/d)
            require(bound >= 0, 'remainder majorant')
            error += abs(weight)*bound
    margin = known-image-error
    require(margin > 0, 'no strict obstruction')
    return cap, known, image, error, margin.lower()


if __name__ == '__main__':
    with ctx.workdps(150):
        rows = load()
        print('largest heat fraction', heat(rows).str(14))
        print('grid 80, witness 82, signed half discrepancy',
              *(x.str(12) for x in grid(rows)))
        print('rectangle limit approx', float(rectangle_limit()))
        for epsilon in (R(0), R(1)/10**9):
            print('radius', epsilon.str(5), 'cap, known, image, error, margin lower',
                  *(x.str(16) for x in obstruction(rows,epsilon)))
