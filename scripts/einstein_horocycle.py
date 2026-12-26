"""E94 positive control. Spin power for the circle difference Θ₂−Θ₁."""
from fractions import Fraction
from flint import arb as R, ctx


def powers(n, scale=6):
    # y=1/n². Compute all positive signed coefficients within an ellipse box.
    if n < 1 or scale < 1 or n % 2:
        raise ValueError('positive even n and positive integer scale required')
    pi=R.pi()
    vals={}
    for radius,sign in [(2,1),(1,-1)]:
        a,b=n*radius,n//radius
        # Summing the two simultaneous signs for positive j.
        ns=[2*sign*(-pi*j*j/(a*a)).exp()/n for j in range(1,scale*a+1)]
        ms=[(-pi*k*k/(b*b)).exp() for k in range(1,scale*b+1)]
        for j,u in enumerate(ns,1):
            for k,v in enumerate(ms,1):
                l=j*k
                vals[l]=vals.get(l,0)+u*v
    # For either omitted axis sum_{j>L a} exp(-π(j/a)^2) ≤ a exp(-πL²)/(2πL).
    # The other full positive axis costs ≤ b/2. Total ell¹ error for both radii.
    tail=2*n*(-pi*scale**2).exp()/(pi*scale)
    # Sum of both absolute untruncated coefficient lists ≤ n.
    cost=2*n*tail
    return vals,cost


BANDS=[(Fraction(0),Fraction(1,16)), (Fraction(1,16),Fraction(1,4)),
       (Fraction(1,4),Fraction(1,2)), (Fraction(1,2),Fraction(1))]


def band(n,vals,cost,lo,hi):
    # Half-open (lo,hi], unnormalized power for a single sign.
    return sum((v*v for j,v in vals.items() if lo*n*n<j<=hi*n*n),R(0))+R(0,cost.upper())


def run(n):
    vals,cost=powers(n)
    out=[band(n,vals,cost,*ends) for ends in BANDS]
    print(n,*(v.str(8) for v in out))
    return out


if __name__=='__main__':
    ctx.dps=60
    for n in (8,16,32,64,128):
        run(n)
