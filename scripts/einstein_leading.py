"""E140. Thermal cost of retaining the full leading vacuum image."""
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_band import functional, positive_interval
from einstein_blocks_budget import charge

COUNT=166000000000000000000


def tests():
    g,p=R(11)/4,2*R.pi()
    with ctx.workdps(1120):
        f,v=functional(100,R(3))
        h,w=functional(100)
        A,B=-v*(8*p).exp()/f(g),-w*(8*p).exp()/h(g)
        f,h=f*(-1/f(g)),h*(1/h(g))
        G=h+f
        q,rem=divmod(G,P([-g,1]))
        assert rem[0].contains(0) and positive_interval(q,g,R(3))
    assert 0<A<COUNT<B
    return h,f,A,B


def tail(poly,U):
    p,g=2*R.pi(),R(11)/4
    alpha=p*R(21).sqrt()
    rate=(p-alpha/(2*R(U).sqrt()))/2
    assert rate>0
    cap=sum(abs(c)*((k/(rate*R(1).exp()))**k if k else R(1))
            for k,c in enumerate(poly(P([U,1])).coeffs()))
    z=(-rate).exp()
    return 2*cap*(alpha*R(U).sqrt()-p*(U-g)).exp()*(
            (2*U+3)/(1-z)+2*z/(1-z)**2)


def panels(poly,U,N):
    # On |z-1/2|<=1 use |z^2|<=9/4, Re z^2 >= -7/8.
    g,p=R(11)/4,2*R.pi()
    costs=[]
    shifts=[]
    for k in range(3,U):
        q=poly(P([k,1]))
        radius=R(9)/4
        cap=sum(abs(c)*radius**i for i,c in enumerate(q.coeffs()))
        cap*=192*(2*k+1)*(p*(R(21)*(k+radius)).sqrt()-p*(k-g-R(7)/8)).exp()
        costs.append((4*cap/R(2)**(2*N)).upper())
        shifts.append(q)
    return shifts,sum(costs)


def integrate(h,f,U=200,N=80):
    assert U>=16 and N>0
    hs,eh=panels(h,U,N)
    fs,ef=panels(f,U,N)
    errors=[eh+tail(h,U),ef+tail(f,U)]
    print('errors',*(v.str(6) for v in errors),flush=True)
    p=2*R.pi()
    a,b=p*(R(21)/2).sqrt(),p*(R(13)/2).sqrt()
    ans=[[R(0),R(0)] for _ in range(U)]
    with ctx.workdps(70):
        for i in range(N):
            x,w=R.legendre_p_root(N,i,weight=True)
            z=(1+x)/2
            u=z*z
            # Reuse the two chiral factors at every integer k +/- j.
            def chiral(n):
                r=((n+u)/2).sqrt()
                return ((a*r).cosh()-(b*r).cosh())/r
            c=[chiral(n) for n in range(2*U)]
            for k in range(3,U):
                d=c[k]**2+2*sum(c[k-j]*c[k+j] for j in range(1,k+1))
                weight=d*z*w*(-p*(k+u-R(11)/4)).exp()
                ans[k][0]+=weight*hs[k-3](u)
                ans[k][1]+=weight*fs[k-3](u)
    return ans,errors


def total(values,errors,start,stop=None):
    return [sum(row[i] for row in values[start:stop])+R(0,errors[i])
            for i in range(2)]


def certify():
    h,f,A,B=tests()
    values,errors=integrate(h,f)
    for k in [3,4,5,6,7,8,9,11]:
        H,F=total(values,errors,k)
        print('cut',k,*(x.str(12) for x in [H,F,(B-A)/(H+F),(COUNT-A)/F]),flush=True)
    print('short',*(x.str(8) for x in total(values,errors,3,8)))
    assert max(errors)<R('1e-9')
    H,F=total(values,errors,3)
    assert (B-A)/(H+F)<R('.42941')
    assert (COUNT-A)/F<R('.14667')
    assert (COUNT-A)/total(values,errors,7)[1]<R('.89953')
    H,F=total(values,errors,8)
    assert charge(f)<2*10**9 and charge(h)<10**9
    b=M(2,1,[B-COUNT-H+R(0,10**9),COUNT-A-F+R(0,2*10**9)])
    g,p=R(11)/4,2*R.pi()
    def col(t):
        x=R(t,'1e-12')
        return [q(x-t)*(-p*(x-g)).exp() for q in (h(P([t,1])),f(P([t,1])))]
    ans=M([col(R('3.0001')),col(R(4))]).transpose().solve(b).entries()
    print('T=8 extra masses',*(x.str(9) for x in ans))
    assert all(v>0 for v in ans)
    return ans


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=300
    certify()
