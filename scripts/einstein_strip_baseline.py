"""Standalone certificate. Run with Python 3 and mpmath. No optimizer or file inputs.
Coordinates x=t+J, y=t-J, z=y-1. Swap l,r throughout for the opposite sign.
"""
from mpmath import iv
from time import process_time
start=process_time()
if not __debug__: raise RuntimeError("assertions must be enabled")
iv.dps=65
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
def upper(L,R):
    # N(1/L,1/R) <= N(1/R,1/R) by x >= 0. Bound the latter
    # by S and N(R,R) <= exp[-2 pi (11/4)(R-1/R)] N(1/R,1/R).
    assert 0<L<1<R
    den=1-R*E(-2*p*(I(11)/4)*(R-1/R))
    assert den>0
    return lower(L,R)+lower(1/R,1/R)/(den*iv.sqrt(L*R))
pairs=[(l,T),(l,I('1.25')),(I('0.24'),r),(I('0.14'),r)]
anchors=[(0,1),(0,1+T),(89,0),(261,0)]
coeff=list(map(I,('0.99965241229011917359811756993626',
                  '0.85966791446045161501809136440770',
                  '10.95109239053562811127174668638679',
                  '0.55746289237938109587678972442625')))
M=I('3.898707110668727713130089516813e-32')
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
print('all support verified, CPU seconds',process_time()-start)
