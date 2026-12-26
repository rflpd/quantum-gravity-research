"""Standalone E55 referee replay from the repository root."""
import time,json,os,math
from flint import arb as A,arb_poly as P,arb_mat as M,ctx
if not __debug__: raise RuntimeError('Assertions required')
def note(*a):print(round(time.process_time(),2),*a,flush=True)
ctx.dps=2020
p=4*A.pi()
g=A('2.75')
def read(path):return json.load(open(path),parse_float=str)
base=os.getcwd()+'/data/derived/modular-bootstrap/'
mid,=[v['high']['levels_t'][4:] for v in read(base+'high-p100.json')['selected'] if v['high']['P']==100]
big=read(base+'tail-320.json')['adjacent'][-1]['levels_t'][1:]
mid,big=[list(map(A,x)) for x in (mid,big)]
assert (len(mid),len(big))==(46,99)
c=list(map(A,read('data/derived/einstein/mixed.json')))
assert len(c)==48
def rows(t,m,N):
 x=p*t
 a,b,d,e=A(0),A(1),A(0),A(0)
 r=[];s=[]
 for j in range(2*N):
  v=(2*j+1+2*m)-x
  a,b,d,e=b,(v*b-(j+2*m)*a)/(j+1),e,(v*e-p*b-(j+2*m)*d)/(j+1)
  if j%2==0:r.append(b);s.append(e)
 return r,s
def solve(nodes,m,K,cs):
 N=2*len(nodes)+K
 xx=[g]+list(map(A,range(3,2+K)))
 mat=[r for x in nodes for r in rows(x,m,N)]+[rows(x,m,N)[0] for x in xx]
 rhs=M(N,K)
 for i,x in enumerate(xx):rhs[N-K+i,i]=x**(-m)
 note('matrix',m,N)
 B=M(mat).solve(rhs,algorithm='lu')
 out=[A(0)]*N
 for k in reversed(range(K)):
  for j in range(N-K+k+1):out[j]+=cs[k]*B[j,k]
  if k:
   pivot=B[N-K+k,k]
   assert abs(pivot)>0
   for i in range(k):
    f=B[N-K+k,i]/pivot
    for j in range(N-K+k):B[j,i]-=f*B[j,k]
 note('solve',m,N,min(v.rel_accuracy_bits() for v in out))
 return out
# Last group G and F both normalize at g. Obtain G by removing highest mode from F using cardinal at 3.
def last():
 N=200
 mat=[r for x in big for r in rows(x,0,N)]+[rows(x,0,N)[0] for x in (g,A(3))]
 rhs=M(N,2);rhs[198,0]=rhs[199,1]=1
 note('matrix G,F')
 B=M(mat).solve(rhs,algorithm='lu')
 f=B[199,0]/B[199,1]
 assert abs(B[199,1])>0
 out=[(c[45]+c[46])*B[j,0]-c[45]*f*B[j,1] for j in range(N)]
 note('GF',min(v.rel_accuracy_bits() for v in out))
 return out
L={0:last(),2:solve(big,2,1,c[47:])}
D={m:solve(mid,m,k,c[i:i+k]) for m,k,i in [(0,9,21),(2,8,30),(4,7,38)]}
S={m:c[i:i+6-m//2] for m,i in zip(range(0,12,2),[0,6,11,15,18,20])}
tails=[]
X=P([0,1])
def radial(m,b):
 # Laguerre explicit series
 z=[A(0)]*(2*len(b))
 for i,v in enumerate(b):
  n=2*i+1
  h=math.comb(n+2*m,n)
  for j in range(n+1):
   z[j]+=v*h
   h=h*(n-j)//(2*m+j+1)
 f=A(1)
 for j in range(len(z)):
  z[j]*=f
  f*=-p/(j+1)
 return P(z)
groups=[]
for group,nodes in [(S,[]),(D,mid),(L,big)]:
 den=P.from_roots(nodes)**2 if nodes else P([1])
 rad={m:radial(m,b) for m,b in group.items()}
 groups.append(rad)
 Q={}
 for m,r in rad.items():
  q,rem=divmod(r,den)
  assert all(v.contains(0) for v in rem)
  Q[m]=(q.left_shift(m))(X+16)
 note('tail',len(nodes),[(m,v.degree(),min(x.rel_accuracy_bits() for x in v)) for m,v in Q.items()])
 tails.append(Q)
R={m:sum(r[m] for r in groups if m in r) for m in S}
def angular(m,j):
 a,b=P([1]),X**2-2*j*j
 if m==0:return a
 for i in range(4,m+1,2):a,b=b,2*(X**2-2*j*j)*b-X**4*a
 return b
def spin(j):return sum(angular(m,j)*r for m,r in R.items())
def val(t,j):return spin(j)(t)*(-p*t/2).exp()
v0=A('-5.25')
vac=val(v0,0)-2*val(v0+1,1)+val(v0+2,0)
note('vac',vac.str(24))
for j in range(4):
 for t in [g,A(3)]:
  note('probe',j,float(t),val(t,j).str(16))
assert vac>0
# Independent evaluation via three-term Laguerre and first-kind Chebyshev recurrence.
for t,j in [(v0,0),(v0+1,1),(v0+2,0),(g,1),(A(3),1),(A(16),15)]:
 u=1-2*j*j/(t*t)
 cheb=[A(1),u]
 for _ in range(4): cheb.append(2*u*cheb[-1]-cheb[-2])
 direct=A(0)
 for block in (S,D,L):
  for m,b in block.items():
   vals=rows(t,m,len(b))[0]
   direct+=t**m*cheb[m//2]*sum(a*v for a,v in zip(b,vals))
 assert (direct-spin(j)(t)).contains(0)
note('direct checks passed')
ctx.dps=330
def certify(poly,a,b,depth=0):
 h=(b-a)/2
 z=poly(X+(a+h))
 if z(A(0,h))>0:return 1,depth
 if depth>=65 or z[0]<0:
  raise ValueError((str(a)[:40],str(b)[:40],z[0].str(10),depth))
 l,d=certify(poly,a,a+h,depth+1)
 r,e=certify(poly,a+h,b,depth+1)
 return l+r,max(d,e)
T=[P([1]),X]
for i in range(2,6):T.append(2*X*T[-1]-T[-2])
for Q in tails:
 assert max(map(len,Q.values()))==len(Q[0])
 stats=[]
 for i in range(len(Q[0])):
  u=sum(T[m//2]*q[i] for m,q in Q.items())
  stats.append(certify(u,A(-1),A(1)))
 note('tail proof',len(stats),sum(x for x,y in stats),max(y for x,y in stats))
pieces=0
for j in range(16):
 a=A(3) if j==1 else (g if j<3 else A(j))
 size,depth=certify(spin(j),a,A(16))
 pieces+=size
 note('finite',j,size,depth)
note('total finite pieces',pieces)
assert val(g,1)<0
f=spin(1)
d=f.derivative()-f*(p/2)
note('derivative endpoints',d(g).str(12),d(A(3)).str(12))
note('derivative',certify(d,g,A(3)))
ratio=vac/(-val(g,1))
note('ratio',ratio.str(50),ratio.ceil().unique_fmpz())
assert ratio>4227299750366337070 and ratio<4227299750366337071
