"""Enclose projected probe responses on external scalar seeds on [6,9]."""
from math import comb
from pathlib import Path
import json

from flint import arb as R, arb_mat as M, arb_poly as P, ctx
from einstein_band_response import anchor_gram
from einstein_repair import basis
from einstein_wide import tail
from einstein_laplace_check import TABLE, contrast as first_bound
from einstein_band import functional, positive_interval

DATA = TABLE.with_name("anchor-12-24.json")


def contrast(start, order):
    # Remove the common S image at the next height. The added term is positive.
    v = (-6*R.pi()).exp()
    end = start+order+1
    weights = {y: R((-1)**i*comb(order,i)) for i,y in enumerate(range(start,end))}
    weights[end] = -sum(c*v**(end-y)*(R(end)/y).sqrt() for y,c in weights.items())
    assert weights[end] > 0 and order % 2
    return {str(k):v for k,v in weights.items()}


def difference(start, order):
    if order % 2:
        return contrast(start,order)
    # X^start (1-X)^(order-1) [(1-X)+cX], with c chosen for S.
    v = (-6*R.pi()).exp()
    end = start+order
    weights = {y:R((-1)**i*comb(order,i)) for i,y in enumerate(range(start,end+1))}
    def common(d):
        return sum(c*v**(end-y)*(R(end)/y).sqrt() for y,c in d.items())
    lower = {y:R((-1)**i*comb(order-1,i)) for i,y in enumerate(range(start+1,end+1))}
    c = -common(weights)/common(lower)
    assert c>0
    return {str(k):x+c*lower.get(k,0) for k,x in weights.items()}


def compute(filename=DATA, last=24):
    data = json.loads(Path(filename).read_text())
    n = 225
    names = ['threshold','edge0','edge1','edge2']+[str(i) for i in range(12,last+1)]
    V = M([[R(x) for x in data[key][1]] for key in names])
    assert V.ncols()==n+1
    J = anchor_gram(n)
    G = V*J*V.transpose()
    g = M(n+1,1,[1]+[x/y for x,y in zip(basis(0,R(11)/4,n),basis(0,R(9),n))])
    h = R(166)*10**18
    raw = M(len(names),1,[R(data[k][0]) for k in names])
    point = V*g
    assert point[0,0].overlaps(R(data['zg']))
    assert G[0,0].overlaps(R(data['norm']))
    errors = [R('1e-50') if i==0 else R('1e-27') for i in range(len(names))]
    B = raw+point*h
    for i,e in enumerate(errors):
        B[i,0] += R(0,e*(1+h))
    norms = [G[i,i].sqrt() for i in range(len(names))]
    for i,e in enumerate(errors):
        for j,f in enumerate(errors):
            G[i,j] += R(0,e*norms[j]+f*norms[i]+e*f)
    N = G[0,0]
    assert R("1e-32") < N < R("3e-32")
    base = []
    projected = M(len(names),len(names))
    for i in range(len(names)):
        base.append(B[i,0]+(6-B[0,0])*G[i,0]/N)
        for j in range(len(names)):
            projected[i,j] = G[i,j]-G[i,0]*G[0,j]/N
    def row(weights):
        assert set(weights)<=set(names)
        return M(1,len(names),[weights.get(k,0) for k in names])
    baseline = M(len(names),1,base)
    w = row(contrast(12,1))
    old = (w*baseline)[0,0]
    response = projected*w.transpose()
    q = (w*response)[0,0]
    print('E34 before',old.str(12),'norm squared',q.str(12))
    assert q>0 and old<0
    minimum = -old/q.sqrt()
    alpha = -R(11)*old/(10*q)
    changed = baseline+response*alpha
    print('baseline norm', (abs(6-B[0,0])/N.sqrt()).str(12))
    print('minimum L2',minimum.str(12),'alpha',alpha.str(12))
    threshold = row({'threshold':1})
    factor = (w*G*threshold.transpose())[0,0]/N
    # Degree 448 in sqrt(u/9), with uniform model error bounded separately.
    error = R('3e-27')+abs(factor)*errors[0]
    sup = 449*(q.sqrt()+error)/(2*(1-(R(2)/3).sqrt())).sqrt()+error
    assert sup < R('0.009')
    print('sup',sup.str(10),'TV needed',(-old/sup).str(10),
          'min TV any band',(R('4e20')/sup).str(10))
    assert changed[2,0] < -R('3e24') and (w*changed)[0,0]>0
    if last==24:
        for start in (21,22):
            a = row(contrast(start,1))
            assert (a*baseline)[0,0]>0 and (a*changed)[0,0]>0
            a = row({str(start):1,str(start+1):-2,str(start+2):1})
            assert (a*baseline)[0,0]<0 and (a*changed)[0,0]>0
    A = M([row(contrast(12,k)).entries() for k in (1,3,5)])
    D = A*projected*A.transpose()
    print('changed',[(x.str(9)) for x in (A*changed).entries()])
    assert D[2,0] < -R("1e-13")
    assert (A*changed)[2,0] < -R("1e19")
    dual = M(1,3,[1,20,0])
    norm = (dual*D*dual.transpose())[0,0].sqrt()
    assert norm < R("2.6e-5")
    return minimum,D,norm


def weighted_band():
    # Reuse E15 h, an all-support upper count functional.
    with ctx.workdps(1120):
        h,v = functional(100)
        g,p = R(11)/4,2*R.pi()
        assert v<0 and h(g)>0 and positive_interval(p*h-h.derivative(),g,R(3))
        assert -v*(8*p).exp()/h(g) < R("2.381e20")
        return [(h(g+R(i)/32)*(-p*i/32).exp()/h(g)).lower() for i in range(1,9)]


def uniform_bound(order, floors, table=TABLE):
    data = json.loads(Path(table).read_text())
    c = contrast(12,order)
    base = sum(w*R(data[y]['base']) for y,w in c.items())
    edge = sum(w*R(data[y]['edge']) for y,w in c.items())
    ratio = max(R(0), (edge/floors[-1]).upper())
    for j in range(3):
        poly = sum(w*P([R(t) for t in data[y]['polys'][j]]) for y,w in c.items())
        for i in range(256):
            # Equal segments in sqrt(u) end no higher than those in u.
            z = R((2*i+1)/256-1,1/256)
            ratio = max(ratio,(poly(z)/floors[i//32]).upper())
    bound = base+ratio*R('2.381e20')+R("1e15")
    print('order',order,'ratio',ratio.str(9),'upper',bound.str(10))
    return bound


def verify():
    minimum,D,norm = compute()
    floors = weighted_band()
    assert first_bound()[3] < -R("4e20")
    assert uniform_bound(3,floors) < -R("1.5e20")
    assert uniform_bound(5,floors) < -R("6e18")
    # E36 angular normalization, assuming the separate full-size solves.
    exterior = 10*R("1e140")*(6*R.pi()*17).exp()*tail(R(1)/19)
    assert exterior < R("1e-50")
    assert (R("3.4e21")-21*exterior)/norm > R("1.3e26")
    return minimum,D,norm


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.dps = 240
    verify()
