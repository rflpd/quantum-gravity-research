"""E132–133. Population strictly above the classical rotating threshold."""
from flint import arb as R, arb_poly as Poly, ctx
from einstein_twist import sequence
from einstein_rank import saddle
from einstein_tail import mass

COEFFICIENTS = [-2,44,-286,595,39,-704,-251,-50,-8,-1]


def filter_cap(h,rate,coefficients,panels=1024):
    # x=exp(-pi h delta), base Boltzmann rate at least rate.
    assert h>0 and rate>0 and panels>0
    b=(-2*R.pi()*h).exp()
    a=(-R.pi()*h/12).exp()
    q=Poly(coefficients)
    g=q*q*Poly([-a*b,a+b,-1])
    cap=R(0)
    for i in range(panels):
        x=b+(a-b)*R(2*i+1,1)/(2*panels)
        v=g(x)*((rate/h)*x.log()).exp()
        assert v.is_finite()
        cap=max(cap,v.upper())
    assert cap>0
    return g.coeffs(),cap


def finite(l,first,last):
    h=R(1)/16
    coeff,cap=filter_cap(h,1+l,COEFFICIENTS)
    js=range(first,last+1)
    moments=sequence(l,R(1),h,10,2048,js)
    assert len(moments)==len(js) and len(coeff)==21
    bounds=[]
    for j in js:
        D=(R(8)*j/21).sqrt()
        factor=D*(2*R.pi()*(l*j-R(21)/4*D)).exp()
        m=moments[j]
        val=sum(z*x for z,x in zip(coeff,m,strict=True))
        lower=(val*factor/cap).lower()
        # Each moment controls even the endpoints by monotonicity.
        upper=min((v*factor*(2*R.pi()*(l+1+k*h)).exp()).upper()
                  for k,v in enumerate(m))
        bounds.append((lower,upper))
    return bounds


def uniform(blocks=32,panels=1024):
    # D>=8, l=1/D. The saddle routine already includes D exp(-pi a D).
    r,h=R(9)/5,R(3)/10
    coeff,cap=filter_cap(h,r,[1])
    assert len(coeff)==3
    bounds=[]
    step=1/(R(8).sqrt()*blocks)
    for i in range(blocks):
        s=R(2*i+1,1)*step/2
        m=[saddle(r+k*h,s,panels) for k in range(3)]
        lower=(sum(z*x for z,x in zip(coeff,m,strict=True))/cap).lower()
        upper=(m[0]*(2*R.pi()*(r+s*s)).exp()).upper()
        bounds.append((lower,upper))
    return bounds


def report(name,bounds):
    lo=min(z[0] for z in bounds)
    hi=max(z[1] for z in bounds)
    print(name,lo.str(12),hi.str(12),flush=True)
    assert lo>5000 and hi<5*10**9


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=105
    # Explicit E4 dependency in the independent large-spin replay.
    B=mass(R(1)/2)
    assert 0<B<10**30 and B*(-42*R.pi()).exp()<R("1e-27")
    for u,v,l in [(11,21,23),(22,160,16),(161,399,9)]:
        report((u,v),finite(R(l)/100,u,v))
    report('D>=8',uniform())
