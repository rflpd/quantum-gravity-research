"""Interval bound on the protected scalar response and the exterior cost."""
import json
from pathlib import Path
import sys

from flint import arb as R, arb_poly as P, ctx
from einstein_wide import tail

TABLE = Path(__file__).resolve().parents[1]/'data/derived/einstein/laplace-12-20.json'


def integrated_tail():
    p = 24*R.pi()
    H = 16*R.pi()**2*9
    n = 225
    first = 1000*(3*p).exp()*(H/p)**n*R(n-1).fac()/R(2*n).fac()
    assert first/(1-H/p/900) < R("1e-175")
    # Direct anchor and unwanted extension beyond the cell.
    assert R("1e111")*(-3*p).exp() < R("1e13")
    # For t >= 3072 the density excluding the direct anchor is below
    # 1e200 * t * exp(t). Integrate this coarse majorant against exp(-p(t-3)).
    assert 4*R.pi()*R(21/4).sqrt()<R(3072).sqrt()
    assert R("1e200")*(3*p-(p-1)*3072).exp()/(p-1) < 1


def contrast(filename=TABLE):
    integrated_tail()
    data = json.loads(Path(filename).read_text())
    v = (-6*R.pi()).exp()
    eta = v*(R(14)/13).sqrt()-v*v*(R(14)/12).sqrt()
    assert 0 < eta < R("1e-8")
    coeff = [R(1),R(-1),eta]
    base,edge = R(0),R(0)
    polys = [P([0]) for _ in range(3)]
    for y,w in zip((12,13,14),coeff):
        row = data[str(y)]
        base += w*R(row['base'])
        edge += w*R(row['edge'])
        assert len(row['polys'])==3
        for i,cs in enumerate(row['polys']):
            polys[i] += P([R(x) for x in cs])*w
    slopes = [max(p(R((2*k+1)/256-1,1/256)).upper() for k in range(256))
              for p in polys]+[edge.upper()]
    assert base < -R('1.33e21')
    assert all(s<R('0.86') for s in slopes)
    cap = 1027686414889880877018
    result = base + cap*max(R(0),*slopes) + R("4e13")
    assert result < -R("4e20")
    return eta,base,slopes,result


def exterior_bound(cutoff, joint):
    # For the joint case the weight norm is verified by einstein_angles.py.
    q = 15 if joint else 14
    norm = R("2e67") if joint else R(2)
    return R("4e20")/(10*norm*(6*R.pi()*13).exp()*tail(R(1)/q,cutoff=cutoff))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.dps=90
    eta,base,slopes,result=contrast(Path(sys.argv[1]) if len(sys.argv)>1 else TABLE)
    print("eta",eta.str(10),"intercept",base.str(12))
    print("upper slopes",*(x.str(10) for x in slopes))
    print("upper bound",result.str(12))
    for b in (3072,6148):
        print(b, "scalar",exterior_bound(b,False).str(10),"joint",exterior_bound(b,True).str(10))
