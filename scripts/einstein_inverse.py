"""Uniform constants for conditional fixed-spin bounds in an inverse-spin window.

The accompanying proof gives the Fourier identity and inequality chain.
This script certifies the scalar comparisons, including the infinite tail.
"""
from flint import arb as R,ctx
from einstein_tail import mass


def require(cond,reason):
    if not cond:
        raise ArithmeticError(reason)


def certified():
    ctx.dps = 80
    pi = R.pi()
    p,a = 2*pi,R(21)/4
    c = pi*a
    d0 = R(160)   # lower endpoint of D, not the temperature d
    j0 = a*d0**2/2
    alpha,beta = p*(2*a).sqrt(),p*(2*a-4).sqrt()
    require(j0==67200 and d0/10==16,'onset')
    require(10+R(10)/16<11 and 5/d0+R(1)/2<R('0.55'),'floor bounds')
    # L/D and H/D bounds for d=1/D, 8<=r<=.55D.
    require(R(1)/4+1/d0**2<R('.251') and
            R('.55')+1/(32*d0)<R('.551') and
            R('.251')*(1+R(1)/256)<1,'dual prefactor')
    require(mass(R(1)/2)<(R('.802')*c*d0).exp() and
            (1-R('.802'))*c>3,'dual suppression')
    # The full-line transformed vacuum tails use |1-exp(-p/z)|<=p/|z|.
    require(4*p**2*(c*(4/d0+R(1)/8)-(c-3)*d0).exp()<d0,'outer arc')
    require(5*R(7).log()<10 and 2*d0>9,'coefficient growth')
    amplified = 18*d0**9*(-2*d0).exp()
    require(amplified<R('.01'),'total moment error times n^7')
    # Bounds for the full-line vacuum measure relative to sqrt(u) du.
    require(alpha<21 and (R(2).sqrt()*alpha**2/2)<300 and 2/a.sqrt()<1,
            'large argument bounds')
    upper = 300/(p*p.sqrt())*(R(441)/(26*p)).exp()
    require(upper<400,'upper density')
    require((-(alpha-beta)*j0.sqrt()).exp()<R(1)/4 and
            (2*d0**2/(j0+1)).sqrt()/4>R(1)/5,'left kernel')
    require(R(2).sqrt()*(alpha**2-beta**2)/2>100,'right kernel')
    y = 1-R(1)/1024
    require(-y.log()/p<1 and 20*y**8/(p*p.sqrt())>1,'lower density')
    # Fejer minorant. Retain .01 <= n^2 u <= .25 for the positive piece.
    lo,hi = R('0.001'),R(128)
    require((2*R(2).sqrt()/pi)**10>R(1)/4 and hi/16**2<=R(1)/2,'inner kernel')
    pos = R('.9')*(hi-R('.25'))/4*(R(2)/5)*(R(1)/32-R('0.00001'))
    small = 400*lo*hi*(R(2)/3)*lo*lo.sqrt()
    far = 400*(R(2)/3)/(hi*hi.sqrt())
    net = pos-small-far-R('.01')
    require(net>R('.1') and R('.1')*1000/hi**2>R(1)/200,'minorant')
    require(lo*100*a/p>R(1)/12 and 2*hi*121*a/p<26000,'twist distances')
    # Fejer majorant. m>=n/40 and, when m>1, m<=n/20.
    require(2*pi*26000/(a*100)<312 and 312<20**2,'outer kernel')
    weight = (-9*pi*26000/j0).exp()*(2/pi)**4
    cap = (400*(R(2)/3+2)+1)*(40*11)**3/weight
    require(cap<10**17,'majorant')
    return dict(moment_error=amplified,density=upper,positive=pos,near=small,
                far=far,net=net,weight=weight,upper=cap)


if __name__=='__main__':
    print({k:x.str(10) for k,x in certified().items()})
