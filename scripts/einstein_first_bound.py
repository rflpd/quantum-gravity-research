"""E45. Check the first-band sign test on all allowed primary states."""
import json
from pathlib import Path
from flint import arb as R, arb_poly as P, ctx

from einstein_first_check import ROOT, polynomials
from einstein_rotation import cover, row
from einstein_band import positive_interval

CASE = ROOT/'first-separator.json'
MODES = [[0,159],[2,77],[4,13],[6,9],[8,5]]


def blocks(path=CASE):
    data = json.loads(Path(path).read_text())
    if data['modes']!=MODES or len(data['coefficients'])!=134:
        raise ValueError('expected 134 coefficients')
    polys = polynomials()
    coeff = iter(data['coefficients'])
    return [sum(f*R(next(coeff)) for f in polys[m][:(n+1)//2]) for m,n in MODES]


def verify(B,join=80):
    # For t>=join, |T_m(j/t)|<=1. Bound every coefficient of the
    # shifted angular terms by the corresponding thermal coefficient.
    if type(join)!=int or join<4:
        raise ValueError('join')
    x = P([join,1])
    shifted = [x**(2*i)*block(x) for i,block in enumerate(B)]
    for k in range(160):
        if not shifted[0][k]>sum(abs(f[k]) for f in shifted[1:]):
            raise ArithmeticError('tail',k)
    p = 2*R.pi()
    q = (-p).exp()
    g = R(11)/4
    V = sum((-q)**(l+r)*row(B,l-r)(R(l+r)-R(21)/4)
            for l in (0,1) for r in (0,1))
    if not V>0:
        raise ArithmeticError('vacuum')
    pieces = 0
    needed = []
    # Count only the low-spin intervals where the test can be negative.
    ends = (R(3), R(47)/16)
    for j in range(join):
        f = row(B,j)
        lo = g if j==2 else R(max(3,j))
        if j<2:
            if not (f(g)<0 and positive_interval(f.derivative()-p*f,g,R(3))):
                raise ArithmeticError('weighted monotonicity',j)
            needed.append(-V/(q**8*f(g)))
            lo = ends[j]
        pieces += cover(f,lo,R(join))
    if not (9978214448848909794 < needed[0] < 9978214448848909795 and
            13401468095159426223 < needed[1] < 13401468095159426224):
        raise ArithmeticError('count')
    return V,needed,pieces


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.dps = 420
    v,cost,n = verify(blocks())
    print('vacuum',v.str(12),'counts',*(x.str(26) for x in cost),'pieces',n)
