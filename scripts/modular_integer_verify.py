"""Independent of Newton search. Certify an exact root inside a decimal box."""
from pathlib import Path
from fractions import Fraction
import json
import sys
from flint import arb as R, arb_mat as M, ctx
from modular_spin_verify import tests

CASE = Path(__file__).resolve().parents[1]/'data/derived/integer-pilot/case.json'
N = 122


def decimal(value):
    if type(value) is not str:
        raise ValueError('decimal string required')
    f = Fraction(value)
    return R(f.numerator)/f.denominator


def parse(packet,size=N):
    r = decimal(packet['radius'])
    if not r.is_finite() or not r>0 or len(packet['points'])!=size:
        raise ValueError('invalid radius or size')
    points = []
    for s,j,n in packet['points']:
        d = decimal(s)
        if type(j) is not int or type(n) is not int or n<1:
            raise ValueError('invalid quantum numbers')
        if not d.is_finite() or not d-r>=8 or not d-r>abs(j):
            raise ValueError('invalid domain')
        points.append((d,j,n))
    return points,r


def column(d,j,n,basis,derivative=False):
    p = 2*R.pi()
    t = d-R(21)/4
    w = n*(-p*d).exp()
    result = []
    for a,poly,der in basis:
        fac = 2*j*j-t*t if a else R(1)
        value = poly(t)*fac
        if derivative:
            value = der(t)*fac - p*value - (2*t*poly(t) if a else 0)
        result.append(w*value)
    b = R(3)/4
    result.append(sum(sign*scale*w*(p*(1-y)*t).exp()*(-p*y if derivative else 1)
                      for y,sign,scale in ((b,1,1),(1/b,-1,1/b))))
    y = R(3).sqrt()/2
    slope = 1/(2*y)-p*t
    sign = (-1)**abs(j)
    amplitude = sign*w*(p*(1-y)*t).exp()
    # Constant row rescalings relative to the search do not change roots.
    for f,df in ((slope,-p),(slope*slope-1/(2*y*y)+(p*j)**2,-2*p*slope)):
        result.append(amplitude*(df-p*y*f if derivative else f))
    return result


def norm(a):
    return max(sum(x.abs_upper() for x in row).upper() for row in a.tolist())


def verify(packet,size=N,evaluate_column=column,constant=None):
    ctx.dps = 820
    pts,r = parse(packet,size)
    box = R(0,r.upper())
    basis = [(a,f,f.derivative()) for a,f in tests(80)]
    terms = [evaluate_column(R(l+k),l-k,(-1)**(l+k),basis) for l in (0,1) for k in (0,1)]
    terms.extend(evaluate_column(d,j,n,basis) for d,j,n in pts)
    residual = M(size,1,[sum(row) for row in zip(*terms,strict=True)])
    if constant is not None:
        residual += M(size,1,constant)
    jac = M([evaluate_column(d+box,j,n,basis,True) for d,j,n in pts]).transpose()
    ident = M(size,size)
    for i in range(size):
        ident[i,i] = 1
    pre = jac.mid().solve(ident,algorithm='approx').mid()
    contraction = norm(ident-pre*jac)
    correction = norm(pre*residual)
    if not (contraction<1 and correction+contraction*r<r):
        raise ArithmeticError(('no contraction proof',contraction.str(12),correction.str(12)))
    gap = min(d for d,j,n in pts)+box
    W = sum(n*(-2*R.pi()*(d+box)).exp() for d,j,n in pts if j and d+box<9)
    if any(j and (d+box-9).contains(0) for d,j,n in pts):
        raise ArithmeticError('ambiguous band')
    return dict(points=len(pts),contraction=contraction.str(12),
                correction=correction.str(12),gap=gap.str(35),W=W.str(18))


if __name__=='__main__':
    print(verify(json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else CASE).read_text())))
