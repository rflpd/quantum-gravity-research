"""E142. A continuous spinning control for all 100 thermal rows."""
from flint import arb as R, arb_series as S, arb_mat as M, ctx
from einstein_leading import COUNT
from einstein_threshold_ratio import limits
NODES="""
4.050798498 5.129029231 6.186983312 7.233505270 8.274523542
9.313622647 10.353161951 11.394846866 12.440021483 13.489826760
14.545290528 15.607380938 16.677039291 17.755200804 18.842808119
19.940820422 21.050219956 22.172017111 23.307254888 24.457013331
25.622414354 26.804627327 28.004875701 29.224444976 30.464692284
31.727057903 33.013079102 34.324406779 35.662825532 37.030277956
38.428894273 39.861028755 41.329304952 42.836672511 44.386479518
45.982566009 47.629386936 49.332177043 51.097176950 52.931951279
54.845850124 56.850703150 58.961910623 61.200255071 63.595129142
66.190854577 69.060818411 72.346385349 76.414519401
""".split()


def background(K=256):
    p=2*R.pi()
    g=R(11)/4
    alpha=p*(R(21)/2).sqrt()
    beta=p*(R(13)/2).sqrt()
    x=S([0,1],prec=200)
    y=(1+x)/(1-x)
    common=(R.pi()/p).sqrt()/(1-x*x).sqrt()
    high=(alpha**2/(4*p*y)).exp()
    edge=(alpha**2/(8*p*y)).exp()-(beta**2/(8*p*y)).exp()
    total=0
    for j in range(K):
        k=max(j,3)
        scale=(alpha*R(j).sqrt()).exp()
        c=R('1e-6') if j<=3 else R('1e-7')*scale/(j+1)
        mix=10**9+c*high
        if j>=11:
            mix+=scale/R(2*j).sqrt()*edge
        total+=(1 if not j else 2)*mix*(p*g-p*k*y).exp()
    return common*total


def basis(t):
    p,g=2*R.pi(),R(11)/4
    v,d=R(1),1-2*p*t
    w=(p*(g-t)).exp()
    line=[]
    for k in range(1,200):
        if k%2:
            line.append(d*w)
        d,v=((2*k+1-2*p*t)*d-k*v)/(k+1),d
    return line


def remainder(K):
    assert K>=256
    p=2*R.pi()
    alpha=p*(R(21)/2).sqrt()
    # |x|=.1 gives Re y >= 9/11 and Re(1/y) <=11/9.
    r=p*9/11
    ratio=(alpha/(2*R(K).sqrt())-r).exp()
    assert ratio<1
    cap=10**199*8*(p*11/4+alpha**2*11/(36*p)+alpha*R(K).sqrt()-r*K).exp()/(1-ratio)
    assert cap<R('1e-200')
    return cap


def floors():
    alpha=2*R.pi()*(R(21)/2).sqrt()
    u=R(37)
    # For j>=4, sqrt(j+v) <= sqrt(j)+sqrt(v).
    assert R('1e-7')/2*701**2*701**R('.5')*u.sqrt()/(u+1)>R('.005')
    # The previous expression eventually falls, so use the denominator
    # growth uniformly: (701+21 sqrt(t))^2.5 >= 701^1.5 * 21 sqrt(t).
    assert R('1e-7')/2*701**R('1.5')*21*u/(u+1)>R('.005')
    assert R('1e-6')/2*701**R('2.5')*u.sqrt()>(alpha*(u.sqrt()-(u-3).sqrt())).exp()/200
    below,_,wide,_,_=limits()
    for j,b in ((11,R(2)),(161,R(1)/12)):
        # Divide the first two components by W. Both bounds decrease.
        q=(2*R(j)/(R(21)/4)).sqrt()
        spill=2*b.sqrt()*q*(10**9*(-alpha*R(j).sqrt()).exp()+
                    R('1e-7')*(alpha*b.sqrt()).cosh()/(j+1))
        assert (wide+spill<5*10**9 if j==11 else below+spill<R('7.1'))


def solve(K=320):
    g=R(11)/4
    a=R(21)/4
    t=[R('3.01'),R('3.11')]+[R(x)+i*R('.05') for x in NODES for i in (-1,1)]
    v=[basis(i-a) for i in range(3)]
    old=ctx.cap
    try:
        ctx.cap=200
        y=background(K)
        assert y.prec>=200
    finally:
        ctx.cap=old
    err=R(0,remainder(K))
    b=M(100,1,[-r+2*s-u-COUNT*h-y[2*k+1]+err for k,(r,s,u,h) in
                enumerate(zip(*v,basis(g),strict=True))])
    assert len(t)==100 and min(t)>3
    A=M([basis(x+R(0,'1e-490')) for x in t]).transpose()
    sol=A.solve(b).entries()
    print('negative indices',[i for i,v in enumerate(sol) if not v>0])
    print('weights',*(x.str(7) for x in (sol[:6]+sol[-4:])))
    assert all(x>0 for x in sol)
    return sol


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    ctx.dps=580
    floors()
    solve()
