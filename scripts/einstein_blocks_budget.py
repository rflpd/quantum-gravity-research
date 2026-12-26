"""E139. Compare the sufficient density floor with both E15 moments."""
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_band import functional


def charge(poly):
    # Nonnegative normalized test on [3,infinity). Each signed spin row
    # has d-omega length at most one on [k,k+1] for k>=3.
    p=2*R.pi()
    g=R(11)/4
    alpha=p*(R(21)/2).sqrt()
    costs=[]
    for k in range(3,200):
        F=poly(P([R(2*k+1)/2,R(1)/2]))
        peak=sum(abs(c) for c in F.coeffs())*(-p*(k-g)).exp()
        density=10**9 if k<37 else (alpha*R(k+1).sqrt()).exp()/200
        costs.append((peak*density*(2*k+3)).upper())
    # At 200 use the tangent line to alpha sqrt(t) and split the damping.
    U=R(200)
    rate=(p-alpha/(2*U.sqrt()))/2
    assert rate>0
    shifted=poly(P([U,1]))
    cap=sum(abs(c)*((k/(rate*R(1).exp()))**k if k else R(1))
            for k,c in enumerate(shifted.coeffs()))
    z=(-rate).exp()
    total=cap*(alpha*U.sqrt()-p*(U-g)).exp()/200*(403/(1-z)+2*z/(1-z)**2)
    print('3..37, 37..200, beyond',*(x.str(9) for x in
          [sum(costs[:34]),sum(costs[34:]),total]),flush=True)
    return sum(costs)+total


def budget():
    g,p=R(11)/4,2*R.pi()
    with ctx.workdps(1120):
        f,v=functional(100,R(3))
        h,w=functional(100)
        A,B=-v*(8*p).exp()/f(g),-w*(8*p).exp()/h(g)
        f,h=f*(-1/f(g)),h*(1/h(g))
    assert 0<A<B
    assert charge(f)<2*10**9 and charge(h)<10**9
    count=166000000000000000000
    # Cover all permitted actual integrated floor charges, no need to
    # substitute the upper bounds as if they were exact moments.
    b=M(2,1,[B-count-R(0,10**9),count-A-R(0,2*10**9)])
    def column(t):
        u=R(t,'1e-12')
        return [q(u-t)*(-p*(u-g)).exp() for q in
                (h(P([t,1])),f(P([t,1])))]
    # A normalized uniform density against dt in each tiny interval.
    cols=[column(t) for t in (R('3.005'),R(4))]
    x,y=M(cols).transpose().solve(b).entries()
    print('positive masses',x.str(10),y.str(10))
    assert 0<x<R('1e21') and R('1e24')<y<R('8e26')
    return x,y


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=300
    budget()
