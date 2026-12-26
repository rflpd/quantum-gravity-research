"""E119. Bound the full compact input via the E108 weighted Gram."""
from flint import arb as R, arb_mat as M, ctx
from einstein_cell_control import solve, packets, coordinate, SCALE
from einstein_spin_holdout import vector
from einstein_seed_norm import COUNT,TABLE,DIGEST,weighted_gram,upper_variation,sha256
from einstein_repair import basis
from einstein_band_response import run


def inspect(U,Le,l,c,G,norms,diags,edge,mwk):
    n=225
    windows=packets()
    weights=solve()
    v=M(3*n,len(windows)+1)
    for i,(x,y) in enumerate(zip(basis(0,R(11)/4,n),norms[0])):
        v[i,0]=x/y
    for k,(j,sign,_,a,b) in enumerate(windows):
        lo,hi=coordinate(R(3),j),coordinate(R(9),j)
        ends=[(2*x-hi-lo)/(hi-lo) for x in (a,b)]
        block=vector(j,ends,None,n,norms,lower=3,window=lambda z,_: z)
        for d,val in enumerate(block):
            v[n*j+d,1+k]=sign*val
    a=U*v
    m=len(windows)+2
    cols=M(3*n,m,[x for i in range(3*n) for x in [l[i,0]]+[a[i,k] for k in range(m-1)]])
    w=M(m,1,[1,COUNT]+[x*SCALE for x in weights])
    sq=(w.transpose()*(cols.transpose()*weighted_gram(n,norms)*cols)*w)[0,0]
    print('square',sq.str(12),'band TV upper',upper_variation(sq).str(12))
    assert upper_variation(sq)+COUNT+sum(weights)*SCALE+1<R('6e39')


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('check inputs')
    ctx.dps=285
    run(TABLE,225,probe_family=lambda n:(),inspect_operator=inspect)
