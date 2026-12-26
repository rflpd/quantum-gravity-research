"""Independent formulae for the finite first-band equations."""
from pathlib import Path
from math import factorial, comb
import json
import sys

from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from modular_integer_verify import norm, parse

SIZE = 157
ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'


def polynomials(modes=((0,199),(2,77),(4,13),(6,9),(8,5))):
    powers = [(-4*R.pi())**i/factorial(i) for i in range(1+max(n for _,n in modes))]
    return {m:[P([powers[i]*comb(n+2*m,n-i) for i in range(n+1)])
               for n in range(1,stop+1,2)]
            for m,stop in modes}


def values(d,j,n,polys,derivative=False):
    t,p = d-R(21)/4,2*R.pi()
    out = []
    for m,block in polys.items():
        h = sum((-1)**k*comb(m,2*k)*j**(m-2*k)*(t*t-j*j)**k for k in range(m//2+1))
        dh = sum((-1)**k*comb(m,2*k)*j**(m-2*k)*k*2*t*(t*t-j*j)**(k-1)
                 for k in range(1,m//2+1))
        for f in block:
            value = h*f(t)
            out.append(h*f.derivative()(t)+dh*f(t)-p*value if derivative else value)
    b = R(3)/4
    out.append(sum(s*(p*(1-y)*t).exp()*(-p*y if derivative else 1)
                   for y,s in ((b,1),(1/b,-1/b))))
    y = R(3).sqrt()/2
    slope = 1/(2*y)-p*t
    for v,dv in ((slope,-p),(slope*slope-1/(2*y*y)+(p*j)**2,-2*p*slope)):
        out.append((-1)**abs(j)*(p*(1-y)*t).exp()*(dv-p*y*v if derivative else v))
    weight = n*(-p*d).exp()
    return [weight*v for v in out]


def domain(packet,size=SIZE):
    d,j,n = packet['fixed']
    if any(type(x)!=int for x in (d,j,n)) or d!=8 or j not in (0,1,2) or n<=0 or j and n%2:
        raise ValueError('fixed atom')
    pts,r = parse(packet,size)
    if any(not (x-r>R(33)/4 and x-r>R(21)/4+k and k>=0 and (k==0 or m%2==0))
           for x,k,m in pts):
        raise ValueError('moving support')
    return (R(d),j,n),pts,r


def verify(packet,modes=None):
    ctx.dps=1050
    basis = polynomials() if modes is None else polynomials(modes)
    size = 3+sum(map(len,basis.values()))
    fixed,pts,r = domain(packet,size)
    atoms = [(R(u+v),u-v,(-1)**(u+v)) for u in (0,1) for v in (0,1)]
    atoms.extend([fixed]+pts)
    val = [values(*atom,basis) for atom in atoms]
    residual = M(size,1,[sum(row) for row in zip(*val,strict=True)])
    box = R(0,r.upper())
    jac = M([values(d+box,j,n,basis,True) for d,j,n in pts]).transpose()
    I = M(size,size)
    for i in range(size):
        I[i,i] = 1
    C = jac.mid().solve(I,algorithm='approx').mid()
    L = norm(I-C*jac)
    err = norm(C*residual)
    if not (L<1 and err+L*r<r):
        raise ArithmeticError('box',L.str(15),err.str(15))
    return fixed[1:],(min(d for d,j,n in pts)+box).str(17),L.str(9),err.str(9)


def extra_harmonic(packet):
    """Unfitted m=10,n=1 equation with the same Boltzmann normalization."""
    fixed,pts,r = domain(packet)
    box = R(0,r.upper())
    def term(d,j,n):
        t = d-R(21)/4
        prev,cur = R(1),R(j)
        for _ in range(9):
            prev,cur = cur,2*j*cur-t*t*prev
        return n*(-2*R.pi()*d).exp()*cur*(21-4*R.pi()*t)
    return (term(R(0),0,1)+term(R(1),1,-2)+term(R(2),0,1)+term(*fixed)
            +sum(term(d+box,j,n) for d,j,n in pts))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for name in sys.argv[1:] or (ROOT/'first-0.json',ROOT/'first-1.json'):
        packet = json.loads(Path(name).read_text())
        print(verify(packet),flush=True)
        print('extra harmonic',extra_harmonic(packet).str(12))
