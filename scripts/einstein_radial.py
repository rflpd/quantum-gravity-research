"""E143–144. Compact Hankel repair test for exact diagonal inversion."""
from flint import arb as R, arb_mat as M, arb_poly as P, ctx
from einstein_band import positive_interval


def tail(n,x):
    # Absolute power coefficients omitted in p J0(2 p sqrt(tu)), |tu|<=x.
    p=2*R.pi()
    base=p*p*x
    ratio=base/(n+1)**2
    assert ratio<R(1)/2
    return p*base**n/R(n).fac()**2/(1-ratio)


def response(n=156):
    assert n>=156
    p=2*R.pi()
    g,a=R(11)/4,R(21)/4
    l,u=R(63)/20,R(13)/4
    d=[p]
    for k in range(1,n):
        d.append(-d[-1]*(3*p/k)**2)
    A=M([[3*d[i]/(i+j+1)+int(i==j) for j in range(n)] for i in range(n)])
    b=M(n,1,[3*d[i]*((u/3)**(i+1)-(l/3)**(i+1))/(i+1) for i in range(n)])
    I=A.inv()
    c=I*b
    # Bound inverse on the entire C[0,3] by first taking moments.
    inv=1+3*sum(abs(x) for x in I.entries())*max(abs(x) for x in d)
    rem=tail(n,9)
    slope=3*rem
    assert inv*slope<R('1e-90')
    norm=sum(abs(v) for v in c.entries())
    err=(tail(n,3*u)/10+slope*norm)*inv/(1-inv*slope)
    # Both the finite and exact equations can be differentiated.
    # Derivative tail evaluated at 3 is <= (n+1)/3 times tail bound.
    derr=R(n+1)/3*(tail(n,3*u)/10+slope*norm)+3*p**3*err
    q=P(c.entries())(P([0,R(1)/3]))
    assert norm<R('1e25') and err<R('1e-60') and derr<R('1e-55')
    assert positive_interval(-q-R('.1'),g,R(3))
    # Extrapolate the *kernel*, not the approximation error on the band.
    verr=tail(n,a*u)*(R(1)/10+3*norm)+3*p*(2*p*(a*3).sqrt()).exp()*err
    assert verr<1
    vacuum=q(-a)-2*q(1-a)+q(2-a)+R(0,4*verr)
    assert vacuum < -R('6.20e23')
    x=P([0,1])
    energy=p*p*(u*u-l*l)/2+(x*(p*p*q*q-q.derivative()**2)).integral()(R(3))
    ecost=R(9)/2*(p*p*err*(2*norm+err)+derr*(2*n*norm/3+derr))
    assert ecost<R('1e-20') and energy+ecost<68
    print('inverse, norm, error, derivative, vacuum error, energy error',
          *(v.str(6) for v in (inv,norm,err,derr,verr,ecost)))
    print('vacuum, exterior derivative energy',vacuum.str(10),energy.str(10))
    return vacuum,energy


def costs():
    sup=(2*(R(68)/30).sqrt()).sqrt()
    tv=R('6.20e23')/(1+sup)
    l2=R('6.20e23')*R(10).sqrt()/2
    print('TV and L2 lower bounds',tv.str(10),l2.str(10))
    assert tv>R('2.26e23') and l2>R('9.80e23')
    return tv,l2


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=250
    response()
    costs()
