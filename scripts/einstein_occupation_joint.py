"""E130. Verify positive real controls at all 170 retained equations."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_first_check import ROOT, polynomials, values
from einstein_occupation_controls import angular, challenge
from einstein_occupation_spin import MODES
from einstein_occupation_common import common
from einstein_spinning import angle


def domain(points, target):
    assert len(points) == 170
    assert all(type(t) is int and type(j) is int and j >= 0 and
               t >= max(275, 100*j) for t,j in points)
    spins = {j for t,j in points if 376 < t < 474}
    assert spins and spins <= set(map(int, target))


def verify():
    rows, basis = common(), polynomials(MODES)
    p = 2*R.pi()

    def column(d,j):
        t = d-R(21)/4
        w = (p*d).exp()
        low = values(d,j,1,basis)[:-3] + angular(d,j,1,False)
        return [x*w for x in low] + [f(t)*angle(m,t,j) for m,f,_,_ in rows]

    vac = [(R(i+k),i-k,(-1)**(i+k)) for i in (0,1) for k in (0,1)]
    q = (-p).exp()
    v = M(170,1,[x-2*q*y+q*q*z for x,y,z in zip(
        column(R(0),0),column(R(1),1),column(R(2),0),strict=True)])
    data = json.loads((ROOT/'occupation-joint.json').read_text())
    assert set(data) == {'1','01','01234'}
    for target, points in data.items():
        domain(points,target)
        nodes = [(R(t+525)/100,j) for t,j in points]
        A = M([column(d,j) for d,j in nodes]).transpose()
        weights = A.solve(-v,algorithm='precond').entries()
        assert all(x > 0 for x in weights)
        pts = [(d,j,x*(p*d).exp()) for (d,j),x in zip(nodes,weights,strict=True)]
        total = sum(n for (_,_,n),(t,_) in zip(pts,points,strict=True) if 376<t<474)
        print(target,'window',total.str(12),flush=True)
        assert challenge(vac,pts,R(32001)/1000,True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps = 640
    verify()
