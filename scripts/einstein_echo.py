"""E88–89. Scalar onset, Hecke images and quantitative norm checks."""
from flint import arb as R,ctx
from math import isqrt


def onset(kappa,s):
    pi=R.pi()
    t=kappa/(2*pi)-R(21)/4
    if not t>0:
        raise ValueError('require positive onset')
    return t,R(1)/2-2*s,(pi/kappa).sqrt(),kappa-s/(2*kappa)


def images(q,t,j):
    """(spin, energy, sign) after Hecke minus wave on the cylinder seed."""
    if j==0 or type(j)!=int or not t>=abs(j):
        raise ValueError('nonzero spin in the cone required')
    if type(q)!=int or q<2 or any(q%d==0 for d in range(2,isqrt(q)+1)):
        raise ValueError("prime required")
    t=R(t)
    v=((t-abs(j))*(t+abs(j))).sqrt()
    center=t*(q*q+1)/2
    shift=v*(q*q-1)/2
    return [(j,t,1),(j*q*q,t*q*q,1),(j*q,center-shift,-1),(j*q,center+shift,-1)]


def norm(q,T):
    """L² upper bound per unit total variation on |j|<=t<=T."""
    if type(q)!=int or q<5 or any(q%d==0 for d in range(2,isqrt(q)+1)) or not q>T+1 or not T>1:
        raise ValueError('prime and cutoff')
    p=2*R.pi()
    k=p*q*q*(T+2)
    # The c>=1 Gaussian majorant at the smallest fundamental height.
    y=R('0.86')
    a=k/8
    bound=(1+(R.pi()*y/a).sqrt())*(-a*y).exp()/(1-(-3*a*y).exp())
    if not (a*y>1 and bound<1 and 1/y+R(1)/2<2*R(7)/8):
        raise ArithmeticError('orbit majorant')
    seed=(-p*q/2).exp()/R(2).sqrt()+(-k/2).exp()
    return 2*(q+1)/R(q).sqrt()*(R.pi()/3).sqrt()*seed


def positive_floor(t):
    # Invariant area restricted to 1<=y<=1.1, one signed Fourier mode.
    return (-2*R.pi()*t*11/10).exp()/R(11).sqrt()


def control():
    t=R(11)/4
    q=17
    upper=norm(q,R(3))
    lower=positive_floor(t)
    print('unit mode, cusp norm upper, positive floor',upper.str(10),lower.str(10))
    if not upper<R('1e-21')<R('1e-9')<lower:
        raise ArithmeticError('norm separation')
    for j,x,sign in images(q,t,2):
        print('spin, t, sign',j,x.str(10),sign)
    return upper,lower


if __name__=='__main__':
    ctx.dps=90
    control()
