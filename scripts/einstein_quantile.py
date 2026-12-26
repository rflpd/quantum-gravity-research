"""E135–136. Quantile image, band repair and contraction estimates."""
from flint import arb as R, ctx


def floor(t):
    x=R(t).sqrt()
    n=701+21*x
    return (2*R.pi()*(R(21)/2).sqrt()*x).exp()/(n**2*n.sqrt())


def integrated(T,power):
    """Bound integral_T^infty t^power/H(t) dt by a tangent exponential."""
    assert type(T) is int and T>=37 and 0<=power<=4
    x=R(T).sqrt()
    a=2*R.pi()*(R(21)/2).sqrt()
    rate=a-(2*power+1+R(5)/2)/x
    assert rate>0
    return 2*x*R(T)**power/(floor(T)*rate)


def estimate(T,M):
    """M times the sup of the raw image divided by t² bounds compact seed TV."""
    p=2*R.pi()
    geom=R(4).zeta()
    rows=2+R(1)/T
    volume=250*rows*integrated(T,2)
    second=4*p**4*geom/3
    radius=second*volume/8
    seed=M*radius
    # Need f+D+R sigma >= .004 H on the entire tail.
    fraction=(radius*T**2+6000*R(T).sqrt()*seed)/floor(T)
    assert floor(T)>250*T
    # b<=u+1<=(1+1/T)u throughout each cell. Integrate |u-center| exactly.
    ratio=1+R(1)/T
    slope=second*250*rows/2*(ratio**2*integrated(T,4)+
                             12000*ratio.sqrt()*M*integrated(T,R(5)/2))
    return radius,seed,fraction,slope


def certify():
    M=R('3.1e32')
    radius,seed,fraction,slope=estimate(37,M)
    assert radius<R('4.1e-39') and seed<R('1.3e-6')
    assert fraction<R('1e-47') and slope<R('0.38')
    # The compact direct measure misses (3,3.05].
    end=R(61)/20
    loss=(radius*end**2+6000*end.sqrt()*seed)*(end/3).log()
    assert loss<R('0.001')
    print('radius, seed TV, floor cost, slope, low mass cost',
          *(v.str(10) for v in (radius,seed,fraction,slope,loss)))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=85
    certify()
