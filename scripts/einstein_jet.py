"""E51. Test continuation of paired E49 packets to all degree 23 rows."""
import json
from flint import arb as R, arb_poly as P, ctx
from einstein_first_check import ROOT, domain, polynomials
from einstein_rotation import row, cover
from modular_integer_verify import decimal

T = P([0,1])
MODES = [(m,23-m) for m in range(0,23,2)]


def blocks(coefficients):
    if len(coefficients)!=78:
        raise ValueError('expected 78 coefficients')
    it = iter(map(decimal,coefficients))
    return [sum(f*next(it) for f in fs) for fs in polynomials(MODES).values()]


def exterior(B,cut,join=25):
    """Fixed integer spins in the compact part, continuous spin ratio above."""
    lo = R(cut)-R(21)/4
    if not 0<lo<join:
        raise ValueError('cutoff')
    small = sum(cover(row(B,j),max(lo,R(j)),R(join)) for j in range(join))
    shifted = [b(T+join)*(T+join)**(2*i) for i,b in enumerate(B)]
    large = 0
    for k in range(24):
        a,b = P([1]),2*T-1
        poly = P([])
        for f in shifted:
            poly += a*f[k]
            a,b = b,2*(2*T-1)*b-a
        large += cover(poly,R(0),R(1))
    return small,large


def core(packet,cut):
    fixed,points,r = domain(packet,228)
    yield fixed
    for d,j,n in points:
        if d+r<cut:
            yield d,j,n
        elif not d-r>=cut:
            raise ValueError('ambiguous cutoff')
    for offset in range(10,14):
        for j in range(cut-offset):
            yield R(j+offset),j,1 if j==0 else 2


def margin(B,packet,cut,delta,relative):
    """Lower bound for independently split and moved groups of primaries."""
    if not (delta>0 and 0<=relative<1):
        raise ValueError('movement')
    a,p = R(21)/4,2*R.pi()
    nominal = sum((-1)**(u+v)*(-p*(u+v)).exp()*row(B,u-v)(R(u+v)-a)
                  for u in (0,1) for v in (0,1))
    movement = counts = R(0)
    for d,j,n in core(packet,cut):
        f = row(B,j)(T+d-a)
        weight = n*(-p*d).exp()
        nominal += weight*f[0]
        counts += weight*relative*abs(f[0])
        slope = f.derivative()-p*f
        cap = sum(abs(c)*delta**k for k,c in enumerate(slope.coeffs()))
        movement += weight*(1+relative)*delta*(p*delta).exp()*cap
    return nominal,counts,movement


def verify(case):
    spin,cut = case['spin'],case['cut']
    B = blocks(case['coefficients'])
    parts = exterior(B,cut)
    packet = json.loads((ROOT/f'orbit-{spin}.json').read_text())
    delta = decimal(case['radius'])
    # Account separately for the unresolved E49 root inside its original box.
    v,c,m = margin(B,packet,cut,delta+decimal(packet['radius']),delta)
    error = chiral_norm(case['coefficients'])*R(5)/2**25
    if not v-c-m>error:
        raise ArithmeticError('inconclusive core',v.str(9),c.str(9),m.str(9))
    return parts,v,c,m


def chiral_norm(coefficients):
    """Bound sum of absolute coefficients in the product Laguerre basis."""
    from math import factorial
    it = iter(map(decimal,coefficients))
    return sum(abs(next(it))*4**m*2**n*factorial(m+n)
               /factorial(n)/(4*R.pi())**m
               for m,k in MODES for n in range(1,k+1,2))


if __name__=='__main__':
    ctx.dps = 155
    for case in json.loads((ROOT/'jet.json').read_text()):
        parts,v,c,m = verify(case)
        print(case['spin'],case['cut'],case['radius'],parts,
              *(x.str(10) for x in (v,c,m,v-c-m,chiral_norm(case['coefficients'])*R(5)/2**25)))
