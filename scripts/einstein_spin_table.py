"""E111. Exact-moment response columns before choosing an exterior seed."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from flint import arb as R, arb_mat as M, ctx
from einstein_band_response import run
from einstein_laplace import probes
from einstein_repair import basis
from einstein_seed_norm import TABLE, DIGEST

N=225


def columns(U,Le,l,c,G,norms,diags,edge,mwk,points=False):
    n=N
    scales=[x/y for j in range(3) for x,y in zip(basis(j,R(9),n),norms[j])]
    bounds=[R(0)]*3
    for row in U.tolist():
        for k,val in enumerate(row):
            bounds[k//n]+=abs(val*scales[k])
    print('column bounds',*(x.str(6) for x in bounds),flush=True)
    assert all(b<R('1e72') for b in bounds)
    result={}
    def store(key,raw,vals,tip):
        def show(x):
            return x.str(95)
        result[str(key)]=dict(raw=show(raw),tip=show(tip),
            spins=[[show(vals[0,k]*scales[k]) for k in range(j*n,(j+1)*n)] for j in range(3)])
    if points:
        for t in ('3.01','3.05','3.1','3.25','3.5','4'):
            for j in range(3):
                vals=basis(j,R(t),n)
                Y=M(1,3*n,[norms[i][k]*diags[i][j][k]*vals[k]
                           for i in range(3) for k in range(n)])
                assert sum(abs(x) for x in Y.entries())<R('1e28')
                T=Y*G
                raw=sum(vals[k]*mwk(j,k) for k in range(n))-(T*l)[0,0]
                tip=sum(edge[j][k]*vals[k] for k in range(n))-(T*Le)[0,0]
                store(f'{t}/{j}',raw,Y-T*U,tip)
        return dict(norms=[v.str(15) for v in bounds],rows=result)
    store('threshold',-(c*l)[0,0],-c*U,4-(c*Le)[0,0])
    for j in range(3):
        row=M(1,3*n,[int(i==j) for i in range(3) for _ in range(n)])
        store('edge'+str(j),(row*l)[0,0],row*U,(row*Le)[0,0])
    for y,obs in probes(n,25):
        Y=M(1,3*n,[norms[j][k]*diags[j][0][k]*obs[k] for j in range(3) for k in range(n)])
        assert sum(abs(x) for x in Y.entries())<R('1e21')
        T=Y*G
        raw=sum(obs[k]*mwk(0,k) for k in range(n))-(T*l)[0,0]
        tip=sum(edge[0][k]*obs[k] for k in range(n))-(T*Le)[0,0]
        store(y,raw,Y-T*U,tip)
    return dict(norms=[v.str(15) for v in bounds],rows=result)


def generate(path,points=False):
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('Use the E28 table with assertions enabled')
    values=[]
    run(TABLE,N,probe_family=lambda n:(),inspect_operator=lambda *args:values.append(columns(*args,points=points)))
    with Path(path).open('x') as f:
        json.dump(values[0],f)


if __name__=='__main__':
    ctx.dps=285
    generate(sys.argv[1],sys.argv[2:]==['--points'])
