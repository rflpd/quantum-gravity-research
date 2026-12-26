"""E116 compact variation, including all retained and exterior inputs."""
from flint import arb as R, arb_mat as M, ctx
from einstein_spin_holdout import vector
from einstein_relocate import certified,PACKETS,interval,SCALE
from einstein_seed_norm import COUNT,TABLE,DIGEST,weighted_gram,upper_variation,sha256
from einstein_repair import basis
from einstein_band_response import run


def inspect(U,Le,l,c,G,norms,diags,edge,mwk):
    n=225
    m=len(PACKETS)
    v=M(3*n,m+1)
    for i,(x,y) in enumerate(zip(basis(0,R(11)/4,n),norms[0])):
        v[i,0]=x/y
    for k,(j,i,sign) in enumerate(PACKETS):
        block=vector(j,i,R('1e-6'),n,norms,lower=4,window=interval)
        for d,val in enumerate(block):
            v[n*j+d,1+k]=sign*val
    a=U*v
    cols=M(3*n,m+2,[x for i in range(3*n) for x in [l[i,0]]+[a[i,k] for k in range(m+1)]])
    w=M(m+2,1,[1,COUNT]+[x*SCALE for x in certified()[:m]])
    sq=(w.transpose()*(cols.transpose()*weighted_gram(n,norms)*cols)*w)[0,0]
    assert upper_variation(sq)<R('1.493e38')
    print('square',sq.str(12),'band TV upper',upper_variation(sq).str(12))


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('check inputs')
    ctx.dps=285
    run(TABLE,225,probe_family=lambda n:(),inspect_operator=inspect)
