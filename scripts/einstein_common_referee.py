"""Standalone E53 check. From the repository root run python scripts/einstein_common_referee.py lu."""
import json, time, sys
from flint import arb as A, arb_mat as M, arb_poly as B, ctx
start=time.monotonic()
def log(*a): print('%.2fs'%(time.monotonic()-start),*a,flush=True)
if not __debug__: raise RuntimeError('assertions required')
ctx.dps=2100
method=sys.argv[1] if len(sys.argv)>1 else 'precond'
assert method in ('lu','precond')
log('validated method',method)
with open("data/derived/modular-bootstrap/tail-320.json") as src:
    inp=json.load(src,parse_float=str)['adjacent'][-1]
assert inp['P']==200
nodes=[A(str(t)) for t in inp['levels_t'][1:]]
assert len(nodes)==99 and all(b>a for a,b in zip([3]+nodes,nodes))
p=2*A.pi()
g=A(11)/4
X=B([0,1])
D=B.from_roots(nodes)**2
def basis(a,N):
    # Three-term recurrence, differentiated in tandem at each interpolation point.
    inv=[A(1)/(n+1) for n in range(N)]
    def rows(t):
        prev,u=A(0),A(1)
        dprev,du=A(0),A(0)
        vals,ders=[],[]
        z=1+a-2*p*t
        for n in range(N):
            b=z+2*n
            dprev,du=du,(b*du-2*p*u-(n+a)*dprev)*inv[n]
            prev,u=u,(b*u-(n+a)*prev)*inv[n]
            if n%2==0:
                vals.append(u)
                ders.append(du)
        return vals,ders
    R=[rows(g)[0]]
    for t in nodes: R.extend(rows(t))
    mat=M([r[:199] for r in R])
    rhs=M([[int(i==0),-r[-1]] if not a else [int(i==0)/(g*g)] for i,r in enumerate(R)])
    log('solve',a)
    U=mat.solve(rhs,algorithm=method)
    log('solved',a,min(v.rel_accuracy_bits() for v in U))
    # Reconstruct via independent explicit finite series.
    from math import comb
    powers=[A(1)]
    for k in range(1,N+1): powers.append(powers[-1]*(-2*p)/k)
    pol=[B([powers[k]*comb(n+a,n-k) for k in range(n+1)]) for n in range(1,N+1,2)]
    def combine(j):
        return sum((pol[i]*U[i,j] for i in range(199)),B([]))
    base=combine(0)
    if a: return base
    null=combine(1)+pol[-1]
    assert not null(3).contains(0)
    return base-null*(base(3)/null(3)),base
F,G=basis(0,399)
H=basis(4,397)
assert F(g).contains(1) and G(g).contains(1) and (g*g*H(g)).contains(1) and F(3).contains(0)
def quotient(P):
    Q,R=divmod(P,D)
    assert all(c.contains(0) for c in R)
    log('quotient degree, min bits',Q.degree(),min(c.rel_accuracy_bits() for c in Q))
    return Q
# The defining equations imply exact divisibility for the exact solution.
# Remainder containment above is only a consistency check.
f,qG,h=map(quotient,(F,G,H))
assert all(not Q(t).contains(0) for Q in (f,qG,h) for t in nodes)
log('all 297 prescribed zeros have multiplicity exactly two')
a,b,c=A(736)/1000,A(535)/1000,A(265)/1000
def L(t,j):
    return (a+b)*G(t)-b*F(t)-(t*t-2*j*j)*H(t)
V=A(0)
for l in (0,1):
    for r in (0,1):
        t=A(l+r)-A(21)/4
        term=(-(-p).exp())**(l+r)*L(t,l-r)
        log('vac',l,r,term.str(34))
        V+=term
bound=(8*p).exp()*V/c
log('V',V.str(45),'bound',bound.str(45),'bits',bound.rel_accuracy_bits())
assert V>0
ceiling=int(bound.ceil().unique_fmpz())
assert ceiling-1 < bound and bound < ceiling
log('integer lower bound',ceiling)
def prove(label,P,lo,hi=None):
    # Strict signs of every coefficient. The endpoints are included.
    d=P.degree()
    def test(Q):
        return Q.degree()==d and all(k>0 for k in Q)
    def interval(l,r,depth=0):
        C=P(X+l)
        co=C.coeffs()
        power=A(1)
        for i in range(len(co)):
            co[i]*=power
            power*=r-l
        Q=B(co[::-1])(X+1)
        if test(Q):
            log(label,l.str(10),r.str(10),'positive',d+1,'coeffs')
            return
        m=(l+r)/2
        for v in (l,m,r):
            if not P(v)>0: raise ArithmeticError((label,v.str(20),P(v).str(20)))
        assert depth<15
        interval(l,m,depth+1)
        interval(m,r,depth+1)
    if hi is not None: return interval(lo,hi)
    z=lo
    for _ in range(15):
        if test(P(X+z)):
            log(label,z.str(10),'infinity positive',d+1,'coeffs')
            return
        interval(z,2*z)
        z=2*z
    raise ArithmeticError(label)
scalar=(a+b)*qG-b*f-X*X*h
checks=[
    ('G band',qG,g,A(3)),
    ('pG-Gprime',G*p-G.derivative(),g,A(3)),
    ('scalar lower',scalar+c*qG,g,A(3)),
    ('scalar exterior',scalar,A(3)),
    ('spin one',scalar+2*h,g),
    ('spin t',scalar+2*X*X*h,g)]
failed=[]
for args in checks:
    try: prove(*args)
    except (ArithmeticError,AssertionError) as e:
        log('unproved',args[0],e)
        failed.append(args[0])
assert not failed, failed
log('PASS')
# Optional stronger test outside the specified band.
try: prove('G exterior',qG,A(3))
except (ArithmeticError,AssertionError) as exc: log('optional G exterior unresolved',exc)
