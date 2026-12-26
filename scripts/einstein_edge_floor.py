"""E109. Sufficient constants for a uniform lower bound beyond a cutoff."""
from flint import arb as R, ctx


def check(test,label):
    if not test:
        raise ArithmeticError(label)


def certify(start=37,variation='6e39'):
    check(R(variation)>=0,'negative total variation')
    if start < 23:
        raise ValueError("packet family starts at spin 23")
    p=2*R.pi()
    alpha,beta=p*(R(21)/2).sqrt(),p*(R(13)/2).sqrt()
    check(alpha>20 and alpha<R('20.4') and alpha-beta>4,'rates')
    # Sum exp(-.6 sqrt(j)) over j>=1 by comparison with the integral.
    check(p*(R(1).exp()).sqrt()<11,'Taylor rate')
    check(4*2*(2/R('.6')**2)*(-R(700)).exp()*11**2<R('1e-290'),'image price')
    check(2*1200*(R(2).sqrt()+1/R(2).sqrt())+8*p*3+36<6000,'R kernel')
    check(1+R(1)/8/23<R('1.01')**2,'Jacobian')
    # Leading vacuum lower bound from the two factors of L.
    def factor(w):
        return (1-(-(alpha-beta)*w).exp())*(1-(-(alpha+beta)*w).exp())/2
    check(factor(R(1))>R('.4') and factor((R(1)/8).sqrt())>R('.3'),'bulk')
    check(8*R.pi()**2*R('.8')/8/16>R('.45'),'outer packet')
    check((alpha/8/R(23).sqrt()).exp()<2,'shift')
    check(R('.75')/20/2>R('.015'),'inner packet')
    # Factors after division by exp(alpha sqrt(t)), using D<=alpha sqrt(2t).
    x=R(start).sqrt()
    n=701+21*x
    scale=n**2*n.sqrt()
    vacuum=(4*((R(2).sqrt()/2-1)*alpha*x).exp()+4*(-alpha*x).exp()
            +8000*x*(-alpha*x).exp()+8*alpha**2*x*x*((R(2).sqrt()/3-1)*alpha*x).exp())
    leakage=R('1e-290')*x*x*((11-alpha)*x).exp()
    correction=6000*x*R(variation)*(-alpha*x).exp()
    check((vacuum+leakage+correction)*scale<R('.01'),'exterior errors')
    return tuple(v*scale for v in (vacuum,leakage,correction))


if __name__=='__main__':
    ctx.dps=70
    for start,variation in [(23,0),(37,'6e39')]:
        print('scaled costs',start,variation,*(v.str(12) for v in certify(start,variation)))
