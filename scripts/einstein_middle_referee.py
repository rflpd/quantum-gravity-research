"""Run with python-flint, no optimization flags. Input decimals taken literally."""
from pathlib import Path
from flint import arb as R, ctx
import json, time
if not __debug__:
    raise RuntimeError("Run without -O so that assertions execute")
ctx.prec=320
start=time.process_time()
with open(Path(__file__).resolve().parents[1]/'data/derived/einstein/census-weights.json') as f:
    W=[[R(a) for a in row] for row in json.load(f)]
assert len(W)==234 and all(len(row)==5 for row in W)
p=2*R.pi()
a=R(11)/4
b=R(3)
g=R(21)/4
def vacuum(y, derivative=False):
    v=R(0)
    for l in (0,1):
        for r in (0,1):
            t=l+r-g
            v+=(-1)**(l+r)*y.sqrt()*(-p*y*t).exp()*(R(1)/2-p*y*t if derivative else 1)
    return v
# S at i, differentiated. D(t) is positive and decreasing from a onwards.
def D(t):
    return (p*t-R(1)/2)*(-p*t).exp()
budget=vacuum(R(1),True)
assert budget>0 and D(b)>0 and p*a>R(3)/2
mass=budget/D(b)
# F(iq)=F(i/q). Bound the nonvacuum sum at 1/q by derivative budget.
q=(g/120).sqrt()
assert 0<q<R(1)/2
Y=1/q
F=vacuum(Y)+Y.sqrt()*budget*(-p*(Y-1)*a).exp()/(p*a-R(1)/2)
def points():
    for i in range(26):
        y=R(1)/2+3*R(i)/100
        for k in range(9):
            x=R(k)/16
            d=x*x+y*y
            yield (x,y),(-x/d,y/d)
P=list(points())
assert all(y>=R(1)/2 and y<=2 for pair in P for x,y in pair)
def tail(y):
    return (y/q).sqrt()*(-p*(y-q)*120).exp()*F
high=[sum(abs(w)*(tail(u[1])+tail(v[1])) for w,(u,v) in zip(col,P)) for col in zip(*W)]
noise=[sum(map(abs,col))*R("1e-21") for col in zip(*W)]
print('mass',mass.str(8),'high',[x.str(8) for x in high],'noise',[x.str(8) for x in noise])
# Expand H(z)-H(Sz) at midpoint, variable u in [-1,1].
n=50
c=(a+b)/2
h=(b-a)/2
spins=range(-2,3)
C=[{j:[R(0) for _ in range(n)] for j in spins} for m in range(5)]
rem=[R(0) for _ in range(5)]
for row,pair in zip(W,P):
    for sign,(x,y) in zip((1,-1),pair):
        z=-p*y*h
        val=sign*y.sqrt()*(-p*y*c).exp()
        series=[]
        for d in range(n):
            series.append(val)
            val=val*z/(d+1)
        for m,w in enumerate(row):
            rem[m]+=abs(w*val)*abs(z).exp()
        for j in spins:
            sn,cs=(2*x*j).sin_cos_pi()
            for m,w in enumerate(row):
                factor=w*(cs if m<3 else sn)
                for d,s in enumerate(series):
                    C[m][j][d]+=factor*s
# Sign convention: S has real part -x/d. Thus the observed K(Sz)-K(z)
# equals the unknowns evaluated with the +,- signs used above.
# Rows below are targets at signed spins (-2,-1,0,1,2).
targets=((0,0,1,0,0), (0,1,0,1,0), (1,0,0,0,1),
         (0,-1,0,1,0), (-1,0,0,0,1))
# Strict decimal upper bounds, columns low, high, propagated input, total.
caps=[
    ('0.002311','3.075e-9','0.076170','0.078481'),
    ('0.004117','8.788e-10','0.044419','0.048536'),
    ('0.007069','7.337e-10','0.022828','0.029896'),
    ('0.006990','2.918e-9','0.022713','0.029702'),
    ('0.005814','4.270e-9','0.030460','0.036273')]
for m in range(5):
    e=[]
    for j,target in zip(spins,targets[m]):
        poly=C[m][j]
        poly[0]-=target
        # Remainder for exp(z*u) is bounded by exp(|z|)*|z|^n/n!.
        # The abs_upper endpoint avoids comparing overlapping balls.
        e.append((sum(map(abs,poly))+rem[m]).abs_upper())
    low=mass*max(e)
    total=low+high[m]+noise[m]
    print(m,'low bounds by signed spin',[(v*mass).str(10) for v in e])
    print('low, high, input, combined bounds')
    for v,limit in zip((low, high[m], noise[m], total),caps[m]):
        print(v.str(13),'<',limit)
        assert v<R(limit)
    assert R(caps[m][-1])<R(1)/2
print('PASS. CPU seconds',time.process_time()-start)
