# From project root with PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages"
import json,math,time
from flint import ctx,arb as R,arb_poly as P,fmpq as Q
ctx.prec=400
with open('data/derived/einstein/anchor-12-24.json') as stream:
    data=json.load(stream)
a={2:Q(2477906137599,10),3:Q(6354285656054,100),10:Q(9292160365891,100000),11:Q(5860034934011,10000000)}
weights={str(12+j):sum(v*math.comb(12-k,j-k)*(-1)**(j-k) for k,v in a.items() if k<=j) for j in range(13)}
L=sum(map(abs,weights.values()))
b=-4036831893395114
weights['threshold']=b
h=166000000000000000000
raw=R(-6*b)
c=[R(0) for _ in range(449)]
for key,w in weights.items():
    val,vec=data[key]
    raw+=R(w)*R(val)
    assert len(vec)==226
    for i,x in enumerate(vec):
        c[i if i<2 else 2*(i-1)]+=R(w)*R(x)
p=P(c)
fixed=raw+h*p((R(11)/36).sqrt())
e=R(L)*R('1e-27')+abs(b)*R('1e-50')
num=-fixed-(1+h)*e-R('1e-100')
left=(R(2)/3).sqrt()
q=p(P([left,1-left]))
def fmt(x):return x.str(27)
print('L',L,'fixed',fmt(fixed),'e',fmt(e),'numerator',fmt(num))
# Map [-1,1] to [sqrt(2/3),1]. On this domain the sum of absolute
# second derivative coefficients is a uniform bound on curvature.
g=q(P([R(1)/2,R(1)/2]))
d=g.derivative()
M=sum(abs(x) for x in d.derivative().coeffs()).upper()
print('curvature',fmt(M))
best=R(0)
cells=[R(0)]
radius=R(1)
tol=R('1e-23')
visited=0
for depth in range(55):
    bounds=[]
    for x in cells:
        visited+=1
        v=abs(g(x))
        if v.lower()>best:
            best=v.lower()
            peak=x
        up=(v+radius*(abs(d(x))+M*radius/2)).upper()
        bounds.append((x,up))
    radius/=2
    cells=[y for x,up in bounds if not up<best+tol for y in (x-radius,x+radius)]
    if not cells:break
assert not cells
# Every discarded cell everywhere in the tree has upper bound less
# than the final best + tol, by monotonicity of best.
U=(best+tol).upper()
assert num>0
B=num/(U+e)
print('depth',depth,'visited',visited,'witness t',fmt(peak),'witness lower',fmt(best),'sup upper',fmt(U))
print('TV lower',fmt(B),'CPU',time.process_time())
assert M<58223 and U<R('1.000406749103736041462602')
assert B>R('2.59486741834810092056167e26')
