from flint import arb as A,arb_mat as M,arb_poly as P,ctx
import json,time,resource
if not __debug__:raise RuntimeError('assertions required')
resource.setrlimit(resource.RLIMIT_CPU,(170,171))
ctx.threads=1
ctx.dps=2030
def read(p):
    with open(p) as f:return json.load(f,parse_float=str)
base='data/derived/modular-bootstrap/'
co=list(map(A,read('data/derived/einstein/oriented.json')))
high,=[a['high'] for a in read(base+'high-p100.json')['selected'] if a['high']['P']==100]
roots=[[],list(map(A,high['levels_t'][4:])),list(map(A,read(base+'tail-320.json')['adjacent'][-1]['levels_t'][1:]))]
assert list(map(len,roots))==[0,46,99]
it=iter(co)
g=A(11)/4
q=4*A.pi()
def stamp(*s):print(round(time.process_time(),2),*s,flush=True)
def rows(m,x,N):
    a,b=A(0),A(1)
    vals=[];sl=[]
    z=q*x
    for n in range(2*N):
        if (m+n)%2:
            vals.append(b);sl.append((n*b-(n+2*m)*a)/x)
        a,b=b,((2*n+1+2*m-z)*b-(n+2*m)*a)/(n+1)
    return vals,sl
def radial(m,c):
    b=P([]);a=P([])
    for n in reversed(range(2*len(c))):
        w=c[n//2] if (n+m)%2 else A(0)
        a,b=b,P([2*n+1+2*m,-q])*b*(A(1)/(n+1))-a*(A(n+1+2*m)/(n+2))+P([w])
    return b
# Invert the first d columns on all later ones. Each new null
# vector is triangularized at the earlier simple nodes before scaling.
def group(i,m,K):
    d=len(roots[i])*2
    N=d+K+1
    mat=[r for x in roots[i] for r in rows(m,x,N)]
    sol=M([r[:d] for r in mat]).solve(-M([r[d:] for r in mat]),algorithm='lu')
    X=[g]+[A(j+2) for j in range(1,K+1)]
    W=[rows(m,x,N)[0] for x in X]
    basis=[];c=[A(0)]*N
    for k in range(K+1):
        v=[sol[j,k] for j in range(d)]+[A(int(j==k)) for j in range(K+1)]
        def val(j):return sum(a*b for a,b in zip(v,W[j]))
        for j,u in enumerate(basis):
            b=val(j)*X[j]**m
            v=[a-b*l for a,l in zip(v,u)]
        b=val(k)*X[k]**m
        assert not b.contains(0)
        v=[a/b for a in v]
        if (i,m,k)==(2,0,1):
            b=sum(a*l for a,l in zip(basis[0],W[1]))
            v=[a-b*l for a,l in zip(basis[0],v)]
        for j in range(k+1):
            y=int(j==0) if (i,m,k)==(2,0,1) else int(j==k)*X[j]**(-m)
            assert (val(j)-y).contains(0)
        basis.append(v)
        b=next(it)
        c=[a+b*l for a,l in zip(c,v)]
    R=radial(m,c)
    Rp=R.derivative()
    for x in roots[i]:
        assert R(x).contains(0) and Rp(x).contains(0)
    return R
def build():
    groups=[{}, {}, {}]
    for i,ms in enumerate([list(range(0,14,2))+list(range(1,14,2)),[0,2,4,1,3,5],[0,2,1,3]]):
        for m in ms:
            if i==0:r=radial(m,[next(it) for n in range(14-m) if (n+m)%2])
            else:r=group(i,m,(8 if i==1 else 1)-m//2)
            assert r[0].is_finite()
            groups[i][m]=-r if m%4==2 else r
            stamp(i,m,r.degree(),r[0].str(8),r[0].rel_accuracy_bits())
    assert next(it,None)==None
    return groups
groups=build()
stamp('built')
ctx.dps=650
T=P([0,1])
def chebs(Y,Z):
    C=[P([1]),Y]
    for m in range(2,14): C.append(Y*2*C[-1]-Z*C[-2])
    return C
def fixed(J):
    C=chebs(P([J]),T*T)
    return sum((C[m]*r for G in groups for m,r in G.items()),P([]))
V=A(0)
for l,r in [(0,0),(1,0),(0,1),(1,1)]:
    t=A(l+r)-21/4
    h=(-1)**(l+r)*fixed(l-r)(t)*(-q*t/2).exp()
    stamp('vacuum',l,r,h.str(18));V+=h
p=fixed(1)
F=(-q*g/2).exp()
stamp('V',V.str(25),'p(g)',p(g).str(20),'ratio',(-V/(F*p(g))).str(25),'p(3)',p(3).str(15))
def pos(p,a,b,depth=0):
    # x^d p(a+(b-a)/x) at x=1+y
    w=p(P([a,b-a]))
    rev=P(w.coeffs()[::-1])
    z=rev(P([1,1]))
    if z.degree()==p.degree()>=0 and all(v>0 for v in z.coeffs()):return 1
    h=(a+b)/2
    if depth>=30 or p(h)<0 or p(a)<0 or p(b)<0:
        raise ValueError(a.str(15),b.str(15),p(a).str(10),p(h).str(10),p(b).str(10))
    return pos(p,a,h,depth+1)+pos(p,h,b,depth+1)
# Exact divisibility follows from the interpolation, not from
# the interval remainder check. Angular argument is J/t here.
def tail():
    C=chebs(T,P([1]))
    for i,G in enumerate(groups):
        D=P.from_roots(roots[i])**2 if i else P([1])
        H={}
        for m,r in G.items():
            u,v=divmod(r,D)
            assert all(e.contains(0) for e in v.coeffs())
            H[m]=u.left_shift(m)(P([16,1]))
        d=max(h.degree() for h in H.values())
        count=0
        for n in range(d+1):
            poly=sum((C[m]*h[n] for m,h in H.items()),P([]))
            try:count+=pos(poly,A(-1),A(1))
            except ValueError:
                stamp('tail issue',i,n,poly.str(5));raise
        stamp('tail',i,d,count)
def finite():
    leaves=0
    for j in range(-15,16):
        p=fixed(j)
        a=max(g,A(abs(j)))
        if j==1:a=A(3)
        try:count=pos(p,a,A(16))
        except ValueError:
            stamp('finite issue',j);raise
        leaves+=count
        stamp('finite',j,count)
    stamp('finite total',leaves)
tail()
finite()
assert V>0 and p(g)<0 and p(3)>0
stamp('increasing',pos(p.derivative(),g,A(3)))
rho=-V/(F*p(g))
n=560981058062066096
assert rho>n and rho<n+1
stamp('lower bound',n+1)
lo,hi=g,A(3)
for _ in range(50):
    mid=(lo+hi)/2
    if p(mid)<0:lo=mid
    else:
        assert p(mid)>0
        hi=mid
stamp('unique target zero in t',lo.str(20),hi.str(20))
