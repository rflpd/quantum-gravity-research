"""Standalone certificate. Run with Python 3 and mpmath. No optimizer or file inputs.
Coordinates x=t+J, y=t-J, z=y-1. Swap l,r throughout for the opposite sign.
"""
from mpmath import iv
from time import process_time
start=process_time()
if not __debug__: raise RuntimeError("assertions must be enabled")
iv.dps=110
I=iv.mpf
p=iv.pi
E=iv.exp
l,r,T=map(I,('0.175','2.25','2.5'))
def vacuum(L,R):
    a=I(21)/4
    four=sum((-1)**(i+j)*E(p*(L*(a-2*i)+R*(a-2*j)))
             for i in range(2) for j in range(2))
    product=E(p*a*(L+R))*(1-E(-2*p*L))*(1-E(-2*p*R))
    assert four.a <= product.b and product.a <= four.b
    return four
def lower(L,R):
    return vacuum(1/L,1/R)/iv.sqrt(L*R)-vacuum(L,R)
def diagonal(b):
    # S and N(1/b,1/b) <= exp[-2 pi gap (1/b-b)] N(b,b).
    den=1-E(-2*p*(I(11)/4)*(1/b-b))/b
    assert 0<b<1 and den>0 and lower(b,b)>0
    return lower(b,b)/den
A=I('0.24')
B=I('0.732482872743446')
def dual(L,R,U):
    # U bounds both N(A,r) and N(r,A). For b<B, dominate the
    # dual kernel by a geometric mean, then apply Holder to the sum.
    b=1/R
    if b>=B:
        assert 1/L>=b
        return diagonal(b)
    f=(B-b)/(B-A)
    assert 0<f<1 and 1/L>f*r+(1-f)*B and U>0
    return E(f*iv.ln(U)+(1-f)*iv.ln(diagonal(B)))
assert 1/A>1/r
U=lower(A,r)+diagonal(1/r)/iv.sqrt(A*r)
for _ in range(5):
    # Every step uses the preceding bound on the opposite orientation.
    U=lower(A,r)+dual(A,r,U)/iv.sqrt(A*r)
def upper(L,R):
    return lower(L,R)+dual(L,R,U)/iv.sqrt(L*R)
pairs=[(l,T),(l,I('1.25')),(I('0.24'),r),(I('0.14'),r)]
anchors=[(0,1),(0,1+T),(89,0),(261,0)]
coeff=list(map(I,('0.99965087716528443337029030175499',
                  '0.85966674340758927485604987713592',
                  '14.67974223012109813744398356917285',
                  '0.55746331911242146001936180743458')))
M=I('1.859138326279264713840847946132e-32')
net=lower(l,r)
for (L,R),(X,Y),a in zip(pairs,anchors,coeff):
    scale=a*E(p*((L-l)*X+(R-r)*Y))
    assert scale>0
    net-=scale*upper(L,R)
print('residual lower bound',net)
print('residual / per-copy cap',net/M)
# F is the sum of auxiliary kernels divided by main kernel W.
# H = F + (M/W if counted else 0) is convex in z for each fixed spin.
def value_slope(j,z,counted):
    x=2*j+1+z
    y=1+z
    h=dh=I(0)
    for (L,R),(X,Y),a in zip(pairs,anchors,coeff):
        term=a*E(-p*((L-l)*(x-X)+(R-r)*(y-Y)))
        h+=term
        dh-=p*((L-l)+(R-r))*term
    if counted:
        term=M*E(p*(l*x+r*y))
        h+=term
        dh+=p*(l+r)*term
    return h,dh
def tangent(j,counted,left,right):
    # Binary search only selects a tangent. The endpoint tests prove
    # the affine minorant exceeds one on the entire closed interval.
    lo,hi=left,right
    for _ in range(122):
        z=(lo+hi)/2
        h,d=value_slope(j,z,counted)
        margin=h+min((d*(left-z)).a,(d*(right-z)).a)-1
        if margin>0: return margin
        if d>0: hi=z
        elif d<0: lo=z
        else: break
    raise ArithmeticError((j,z,h,d))
# J <= 44 (including the whole negative tail). Either x <= 92 or z >= 3.
assert coeff[2]*E(-p*(pairs[2][0]-l)*3)>1
assert coeff[1]*E(p*(r-pairs[1][1])*(3-T))>1
# J >= 130: x >= 260, and the two x terms together are increasing
# by convexity and the derivative sign at x=260.
s=p*(pairs[2][0]-l)
w=p*(l-pairs[3][0])
assert w*coeff[3]*E(-w)>s*coeff[2]*E(-s*(260-89))
assert tangent(130,False,I(-1),I(3))>0  # z>=3 already covered
for j in range(45,130):
    h,d=value_slope(j,I(0),False)
    assert h>1 and d<0, (j,h,d)  # z <= 0
    h,d=value_slope(j,T,False)
    assert h>1 and d>0, (j,h,d)  # z >= T
    assert tangent(j,True,I(0),T)>0
copies=int((net/M).a)+1
assert net/M>copies-1
print('at least',copies,'per sign')
print('all support verified, CPU seconds',process_time()-start)
