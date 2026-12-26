"""E86–87. A local family on the entire E85 sample set, including the tail."""
import json
from math import factorial
from flint import arb as R, arb_mat as M, ctx
from einstein_middle import ROOT, points
from einstein_rank import thermal, selfdual, V
from einstein_two import row_norm

EXTRA=10**7


def grid():
    pts=list(points())
    # (0,5/4) and (0,4/5) give opposite equations.
    for k,a,b in [(225,5,4),(90,4,5)]:
        x,y,u,v=pts[k]
        if not (x.is_zero() and u.is_zero() and (b*y).unique_fmpz()==a
                and (a*v).unique_fmpz()==b):
            raise ValueError('reciprocal heights')
    pts.pop(225)
    return [(x,y) for x,y,u,v in pts]+[(u,v) for x,y,u,v in pts]


def data(radius):
    fixed,moving=json.loads((ROOT/'sample-interior.json').read_text())
    if any(type(i)!=int for i,j,n in fixed):
        raise ValueError('grid')
    if len(moving)!=233 or len(fixed)!=1329:
        raise ValueError('dimensions')
    fixed=[(R(i)/16,j,n) for i,j,n in fixed]
    moving=[(R(s),j,n) for s,j,n in moving]
    for group,dr in [(fixed,R(0)),(moving,radius)]:
        for t,j,n in group:
            if type(j)!=int or j<0 or type(n)!=int or n<1 or (j and n%2):
                raise ValueError('multiplicity')
            if not t-dr>=max(j,3) or not t+dr<120 or (j==2 and not t-dr>3):
                raise ValueError('support')
    return fixed,moving


def diff(w):
    return [u-v for u,v in zip(w[:233],w[233:],strict=True)]


def verify():
    p,g=2*R.pi(),R(11)/4
    radius=R('1e-12')
    fixed,moving=data(radius)
    xy=grid()
    base=[(-R(21)/4,0,1),(-R(17)/4,1,-2),(-R(13)/4,0,1),
          (g,0,2*10**19),(g,1,10**19)]+fixed
    def trace(x,y):
        c={j:(p*x*j).cos() for j in set(j for t,j,n in base)}
        return y.sqrt()*sum(n*c[j]*(-p*y*t).exp() for t,j,n in base)
    frozen=diff([trace(x,y) for x,y in xy])
    injection=M([[r] for r in diff([y.sqrt()*(-p*g*y).exp()*(p*2*x).cos() for x,y in xy])])
    s=[-p*y for x,y in xy]
    cols=[[y.sqrt()*n*(-p*t*y).exp()*(p*j*x).cos() for x,y in xy]
          for t,j,n in moving]
    residual=M([[z+sum(row)] for z,row in zip(frozen,zip(*map(diff,cols)),strict=True)])
    def derivatives(order):
        return M([diff([a*b**order for a,b in zip(c,s,strict=True)]) for c in cols]).transpose()
    J=derivatives(1)
    Q=J.inv()
    e0=row_norm(Q*residual)
    e1=row_norm(Q*injection)
    b=R(21)/100
    U=thermal(b,selfdual())
    tail=row_norm(Q)*R(2).sqrt()*U*(-p*120*(R(1)/2-b)).exp()
    print('center, unit, tail',*(v.str(8) for v in (e0,e1,tail)),flush=True)
    variation=R(0)
    for k in range(1,4):
        change=row_norm(Q*derivatives(k+1))*radius**k/factorial(k)
        print('degree',k,change.str(8),flush=True)
        variation+=change
    # Bound the order-four remainder of the Jacobian exponential.
    absolute=M([[abs(c[i]*s[i])+abs(c[233+i]*s[233+i]) for c in cols] for i in range(233)])
    r=2*p*radius
    variation+=row_norm(Q)*row_norm(absolute)*r.exp()*r**4/24
    print('variation',variation.str(8))
    if not (variation<R('.1') and e0+EXTRA*e1+tail<R('.8')*radius):
        raise ArithmeticError('contraction')
    return e0,e1,tail,variation


def costs():
    p,g=2*R.pi(),R(11)/4
    fixed,moving=data(R('1e-12'))
    b=R(21)/100
    U=thermal(b,selfdual())
    def mid(y):
        return (sum(n*(-p*y*t).exp() for t,j,n in fixed)
                +sum(n*(-p*y*(t-R('1e-12'))).exp() for t,j,n in moving))
    for y in (b,R(1)):
        value=mid(y)+(3*10**19+EXTRA)*(-p*y*g).exp()+U/2*(-p*120*(y-b)).exp()
        ratio=value/thermal(y,selfdual())
        print('thermal',y.str(3),ratio.str(9),flush=True)
        if not ratio<1:
            raise ArithmeticError('thermal')
    # Permit all nonnegative low and high replacements allowed by S.
    y=R(7)/20
    cap=mid(y)+selfdual()*(p*3-p*y*g).exp()+U*(-p*120*(y-b)).exp()
    ratio=(V(y)+cap)*y/V(1/y)
    print('middle obstruction',ratio.str(9))
    if not ratio<R('.12'):
        raise ArithmeticError('unused test')
    return ratio


if __name__=='__main__':
    ctx.dps=125
    costs()
    verify()
