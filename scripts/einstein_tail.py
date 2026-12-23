"""Proof constants for full S invariance under the shifted support condition."""
from flint import arb as R,ctx


def vacuum(l,r):
    p = 2*R.pi()
    return (p*R(21)/8*(l+r)).exp()*(1-(-p*l).exp())*(1-(-p*r).exp())


def mass(b,error=0):
    # |H(ib)-H(i/b)| <= error. P is reduced without the square-root factor.
    if not (b>0 and b<=R(1)/2):
        raise ValueError('temperature')
    ratio = (-2*R.pi()*(1/b-b)*R(11)/4).exp()/b
    if not ratio<1:
        raise ArithmeticError('unbounded')
    return (vacuum(1/b,1/b)/b + error/b.sqrt())/(1-ratio)


def upper(d,r):
    # Bound P(d,r) from the dual channel and discard -V(d,r).
    if not (r>=2 and r>=d):
        raise ValueError('temperatures')
    return (vacuum(1/d,1/r)+mass(1/r))/(d*r).sqrt()


def bound():
    ctx.dps = 100
    p = 2*R.pi()
    d,h = R(1)/17,R(1)/18
    right,mid = R(16),R(8)
    cap = R(1024)
    lower = vacuum(1/d,1/right)/(d*right).sqrt()-vacuum(d,right)
    bulk = (-p*(right-mid)/24).exp()*upper(d,mid)
    tail = (-p*(d-h)*(cap-R(21)/4)).exp()*upper(h,mid)
    if not (right-mid>=d-h>0 and lower>0 and lower-bulk-tail>55489*10**116):
        raise ArithmeticError((lower.str(10),(bulk/lower).str(10),(tail/lower).str(10)))
    return dict(lower=lower.str(15),bulk_ratio=(bulk/lower).str(15),
                tail_ratio=(tail/lower).str(15),remaining=(lower-bulk-tail).str(15))


if __name__=='__main__':
    print(bound())


def cutoff(ymin,ymax,n):
    """Sufficient shifted-energy cutoff for error 1/n on any such test set."""
    if type(n) is not int or n<1 or not (ymax>=ymin>0):
        raise ValueError('invalid range')
    b = min(ymin/2,R(1)/2)
    # With the exact spectrum, the two omitted terms together are <1/n.
    logsize = (2*n*ymax.sqrt()*mass(b)).log()
    K = max(3,int((logsize/(2*R.pi()*(ymin-b))).upper().ceil().unique_fmpz())+1)
    if not 2*n*ymax.sqrt()*mass(b)*(-2*R.pi()*(ymin-b)*K).exp()<1:
        raise ArithmeticError('cutoff')
    return K
