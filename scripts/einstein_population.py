"""E52. Independent of search. All-spin tests on free primary spectra."""
import json
from math import comb,factorial
from flint import arb as R, arb_poly as P, ctx
from einstein_rotation import cover,ROOT
from modular_integer_verify import decimal

T = P([0,1])


def blocks(case):
    out = []
    coeff = iter(case['coefficients'])
    for m in range(24):
        f = P([])
        if case['signed'] or m%2==0:
            for n in range((1+m)%2,24-m,2):
                f += decimal(next(coeff))*P([comb(n+2*m,n-i)*(-4*R.pi())**i/factorial(i)
                                             for i in range(n+1)])
        out.append(f)
    if list(coeff):
        raise ValueError('coefficient count')
    return out


def angular(blocks,j,t):
    a,b = P([1]),P([j]) if type(j)==int else j
    f = P([])
    for block in blocks:
        f += a*block
        a,b = b,2*j*b-t*t*a
    return f


def tail(B,join):
    v = [f(T+join)*(T+join)**m for m,f in enumerate(B)]
    n = 0
    for k in range(24):
        f = angular([g[k] for g in v],T,1)
        n += cover(f,R(-1),R(1))
    return n


def contribution(f,left,right,steps=256):
    """Upper bound on any single negative contribution in the target interval."""
    p = 2*R.pi()
    width = (right-left)/steps
    cap = R(0)
    for i in range(steps):
        lo = left+i*width
        val = f(T+lo)(R(width/2,(width/2).upper()))
        cap = max(cap,(-val*(-p*(lo+R(21)/4)).exp()).upper())
    return cap


def verify(case,join=25,steps=256):
    if case['signed'] != (case['spin']!=0):
        raise ValueError('signed-spin convention')
    B = blocks(case)
    target,cut = case['spin'],R(case['cut'])-R(21)/4
    q = (-2*R.pi()).exp()
    V = sum((-q)**(l+r)*angular(B,l-r,T)(R(l+r)-R(21)/4) for l in (0,1) for r in (0,1))
    if not V>0:
        raise ArithmeticError('vacuum')
    if not (0<=target<join and max(R(target),R(11)/4)<cut<join):
        raise ValueError('cut')
    n = 0
    for j in range(1-join if case['signed'] else 0,join):
        lo = max(R(abs(j)),R(11)/4)
        f = angular(B,j,T)
        if j==target:
            start = max(lo,R(case['lower'])-R(21)/4)
            if not start<cut:
                raise ValueError('window')
            if lo<start:
                n += cover(f,lo,start)
            cost = contribution(f,start,cut,steps)
            lo = cut
        try:
            n += cover(f,lo,R(join))
        except ArithmeticError as e:
            raise ArithmeticError('spin',j) from e
    if not cost>0:
        raise ArithmeticError('no negative contribution')
    return V,V/cost,n,tail(B,join)


def first_tradeoff():
    """Combine E15 and E45, replaying the input sign conditions."""
    import einstein_first_bound as first
    from einstein_band import functional,positive_interval
    with ctx.workdps(1120):
        g,p = R(11)/4,2*R.pi()
        F,raw = functional(100,R(3))
        A = -raw*(8*p).exp()/F(g)
        F = F*(1/F(g))
        if not (A>0 and positive_interval(p*F-F.derivative(),g,R(3))):
            raise ArithmeticError('thermal weight')
        B = first.blocks()
        # E45 already certifies all spins from 3 on. Its interval and
        # count checks use a smaller working precision.
        with ctx.workdps(420):
            first.verify(first.blocks())
        q = (-p).exp()
        V = sum((-q)**(i+j)*first.row(B,i-j)(R(i+j)-R(21)/4)
                for i in (0,1) for j in (0,1))
        if not V>0:
            raise ArithmeticError('normalization')
        alpha = R(319)/1000
        H = [first.row(B,j)*(A*q**8/V)-alpha*F for j in (0,1,2)]
        if not (positive_interval(H[1],R(47)/16,R(3)) and positive_interval(H[2],g,R(3))):
            raise ArithmeticError('unrestricted band')
        if not all(h(g)<0 and positive_interval(h.derivative()-p*h,g,R(3)) for h in H[:2]):
            raise ArithmeticError('counted band')
        return [-A*(1+alpha)/h(g) for h in H[:2]]


if __name__=='__main__':
    ctx.dps = 120
    for case in json.loads((ROOT/'population.json').read_text()):
        V,N,n,m = verify(case)
        print(case['spin'],case['lower'],case['cut'],N.str(9),n,m,flush=True)
    print('tradeoff',*(x.str(25) for x in first_tradeoff()))
