"""Independent E52 replay of the E15 and E45 combination."""
if not __debug__:
    raise RuntimeError('Enable assertions')
import json, math
from flint import arb as R, arb_poly as Poly, arb_mat as Mat, ctx
ctx.prec=3072
d=json.load(open("data/derived/einstein/first-separator.json"))
h=json.load(open("data/derived/modular-bootstrap/high-p100.json"))
levels,=[s['high']['levels_t'] for s in h['selected'] if s['high']['P']==100]
assert len(levels)==50
p=2*R.pi()
q=(-p).exp()
g=R(11)/4
u=R(47)/16
r=R(319)/1000
t=Poly([0,1])
def lag(a,N):
    old,b=Poly([0]),Poly([1])
    ls=[]
    for k in range(N):
        old,b=b,((2*k+1+a-2*p*t)*b-(k+a)*old)*(R(1)/(k+1))
        if k%2==0:
            ls.append(b)
    return ls
def combine(L,cs):
    return sum((f*c for f,c in zip(L,cs,strict=True)),Poly([0]))
it=iter(map(R,d['coefficients']))
modes={}
for m,n in d['modes']:
    assert m%2==0 and n%2==1
    modes[m]=combine(lag(2*m,n),[next(it) for _ in range((n+1)//2)])
assert next(it,None) is None
def P(j):
    T=[Poly([1]),Poly([j])]
    while len(T)<=max(modes):
        T.append(2*j*T[-1]-t*t*T[-2])
    return sum(T[m]*b for m,b in modes.items())
def vacuum(fun):
    return sum((-q)**(a+b)*fun(a-b)(R(a+b)-R(21)/4) for a in (0,1) for b in (0,1))
V=vacuum(P)
print('V',V.str(34))
assert V>0
L=lag(0,199)
D=[f.derivative() for f in L]
rows=[[f(x) for f in L] for x in (g,R(3))]
for val in levels[1:]:
    x=R(val)
    rows.extend([f(x) for f in fs] for fs in (L,D))
c=Mat(rows).solve(Mat(100,1,[1]+[0]*99),algorithm='precond')
F=combine(L,[c[i,0] for i in range(100)])
B=-vacuum(lambda j:F)
A=B/q**8
print('A',A.str(40),'B',B.str(30))
assert A>0
def H(j):
    return P(j)*(B/V)-F*r
for j in (0,1,2):
    print('spin',j,'H(g), H(u), H(3)',*[H(j)(x).str(24) for x in (g,u,R(3))])
    if j<2:
        deficit=r-B*P(j)(g)/V
        assert deficit>0
        print('deficit',deficit.str(34),'denom',((1+r)*A/deficit).str(42))
def verify(f,a,b,depth=0):
    # x in [0,1], x=y/(1+y). Multiply by (1+y)^n.
    n=f.degree()
    z=f(Poly([a,b-a]))
    rev=Poly([z[n-i] for i in range(n+1)])
    w=rev(1+t)
    bern=[w[i]/math.comb(n,i) for i in range(n+1)]
    if all(v>0 for v in bern):
        return 1,min(v.lower() for v in bern)
    assert depth<16 and f(a)>0 and f(b)>0,(a,b,f(a),f(b))
    mid=(a+b)/2
    l,s=verify(f,a,mid,depth+1)
    k,v=verify(f,mid,b,depth+1)
    return l+k,min(s,v)
for j,a in [(2,g),(1,u)]:
    count,lower=verify(H(j),a,R(3))
    print('H spin',j,'pieces',count,'min Bernstein lower bound',lower.str(25))
assert H(2)(g)>R('0.00011751812826') and H(1)(u)>R('0.15492836165')
assert (vacuum(H)-(1+r)*A*q**8).contains(0)
for j in (0,1):
    ratio=(1+r)*A/(-H(j)(g))
    rounded=int(ratio.ceil().unique_fmpz())
    assert rounded-1<ratio<rounded
    print('ceiling',j,rounded)
for label,f in [('P0',P(0)),('P1',P(1)),('-F',-F)]:
    k,v=verify(f.derivative()-p*f,g,R(3))
    print('weighted derivative after removing exponential',label,k,v.str(18))
# Exact interpolation implies divisibility. Enclose the quotient by synthetic division.
assert F.degree()==199
Q=-F
for x in [R(3)]+[R(level) for level in levels[1:] for _ in range(2)]:
    coeff=[Q[Q.degree()]]
    for i in range(Q.degree()-1,0,-1):
        coeff.append(Q[i]+x*coeff[-1])
    assert (Q[0]+x*coeff[-1]).contains(0)
    Q=Poly(coeff[::-1])
assert Q.degree()==100
shifted=Q(t+3)
if all(shifted[i]>0 for i in range(101)):
    print('strictly positive quotient of -F above 3 by shifted coefficients')
else:
    inv=Poly([shifted[100-i] for i in range(101)])
    for f in [shifted,inv]:
        k,v=verify(f,R(0),R(1))
        print('F quotient chart',k,v.str(18))
