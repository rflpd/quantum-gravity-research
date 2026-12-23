if not __debug__: raise RuntimeError('Enable assertions')
import json
from flint import arb, acb, ctx
ctx.prec=192
P=2*arb.pi()
a=arb(21)/4
g=8-a
terms=[(l+r,l-r,(-1)**(l+r)) for l in range(2) for r in range(2)]
def V(y,j=None):
    return arb(0)+sum(s*(P*(a-d)*y).exp() for d,k,s in terms if j is None or j==k)
B=sum(s*(P*(a-d)+arb(1)/2)*(P*(a-d)).exp() for d,k,s in terms)
u=(-P).exp()
assert (B-(P*a).exp()*((P*a+arb(1)/2)*(1-u)**2+2*P*u*(1-u))).contains(0)
N1=B/(P*g-arb(1)/2)
assert N1>0
print('N1 cap',N1)
def rem(b):
    t=b+1/(4*b)
    # t>=1 algebraically
    m=1/t
    Nm=t*(V(t)+N1*(-P*g*(t-1)).exp())-V(m)
    assert Nm>0
    n=8192
    scale=sum((-P*g*(b/(b*b+(arb(i+1)/(2*n))**2)-m)).exp()/
              (b*b+(arb(i)/(2*n))**2).sqrt() for i in range(n))/n
    return Nm*scale,Nm/b
def dual(b,j):
    def f(z,analytic):
        D=b*b+z*z
        y=b/D
        w=P*z/D
        v=(P*a*y).exp()*(1-2*(-P*y).exp()*w.cos()+(-2*P*y).exp())
        return 2*(P*j*z).cos()*v/D.sqrt(analytic=analytic)
    I=acb.integral(f,0,arb(1)/2)
    assert I.is_finite() and I.imag.contains(0)
    return I.real
packet=json.load(open('data/derived/einstein/moments.json'))
assert len(packet)==3
for j,((start,h,q),c) in enumerate(zip(packet,[1228,1241,1282])):
    assert h>0 and len(q)==7
    coef=[sum(v*w for r,v in enumerate(q) for s,w in enumerate(q) if r+s==k) for k in range(13)]
    M=[]; E=[]; C=[]
    for i in range(14):
        b=arb(start+i*h)/40
        assert b>0
        v=V(b,j)
        assert (v-V(b,-j)).contains(0)
        A=(P*a*b).exp()
        z=(-P*b).exp()
        assert (v-A*[(1+z*z),-z,0][j]).contains(0)
        M.append(dual(b,j)-v)
        e,crude=rem(b)
        E.append(e); C.append(crude)
    cut=(-P*h*(arb(c)/100-a)/40).exp()
    def dot(xs,k):
        return sum(v*xs[i+k] for i,v in enumerate(coef))
    D=dot(M,0); U=dot(M,1)
    print(j,'central D U cut',D,U,cut)
    for R in [C,E]:
        err=[sum(abs(v)*R[i+k] for i,v in enumerate(coef)) for k in [0,1]]
        den=D+arb(0,err[0])
        num=U+arb(0,err[1])
        ratio=num.lower()/den.upper()
        print('err',*err,'ratio lower enclosure',ratio.lower(),ratio.upper(),'Dlower',den.lower(),'margin',(num-cut*den).lower())
        if den>0 and ratio>0:
            print('dimension cap',(a-40*ratio.log()/(P*h)).upper())
    assert den>0 and ratio>cut
