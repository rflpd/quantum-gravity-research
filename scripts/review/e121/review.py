from einstein_band import functional,nodes,positive_interval,R,Poly,ctx,M
from time import process_time
ctx.dps=1120
p,g,u=2*R.pi(),R(11)/4,-R(21)/4
t=Poly([0,1])
xs=[R(i) for i in nodes(100)]
assert 4<xs[0] and all(x<y for x,y in zip(xs,xs[1:]))
def pos(P,l,r):
    l,r=R(l),R(r)
    # Direct Bernstein numerator coefficients via homogeneous Horner, ascending t
    a,b=Poly([l,r]),Poly([1,1])
    z,D=Poly([P[P.degree()]]),Poly([1])
    for i in reversed(range(P.degree())):
        D*=b
        z=z*a+D*P[i]
    assert z.degree()==P.degree() and all(z[i]>0 for i in range(P.degree()+1))
    assert positive_interval(P,l,r)
def strip(P,points):
    for x in points:
        P,res=divmod(P,t-x)
        assert res[0].contains(0)
    return P
def vac(P):
    return sum((-1)**(i+j)*P(u+i+j)*(p*(g-u-i-j)).exp() for i in (0,1) for j in (0,1))
f,v=functional(100,3)
h,w=functional(100)
print('cpu',process_time())
assert f(g)<0<h(g)
F,H=f*(1/f(g)),h*(1/h(g))
A,B=-vac(F),-vac(H)
assert A.overlaps(-v*(8*p).exp()/f(g)) and B.overlaps(-w*(8*p).exp()/h(g))
P=H-F
C=B-A
b=R(69)/20
E=P(b)*(-p*(b-g)).exp()
print('A B C G(b) bound',*[i.str(40) for i in [A,B,C,E,C/E]])
assert C>0 and E>0
pos(p*P-P.derivative(),3,4)
print('derivative ok')
pos(strip(P,[g]),g,3)
print('low ok')
Q=strip(P,[g]+xs*2)
print('degree',Q.degree())
assert Q.degree()==100
for start in [g,3,4,8,16,32,64,128]:
    T=Q(t+start)
    if all(T[k]>0 for k in range(101)):
        print('tail',start.str(8))
        break
else: raise AssertionError
if start>g: pos(Q,g,start)
print('cpu',process_time())
# Second construction from the crossing kernel differential equation.
L0,L1=Poly([1]),1-2*p*t
basis=[L1]
for n in range(1,199):
    L0,L1=L1,((2*n+1-2*p*t)*L1-n*L0)*(R(1)/(n+1))
    if n%2==0: basis.append(L1)
def direct(cut,old):
    m=99+int(cut)
    bs=basis[:m]
    points=[g]+xs+([R(3)] if cut else [])
    rows=[[l(x) for l in bs] for x in points]
    ds=[l.derivative() for l in bs]
    rows.extend([[d(x) for d in ds] for x in xs])
    a=M(rows)
    # Midpoint approximate inverse V. Verify nonsingularity by residual.
    inv=a.inv()
    V=M([[inv[i,j].mid() for j in range(m)] for i in range(m)])
    AV=a*V
    err=max(sum(abs(AV[i,j]-int(i==j)).upper() for j in range(m)).upper() for i in range(m))
    print('size, residual upper bound',m,err.str(6))
    assert err<1
    new=sum((inv[i,0]*bs[i] for i in range(m)),Poly([0]))
    assert new.degree()==2*m-1 and all(old[k].overlaps(new[k]) for k in range(2*m))
    return new
ff=direct(True,F)
hh=direct(False,H)
d=hh-ff
q=strip(d,[g]+[x for x in reversed(xs) for _ in range(2)])
assert q.degree()==100 and all(q(t+g)[k]>0 for k in range(101))
pos(p*d-d.derivative(),3,4)
# Direct vacuum with exponential weights in gap-relative convention.
c=-vac(d)
e=d(b)*(-p*(b-g)).exp()
N=27183706214896159262007
assert c>0 and e>0 and N<c/e<N+1 and N<C/E<N+1
print('independent',c.str(35),e.str(35),(c/e).str(35),'cpu',process_time())
