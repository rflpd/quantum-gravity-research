"""E147–148. Verified thermal seed and bounds for integer replacement."""
from math import factorial
from flint import arb as R, arb_mat as M, arb_poly as P, ctx
from einstein_radial import tail
from einstein_blocks import selector

key=[110,111,154,155,195,196,235,236,273,274,310,344,346,379,380,411,412,439]


def generate():
    # Use only decimal outputs as inputs to the independent checks below.
    n=372
    p=2*R.pi()
    r=R(11)
    a=R(21)/4
    d=[p]
    for i in range(1,n): d.append(-d[-1]*(r*p/i)**2)
    A=M([[r*d[i]/(i+j+1)+int(i==j) for j in range(n)] for i in range(n)])
    def scale(t):return (2*p*(t*a).sqrt()).exp()
    pts=[R(i)/40 for i in key]
    xs=[r+4*(1-(R.pi()*i/140).cos()) for i in [1,2,5,6,9,10,13,14,16,17,20,21,27,34,35,41,46,52]]
    m=len(pts)
    B=M([[d[i]*(u/r)**i for u in pts] for i in range(n)])
    V=M(n,1,[d[i]*(sum(w*((k-a)/r)**i for k,w in enumerate((1,-2,1)))+
                 10**18*r*(1-(3/r)**(i+1))/(i+1)) for i in range(n)])
    L=M([[(x/r)**i for i in range(n)] for x in xs])
    T=M([[scale(x)/10] for x in xs])
    Z=M([a1+[-z for z in b] for a1,b in zip(A.tolist(),B.tolist())]+[l+[0]*m for l in L.tolist()])
    rhs=M(V.tolist()+T.tolist())
    C=Z.solve(rhs,algorithm='approx')
    u=C.entries()
    data=dict(weights=[x.str(265,radius=False) for x in u[n:]],coeffs=[x.str(265,radius=False) for x in u[:n]])
    return data


def certify(h,l,r,depth=0):
    q=h(P([(l+r)/2,(r-l)/2]))
    if q[0]>sum(abs(x) for x in q.coeffs()[1:]):return 1
    if depth>15:
        raise ValueError('polynomial sign unresolved on [%s, %s]'%(l,r))
    m=(l+r)/2
    return certify(h,l,m,depth+1)+certify(h,m,r,depth+1)


def verify(seed):
    c=list(map(R,seed['coeffs']))
    w=list(map(R,seed['weights']))
    p,r,a=2*R.pi(),R(11),R(21)/4
    pts=[R(i)/40 for i in key]
    n=len(c)
    q=P(c)
    norm=sum(abs(x) for x in c)
    tv=(r*(q*q).integral()(R(1))).sqrt()*r.sqrt()+sum(w)+8*10**18
    print('tv',tv.str(7),'norm',norm.str(7),flush=True)
    mom=[(-a,1),(1-a,-2),(2-a,1)]+list(zip(pts,w))
    N=760
    d=[p]
    for i in range(1,N): d.append(-d[-1]*(r*p/i)**2)
    def moment(k):
        return sum(x*(t/r)**k for t,x in mom)+10**18*r*(1-(3/r)**(k+1))/(k+1)-r*sum(v/(k+i+1) for i,v in enumerate(c))
    vals=[b*moment(k) for k,b in enumerate(d)]
    e=sum(abs(x-y) for x,y in zip(vals,c))+tail(n,121)*(tv+4)
    print('error',e.str(8),'high',((tv+4)*tail(N,891)).str(7),flush=True)
    ints=[int((v+R(1)/2).floor().unique_fmpz()) for v in w]
    delta=[z-x for z,x in zip(ints,w)]
    l=156
    dd=[p]
    for i in range(1,l): dd.append(-dd[-1]*(3*p/i)**2)
    A=M([[3*dd[i]/(i+j+1)+int(i==j) for j in range(l)] for i in range(l)])
    b=M(l,1,[dd[i]*sum(z*(t/3)**i for z,t in zip(delta,pts)) for i in range(l)])
    f=P(A.solve(b).entries())
    cost=3*((f*f).integral()(R(1))).sqrt()
    print('round cost',cost.str(8),sum(abs(x) for x in f.coeffs()).str(8), 'tail',tail(l,33).str(7),flush=True)
    h=P([x-b*R('.05')*(-a/r)**i for i,(x,b) in enumerate(zip(vals,d))])
    assert len(c)==372 and len(w)==18 and min(w)>10**18
    assert tv<R('1e100') and e<R('1e-81')
    assert (tv+5)*tail(N,891)<R('1e-160')
    inv=1+3*sum(abs(x) for x in A.inv().entries())*max(abs(x) for x in dd)
    assert inv*3*tail(l,9)<R('.5') and 2*inv<R('1e51')
    assert cost<R('8.2e16')
    eps=2*inv*(e+9*tail(l,33)+cost*tail(l,9))
    assert eps<R('1e-12') and p*(9+cost+3*eps)<R('5.2e17')
    assert (p*p*a*11)**47/factorial(47)**2>R('1e38')
    assert (p*p*a*81)**129/factorial(129)**2>R('1e109')
    assert (a-1)/a<R('.81') and 2*p*(a*81).sqrt()>250
    assert 10*p*(-R('.095')*250).exp()<R('.01')
    count=certify(h,R(1),R(81)/11)
    print('positive panels',count,'first two multiplicities',ints[:2])
    return ints


def blocks():
    selector()
    p,a=2*R.pi(),R(21)/4
    # Each [k,k+1] contributes 1000 k blocks of actual half-width <= 1/(1000 k).
    power=3*p*(p*p)**36/(factorial(35)*factorial(36))*R(35).zeta()/1000**35
    print('block power coefficient',power.str(8))
    assert power<R('1e-99')
    eps=R('1e-99')*4**37
    assert p*3*R('1e51')*eps<R('1e-22')
    assert R('1e-99')*12**37<R('1e-40')
    # X=max(1,t/11). The order 40 term bounds density below by 4e17 X^40.
    assert (p*p*a*11)**40/factorial(40)**2>R('1e36')
    assert p*3*R('1e51')*eps+R('1e-99')*12**37<R('5e-25')
    # Cut movement <= 10^-6/k. Nearby X changes by at most one percent.
    assert R('3e17')*R('.99')**40>R('1e17')
    assert R('1e11')/11>1
    assert R('1e17')*R('.00049')/11>10**6
    return power


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=590
    packet=generate()
    ctx.dps=480
    verify(packet)
    blocks()
