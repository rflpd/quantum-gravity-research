"""Interval verifier for the primary spin susceptibility at the self-dual point."""
from math import comb, factorial
import json
from pathlib import Path

from flint import arb as R, arb_poly as P, ctx
from einstein_band import positive_interval

T = P([0,1])


def basis(order, coeffs, spins):
    it = iter(coeffs)
    blocks = []
    for m in spins:
        block = P([0])
        for n in range(1,order-2*m+1,2):
            block += P([comb(n+2*m,n-k)*(-4*R.pi())**k/factorial(k)
                        for k in range(n+1)])*R(next(it))
        blocks.append(block)
    assert not list(it)
    return blocks


def row(B,j):
    # t^(2i) T_(2i)(j/t), generated as polynomials at fixed j.
    first = 2*j*j-T**2
    prev,cur = P([1]),first
    result = B[0]
    for block in B[1:]:
        result += block*cur
        prev,cur = cur,2*first*cur-T**4*prev
    return result


def cover(poly,l,r,depth=0):
    if positive_interval(poly,l,r):
        return 1
    mid = (l+r)/2
    if not (poly(l)>0 and poly(mid)>0 and poly(r)>0 and depth<26):
        raise ArithmeticError('unverified interval',l,r,poly(mid).str(7))
    return cover(poly,l,mid,depth+1)+cover(poly,mid,r,depth+1)


def verify(B,cut,ratio,stop=20,start=20,sign=0):
    """Use sign=0 for fractions, ±1 for bounds including vacuum and descendants."""
    assert sign in (0,1,-1)
    const, slope = (-ratio, R(sign)) if sign else (R(0), -ratio)
    assert 0 < cut and 3 < stop <= start
    q = (-2*R.pi()).exp()
    vac = sum((-q)**(l+r)*row(B,l-r)(R(l+r)-R(21)/4)
              for l in (0,1) for r in (0,1))
    if sign:
        vac += sign*2*q+ratio*(1-q)**2
    if not vac<0:
        raise ArithmeticError('vacuum',vac)
    pieces = 0
    for j in range(start):
        lower = max(R(j),R(11)/4)
        f = -row(B,j)+const+slope*j**2
        change = min(R(j)+cut,R(stop))
        for a,b,z in ((lower,change,f), (max(lower,change),R(stop),f if sign else f+j**2),
                      (max(lower,R(stop)),R(start),f)):
            if b>a:
                try:
                    pieces += cover(z,a,b)
                except ArithmeticError as e:
                    raise ArithmeticError(j,*e.args) from e
    # z=J²/t² in [0,1]. Bound the stricter sign for every real z.
    X = T+start
    first = 2*T-1
    prev,cur = P([1]),first
    zpolys = [prev]
    for _ in B[1:]:
        zpolys.append(cur)
        prev,cur = cur,2*first*cur-prev
    powers = [-(block*T**(2*i))(X) for i,block in enumerate(B)]
    for k in range(max(f.degree() for f in powers)+1):
        z = sum(f[k]*p for f,p in zip(powers,zpolys)) + slope*(X**2)[k]*T
        if k==0:
            z += const
        try:
            pieces += cover(z,R(0),R(1))
        except ArithmeticError as e:
            raise ArithmeticError('tail',k,*e.args) from e
    return vac,pieces


ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'


def packet(name):
    data = json.loads((ROOT/f'rotation-{name}.json').read_text())
    spins = data['modes']
    assert data['order']==21 and spins==list(range(0,6 if name=='interior' else 10,2))
    return basis(data['order'],data['coefficients'],spins)


def descendants():
    q = (-2*R.pi()).exp()
    # successive tail terms have ratio below 2q starting at k=11.
    v = sum(2*k*k*q**k/(1-q**k)**2 for k in range(1,11))
    return v+R(0,2*121*q**11/((1-q**11)**2*(1-2*q)))


def run():
    lower,upper = R('0.839'),R('0.853')
    for name,cut,ratio,stop,sign in (
        ('interior',R(1),R('0.82'),20,0),
        ('classical',R(1)/12,R('0.94'),R(39)/4,0),
        ('lower',R(1),lower,20,1),
        ('upper',R(1),-upper,20,-1)):
        vac,pieces=verify(packet(name),cut,ratio,stop,start=25 if name=='lower' else 20,sign=sign)
        print(name,vac.str(10),pieces)
    v = descendants()
    print('variance', (lower+v).str(10), (upper+v).str(10))
    print('family share', (R('0.94')*lower/(lower+v)).str(10))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.dps=100
    run()
