"""E91. Absolute Gaussian scalar comparison using the M+6Θ reference."""
from flint import arb as R,ctx
from einstein_scalar_compare import lattice
from einstein_window import wave_bound
from einstein_rank import thermal, selfdual

N=2600
K=60
D=7


def coefficients(nmax):
    # Integrated scalar coefficients and an upper sequence before y^(-n).
    p=2*R.pi()
    A=p*R(21).sqrt()
    B=p*R(13).sqrt()
    u,v=(A+B)/2,(A-B)/2
    base=R(1)/(2*p)
    for n in range(1,nmax+1):
        a=A**(2*n)
        c=base*((a+B**(2*n))*R(2*n).zeta()-2*(u**(2*n)+v**(2*n)))/R(2*n+1).zeta()
        if not 0<c<4*base*a:
            raise ArithmeticError('scalar coefficient',n)
        yield c,4*base*a
        base*=n/(p*(2*n+1)*(2*n+2))


def moments(d,eps,nmax):
    # Lower gamma at half-integers, recurring downwards with positive terms.
    pi=R.pi()
    x=pi*d*d/eps
    s=R(nmax)+R(7)/2
    term=(-x).exp()*x**s
    # Series for gamma(s,x). Use positive terms even at the transition.
    add=term/s
    h=add
    for k in range(1,10001):
        add*=x/(s+k)
        h+=add
        r=x/(s+k+1)
        if r<1 and add<R("1e-375")*h:
            h+=R(0,(add*r/(1-r)).upper())
            break
    else:
        raise ArithmeticError('gamma tail')
    g=[h]
    while len(g)<nmax+2:
        s-=1
        term/=x
        h=(h+term)/s
        g.append(h)
    g.reverse()
    scale=1/(pi.sqrt()*d)
    for n in range(1,nmax+1):
        scale/=pi*d*d
        yield scale*(-24*g[n-1]+36*g[n]-8*g[n+1])


def distant(eps,coeff):
    # d>=D. Use complete moments for n<=K. Enclose everything else.
    pi=R.pi()
    total=error=R(0)
    for n,(c,upper) in enumerate(coeff[:K+1],1):
        s=R(n)+R(1)/2
        g=(s+1).gamma()
        major=68*(g+(s+3).gamma())*(1+R(D)/(2*n))/(pi*D*D)**s
        if n<=K:
            zeta=R(2*n+1).zeta()-sum(R(d)**(-2*n-1) for d in range(1,D))
            total-=4*n*(2*n-1)*c*g*zeta/pi**s
            error+=upper*major*R(2)**(s+3)*(-pi*D*D/(2*eps)).exp()
        else:
            ratio=R(21)/(2*D*D)*(1+R(7)/(2*n))
            if not ratio<1:
                raise ArithmeticError('distant ratio')
            error+=upper*major/(1-ratio)
    return total,error


def evaluate():
    pi=R.pi()
    eps=R(1)/25
    coeff=list(coefficients(N+1))
    ratio=21*pi/(2*(N+1)*eps)
    if not ratio<1:
        raise ArithmeticError('Taylor tail')
    tail=200*coeff[N][1]/((N+1)*eps**(N+1)*(1-ratio))
    ans,far=distant(eps,coeff)
    for d in range(1,D):
        part=sum(c*m for (c,_),m in zip(coeff[:N],moments(d,eps,N),strict=True))
        print('d',d,part.str(9),flush=True)
        ans+=part
    x=pi/eps
    small=136/pi*(-x).exp()*(x**3+3*x**2+6*x+6)
    ans+=6*lattice(R(1),60)
    theory=small*wave_bound(R('0.01'))+200*thermal(eps/2,selfdual())*(
        -pi*eps*15000).exp()/(2*pi*15000*eps)
    print('series, distant, lattice, theory errors',*(e.str(7) for e in [tail,far,12*small,theory]))
    result=ans+R(0,(tail+far+12*small+theory).upper())
    print('value',result.str(360))
    if not result.rad()<R('2.38e-8'):
        raise ArithmeticError('absolute precision')
    return result


def ambiguity(result):
    # An impostor for the one inequality, with any h=0,...,10^20 at the gap.
    p=2*R.pi()
    eps=R(1)/25
    a,g=R(21)/4,R(11)/4
    t=a/eps**2
    h=10**20
    def cost(t,y):
        return 200*(-p*t*y).exp()/(p*t*y)
    width=R('0.00004')
    if not (77<R.pi()/(eps+width) and R.pi()/eps<79
            and (eps+width)**(-R(3)/2)>120):
        raise ArithmeticError('subinterval')
    lower=width*120*7*77**3*(-79-p*t*(eps+width)).exp()-cost(t,R.pi()/4)
    if not (result<-h*cost(g,eps) and lower>0 and cost(t,eps)<R('1e-350')):
        raise ArithmeticError('rounding')
    scaled=(abs(result)/lower+1)*(-2*p*a/eps).exp()
    # Compare with the thermal upper envelope on both sides of y=.9.
    b=R('.9')
    light=h*(-p*(a/b+g*b)).exp()
    cold=(h+scaled*(2*p*a/eps-p*(t-g)*b).exp())*(
        p*g*(1/b-1-b)).exp()/selfdual()
    if not (scaled+light<R('.9') and (1-(-p).exp())**2-(
            p*a*(b-1/b)).exp()>R('.9') and cold<1):
        raise ArithmeticError('thermal caps')
    print('hot and cold ratios', (scaled+light).str(8),cold.str(8))
    return scaled,cold


if __name__=='__main__':
    ctx.dps=410
    ambiguity(evaluate())
