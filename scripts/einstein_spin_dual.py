"""E114. Fixed-count TV bound from a scalar polynomial positive on [0,1]."""
from math import comb
from flint import arb as R, arb_poly as Poly, ctx

from einstein_spin_cost import unpack, weighted_rows, limits, local
from einstein_seed_norm import COUNT

A=('2160515146702541','-1.450870633904529e16','3.950827751698366e16',
   '-5.698707541008309e16','4.800324780957557e16','-2.453702706386379e16',
   '7669545214037323','-1445077221507290','158715184995386.1',
   '-9601960146969.311','296708451637.7192','-4062231790.402109','19793754.38444676')
MULT=260190225342730200


def polynomial(coeff=A,shift='0.001'):
    t=Poly([0,1])
    return sum((R(a)*t**i*(1-t)**(12-i) for i,a in enumerate(coeff)),Poly([R(shift)]))


def minimum(q,n=128):
    if q.degree()>12 or n<=0:
        raise ValueError('degree or partition')
    return min(sum(p[j]*comb(i,j)/comb(12,j) for j in range(i+1))
               for k in range(n) for p in [q(Poly([R(k)/n,R(1)/n]))]
               for i in range(13))


def verify():
    q=polynomial()
    m=minimum(q)
    assert m>R('0.0008')
    factors=[('threshold',R(MULT))]+[(str(i+12),q[i]) for i in range(13)]
    raw,_,cols,err=weighted_rows(unpack(),factors)
    fixed=raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err))
    caps=[]
    for j,c in enumerate(cols):
        lo,hi=limits(local(c,j,6,9),err,4096)
        caps.append(max(-lo,hi))
    bound=-fixed/max(caps)
    print('Bernstein, fixed, caps, cost',*(v.str(10) for v in [m,fixed,*caps,bound]))
    assert bound>R('1.123e27')
    return bound


if __name__=='__main__':
    ctx.dps=225
    verify()
