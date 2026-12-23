"""Direct scalar S image at b=3/4, including the candidate's own primaries."""
import json
from flint import arb as R,acb as C,ctx
from modular_integer_verify import parse
from einstein_correlated import ROOT,limits,LONG

CASE = ROOT/'shared-integer-15.json'


def probe(packet):
    ctx.dps = 70
    pts,r = parse(packet,167)
    if tuple(packet['ks'])!=LONG:
        raise ValueError('wrong case')
    a,p,b = R(21)/4,2*R.pi(),R(3)/4
    direct,image = R(0),R(0)
    for d,j,n in pts:
        t = d+R(0,r.upper())-a
        if j==0:
            direct += n*(-p*b*t).exp()
        def term(x,analytic):
            s = x*x+b*b
            if not s.real>0:
                return C(R('nan'))
            return n*(-p*b*t/s).exp()*(p*j*x/s).cos()/s.sqrt(analytic=analytic)
        image += 2*C.integral(term,0,R(1)/2,abs_tol=R('1e-8'),rel_tol=R('1e-25')).real
    m,e,_ = limits(30)
    residual = direct-m[0]-image
    if not residual.is_finite() or residual.contains(0):
        raise ArithmeticError('no separation')
    return dict(direct=direct,center=m[0],image=image,residual=residual,
                fraction=abs(residual)/e,relative=abs(residual)/direct)


if __name__=='__main__':
    print({k:v.str(14) for k,v in probe(json.loads(CASE.read_text())).items()})
