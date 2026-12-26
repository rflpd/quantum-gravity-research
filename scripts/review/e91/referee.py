from flint import arb as R, ctx
from time import process_time
import sys
ctx.prec=int(sys.argv[1]) if len(sys.argv)>1 else 1520
N,L,D,K,M=2600,180,7,6,3900
pi=R.pi()
h=R(1)/2
def z(s):
    return R(s).zeta() if s<1500 else R(1, R(3)*R(2)**(-s))
def coefficients():
    a,b=34+2*R(273).sqrt(),34-2*R(273).sqrt()
    f=pi/4
    c=[R(0)]
    for n in range(1,N+1):
        c.append(f*((R(84)**n+R(52)**n)*z(2*n)-2*(a**n+b**n))/z(2*n+1))
        assert c[-1]>0
        f*=pi*h*n/((2*n+1)*(2*n+2))
    return c
def high(A,d):
    u,v=(-A).exp(),(-25*A).exp()
    T=[None]*(N+4)
    if d<=3:
        r=R(0,10*R(25)**M)
        B=5*R(25)**(M-1)*v
        for m in reversed(range(M)):
            r=(A*r+B-u)/(m+h)
            if m<len(T): T[m]=r
            B/=25
    else:
        T[0]=((A.sqrt()).erfc()-(5*A.sqrt()).erfc())/d
        B=5*v
        for m in range(N+3):
            T[m+1]=((m+h)*T[m]+u-B)/A
            B*=25
    return T
def low(A):
    # W[m] = integral from 1 to infinity of y^-m exp(-A y)
    u=(-A).exp()
    W={0:u/A,1:A.expint(1)}
    for i in (1,2,3): W[-i]=(u+i*W[1-i])/A
    for m in range(1,L+1): W[m+1]=(u-A*W[m])/m
    return W
def ints(B):
    # integer powers 0..3 on [1,25] and [1,inf)
    u,v=(-B).exp(),(-25*B).exp()
    S,F=[],[]
    p=q=R(0)
    for j in range(4):
        p=(j*p+u-v)/B
        q=(j*q+u)/B
        S.append(p); F.append(q)
        v*=25
    return S,F
c=coefficients()
print('precision',ctx.prec,'cpu',process_time())
tot=[R(0) for _ in range(4)]
def show(x): return x.str(35)
for d in range(1,D+1):
    A=pi*d*d
    H,W=high(A,d),low(A)
    p=[(j,r*A**j) for j,r in enumerate([0,-24,36,-8]) if j]
    hi=sum(v*sum(c[n]*H[n+j] for n in range(1,N+1)) for j,v in p)
    dual=[(j,r*A**j) for j,r in enumerate([0,6,-24,8]) if j]
    lo=sum(v*sum(c[n]*W[n+1-j] for n in range(1,L+1)) for j,v in dual)
    top=12*sum(v*(ints(A)[0][j]-H[j]) for j,v in p)
    bot=R(0)
    for k in range(1,K+1):
        S,F=ints(A+pi*k*k)
        top+=24*sum(v*S[j] for j,v in p)
        bot+=24*sum(v*F[j-1] for j,v in dual)
    row=[hi,lo,top,bot]
    print(d,*map(show,row))
    tot=[a+b for a,b in zip(tot,row)]
print('parts',*map(show,tot))
print('finite',show(sum(tot)), 'radius',sum(tot).rad(),'cpu',process_time())
# Uniform absolute errors. Bound the two integration weights by 1.
def remainder(n,x):
    assert 2*x<n+2
    return 36*R(x)**(n+1)/R(n+1).fac()
tails=[
    2*30000*30*R(-63).exp()/63,
    2*30000*48*R(-147).exp()/147,
    30000*remainder(N,825),
    30000*remainder(L,33)]
print('tails',*[show(e) for e in tails])
I=sum(tot)+R(0,sum(tails))
print('certified',I.str(355))
def test(u):
    def val(s,r):
        return sum((-x).exp()*x*(r[0]+x*(r[1]+x*r[2])) for x in
                   (pi*d*d*s for d in range(1,41)))
    raw=val(1/u,(-24,36,-8))
    dual=u.sqrt()*val(u,(6,-24,8))
    assert abs(raw-dual)<R('1e-100')
    print('y',u.str(6),'direct and dual',show(raw),show(dual))
for u in [R(1),R(2),h,R(5),1/R(5)]: test(u)
rounded=(I*10**12+h).floor()
assert rounded.is_exact()
i=int(rounded.unique_fmpz())
q=R(i)/10**12
assert abs(I-q)<R('5.01e-13')
print('decimal',('-' if i<0 else '')+str(abs(i)//10**12)+'.'+str(abs(i)%10**12).zfill(12))
print('cpu',process_time())
