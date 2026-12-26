import json, time, hashlib
from flint import arb as A,arb_poly as P,ctx
ctx.prec=1024
raw=open('data/derived/einstein/occupation-spin.json','rb').read()
d=json.loads(raw)
print(hashlib.sha256(raw).hexdigest(),d['target'])
assert d['target']==[0,1,2]
cs=iter(d['coefficients'])
x=P([0,1])
k=2*A.pi()
Q={}
for m,nmax in d['modes']:
    assert m%2==0 and nmax%2==1
    a,b=P(),P([1])
    s=P()
    for n in range(1,nmax+1):
        a,b=b,((2*n-1+2*m-x*(2*k))*b-(n-1+2*m)*a)*(A(1)/n)
        if n%2: s+=b*A(next(cs))
    Q[m]=s
assert next(cs,None) is None
def poly(j):
    a,b=P([1]),P([j])
    p=Q[0]
    for m in range(2,max(Q)+1):
        a,b=b,b*(2*j)-a*x*x
        if m in Q: p=p+b*Q[m]
    return p
def val(p,t):return p(A(t))*(-k*t).exp()
p0,p1=poly(0),poly(1)
V=val(p0,-5.25)-2*val(p1,-4.25)+val(p0,-3.25)
def fmt(v):return v.str(16)
print('vac',fmt(V),'lead',fmt(p0[119]))
assert V>0
R=45
q={m:(p*x**m)(x+R) for m,p in Q.items()}
assert max(p.degree() for p in q.values())==119
assert all(q[0][i]>sum(abs(r[i]) for m,r in q.items() if m) for i in range(120))
print('tail passed')
lo,hi=A('3.76'),A('4.74')
def positive(p,a,b,dep=0):
    # All coefficients of (1+z)^119 p(b+(a-b)/(1+z)) positive
    s=p(x*(a-b)+b)
    u=P([s[i] for i in range(119,-1,-1)])(x+1)
    if all(u[i]>0 for i in range(120)):return 1
    c=(a+b)/2
    if dep>=230 or p(c)<0: raise ValueError(j,fmt(c),fmt(p(c)),dep)
    return positive(p,a,c,dep+1)+positive(p,c,b,dep+1)
N=0
for j in range(R):
    p=poly(j)
    start=A(max(j,2.75))
    N+=positive(p,start,lo)+positive(p,hi,R) if j in d['target'] else positive(p,start,R)
    if j%5==0:print(j,N,time.process_time())
print('complement passed',N,time.process_time())
def maxcost(p,dp,a,b,depth=0):
    c=(a+b)/2
    h=A(0,(b-a)/2)
    slope=dp(x+c)(h)
    if slope>0:return -val(p,a)
    if slope<0:return -val(p,b)
    if depth>=140:
        return -p(x+c)(h)*(-k*(c+h)).exp()
    return maxcost(p,dp,a,c,depth+1).max(maxcost(p,dp,c,b,depth+1))
B=[]
for j in d['target']:
    p=poly(j)
    b=maxcost(p,p.derivative()-p*k,lo,hi)
    B.append(b)
    print(j,b.str(40),(V/b).str(40))
M=B[0].max(B[1]).max(B[2])
print('bound',(V/M).str(40),time.process_time())
# Second extremum check via Descartes and sign brackets.
assert hashlib.sha256(raw).hexdigest()=='10b5f0b03dc8dc389e0ab3617fbe468126d97c127ef98e14d5786067bc1cf3cd'
def changes(p):
    s=p(x*(lo-hi)+hi)
    u=P([s[i] for i in range(119,-1,-1)])(x+1)
    assert all(abs(u[i])>0 for i in range(120))
    return sum(u[i]*u[i+1]<0 for i in range(119))
def isolate(p,a,b):
    assert p(a)*p(b)<0
    for _ in range(180):
        c=(a+b)/2
        if p(a)*p(c)>0:a=c
        else:b=c
    assert p(a)*p(b)<0
    return a.union(b)
windows=[('3.76088039','4.73771788'),('3.76074082','4.73809989'),('3.80154201','4.66611798')]
print('V',V.str(50))
for j,(l,r) in enumerate(windows):
    p=poly(j)
    g=p.derivative()-p*k
    assert p(lo)>0 and p(hi)>0 and p(A(4))<0 and changes(p)==2
    left=isolate(p,lo,A(4))
    right=isolate(p,A(4),hi)
    assert lo<A(l)<left<right<A(r)<hi
    assert changes(g)==1 and g(lo)<0 and g(hi)>0
    crit=isolate(g,lo,hi)
    cost=-val(p,crit)
    assert cost.overlaps(B[j]) and cost>0
    print(j,'roots',left.str(24),right.str(24),'peak at',crit.str(24),'cost',cost.str(36))
    print('relative cap',(B[j]/B[0]).str(32))
assert B[0]>B[1]>B[2]>0
assert V/M>A('51324620826264809550556.02')
assert V/M<A('51324620826264809550556.03')
print('PASS',time.process_time())
assert B[1]/B[0]<A('0.987161562961978') and B[2]/B[0]<A('0.640464221099829')
