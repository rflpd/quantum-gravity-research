# Run with python -B from repo root and bootstrap flint on PYTHONPATH.
import json, math, hashlib
from pathlib import Path
from flint import arb as R, arb_mat as M, ctx
ctx.dps=190
def load(name):
    data=Path('data/derived/einstein/spin-'+name+'.json').read_bytes()
    print(name,hashlib.sha256(data).hexdigest())
    return json.loads(data)['rows']
table=load('12-24')|load('points')
names=['threshold','edge0','edge1','edge2']+[s+'/'+str(j) for s in
    ['3.01','3.05','3.1','3.25','3.5','4'] for j in range(3)]+list(map(str,range(12,25)))
assert set(names)==set(table)
# Signed spin, centre tuples decoded by hand (sign is separate).
pack=[(0,-95),(0,-68),(0,-67),(0,5),(0,86),(0,87),(2,-99),
      (0,-99),(0,-85),(0,-20),(1,-95),(1,-76),(1,-75),(1,3),
      (2,-95),(2,-78),(2,-11),(2,-10),(2,96)]
assert [600*(k>=7)+200*j+i+99 for k,(j,i) in enumerate(pack)]==[4,31,32,104,185,186,400,600,614,679,804,823,824,902,1004,1021,1088,1089,1195]
def mean(j,i):
    a,b=[R(i)/100+R(h)/10**6 for h in (-1,1)]
    assert -1<a<b<1
    if not j:
        # integrate in s=sqrt(u)/3
        a,b=(5+a)/6,(5+b)/6
        return [(b**n-a**n)/(n*(b-a)) for n in [2]+list(range(3,450,2))]
    a,b=(13+5*a)/(2*j),(13+5*b)/(2*j)
    def T(x,n): return x.chebyshev_t(n)
    def primitive(x,n): return (T(x,n+1)/(n+1)-T(x,n-1)/(n-1))/2
    return [R(1),(a+b)/18*j]+[(primitive(b,n)-primitive(a,n))/((b-a)*T(R(9)/j,n)) for n in range(2,225)]
g=R(11)/36
cols=[(0,[g.sqrt()]+[g**n for n in range(1,225)])]+[(j,mean(j,i)) for j,i in pack]
assert all(len(x)==225 for j,x in cols)
scale=10**26
count=166*10**18
omission=(-24*R.pi()).exp()
print('direct bound',omission.str(10))
assert omission<R('2e-33')
data=[]
for name in names:
    entry=table[name]
    tau=name=='threshold'
    eps=R(0,'1e-50' if tau else '1e-27')
    blocks=[[R(c) for c in row] for row in entry['spins']]
    assert [len(row) for row in blocks]==[225]*3
    vals=[sum(v*w for v,w in zip(blocks[j],basis))+eps+tau*(-1,2,4)[j] for j,basis in cols]
    data.append([(R(entry['raw'])-6*tau+eps+count*vals[0])/scale]+[v if k<7 else -v for k,v in enumerate(vals[1:])])
# Apply finite differences to whole responses. Add direct term once after.
A=[]; rhs=[]
nodes=[1,63,64,127,128,146,188,195,196,199]
for q in range(35):
    if q<22:
        row=data[q]
        moment=[0]*10
    else:
        n=34-q
        row=[sum((-1)**k*math.comb(n,k)*data[q+k][h] for k in range(n+1)) for h in range(20)]
        for h in range(1,20): row[h]+=R(0,'2e-33')
        moment=[-R(m**(12-n)*(200-m)**n)/200**12 for m in nodes]
    A.append(row[1:]+[-int(q==s) for s in (3,4,5,6,7,21)]+moment)
    rhs.append([(R(1)/10**9 if 1<=q<=21 else 0)-row[0]])
A,b=M(A),M(rhs)
C=A.mid().inv().mid()
x=(C*b.mid()).mid()
E=M([[int(i==j) for j in range(35)] for i in range(35)])-C*A
r=C*(b-A*x)
def norm(B): return max(sum(abs(v) for v in row).upper() for row in B.tolist())
d=norm(E)
print('defect',d.str(10))
assert d<R('5e-7')
# Neumann enclosure, three explicit steps then a geometric tail.
tail=d**3*norm(r)/(1-d)
y=[v+R(0,tail) for v in (x+r+E*r+E*(E*r)).entries()]
print('tail',tail.str(10))
for start,end in [(0,19),(19,25),(25,35)]:
    print('min lower',min(v.lower() for v in y[start:end]).str(12))
tv=scale*sum(y[:19])
print('TV endpoints',tv.lower().str(16),tv.upper().str(16))
assert all(v>0 for v in y)
assert scale*sum(y[:19])<R('2.921e27')
# Optional cross-check, after independent proof.
import sys
if '--compare' in sys.argv:
    import einstein_relocate as src
    ctx.dps=220
    P,f=src.system(R('1e-6'),R('1e-9'))
    assert P.overlaps(A) and f.overlaps(b)
    D=P.mid().inv().mid()*P
    for i in range(35): D[i,i]-=1
    print('all entries overlap, original max',max(sum(abs(v) for v in row) for row in D.tolist()).str(9),
          'upper norm',norm(D).str(10))
    assert norm(D)<R('0.01')
