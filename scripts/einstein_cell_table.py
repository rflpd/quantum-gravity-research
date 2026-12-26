"""E117. Responses of averaged density on cells, excluding direct atoms."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from flint import arb as R, arb_mat as M, ctx

from einstein_band_response import run
from einstein_seed_norm import TABLE, DIGEST

N=225


def cell_moments(j,a,b,n=N):
    if not 0<=j<=2 or not j<a<b:
        raise ValueError('cell outside domain')
    if j==0:
        width=(b/a).log()
        values=[2*(b.sqrt()-a.sqrt())]+[(b**i-a**i)/i for i in range(1,n)]
    else:
        v,w=(a/j).acosh(),(b/j).acosh()
        width=w-v
        values=[width]+[((i*w).sinh()-(i*v).sinh())/i for i in range(1,n)]
    return width,[x/width for x in values]


def cells():
    for i in range(20):
        for j in range(3):
            yield f'{i}/{j}',j,3+R(i)/20,3+R(i+1)/20
    yield 'holdout',1,R(314)/100,R(316)/100


def generate(U,Le,l,c,G,norms,diags,edge,mwk):
    n=N
    from einstein_repair import basis
    scales=[x/y for j in range(3) for x,y in zip(basis(j,R(9),n),norms[j])]
    bounds=[R(0)]*3
    for row in U.tolist():
        for k,val in enumerate(row):
            bounds[k//n]+=abs(val*scales[k])
    assert all(b<R('5e52') for b in bounds)
    out={}
    for key,j,a,b in cells():
        width,vals=cell_moments(j,a,b)
        Y=M(1,3*n,[norms[i][k]*diags[i][j][k]*vals[k] for i in range(3) for k in range(n)])
        assert sum(abs(x) for x in Y.entries())<R('1e28')
        T=Y*G
        raw=sum(vals[k]*mwk(j,k) for k in range(n))-(T*l)[0,0]
        tip=sum(edge[j][k]*vals[k] for k in range(n))-(T*Le)[0,0]
        co=(Y-T*U).entries()
        out[key]=dict(raw=raw.str(90),tip=tip.str(90),width=width.str(90),
            spins=[[(co[k]*scales[k]).str(90) for k in range(i*n,(i+1)*n)] for i in range(3)])
    return dict(norms=[v.str(15) for v in bounds],rows=out)


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('Use the E28 table with assertions')
    ctx.dps=285
    data=[]
    run(TABLE,N,probe_family=lambda n:(),inspect_operator=lambda *args:data.append(generate(*args)))
    with Path(sys.argv[1]).open('x') as f:
        json.dump(data[0],f)
