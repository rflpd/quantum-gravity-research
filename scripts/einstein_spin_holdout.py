"""E113. Band variation and out-of-fit tests of the frozen control."""
from flint import arb as R, arb_mat as M, arb_poly as Poly, ctx
from einstein_band_response import run, probes
from einstein_seed_norm import COUNT, TABLE, DIGEST, weighted_gram, upper_variation
from einstein_spin_control import cell, PACKETS, solve, unpack
from einstein_repair import basis
from hashlib import sha256


def vector(j,index,width,n,norms,lower=6,window=cell):
    a,b=window(index,width)
    lo=R(lower).sqrt() if j==0 else R(lower)
    hi=R(3) if j==0 else R(9)
    def u(z):
        return (lo+hi+(hi-lo)*z)/2
    l,h=u(a),u(b)
    if j==0:
        return [(h**m-l**m)/((h-l)*m)/d for i,d in enumerate(norms[j])
                for m in [max(1,2*i)+1]]
    # Antiderivatives of T_k(x), averaged over x=u/j.
    l,h=l/j,h/j
    T=[y-x for x,y in zip(basis(1,l,n+1),basis(1,h,n+1))]
    integ=[h-l,(h*h-l*l)/2]+[(T[i+1]/(i+1)-T[i-1]/(i-1))/2 for i in range(2,n)]
    return [x/(h-l)/d for x,d in zip(integ,norms[j])]


def holdout(U,Le,l,c,G,norms,diags,edge,mwk):
    n=225
    width=R(1)/10000
    weights=solve(width,unpack())[:7]
    assert all(v>0 for v in weights) and sum(weights)<12
    V=M(3*n,8)
    for i,(x,y) in enumerate(zip(basis(0,R(11)/4,n),norms[0])):
        V[i,0]=x/y
    for a,(j,index,sign) in enumerate(PACKETS):
        for i,v in enumerate(vector(j,index,width,n,norms)):
            V[j*n+i,a+1]=sign*v
    A=U*V
    def obs(j,vals):
        Y=M(1,3*n,[norms[i][k]*diags[i][j][k]*vals[k] for i in range(3) for k in range(n)])
        assert sum(abs(x) for x in Y.entries())<R('1e28')
        T=Y*G
        raw=sum(vals[k]*mwk(j,k) for k in range(n))-(T*l)[0,0]
        columns=(Y*V-T*A).entries()
        return raw+COUNT*columns[0]+10**26*sum(x*y for x,y in zip(columns[1:],weights))+R(0,10**8)
    print('mass',obs(0,list(probes(n))[1][1]).str(12))
    for t in ('3.01','3.05','3.1','3.25','3.5','4'):
        print('density',t,*(obs(j,basis(j,R(t),n)).str(10) for j in range(3)))
    W=weighted_gram(n,norms)
    cols=M(3*n,9,[v for i in range(3*n) for v in [l[i,0]]+[A[i,j] for j in range(8)]])
    gram=cols.transpose()*W*cols
    w=M(9,1,[1,COUNT]+[10**26*x for x in weights])
    sq=(w.transpose()*gram*w)[0,0]
    print('square and band TV',sq.str(9),upper_variation(sq).str(9))


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('use assertions and the E28 table')
    ctx.dps=285
    run(TABLE,225,probe_family=lambda n:(),inspect_operator=holdout)
