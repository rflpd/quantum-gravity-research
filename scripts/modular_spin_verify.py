"""Verify a proposed square atom basis using explicit Laguerre coefficients."""
from pathlib import Path
from math import comb, factorial
import json
import sys
import hashlib
from flint import arb, arb_poly, arb_mat, ctx

ROOT=Path(__file__).resolve().parents[1]/'data/derived/spin-pilot'


def tests(p):
    powers=[(-4*arb.pi())**k/factorial(k) for k in range(2*p)]
    return [(a,arb_poly([comb(k+a,k-r)*powers[r] for r in range(k+1)]))
            for a,stop in ((0,2*p),(4,p-2)) for k in range(1,stop,2)]


def evaluate(a,poly,d,j):
    t=d-arb(21)/4
    return poly(t)*(2*j*j-t*t if a else 1)


def check(data):
    p=data['P']
    ctx.dps=8*p+100
    den=data['den']
    if data['relax'] or den<=0:
        raise ValueError('requires integer spins')
    points=[]
    for d,j in data['support']:
        if j%den or d<8*den or abs(j)>=d or (data['restricted'] and d<9*den and j!=0):
            raise ValueError('invalid atom')
        points.append((arb(d)/den,j//den))
    basis=tests(p)
    if len(points)!=len(basis):
        raise ValueError('not square')
    q=(-2*arb.pi()).exp()
    # Four distinct chiral terms with spin 0, -1, 1, 0.
    v=arb_mat([[sum((-q)**(u+r)*evaluate(a,b,arb(u+r),u-r)
                    for u in (0,1) for r in (0,1))] for a,b in basis])
    mat=arb_mat([[evaluate(a,b,d,j) for d,j in points] for a,b in basis])
    weights=mat.solve(-v)
    residual=mat*weights+v
    ws=[weights[i,0] for i in range(len(points))]
    if not all(w>0 for w in ws) or not all(residual[i,0].contains(0) for i in range(len(ws))):
        raise ArithmeticError('unverified solve')
    w=sum((x for x,(d,j) in zip(ws,points) if j and d<9),arb(0))
    return dict(P=p,restricted=data['restricted'],digits=ctx.dps,atoms=len(points),
                minimum_weight=min(ws).str(12),band_weight=w.str(12),
                self_dual_weights=[x.str(20) for x in ws])


if __name__=='__main__':
    for name in sys.argv[1:]:
        src=(ROOT/(name+'.json')).read_bytes()
        result=check(json.loads(src))
        result['source_sha256']=hashlib.sha256(src).hexdigest()
        (ROOT/(name+'-verified.json')).write_text(json.dumps(result,indent=2)+'\n')
        print(name,result['minimum_weight'],result['band_weight'],flush=True)
