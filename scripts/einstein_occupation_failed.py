"""E127. Counterexamples to the two sampled separators on all spins."""
import json
from flint import arb as R,ctx
from einstein_occupation_common import common,ROOT
from einstein_occupation_controls import angular,MODES,polynomials
from einstein_mixed import blocks,fixed,T
from einstein_tail import mass,vacuum
from einstein_rank import thermal,selfdual
from einstein_common import roots
from modular_integer_verify import decimal


def responses(rows,weights):
    # fixed() uses 1-2(J/t)^2, reversing signs on alternate low modes.
    low=[(m,g*((-1)**(m//2))) for m,gs in polynomials(MODES).items() for g in gs]
    high=[(m,f) for m,f,q,v in rows]
    w=list(map(decimal,weights))
    assert len(w)==170
    z=blocks(low+high,w[:134]+w[146:])
    p=2*R.pi()
    def v(t,j):
        d=t+R(21)/4
        return fixed(z,j)(t)*(-p*d).exp()+sum(
            u*x for u,x in zip(w[134:146],angular(d,j,1,False),strict=True))
    V=v(-R(21)/4,0)-2*v(-R(17)/4,1)+v(-R(13)/4,0)
    return V,v,z,w[134:146]


def tail(B,angular_weights,cut=120):
    """E128. Absolute contribution of all t>=cut via one thermal bound."""
    assert cut>=21 and len(angular_weights)==12
    p=2*R.pi()
    a=R(21)/4
    b=(a/cut).sqrt()
    powers=[(f*T**(i*2))(T+cut) for i,f in enumerate(B)]
    total=R(0)
    for k in range(max(f.degree() for f in powers)+1):
        c=sum(abs(f[k]) for f in powers)
        total+=c*((k/(p*(1-b)*R(1).exp()))**k if k else R(1))
    price=mass(b)*total*(-p*(a+(1-b)*cut)).exp()
    # All twelve heights and their images belong to [1/2,2].
    angles=4*mass(b)*sum(abs(c) for c in angular_weights)*(-p*(a+(R(1)/2-b)*cut)).exp()
    return price+angles


def population(t,j):
    """E129. Upper estimate for the number at one signed spin and energy."""
    a=R(21)/4
    assert t>=a+abs(j)
    d,r=(a/(t+abs(j))).sqrt(),(a/(t-abs(j))).sqrt()
    # d <= r by construction. Swap chiral coordinates for opposite sign.
    price=(vacuum(1/d,1/r)+thermal(1/r,selfdual()))/(d*r).sqrt()
    return price*(R.pi()*(d*(t+abs(j))+r*(t-abs(j)))).exp()


def verify():
    rows=common()
    data=json.loads((ROOT/'occupation-failed.json').read_text())
    t=roots(100)[3:][11]
    assert 18<t<19
    for key in ('grid','roots'):
        V,v,z,angular_weights=responses(rows,data[key])
        assert V>0
        r,s=v(t,18),v(R(41)/4,8)
        print(key,'vacuum',V.str(10),'spin 18',r.str(12),'spin 8',s.str(12))
        cap=tail(z,angular_weights)
        print("tail",cap.str(10))
        assert cap<R("2.18e-35") and V>R("5e-5")
        if key=='grid':
            assert r<0
        else:
            assert r>0 and s<0
            u=R(3181)/40
            loss=-v(u,14)
            price=loss*population(u,14)
            print('single-state loss',loss.str(10),'chiral cap',price.str(12),
                  'diagonal cap',(loss*population(u,0)).str(12))
            assert price>R('0.00284')>V


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=480
    verify()
