import json,time
from flint import arb as R, arb_poly as F,ctx
from einstein_spinning import basis
ctx.dps=1200
X=F([0,1])
rows=basis(3)
from einstein_common import roots
nodes=roots(100)[3:]
assert len(nodes)==46
D=F([1])
for t in nodes:
    D=D*(X-t)**2
assert D.degree()==92
print('first retained root',nodes[0].str(18))
# Consistency only. Exact divisibility is part of the shared premise.
for m,f,r,_ in rows:
    assert all(z.contains(0) for z in (f-D*r).coeffs())
print('shared basis CPU',time.process_time(),flush=True)
data=json.load(open('data/derived/einstein/occupation-common.json'))
assert set(data)=={'01','012'}
g=R(11)/4
a=R(21)/4
p=2*R.pi()
L,H=R(94)/25,R(237)/50
def angular(rad,t,j):
    u=t*t
    d=u-2*j*j
    return rad[0]+d*rad[1]+(2*d*d-u*u)*rad[2]
def tail(rad):
    A,B,C=rad
    for T in (10,12,16,20,32,48,64,96,128,192):
        aa,bb,cc=[f(X+T) for f in (A,X**2*B,X**4*C)]
        # z in [-1,1], each Taylor coeff a-c+bz+2cz^2
        for k in range(110):
            u,v,w=aa[k],bb[k],cc[k]
            if not u+w>abs(v): break
            if w<=0 or abs(v)>=4*w: continue
            if not (w>0 and 8*w*(u-w)>v*v):break
        else:return T
    raise ArithmeticError('tail')
def cover(f,l,h,depth=0):
    m=(l+h)/2
    b=f(X+m)( (l-m).union(h-m) )
    if b>0:return 1
    if b<0 or depth>40:raise ArithmeticError('support',j,l.str(14),h.str(14),b.str(10))
    return cover(f,l,m,depth+1)+cover(f,m,h,depth+1)
def maximum(f):
    mid=(L+H)/2
    u=f(X+mid)
    du=p*u-u.derivative()
    def loss(x):return -u(x)*(-p*(x+mid+a)).exp()
    def isolate(l,h,n):
        box=l.union(h)
        b=du(box)
        if b>0:return loss(h)
        if b<0:return loss(l)
        if n>=165:return loss(box)
        m=(l+h)/2
        return isolate(l,m,n+1).max(isolate(m,h,n+1))
    return isolate(L-mid,H-mid,0)
for lab,vec in data.items():
    ctx.dps=1200
    co=list(map(R,vec))
    assert len(co)==len(rows)==24
    assert [m for m,*_ in rows]==[0]*9+[2]*8+[4]*7
    full,red=[[sum((w*r[i] for w,r in zip(co,rows) if r[0]==m),F([]))
               for m in (0,2,4)] for i in (1,2)]
    assert [f.degree() for f in red]==[109,107,105]
    def ev(t,j):return angular([f(t) for f in full],t,j)
    q=(-p).exp()
    V=ev(-a,0)-q*(ev(1-a,1)+ev(1-a,-1))+q*q*ev(2-a,0)
    assert V>0 and V.overlaps(sum(w*r[3] for w,r in zip(co,rows)))
    ctx.dps=180
    T=tail(red)
    print(lab,'V',V.str(60),'tail',T,flush=True)
    boxes=[]
    for j in range(T):
        f=angular(red,X,j)
        assert f.degree()<=109
        for sign in (-1,1):
            y=sign*j
            explicit=red[0]+(X**2-2*y*y)*red[1]+(X**4-8*y*y*X**2+8*y**4)*red[2]
            assert all(z.contains(0) for z in (explicit-f).coeffs())
        if str(j) in lab:
            assert ev(L,j)>0 and ev(H,j)>0
            print(j,'endpoint P',ev(L,j).str(12),ev(H,j).str(12))
        lo=max(g,R(j))
        spans=[(lo,L),(H,R(T))] if str(j) in lab else [(lo,R(T))]
        boxes.append([cover(f,l,h) for l,h in spans])
    print('support boxes',boxes,'cpu',time.process_time(),flush=True)
    costs=[]
    for j in map(int,lab):
        ctx.dps=320
        f=angular(full,X,j)
        cost=maximum(f)
        print('j',j,'cost',cost.str(55),'V/cost',(V/cost).str(50),flush=True)
        costs.append(cost)
    assert all(c>0 for c in costs)
    assert all(costs[0]>c for c in costs[1:])
    cap=costs[0]
    assert cap>0
    bound=V/cap
    n=bound.ceil().unique_fmpz()
    assert n is not None and (n-1)*cap<V<n*cap
    assert n=={'01':113097655770591786585633,'012':168700662701762454607558}[lab]
    print('required',n,'CPU',time.process_time(),flush=True)
