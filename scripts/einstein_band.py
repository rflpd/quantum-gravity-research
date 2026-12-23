"""Thermal functionals bounding the mass in a low primary band at c=64."""
import json
from math import comb,factorial
from pathlib import Path
from flint import arb as R,arb_mat as M,arb_poly as Poly,ctx
from modular_bootstrap_certificate import cover_halfline

SRC = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap/high-p100.json'


def nodes(order):
    data = json.loads(SRC.read_text())
    row = next(v['high'] for v in data['selected'] if v['high']['P']==order)
    return row['levels_t'][1:]


def functional(order,cut=None):
    other = [R(x) for x in nodes(order)]
    ts = ([cut] if cut is not None else [])+other
    size = len(ts)+len(other)+1
    if len(other)!=order//2-1 or not all(x>3 for x in other) or not all(
        x<y for x,y in zip(other,other[1:])):
        raise ValueError('invalid nodes')
    p = 2*R.pi()
    powers = [(-2*p)**i/factorial(i) for i in range(2*size)]
    basis = [Poly([comb(k,i)*powers[i] for i in range(k+1)]) for k in range(1,2*size,2)]
    equations = [[f(t) for f in basis] for t in ts]
    equations += [[f.derivative()(t) for f in basis] for t in other]
    a = M([r[:-1] for r in equations])
    c = a.solve(M([[r[-1]] for r in equations]))
    f = sum((c[i,0]*v for i,v in enumerate(basis[:-1])),-basis[-1])
    q = (-p).exp()
    u = -R(21)/4
    vac = f(u)-2*q*f(u+1)+q*q*f(u+2)
    h = f
    for t in ts+other:
        h,rem = divmod(h,Poly([-t,1]))
        if not rem[0].contains(0):
            raise ArithmeticError('bad division')
    if h.degree()!=size:
        raise ArithmeticError('degree')
    cover_halfline(h(Poly([R(11)/4,1])))
    return f,vac


def positive_interval(poly,l,r):
    # (1+u)^d f(l+(r-l)/(1+u)), including its leading term at l.
    d = poly.degree()
    coeff = poly(Poly([l,r-l])).coeffs()
    z = Poly(coeff[::-1])(Poly([1,1]))
    return len(coeff)==d+1 and all(z[k]>0 for k in range(d+1))


def bound(order,lower=True,cut='3'):
    ctx.dps = 10*order+120
    b,g,a,p = R(cut),R(11)/4,R(21)/4,2*R.pi()
    if not g<b<=3:
        raise ValueError('cutoff')
    f,v = functional(order,b if lower else None)
    if not (v>0 if lower else v<0):
        raise ArithmeticError('vacuum')
    deriv = f.derivative()-p*f
    if not positive_interval(deriv if lower else -deriv,g,b):
        raise ArithmeticError('monotonicity')
    def count(t):
        return -v*(p*(a+t)).exp()/f(t)
    return count(g),None if lower else count(b)


if __name__=='__main__':
    for order in (60,80,100):
        for lower in (True,False):
            print(order,lower,[x.str(15) for x in bound(order,lower) if x is not None],flush=True)
