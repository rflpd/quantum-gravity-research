"""S projection at small signed spins. Positive remainder bounded using the gap."""
import json
from flint import arb as R,ctx
from einstein_infinite_check import CASE
from modular_integer_verify import parse


def V(y):
    p = 2*R.pi()
    return (p*R(21)/4*y).exp()*(1-(-p*y).exp())**2


def selfdual():
    p = 2*R.pi()
    # At y=1 derivative of sqrt(y) Z(y) is zero.
    return V(R(1))*(R(1)/2+p*21/4+2*p/(p.exp()-1))/(p*11/4-R(1)/2)


def projections(b,panels=4096):
    p = 2*R.pi()
    a = R(21)/4
    L = b+1/(4*b)
    if not (L>=1 and b>0):
        raise ValueError('temperature')
    total = [R(0)]*3
    err = R(0)
    h = R(1)/(2*panels)
    fixed = selfdual()
    low = R(1)/L
    mass = L*(V(L)+fixed*(-p*(L-1)*R(11)/4).exp())-V(low)
    for k in range(panels):
        x = R(2*k+1,1)*h/2
        den = b*b+x*x
        y = b/den
        q = (-p*y).exp()
        vac = (p*a*y).exp()*(1+q*q-2*q*(p*x/den).cos())/den.sqrt()
        for j in range(3):
            total[j] += (j*p*x).cos()*vac
        err += mass*(-p*(y-low)*R(11)/4).exp()/den.sqrt()
    vac0 = (p*a*b).exp()
    q0 = (-p*b).exp()
    coeffs = [vac0*(1+q0*q0),-q0*vac0,R(0)]
    return [v*2*h-c+R(0,(2*h*err).upper()) for v,c in zip(total,coeffs)]


def check(panels=4096):
    ctx.dps = 60
    b,c = R(4)/5,R(3)/4
    p = 2*R.pi()
    major,minor = projections(b,panels),projections(c,panels)
    pts,rad = parse(json.loads(CASE.read_text()),126)
    rows = []
    for j,(u,v) in enumerate(zip(major,minor)):
        residual = u-(-p*(b-c)*R(39)/4).exp()*v
        count = residual*(p*b*R(11)/4).exp()
        actual = sum(n*(-p*b*(d+R(0,rad.upper())-R(21)/4)).exp() for d,k,n in pts if k==j)/(2 if j else 1)
        rows.append((u,v,count,actual))
    return rows


if __name__=='__main__':
    for i,row in enumerate(check()):
        print(i,[x.str(12) for x in row])
