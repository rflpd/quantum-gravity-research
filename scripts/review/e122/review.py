import json,time
from flint import arb as R, arb_poly as Poly, arb_mat as Mat, ctx
ctx.prec=2048
p=2*R.pi()
g,a,b=R(11)/4,R(94)/25,R(237)/50
d=json.load(open('data/derived/modular-bootstrap/high-p100.json'))['selected'][-1]['high']
assert d['P']==100
nodes=list(map(R,d['levels_t'][2:]))
assert len(nodes)==48 and all(x<y for x,y in zip([b]+nodes,nodes))
roots=[g,a,b]+nodes*2
X=Poly([0,1])
u,v=Poly([1]),1-X*(2*p)
L=[]
for n in range(1,200):
    if n%2: L.append(v)
    u,v=v,((2*n+1-X*(2*p))*v-n*u)*(R(1)/(n+1))
D=[f.derivative() for f in L]
rows=[[f(r) for f in L] for r in [g,a,b]+nodes]+[[f(r) for f in D] for r in nodes]
sol=Mat([row[:-1] for row in rows]).solve(Mat([[row[-1]] for row in rows]),algorithm='precond')
P=sum((f*sol[i,0] for i,f in enumerate(L[:-1])), -L[-1])
Q=P
for r in roots:
    Q,rem=divmod(Q,X-r)
    assert rem[0].contains(0)
print('Q',Q.degree(),min(c.rel_accuracy_bits() for c in Q.coeffs()),sum(c>0 for c in Q.coeffs()),sum(c>0 for c in Q(X+g).coeffs()))
def F(t): return (-p*t).exp()*P(t)
w=R(-21)/4
V=F(w)-2*F(w+1)+F(w+2)
print('vac',V.str(40),'mid', F((a+b)/2).str(30),'cpu',time.process_time())
H=P.derivative()-P*p
def transform(f):
    T=Poly([0])
    Z=Poly([1])
    for c in reversed(f.coeffs()):
        T=T*(a+X*b)+Z*c
        Z=Z*(1+X)
    return T
T=transform(H)
print('signs',''.join('+' if c>0 else '-' if c<0 else '?' for c in T.coeffs()))
print('cpu',time.process_time())
assert Q.degree()==100 and all(c>0 for c in Q(X+g).coeffs())
assert V>0 and H(a)<0 and H(b)>0 and T.degree()==199
assert all((c<0 if i<23 else c>0) for i,c in enumerate(T.coeffs()))
lo,hi=a,b
for i in range(680):
    m=(lo+hi)/2
    val=H(m)
    if val<0: lo=m
    else:
        assert val>0
        hi=m
I=lo.union(hi)
M=-F(I)
assert M>0
bound=V/M
print('min at',I.str(50),'max negative', M.str(50),'bound',bound.str(100))
print('floor',bound.floor().unique_fmpz(),'cpu',time.process_time())
# Cross-check the factored and direct evaluations at the vacuum and extremum.
def factored(t):
    y=Q(t)*(-p*t).exp()
    for r in roots:
        y*=t-r
    return y
for t in [w,w+1,w+2,I]:
    assert factored(t).overlaps(F(t))
assert bound > R('386092497315645051420887.4404154831144595193735009179986079717708638274640855185285357506085772438139')
print('vacuum unsigned weights before applying 1,-2,1:',[F(w+i).str(30) for i in range(3)])
print('verified; CPU seconds',time.process_time())
