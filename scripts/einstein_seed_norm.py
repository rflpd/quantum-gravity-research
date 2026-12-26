"""E108. Weighted second moments of the combined truncated clearing seed."""
from hashlib import sha256
from pathlib import Path

from flint import arb as R, arb_mat as M, ctx
from einstein_band_response import anchor_gram, gram, run

TABLE=Path(__file__).resolve().parents[1]/'data/derived/einstein/niebur-94.json'
DIGEST='87a3cab4795572525b8ce6bb8f8af69e545862745d853a70e05a2f7dfbd141f7'
COUNT=166000000000000000000


def weighted_gram(n,norms):
    mat,_=gram(n,norms)
    # Scalar reference measure is dt/t. Divide the product by sqrt(t/3).
    for i in range(n):
        for j in range(n):
            mat[i,j]=R(2)/(max(1,2*i)+max(1,2*j)-1)
    return mat


def upper_variation(square):
    # The exact integral is nonnegative even if its enclosure crosses zero.
    if not square.is_finite() or square.upper()<0:
        raise ArithmeticError('invalid square')
    return (8*square.upper()).sqrt().upper()


def inspect(Z,norm,t0,zg,l,L,g,norms):
    n=g.nrows()
    W=weighted_gram(n,norms)
    col=anchor_gram(n)*Z.transpose()
    N=(Z*col)[0,0]
    assert N>R('2e-32') and N<R('3e-32')
    # Use Z itself as the profile, normalized by the exact response.
    e=R(0,'1e-50')
    price=6-t0-e-COUNT*(zg+e)+R(0,"1e-200")
    scale=price/(N+R(0,'3e-66'))
    A=L*M(n,1,col.entries()[1:])
    B=l+(L*g)*COUNT
    print('price, scale',price.str(14),scale.str(14))
    # Keep the uncertain common scalar outside the matrix products.
    a=(A.transpose()*W*A)[0,0]
    b=(A.transpose()*W*B)[0,0]
    c=(B.transpose()*W*B)[0,0]
    for name,square in [('band only',c),('anchor',a*scale**2),
                        ('combined',c+scale*(2*b+scale*a))]:
        print(name,square.str(12),'TV upper',upper_variation(square).str(12))
    assert square.upper()<R('3.3e78')
    assert abs(scale)*N.sqrt()<R('4e25')
    assert abs(price)<R('7e9')
    assert upper_variation(square)<R('5.2e39')
    print('anchor variation upper', (abs(scale)*N.sqrt()).str(12))
    # Independent evaluation order. Pull all column radii outside the
    # inner product by the weighted L1 bound of 8 per basis vector.
    C=B+A*scale
    c0=C.mid()
    sq=(c0.transpose()*W*c0)[0,0]
    tv=upper_variation(sq)+8*sum(v.rad() for v in C.entries())
    print('center square',sq.str(12),'center plus radii TV upper',tv.str(12))


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('Enable assertions and supply the E28 table')
    ctx.dps=285
    run(TABLE,225,probe_family=lambda n:(),inspect=inspect)
