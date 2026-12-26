"""Isolated E132 replay. Run with scripts and bootstrap site-packages on PYTHONPATH."""
from time import process_time
from flint import arb as R, arb_poly as P, ctx
from einstein_twist import sequence

ctx.prec = 512
pi = R.pi()
a = R(21)/4
lo, hi = (-pi/8).exp(), (-pi/192).exp()
x = P([0,1])
q = P([-2,44,-286,595,39,-704,-251,-50,-8,-1])
f = (P([hi])-x)*(x-P([lo]))*q*q
assert f.degree() == 20

def cap(p):
    g = x*f.derivative()+f*p
    todo = [(lo,hi,0)]
    best = R(0)
    leaves = 0
    while todo:
        u,v,d = todo.pop()
        box = u.union(v)
        slope = g(box)
        if slope > 0:
            z = v
        elif slope < 0:
            z = u
        elif d == 56:
            z = box
        else:
            m = (u+v)/2
            todo.extend([(u,m,d+1),(m,v,d+1)])
            continue
        leaves += 1
        best = max(best, (z**p*f(z)).upper())
    assert best > 0
    print('cap',best,'leaves',leaves,flush=True)
    return best

def run(start,end,l):
    b = cap(16*(1+l))
    data = sequence(l,R(1),R(1)/16,10,2048,range(start,end+1))
    ratios = {}
    for j, moments in data.items():
        s = sum(w*f[k] for k,w in enumerate(moments))
        D = (2*j/a).sqrt()
        ratios[j] = s.lower()*D*(2*pi*(l*j-a*D)).exp()/b
    order = sorted(ratios,key=lambda j:ratios[j].lower())
    print(start,end,[(j,ratios[j]) for j in order[:4]],'CPU',process_time(),flush=True)
    return ratios

if __name__ == '__main__':
    results = {}
    for i,j,l in [(11,21,'0.23'),(22,160,'0.16'),(161,399,'0.09')]:
        results.update(run(i,j,R(l)))
    assert set(results)==set(range(11,400))
    for j,value in results.items():
        target = '8178.9255' if j<=21 else ('11021.4391' if j<=160 else '11112.9235')
        if not value > R(target):
            raise ArithmeticError((j, value, target))
    print('All 389 lower bounds passed.')
