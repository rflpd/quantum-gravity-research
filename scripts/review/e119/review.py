"""Independent E119 fixed support test. Run with assertions enabled."""
import json, time, resource, sys
# Post-verdict option to check the shorter one-sided lead windows.
clip = "--clip" in sys.argv
from pathlib import Path
from flint import arb as B, arb_mat as M, ctx
resource.setrlimit(resource.RLIMIT_CPU,(25,26))
ctx.prec=512
if not __debug__: raise RuntimeError("enable assertions")
def read(stem):
    return json.loads(Path('data/derived/einstein',stem+'.json').read_text())
ids=read('cell-candidates')['primal']['3/fixed']
c=read('spin-cells')['rows']
rows=[c[f'{i}/{j}'] for i in range(20) for j in range(3)]
rows.append(read('spin-12-24')['rows']['threshold'])
n=len(ids)
assert n==len(set(ids))==61 and ids==sorted(ids)
S=10**26
ret=B(166*10**18)/S
eps=B(1)/10**6
def T(t):
    y=[B(1),t]
    for _ in range(2,226):
        y.append(2*t*y[-1]-y[-2])
    return y
den=[None,T(B(9)),T(B(9)/2)]
def avg(j,a,b):
    # a,b in sqrt(u) if scalar, otherwise u. Uniform in this coordinate.
    if j==0:
        l,r=a/3,b/3
        return [(l+r)/2]+[(r**k-l**k)/(k*(r-l)) for k in range(3,450,2)]
    l,r=a/j,b/j
    L,R=T(l),T(r)
    # Primitive of T_k is (T_{k+1}/(k+1) - T_{k-1}/(k-1))/2 for k>=2.
    def D(k):
        return (R[k]-L[k])/k
    return [B(1),(r+l)/(2*den[j][1])]+[(D(k+1)-D(k-1))/(2*(r-l)*den[j][k]) for k in range(2,225)]
def packet(idx):
    neg,p=divmod(idx,783)
    assert neg in (0,1)
    if p<483:
        j,m=divmod(p,161)
        q=None
        left,right=B(4),B(9)
        bound0,bound1=left,right
        z=B(m)/80-1
        last=160
    else:
        j,k=divmod(p-483,100)
        i,m=divmod(k,5)
        q=3*i+j
        left,right=B(3),B(4)
        bound0=3+B(i)/20
        bound1=3+B(i+1)/20
        u=bound0+B(m)/80
        z=2*((u.sqrt()-left.sqrt())/(right.sqrt()-left.sqrt()) if not j else u-left)-1
        last=4
    if not j:
        left,right,bound0,bound1=[v.sqrt() for v in (left,right,bound0,bound1)]
    # Shift a boundary centre by one half-width into its assigned region.
    if not clip: z+=eps*((m==0)-(m==last))
    def coord(x):
        return left+(x+1)*(right-left)/2
    a=bound0 if m==0 else coord(z-eps)
    b=bound1 if m==last else coord(z+eps)
    assert (m==0 or a>bound0) and (m==last or b<bound1) and a<b
    fraction=B(1)/2 if clip and m in (0,last) else 1
    assert ((b-a)-(right-left)*eps*fraction).contains(0)
    return j,q,1-2*neg,a,b
P=[packet(k) for k in ids if k<1566]
s=len(P)
assert s==57 and [k-1566 for k in ids[s:]]==[22,24,55,58]
# Distinct regions per spin have disjoint interiors by the containment checks.
for t,(j,q,sign,a,b) in enumerate(P):
    for jj,qq,_,aa,bb in P[:t]:
        if j==jj and q==qq:
            assert b<aa or bb<a
u=(B(11)/4).sqrt()/3
vectors=[[u]+[u**(2*k) for k in range(1,225)]]+[avg(j,a,b) for j,q,sig,a,b in P]
C=M([[B(v) for block in r['spins'] for v in block] for r in rows])
V=M([[B(0)]*(j*225)+v+[B(0)]*((2-j)*225) for j,v in zip([0]+[p[0] for p in P],vectors)]).transpose()
F=C*V
A=M(n,n)
b=M(n,1)
for r,row in enumerate(rows):
    th=r==60
    w=B(1) if th else B(row['width'])
    if not th:
        i,j=divmod(r,3)
        l=3+B(i)/20
        h=l+B(1)/20
        def primitive(t):
            return (t+(t*t-j*j).sqrt()).log()
        assert w.overlaps(primitive(h)-primitive(l)) and 0<w<1
    # Widen even the normalized cell response by the unnormalized budget / width.
    err=B('0 +/- 1e-50') if th else B('0 +/- 1e-27')/w
    raw=(B(row['raw'])-6*int(th)+err)/S
    b[r,0]=(0 if th else eps)-raw-ret*(F[r,0]-int(th)+err)
    for k,(j,q,sig,_,_) in enumerate(P):
        direct=(-1,2,4)[j] if th else 1/(w*(1+(j>0))) if r==q else 0
        A[r,k]=sig*(F[r,k+1]+direct+err)
    for k in range(s,n):
        assert 0<=ids[k]-1566<60
        A[r,k]=-int(r==ids[k]-1566)
# Treat R and x as dyadic point data. Only the ensuing bounds need certify them.
R=A.mid().inv().mid()
x=(R*b.mid()).mid()
D=R*A
for k in range(n):
    D[k,k]-=1
def norm(m):
    return max(sum(abs(v) for v in row).upper() for row in m.tolist())
d=norm(D)
e=norm(R*(b-A*x))
print('defect',d.str(14),'residual',e.str(14))
assert d<1
delta=(e/(1-d)).upper()
sol=[v+B(0,delta) for v in x.entries()]
print('radius',delta.str(14))
print('packets',s,'min',min(v.lower() for v in sol[:s]).str(16),'slacks',n-s,'min',min(v.lower() for v in sol[s:]).str(16))
tv=sum(sol[:s])*S
print('TV',tv.str(40))
if clip:
    assert d<B('1e-20') and delta<B('1e-22') and all(v>0 for v in sol)
    assert B('2.3042999341e25')<tv<B('2.3042999342e25')
    sys.exit(0)
assert d<B('8.783e-23') and e<B('3.551e-25') and delta<B('3.551e-25')
assert all(v>B('0.00025603435') for v in sol[:s])
assert all(v>B('0.00767630597') for v in sol[s:])
assert 23043270945309703784200000<tv<23043270945309703784220000
for k in range(s,n):
    print('slack q',ids[k]-1566,sol[k].str(15))
print('Solution enclosures in frozen order, units of 10^26')
for idx,val in zip(ids,sol):
    print(idx,val.str(26))
print('CPU',time.process_time())
assert all(v>0 for v in sol)
