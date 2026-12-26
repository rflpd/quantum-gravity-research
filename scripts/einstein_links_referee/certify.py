from flint import arb as R, arb_mat, ctx
from math import gcd,isqrt,comb
from time import process_time as cpu
from functools import lru_cache
import sys
def report(*args):print(round(cpu(),2),*args,flush=True)
ctx.prec= int(sys.argv[1]) if len(sys.argv)>1 else 768
I=range(13)
Y=[R(115+4*i)/500 for i in I]
edges=[(i,k,c,d) for i in I for k in range(i) for c in range(1,4) for d in range(c) if gcd(c,d)==1][:299]
E=[]
M=arb_mat(299,299)
for e,(i,k,c,d) in enumerate(edges):
    a=pow(d,-1,c)
    r=(Y[i]/Y[k]-(c*Y[i])**2).sqrt()
    x=(r-d)/c
    z=(a-r*Y[k]/Y[i])/c
    for h,t,sign in [(i,x,1),(k,z,-1)]:
        u=(2*t).cos_pi()
        arr=[R(1),u]
        for j in range(2,23):arr.append(2*u*arr[-1]-arr[-2])
        for j,v in enumerate(arr):M[h*23+j,e]=sign*v
        E.append((e,h,t,sign))
report('start',edges[-1])
# replace constant at height zero with normalization
for e in range(299):M[0,e]=int(e==298)
b=arb_mat(299,1)
b[0,0]=1
W=M.solve(b,algorithm='precond').entries()
report('solve',max(abs(w).abs_upper() for w in W).str(10),max(w.rad() for w in W).str(10))
assert W[-1].contains(1)
W[-1]=R(1)
report('l1',sum(map(abs,W)).str(12))
from flint import fmpq
ctx.prec=480
J=420
L=20
T=2*R.pi()
F=[[R(0) for i in I] for j in range(J)]
for e,h,t,sign in E:
    w=sign*W[e]
    # restart cos recurrence at blocks to avoid uncontrolled interval growth
    v=2*(2*t).cos_pi()
    for p in range(0,J,16):
        old=(2*(p-1)*t).cos_pi()
        now=(2*p*t).cos_pi()
        for j in range(p,min(p+16,J)):
            F[j][h]+=w*now
            old,now=now,v*now-old
assert all(z.contains(0) for row in F[:23] for z in row)
for j in range(23,J):
    for i,y in enumerate(Y): F[j][i]*=y.sqrt()*(-T*j*y).exp()
report('F23', [z.str(4) for z in F[23]])
@lru_cache(None)
def phases(q,j):
    return tuple(sum(R.cos_pi_fmpq(fmpq(2*(j*h+shift*pow(h,-1,q)),q))
                     for h in range(q) if gcd(h,q)==1) for shift in (0,-1,1))
@lru_cache(None)
def prob(q,t):
    n=q*q
    if t>=n*(q-1): return R(1)
    if t<0:return R(0)
    return R(sum((-1)**k*comb(n,k)*comb(t-k*q+n,n)
                  for k in range(t//q+1)))/q**n
A=T*R('10.5').sqrt()
B=T*R('6.5').sqrt()
@lru_cache(None)
def rule(n,m):
    nodes=[]
    for l in range(n):
        r,w=R.legendre_p_root(n,l,weight=True)
        s=m+(r+1)/2
        s2=s*s
        decay=(-2*T*Y[0]*s2).exp()
        ratio=(-2*T*(Y[1]-Y[0])*s2).exp()
        H=[((A*s/q).cosh(),(B*s/q).cosh()) for q in range(1,6)]
        nodes.append((s2,4*w,decay,ratio,H)) # 2 signs, factor 4, weight w/2
    return nodes
def block(j,m,n):
    qs=[]
    for q in range(1,isqrt(isqrt(j+m*m))+1):
        scale=prob(q,j+m*m-q**4)/q
        qs.append((A/q,B/q,*(c*scale for c in phases(q,j%q))))
    coeff=F[j]
    val=R(0)
    err=R(0)
    for s2,weight,decay,ratio,H in rule(n,m):
        X=(j+s2).sqrt()
        K=coeff[12]
        for i in range(11,-1,-1):K=K*ratio+coeff[i]
        K*=decay
        err+=abs(K)
        D=R(0)
        for (a,b,c,d,e),(u,v) in zip(qs,H):
            D+=(a*X).cosh()*(c*u-d*v)+(b*X).cosh()*(c*v-e*u)
        val+=K*D*weight/X
    return val,4*err
val=R(0)
err=R(0)
for j in range(23,J):
    base=32+8*isqrt(1<<j.bit_length())
    for m in range(L):
        v,r=block(j,m,base+m*m)
        val+=v
        err+=r
    if j in (23,24,25,30,40,50,60,80,100,120,150,180,210,250,300,350,400,J-1):
        report(j,val.str(16),err.str(14))
report('finite',val.str(45),err.str(25))
