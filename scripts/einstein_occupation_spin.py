"""E123. Test every allowed primary outside a specified spin/energy window."""
import json
from flint import arb as R, arb_poly as P, ctx
from einstein_first_check import ROOT, polynomials
from einstein_rotation import cover, row
from modular_integer_verify import decimal

MODES=((0,119),(2,59),(4,25),(6,17),(8,13),(10,9),(12,7),(14,5),(16,3),(18,1))


def blocks(path=ROOT/'occupation-spin.json'):
    data=json.loads(path.read_text())
    assert data['target']==[0,1,2] and tuple(map(tuple,data['modes']))==MODES
    it=iter(data['coefficients'])
    result=[sum(decimal(next(it))*g for g in gs) for gs in polynomials(MODES).values()]
    assert not list(it)
    return result


def maximum(f,lo,hi,n=512):
    """Bound -P(t,j) exp(-p Delta) by the mean value theorem."""
    p=2*R.pi()
    d=(hi-lo)/2
    m=(hi+lo)/2
    h=-f(P([m,d]))
    slope=h.derivative()-h*(p*d)
    r=R(1)/n
    result=R(0)
    for i in range(n):
        x=R(2*i+1)/n-1
        z=R(x,r)
        value=h(x)*(-p*(R(21)/4+m+d*x)).exp()
        derivative=slope(z)*(-p*(R(21)/4+m+d*z)).exp()
        result=max(result,(value+r*abs(derivative)).upper())
    return result


def verify(B,join=78):
    assert type(join)==int and join>=5
    x=P([join,1])
    high=[x**(2*i)*f(x) for i,f in enumerate(B)]
    assert max(f.degree() for f in high)==119
    for k in range(120):
        assert high[0][k]>sum(abs(f[k]) for f in high[1:])
    q=(-2*R.pi()).exp()
    V=sum((-q)**(l+r)*row(B,l-r)(R(l+r)-R(21)/4) for l in (0,1) for r in (0,1))
    assert V>0
    g,a,b=R(11)/4,R(94)/25,R(237)/50
    caps=[]
    pieces=0
    for j in range(join):
        f=row(B,j)
        lower=max(g,R(j))
        if j<=2:
            pieces+=cover(f,lower,a)
            caps.append(maximum(f,a,b))
            lower=b
        pieces+=cover(f,lower,R(join))
    assert max(caps)>0
    print('V',V.str(9),'pieces',pieces,'maxima',*(x.str(9) for x in caps))
    print('counts',*((V/x).str(12) for x in caps if x>0))
    return V,caps


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=340
    V,caps=verify(blocks())
    assert V/max(caps)>R("5.132e22")
