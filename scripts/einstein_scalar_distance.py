"""E99. Uniform separation from targets with vanishing angular average."""
from flint import arb as R, ctx
from einstein_scalar_reference import coefficients


def reference_bound(order=128):
    coeff=list(coefficients(order+1))
    pi=R.pi()
    def evaluate(y):
        # Normalized by √y, including the angular lattice axes.
        inv=1/y
        total=R(0)
        for c,_ in reversed(coeff[:-1]):
            total=(total+c)*inv
        ratio=21*pi/(2*(order+1)*y)
        if not ratio<1:
            raise ArithmeticError('series ratio')
        tail=coeff[-1][1]*inv**(order+1)/(1-ratio)
        axes=24*(-pi*y).exp()/(1-(-pi*y).exp())
        return y.sqrt()*(total+R(0,(tail+axes).upper()))
    return evaluate


def separation(panels=800):
    if panels<1:
        raise ValueError("panels")
    ref=reference_bound()
    pi=R.pi()
    a=R(34)/25
    h=R(2)/25
    damping=(-2*pi*h*11/4).exp()
    low=[]
    for i in range(panels):
        y=a+i*h/panels
        ratio=damping*(1+h/y).sqrt()
        if not ratio<R('.3'):
            raise ArithmeticError("ratio")
        # Both reference contributions decrease in Y, as does ratio.
        low.append((ref(y+h+h/panels)-ratio*ref(y)).lower())
    gap=min(low)
    far=ref(R(4))
    paired=(3/pi*h/(a+2*h)**2/(1+R('.3')**2)).sqrt()*15*10**7
    distant=(3/(4*pi)).sqrt()*(5*10**7-4000)
    if not (gap>2*10**8 and far<4000 and min(paired,distant)>24*10**6):
        raise ArithmeticError("separation",gap,far,paired,distant)
    return gap,far,paired,distant


if __name__=='__main__':
    ctx.dps=70
    print('gap, far, paired RMS, far RMS',*(v.str(10) for v in separation()))
