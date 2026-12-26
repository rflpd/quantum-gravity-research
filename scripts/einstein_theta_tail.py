"""E101–103. Regularized scalar theta integrals and interpolation margins."""
from flint import arb as R, acb as C, ctx


def power_sum(a, b, n=11):
    # Sum ∫_1^∞ t^a exp(-b k² t²) dt/t. Intended for Re a<=2.
    if not (a.real<=2 and b>0 and n>0):
        raise ValueError('tail domain')
    s=a/2
    value=C(0)
    for k in range(1,n+1):
        x=C(b*k*k)
        value+=x.gamma_upper(s)*x**(-s)/2
    x=b*(n+1)**2
    error=(-x).exp()/(2*x*(1-(-b*(2*n+3)).exp()))
    return value+C(R(0,error.upper()),R(0,error.upper()))


def compare(rho,y,n=11):
    """Return the Poisson calculation, tower calculation, and latter w/o zeta term."""
    if not (rho.real>0 and rho.real<1 and y>0):
        raise ValueError('test strip')
    b=R.pi()*y
    a=R.pi()/y
    sy=y.sqrt()
    direct=1/(rho-1)+2*power_sum(1-rho,a,n)+2*sy*power_sum(-rho,b,n)
    stripped=sy/rho+2*sy*(power_sum(-rho,b,n)-power_sum(rho,b,n))
    full=stripped+sy*(rho/2).gamma()*C(b)**(-rho/2)*rho.zeta()
    return direct,full,stripped


def margins():
    pi=R.pi()
    length=R(11).log()/2-R(2).log()/2
    span=R('.87')
    window=R('.64')
    perturb=(span*(R('.25')**2+window**2).sqrt()).exp()-1
    count=window/pi-2*R('.10076')
    if not (length<span and 2*window<pi/span and perturb<1 and count>0
            and (2*length).cosh()>R(11)/4):
        raise ArithmeticError('window')
    return length,perturb,count,(2*length).cosh()


def run():
    print('L, perturbation, count slope, cosh(2L)',*(v.str(10) for v in margins()))
    for rho in (C.zeta_zero(1),C.zeta_zero(9),C('.75',14)):
        for y in (R(1)/2,R(1),R(2)):
            direct,full,bare=compare(rho,y)
            if not direct.overlaps(full) or not abs(direct-full)<R('1e-46'):
                raise ArithmeticError('normalization')
            print(rho.str(6),y.str(3),'without zeta term',abs(direct-bare).str(7))


if __name__=='__main__':
    ctx.dps=90
    run()
