"""Replay with python-flint. E48 diagonal input B(1/2) stays symbolic."""
from flint import arb as F, acb as C, ctx
ctx.prec=100
pi=F.pi()
p=2*pi
c=pi*21/4
h=F(3)/10
a=(-pi*h/12).exp()
b=(-2*pi*h).exp()
G=F(17)/64
D=F(8)
def errors(R):
    A=4*(c/R).exp()/R.sqrt()
    H=R+1/(4*R)
    m=D**2*(G*H/R).sqrt()
    return (2*A*(-p*D/(1+4/D)).exp()
            +A*((-2*c).exp()/c+D*D.sqrt()*(-c*D/2).exp())
            +m*(c*(H-(1-G)*D)).exp(),m)
def peak(d):
    n=6+d/h
    u=(n+1)*(a+b)
    x=(u+(u*u-4*n*(n+2)*a*b).sqrt())/(2*(n+2))
    assert b<x<a
    return x**n*(a-x)*(x-b)
def box(i,n):
    return F(2*i+1,1)/(2*n)
def main(ns=32,nw=1024):
    rs=[6*h,7*h,8*h]
    err=[errors(r) for r in rs]
    print("errors, with coefficients of T = B(1/2) exp(-8c)",err)
    ws=[2*box(i,nw) for i in range(nw)]
    limits=[]
    for i in range(ns):
        s=box(i,ns)/D.sqrt()
        m=[F(0)]*3
        for w in ws:
            z=C(1,-s*w)
            f=(-c*w*w/z).exp()/z.sqrt()
            for k,r in enumerate(rs):
                y=C(r,s**3*w)
                m[k]+=(f*(c/y).exp()*(1-(-p/y).exp())/y.sqrt()).real
        m=[4*v/nw for v in m]
        lo=(a+b)*m[1]-a*b*m[0]-m[2]
        e,t=[a*b*u+(a+b)*v+w for u,v,w in zip(*err)]
        factor=(p*(rs[0]+(F(i+1)/ns)**2/D)).exp()
        mx=peak((F(i)/ns)**2/D)
        limits.append(((lo-e).lower(),t.upper(),(m[0]+err[0][0]).upper(),
                       ((lo-e)/mx).lower(),(t/mx).upper(),
                       ((m[0]+err[0][0])*factor).upper(),(err[0][1]*factor).upper()))
    for k,row in enumerate(zip(*limits)):
        print(k,(min if k in (0,3) else max)(row))
if __name__=='__main__':
    main()
