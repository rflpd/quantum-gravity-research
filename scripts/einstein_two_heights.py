"""E95. Finite checks for the two-height obstruction, with both spin signs."""
from fractions import Fraction as Q
from flint import arb as R, acb as C, ctx
from einstein_horocycle import powers


def rounded(nodes):
    """Exact rational illustration. Input pairs (position,mass), in order."""
    area = total = Q(0)
    count = 0
    last = None
    for t,m in nodes:
        if last is not None:
            if t <= last:
                raise ValueError("unordered nodes")
            area += (count-total)*(t-last)
        total += m
        target = total.__floor__() if area>=0 else total.__ceil__()
        if m<4 or abs(target-count-m)>=2:
            raise ValueError("mass or discrepancy")
        yield target-count, target-total, area
        last, count = t, target


def obstruction():
    # Vertical ratio 4 versus horizontal displacement 3/2 in units of y.
    p = 2*R.pi()
    return R(4)/(5*p)-16/(25*p)


def template(n,first=23):
    # Template b_j=±√y exp(−py|j|) for |j|>=first. Products cancel signs.
    y = R(1)/(n*n)
    u = 2*R.pi()*y
    q = (-5*u).exp()
    z = C(-2*u,3*u/2).exp()
    return 4*y*q**first/(1-q)-2*y*(z**first/(1-z)).real


def lattice(n,scale=6):
    # Θ₂−Θ₁ centered by deleting the instantaneous angular average.
    if n%4:
        raise ValueError("n must be a multiple of four")
    a,_ = powers(n,scale)
    b,_ = powers(n//2,scale)
    horizontal = vertical = R(0)
    for j,v in a.items():
        vertical += 2*v*b.get(j,0)
        horizontal += 2*v*v*(R(3*j)/(n*n)).cos_pi()
    # Positive-spin ell¹ norms <= n and n/2, errors <= norm*eta.
    # Cost <= 2*n²*eta for vertical and 4*n²*eta for horizontal.
    eta = 2*(-R.pi()*scale**2).exp()/(R.pi()*scale)
    return vertical-horizontal+R(0,(6*n*n*eta).upper())


def floor_constants():
    """E97. Rounded-down constants for a single compulsory cusp frequency."""
    pi=R.pi()
    # Dimension estimate on 10^8 cells and cusp tail with zero mean.
    energy=R(99)**2+R(1)/4
    loss=energy*(2*R('0.001')**2/(pi**2*R('0.75'))+1/(2*pi*100)**2)
    # E75 input for the first mode at y=7. Norm on probability Haar.
    k=(14*pi).bessel_k(0)
    projection=R('2.53e12')*k/((2*R(100)).sqrt()*5*(pi/3).sqrt())
    atom=projection**2/10**8
    # Sample the half-period positions on the log grid of step .001.
    phase=R(99)/2000
    series=((pi/50)**2).exp()-1
    unperturbed=((1-3/(1+4*R(3)**2).sqrt())/2).sqrt()
    perstep=2*(unperturbed-phase-series)
    slope=perstep*(R('4e-28')*4/99).sqrt()
    if not (loss<1 and atom>R('4e-28') and 1000*pi/3+1<1100
            and 1000*pi/99>1 and perstep>R('.88') and slope>R('3e-15')):
        raise ArithmeticError("E97 margins")
    return loss,atom,perstep,slope


if __name__=="__main__":
    ctx.dps=65
    print("limiting defect",obstruction().str(14))
    for n in (8,16,32,64,128):
        print(n,template(n).str(10),lattice(n).str(10),flush=True)
    print("E97 margins",*(v.str(9) for v in floor_constants()))
