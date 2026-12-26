"""E104–107. Sufficient packet constants and the q=1,2 edge with tail."""
from flint import arb as R, ctx


def packet(log_t=10000):
    # Envelope sin²(πx) on [0,1], extended by zero. Its first two
    # derivative norms divided by its L² norm are 2π/√3 and 4π²/√3.
    pi=R.pi()
    length=R(log_t)/4-R(10).log()
    if not length>0:
        raise ValueError("empty support")
    error=(4*pi/(R(3).sqrt()*length)
           +4*pi**2*(-R(log_t)).exp()/(R(3).sqrt()*length**2)
           +4*pi**2*(-R(log_t)/2).exp())
    outside=error*10
    ceiling=R(1)/2+R(2).log()/5+(3/R(2).sqrt()+2)*outside
    if not ceiling<1:
        raise ArithmeticError("insufficient frequency resolution")
    return outside,ceiling


def edge(j,b):
    # M only, per positive signed spin per dv, after edge scaling.
    if j<23 or not b>=0:
        raise ValueError("domain")
    p=2*R.pi()
    alpha,beta=p*(R(21)/2).sqrt(),p*(R(13)/2).sqrt()
    root=R(j).sqrt()
    s=b*(-alpha*root/4).exp()
    x=(j+s*s).sqrt()
    def diff(u):
        return 2*((alpha+beta)*u/2).sinh()*((alpha-beta)*u/2).sinh()
    def plus(u):
        return (alpha*u/2).cosh()+(beta*u/2).cosh()
    one=2*diff(x)*diff(s)
    two=(-1)**j*(plus(x)*plus(s)-4)
    rem=8000*root+8*alpha**2*(j+2*s**2)*(alpha*(x+s)/3).exp()
    scale=(-alpha*root/2).exp()
    return (one+two)*scale+R(0,(rem*scale).upper())


def transport(j,b):
    """E107 direct change per dv multiplied by epsilon squared."""
    if j<1 or not b>=0:
        raise ValueError("domain")
    if j<23 or j%2==0 or b>1:
        return R(0)
    if not b<=1:
        raise ValueError("interval straddles packet boundary")
    root=R(j).sqrt()
    epsilon=(-2*R.pi()*(R(21)/2).sqrt()*root/4).exp()
    return (j+(b*epsilon)**2).sqrt()/root*(2-6*b*b)


def report():
    print('outside, assumed ceiling',*(v.str(10) for v in packet()))
    p=2*R.pi()
    for j in (25,101,401):
        for k in (0,1,2):
            b=k/(p*R(2).sqrt())
            print('j, b/b*, scaled M',j,k,edge(j,b).str(12))


if __name__=='__main__':
    ctx.dps=75
    report()
