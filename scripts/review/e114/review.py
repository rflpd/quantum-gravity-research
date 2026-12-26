import json, time
from math import comb
from fractions import Fraction as F
from flint import arb as R,arb_poly as P,ctx
ctx.prec=768
d=json.load(open('data/derived/einstein/spin-12-24.json'))['rows']
a=list(map(F,'2160515146702541 -1.450870633904529e16 3.950827751698366e16 -5.698707541008309e16 4.800324780957557e16 -2.453702706386379e16 7669545214037323 -1445077221507290 158715184995386.1 -9601960146969.311 296708451637.7192 -4062231790.402109 19793754.38444676'.split()))
D=1
b=[D*(a[i]/comb(12,i)+F(1,1000)) for i in range(13)]
def check(b,dep=0):
 if min(b)>0:return 1,dep
 assert dep<100
 l=[];r=[]
 while b:
  l.append(b[0]);r.append(b[-1])
  b=[(x+y)/2 for x,y in zip(b,b[1:])]
 n,h=check(l,dep+1);m,g=check(r[::-1],dep+1)
 return n+m,max(h,g)
print('Q leaves/depth',check(b))
w=[F(260190225342730200)]+[sum(a[i]*comb(12-i,j-i)*(-1)**(j-i) for i in range(j+1))+(F(1,1000) if j==0 else 0) for j in range(13)]
rows=[d['threshold']]+[d[str(i)] for i in range(12,25)]
W=[R(x.numerator)/x.denominator for x in w]
def dot(x):return sum(t*R(v) for t,v in zip(W,x,strict=True))
err=W[0]*R('1e-50')+sum(map(abs,W[1:]))*R('1e-27')
raw=dot(r['raw'] for r in rows)-6*W[0]
def show(*v):print(*(x.str(42) if isinstance(x,R) else x for x in v))
show('raw,err',raw,err)
best=R(0)
for k in range(3):
 c=[dot(r['spins'][k][i] for r in rows) for i in range(225)]
 off=W[0]*[-1,2,4][k]
 if k==0:
  u=R(11)/4
  tip=off+c[0]*u.sqrt()/3+sum(c[i]*(u/9)**i for i in range(1,225))
  base=raw+166000000000000000000*tip
  loss=(1+166000000000000000000)*err
  show('tip,base,loss',tip,base,loss)
 rad=sum(x.rad() for x in c)
 c=[x.mid() for x in c]
 if k==0:
  t=R(6).sqrt()/3
  z=P([(1+t)/2,(1-t)/2])
  p=P([0]+c[1:])(z*z)+c[0]*z+off
 else:
  z=P([15,3])*(R(1)/(2*k))
  h,j=P([1]),z
  s,t=R(1),R(9)/k
  p=P([off+c[0]])
  for x in c[1:]:
   p+=j*(x/t)
   h,j=j,2*z*j-h
   s,t=t,18*t/k-s
 show(k,rad,p(-1),p(0),p(1),sum(abs(x) for x in p.coeffs()))
 dp=p.derivative()
 todo=[(R(0),R(1))]
 count=0
 tol=R('1e-35')
 while todo:
  x,h=todo.pop()
  count+=1
  assert count<100000
  I=R(x,h)
  if abs(p(I))+rad < best:continue
  for y in (x-h,x,x+h):
   v=(abs(p(y))+rad).upper()
   if v>best:
    best=v
    where=(k,(15+3*y)/2 if k else 9*z(y)**2)
  slope=dp(I)
  if abs(slope)>0 or abs(p(x))+h*abs(slope)+rad < best+tol:continue
  todo.extend([(x-h/2,h/2),(x+h/2,h/2)])
 show('running max upper',best+tol,'nodes',count)
cap=best+tol+err
bound=(-base-loss)/cap
show('cap,bound',cap,bound)
show("max sample k and u",*where)
show("deficit", -base-loss)
# Check a rounded, independently divisible pair with outward slack.
A=R("1125041460124765970672221414.97404")
B=R("1.001218010538196127499017333317060392")
L=R(1123672814794861324132300156)
assert -base-loss>A and cap<B and B>0 and A>B*L
print("PASS. TV strictly exceeds",int(L.unique_fmpz()))
print("CPU seconds",time.process_time())
