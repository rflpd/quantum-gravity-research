"""E20. Explicit second-image obstruction at c=64 and thermal parameter B=8."""
from fractions import Fraction
from math import gcd
from flint import arb as R,acb as C,ctx
from einstein_inverse import require
from einstein_tail import mass


def arcs(K):
    """Cyclic Farey arcs, with 0/1 centered at zero."""
    if type(K)!=int or K<1:
        raise ValueError('cutoff')
    fs = sorted(Fraction(m,q) for q in range(1,K+1)
                for m in range(q) if gcd(m,q)==1)
    for i,f in enumerate(fs):
        prev = fs[i-1] if i else fs[-1]-1
        nxt = fs[i+1] if i+1<len(fs) else fs[0]+1
        def mediant(v):
            return Fraction(f.numerator+v.numerator,f.denominator+v.denominator)
        yield f,mediant(prev),mediant(nxt)


def bound():
    ctx.dps = 80
    D,a,p = R(160),R(21)/4,2*R.pi()
    c,j = p*a/2,a*D**2/2
    require(j==67200 and 8-1/(3*D)>7,'onset')
    # On each arc max(1,L)<=D/3+1, max(1,H)<=33, r=8-d.
    require(4/(3*D)<1 and 4*8+1/(9*7)<33 and
            R(33)*3/7<16 and D/3+1<D,'arc')
    require(mass(R(1)/2)<(c*(D/3+34)).exp(),'diagonal')
    # All exterior ray endpoints have |x| >=1/8. Bound 2 rays per cusp.
    require((c*(64/(3*D)+R(1)/7)).exp()<100,'ray amplitude')
    rays = 4*400*(16+64*c)/(p*j)
    require(rays<10,'tails')
    # Normalize errors by exp(cD)/D. Both terms decrease thereafter.
    eps = 8*D**2*(c*(34-D/3)).exp()+10*D*(-2*c*D/3).exp()
    require(c*D/3>2 and eps<R('1e-100'),'normalized remainder')
    # Restrict second integral to 0<v<1/64.
    lo = D/(j+1).sqrt()*(-p/8).exp()/4
    require(lo>R('.05'),'second term')
    return dict(rays=rays,remainder=eps,second=lo)


def cross(j,q,m):
    """Compare two representations for one cusp at B=8. Both scaled by
    D exp(-2 c0 D/q) after stripping the direct Boltzmann factor.
    The angular calculation uses d=1/(qD) for that cusp individually.
    """
    if j<67200 or q not in (1,2,3) or not (0<=m<q and gcd(m,q)==1):
        raise ValueError('case')
    ctx.dps = 75
    a,p = R(21)/4,2*R.pi()
    c,D = p*a/2,(2*R(j)/a).sqrt()
    s = 1/D.sqrt()
    d = 1/(q*D)
    r = 8-d
    phase = C(0,-p*pow(m,-1,q)/q).exp()
    spin = C(0,-p*(m*j%q)/q).exp()
    alpha,beta = p*(2*a).sqrt()/q,p*(2*a-4).sqrt()/q

    def angular(w,analytic):
        z,y = 1-C(0,q*s)*w,r+C(0,s**3)*w
        if not z.real>0 or not y.real>0:
            return C(R('nan'))
        value = (-q*c*w*w/z+c/(q*q*y)).exp()
        value *= (1-phase*(-p*D/(q*z)).exp())*(1-phase.conjugate()*(-p/(q*q*y)).exp())
        return value/((q*z).sqrt(analytic=analytic)*y.sqrt(analytic=analytic))

    # Tail to |x|=1 from decay in w. Then oscillatory integration by parts.
    amp = 4*(c/(q*q*r)).exp()/(q*r).sqrt()
    require(D>9*q*q,'core')
    tail = amp*(2*(-q*c*9/2).exp()/(3*q*c)+2*D*D.sqrt()*(-c*D/(2*q)).exp())
    ray = 2*400*(2+c)/(p*j)*D*(-c*D/q).exp()
    err = (tail+ray).upper()
    left = spin*C.integral(angular,-3,3)+C(R(0,err),R(0,err))

    def spectral(t,analytic):
        y = j+t*t
        z = y.sqrt(analytic=analytic)
        first = (alpha*z).cosh()-phase*(beta*z).cosh()
        second = (alpha*t).cosh()-phase.conjugate()*(beta*t).cosh()
        return 4*D/(q*z)*first*second*(-2*c*D/q-8*p*t*t).exp()

    require(p*r-alpha/2>30,'spectral decay')
    err = 8*(-R(120)).exp()/30
    right = spin*C.integral(spectral,0,2)+C(R(0,err),R(0,err))
    require(left.overlaps(right) and abs(left-right)<R('1e-28'),'Fourier mismatch')
    return left,right


if __name__=='__main__':
    print({k:x.str(8) for k,x in bound().items()})
    for j,q,m in ((67200,1,0),(67200,2,1),(67201,2,1),(67201,3,1),(67201,3,2)):
        print(j,q,m,cross(j,q,m)[0].str(15))
