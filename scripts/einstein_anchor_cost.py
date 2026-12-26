"""E110. A positive scalar test for any signed external measure on [6,9]."""
from hashlib import sha256
import json
from math import comb
from flint import arb as R, arb_poly as Poly, ctx
from einstein_anchor import DATA
from einstein_repair import basis
from einstein_seed_norm import COUNT

WEIGHTS={2:'247790613759.9',3:'63542856560.54',10:'92921603.65891',11:'586003.4934011'}
MULT=-4036831893395114


def expand(weights):
    if not all(0<=k<=12 and R(v)>0 for k,v in weights.items()):
        raise ValueError('positive coefficients required')
    return [sum((R(v)*(-1)**(i-k)*comb(12-k,i-k)
                 for k,v in weights.items() if k<=i),R(0)) for i in range(13)]


def certify(weights=WEIGHTS,mult=MULT,pieces=1024):
    if not __debug__ or pieces<1:
        raise ValueError('positive partition and active assertions required')
    assert sha256(DATA.read_bytes()).hexdigest()=='fe8ffa2530050bb2c44f7913963a6eb4784ee4b179410aca99ec7739cb59b31a'
    data=json.loads(DATA.read_text())
    g=[R(1)]+[x/y for x,y in zip(basis(0,R(11)/4,225),basis(0,R(9),225))]
    vals=[R(0)]*226
    raw=-6*R(mult)
    row=expand(weights)
    for key,a in zip(['threshold']+[str(i) for i in range(12,25)],[R(mult)]+row):
        b,v=data[key]
        assert len(v)==len(vals)
        vals=[x+a*R(y) for x,y in zip(vals,v)]
        raw+=a*R(b)
    intercept=raw+COUNT*sum(x*y for x,y in zip(vals,g))
    total=sum(abs(w) for w in row)
    assert total<R('1e15') and abs(mult)<10**16
    eps=total*R('1e-27')+abs(R(mult))*R('1e-50')
    intercept+=R(0,(1+COUNT)*eps+R('1e-100'))
    power=[R(0)]*449
    for degree,v in zip([0,1]+list(range(2,449,2)),vals):
        power[degree]=v
    lo=(R(2)/3).sqrt()
    local=Poly(power)(Poly([(lo+1)/2,(1-lo)/2]))
    derivative=local.derivative()
    upper=R(0)
    for i in range(pieces):
        x=R(2*i+1)/pieces-1
        r=R(1)/pieces
        bound=abs(local(x))+r*abs(derivative(R(x,r)))
        upper=max(upper,bound.upper())
    cost=upper+eps
    band_lo,band_hi=(R(11)/36).sqrt(),(R(1)/3).sqrt()
    band=Poly(power)(Poly([(band_lo+band_hi)/2,(band_hi-band_lo)/2]))
    cap=max(band(R(R(2*i+1)/256-1,R(1)/256)).upper() for i in range(256))+eps
    bare=raw+R(0,eps+R('1e-100'))
    assert cap < -70000 and bare < -R('6.52e25')
    assert cost<R('1.003') and intercept < -R('2.595e26')
    assert -intercept/cost>R('2.58e26')
    assert -(bare+cap*143515137983883399728)/cost>R('7.49e25')
    print('raw, band upper',bare.str(10),cap.str(10))
    print('intercept, sup, cost lower',intercept.str(10),cost.str(10),(-intercept/cost).str(10))
    return intercept,cost


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    ctx.dps=240
    certify()
