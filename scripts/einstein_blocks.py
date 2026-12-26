"""E137–138. Constants for simultaneous integer replacement, conditional on a floor."""
from math import factorial
from flint import arb as R, ctx
from einstein_quantile import floor,estimate


def selector():
    n,m=35,64
    d,r=R('1e-6'),R('1e-5')
    space=1-(R.pi()/(2*n)).cos()
    gap=2*(R.pi()/n).sin()*(R.pi()/(2*n)).sin()
    assert space>m*d+r and gap>2*(m*d+r)
    k2=2*sum(k*k for k in range(n))
    k4=2*sum(k**4 for k in range(n))
    # In the infinity norm the crude single-site derivative bound fails.
    assert k2*R('0.0004')>1
    cost=k2*r+k4*(m*d)**2/2
    start=k2*(4*d+n*m*(2*d)**2)/(8*n*m)
    assert cost<R('0.314') and start+cost*r<r
    assert 2+n*m*(2*d+r)<3
    # Independent one-site proof in Euclidean norm using variation of T_k.
    single=2*d*(R(k2)/n).sqrt()
    slope=(R(k4)/n).sqrt()
    s=R('1e-4')
    assert single<R('5.6e-5') and slope*s<R('.57')
    assert single+slope*s*s/2<s and 1+n*d+R(n).sqrt()*s<R('1.001')
    print('cluster slope, radius used, single slope, radius used',
          *(v.str(10) for v in (cost,start+cost*r,slope*s,single+slope*s*s/2)))


def weight(t):
    return R('5e-39')*t**2+R('1e-7')*(t/39)**36


def images():
    p=2*R.pi()
    # Total transport <=3 on [-1,1]. Use 35 Taylor terms for the derivative.
    n=36
    rows=10*(7*35+2*sum(range(1,35)))
    assert rows==14350
    at39=2*R(2*n).zeta()*rows*3*n*(2*p*p*39*R('.1001'))**n/factorial(2*n)
    tail=estimate(37,R('3.1e32'))[0]
    assert at39<R('1e-7') and tail<R('5e-39')
    print('compact coefficient at 39, tail coefficient',at39.str(10),tail.str(10))
    return at39,tail


def trial():
    # Restrict the E136 lift to the input band. Include the direct anchor on [6,9].
    eta=weight(R(3))/9
    tv=R('3.1e32')*eta
    direct=12*448**2*tv/(3-R(6).sqrt())
    cost=weight(R(39))+6000*R(39).sqrt()*tv+direct
    assert eta<R('6e-39') and tv<R('2e-6') and cost<10
    # u^36/H(u) decreases on u>=37, and so do the other ratios.
    assert 2*R.pi()*(R(21)/2).sqrt()*R(37).sqrt()>72+R('2.5')
    assert (weight(R(37))+6000*R(37).sqrt()*tv)/floor(37)<R('.001')
    assert floor(37)>250*37 and R('.004')*floor(37)>10**9
    # Cumulative error up to energy 39, all relevant spin orientations.
    assert (R(39)/3).log()<5 and R(39).acosh()<5
    d=R('.000005')
    rho=(10**9-10)/R(39)
    assert rho*d>5*cost+R(1)/2
    assert R('.1')+2*d<R('.1001')
    assert rho*(R('.1')-2*d)/2>10**6
    print('eta, TV, density change, normalized floor',
          *(v.str(9) for v in (eta,tv,cost,rho*(R('.1')-2*d)/2)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=80
    selector()
    images()
    trial()
