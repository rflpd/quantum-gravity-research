"""E112 independent certificate. Run from the repository root with assertions on."""
from flint import arb as B, arb_poly as P, ctx, fmpq as Q
from math import comb
import json,time,hashlib
if not __debug__:
    raise RuntimeError("Run without -O")
ctx.prec=512
data=open("data/derived/einstein/spin-12-24.json","rb").read()
print("sha256",hashlib.sha256(data).hexdigest())
assert hashlib.sha256(data).hexdigest()=="8ce1ceefdd1ac31dfcc086bde66c7dbbf48e126375f0ee7a2db60531235cf1f9"
rows=json.loads(data)["rows"]
w={"threshold":Q(-5874740137700000)}
for i,a in [(0,34017289594),(7,Q(67208203437,100)),(8,Q(20009426785,100)),(12,Q(13406184024,10**6))]:
    for j in range(13-i):
        key=str(12+i+j)
        w[key]=w.get(key,0)+a*(-1)**j*comb(12-i,j)
assert all([len(x) for x in rows[r]["spins"]]==[225]*3 for r in w)
assert sum(w[str(y)] for y in range(12,25))==Q(13406184024,10**6)
err=sum(map(abs,w.values()))/10**27
def mix(get):
    return sum(B(c)*B(get(rows[r])) for r,c in w.items())
raw=mix(lambda r:r["raw"])-6*w["threshold"]
tip=mix(lambda r:r["tip"])
print('error',err,B(err).str(20),'raw',raw.str(24),'tip',tip.str(24))

def make(k):
    # x = sqrt(u)/3 for k=0 and x = u otherwise.

    a=[mix(lambda r:r["spins"][k][i]) for i in range(225)]
    p=P([B(w["threshold"])*[-1,2,4][k]])
    x=P([0,1])
    if k==0:
        return p+P([0,a[0]]+sum(([v,0] for v in a[1:]),[]))
    z=x*(B(1)/k)
    h,g=P([1]),z
    for v in a:
        p+=h*(v/h(B(9)))
        h,g=g,2*z*g-h
    return p

def bound(q,both):
    # Cover [0,1] by closed dyadic intervals. Only certified upper
    # bounds from leaves enter cover. Samples only control subdivision.

    best=B(0)
    cover=B(0)
    todo=[(B(0),B(1))]
    n=0
    def target(v):
        return abs(v) if both else v
    while todo:
        l,r=todo.pop()
        n+=1
        c,h=(r+l)/2,(r-l)/2
        g=q(P([c,h]))
        ends=[target(g(B(t))) for t in (-1,0,1)]
        for v in ends:
            best=best.max(v.lower())
        box=B(0,1)
        # When monotone, even |g| attains its maximum at an endpoint.
        if not g.derivative()(box).contains(0):
            top=ends[0].max(ends[-1]).upper()
        else:
            top=target(g(box)).upper()
        if top < best+B("1e-16"):
            cover=cover.max(top)
        else:
            assert h>B('1e-60'), (best,top)
            todo.extend([(l,c),(c,r)])
    print("nodes, sampled lower, certified upper",n, best.str(30),cover.str(30))
    return cover

print("k, left u, left response, right response")
M,F=tip.upper(),B(0)
for k in range(3):
    p=make(k)
    for a,b in [(Q(11,4),3),(6,9)]:
        l,r=[B(t).sqrt()/3 if k==0 else B(t) for t in (a,b)]
        q=p(P([l,r-l]))
        print(k,a,q(B(0)).str(24),q(B(1)).str(24))
        if b==3: M=M.max(bound(q,False))
        else: F=F.max(bound(q,True))
print('M,F',M.str(25),F.str(25))
lb=(-raw-err-(M+err)*1028*10**18)/(F+err)
print(lb.str(30),time.process_time())

# Check the outward decimal bounds, then finish with exact rationals.
R0=85926265500883306075059700
M0=Q(2883442176306430680943,10**17)
F0=Q(1001352319224045166,10**18)
E0=Q(6014056650773616,10**27)
assert -raw > R0 and tip < B(1) and M < B(M0) and F < B(F0)
assert err < E0
L=56208468136100572616473210
assert R0-E0-1028*10**18*(M0+E0) > L*(F0+E0)
print("PASS: TV(f) >",L)
