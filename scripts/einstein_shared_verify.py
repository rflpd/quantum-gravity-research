"""Certify a shared real measure. No optimizer status or weights are used."""
from pathlib import Path
import json
import sys
from flint import arb as R,arb_mat as M,ctx
from einstein_correlated import ROOT,SHORT,LONG,KERNEL,limits,targets
from modular_spin_verify import tests,evaluate
from modular_gap_verify import extra


def system(data,ks):
    if tuple(data['ks'])!=ks or ks not in (SHORT,LONG):
        raise ValueError('temperature mismatch')
    size = 122+3*len(ks)
    raw = data['points']
    if len(raw)!=size:
        raise ValueError('not square')
    ctx.dps = 1450
    pts = []
    for i,j in raw:
        if (type(i)!=int or type(j)!=int or j<0 or i<96 or i<63+12*j):
            raise ValueError('bad atom')
        pts.append((R(i)/12,j))
    basis = tests(80)
    p = 2*R.pi()
    q = (-p).exp()
    def features(d,j):
        return [evaluate(a,f,d,j) for a,f in basis]+extra(d,j)
    vac = [sum(row) for row in zip(*[
        [(-q)**(l+r)*x for x in features(R(l+r),l-r)]
        for l in (0,1) for r in (0,1)],strict=True)]
    cols = []
    for d,j in pts:
        n = (p*d).exp()/(2 if j else 1)
        cols.append(features(d,j)+[n*(-p*(d-R(21)/4)*k/40).exp() if j==s else R(0)
                                  for k in ks for s in range(3)])
    mat = M(cols).transpose()
    rhs = M([[-v for v in vac]+targets(ks)]).transpose()
    return mat,rhs,pts


def check(data,ks):
    mat,rhs,pts = system(data,ks)
    size = len(pts)
    w = mat.solve(rhs)
    if not all(x.is_finite() and x>0 for x in w.entries()):
        raise ArithmeticError('unverified positivity')
    if not all(x.is_finite() and x.contains(0) for x in (mat*w-rhs).entries()):
        raise ArithmeticError('residual')
    ratios = []
    low = (mat*w).entries()[122:]
    for idx,k in enumerate(ks):
        centers,e,f = limits(k)
        dif = [low[3*idx+s]-c for s,c in enumerate(centers)]
        ratios.extend(abs(x)/e for x in dif)
        ratios.append(abs(sum(c*x for c,x in zip(KERNEL,dif,strict=True)))/f)
    if not all(r<1 for r in ratios):
        raise ArithmeticError('outside Fourier bands')
    return dict(atoms=size,minimum_weight=min(w.entries()).str(10),
                maximum_fraction=max(x.upper() for x in ratios).str(10),bands=len(ratios))


if __name__=='__main__':
    for ks in (SHORT,LONG):
        path = ROOT/f'shared-{len(ks)}.json'
        if path.exists():
            print(path.name,check(json.loads(path.read_text()),ks),flush=True)
