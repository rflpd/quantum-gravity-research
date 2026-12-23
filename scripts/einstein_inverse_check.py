"""Calibration of E17's Laplace kernel against direct angular integration."""
from flint import arb as R,acb as C,ctx
from einstein_inverse import require


def cross(r):
    ctx.dps = 75
    a,p,D = R(21)/4,2*R.pi(),R(160)
    c,j = p*a/2,a*D**2/2
    alpha,beta = p*(2*a).sqrt(),p*(2*a-4).sqrt()
    s = 1/D.sqrt()
    r = R(r)
    require(8<=r<=88,'r range')

    def core(w,analytic):
        z,y = 1-C(0,s)*w,r+C(0,s**3)*w
        if not z.real>0 or not y.real>0:
            return C(R('nan'))
        return ((-c*w*w/z+c/y).exp()*(1-(-p*D/z).exp())*(1-(-p/y).exp())/
                (z.sqrt(analytic=analytic)*y.sqrt(analytic=analytic)))

    # On 3..sqrt(D) use Gaussian decay. Farther out include the
    # remaining finite arc, then both infinite rays in x as in E17.
    amp = 4*(c/r).exp()/r.sqrt()
    arc = amp*(2*(-c*9/2).exp()/(3*c)+D*D.sqrt()*(-c*D/2).exp())
    outer = 4*p*p*D*(c*(4/D+R(1)/8-D)).exp()
    angular = 2*C.integral(core,0,3).real+R(0,(arc+outer).upper())

    def spectral(t,analytic):
        # v=t² cancels the square-root denominator of k(v).
        z = j+t*t
        root = z.sqrt(analytic=analytic)
        f = (alpha*root).cosh()-(beta*root).cosh()
        g = (alpha*t).cosh()-(beta*t).cosh()
        return 4*D*f*g*(-2*c*D-p*(1/D+r)*t*t).exp()/root

    rate = p*r-R('10.5')
    tail = 300*(-4*rate).exp()*(4/rate+1/rate**2)
    transform = C.integral(spectral,0,2).real+R(0,tail.upper())
    require(transform>0 and angular.overlaps(transform) and
            abs(angular-transform)<R('1e-29'),'normalization mismatch')
    return angular,transform


def challenge():
    ctx.dps = 75
    p = 2*R.pi()
    a = R(21)/4
    c = p*a/2
    D = R(160)
    # Independent referee's stronger constants, checked at their worst cases.
    require((R('.19')*c-3)*D-(3*D**2*D.sqrt()).log()>R('7.6'),'dual error')
    require(4*p*p*(c*R('.15')).exp()<2000,'tail')
    require((1-(1-p/c).sqrt())*2*c*D>1100,'kernel ratio')
    require(R('.99')*(-p/1000/D).exp()/(a+R('.002')/D**2).sqrt()>R('.4'),'left')
    require(2*(2*p).sqrt()*(c/R('6.5')).exp()<90,'density upper')
    require(R('.4')*2*(2*p).sqrt()*(R(255)/256)**7>2,'density lower')
    pos = R('.7')*R('.499')*127*R('.68')**5
    require(pos>R('6.44') and (1-R('1.01')**2/6)**2>R('.68'),'inner mass')
    require(R(200)/(3*R(128)*R(128).sqrt())<R('.047'),'outer mass')
    return pos


if __name__=='__main__':
    print('referee positive piece',challenge().str(12))
    for r in (8,85):
        print(r,[v.str(30) for v in cross(r)])
