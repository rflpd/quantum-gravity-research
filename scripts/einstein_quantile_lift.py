"""E136. Independent bounds on the threshold functional and band seed TV."""
from hashlib import sha256
from flint import arb as R, ctx
from einstein_seed_norm import TABLE,DIGEST,weighted_gram,inspect
from einstein_band_response import run


def operator(U,Le,l,c,G,norms,*_):
    n=len(norms[0])
    W=weighted_gram(n,norms)
    center=U.mid()
    err=sum(x.rad() for x in U.entries())
    G1=center*G
    a=c*center
    threshold=(a*G*a.transpose())[0,0]
    W1=W*center
    square=sum(x*y for x,y in zip(W1.entries(),G1.entries(),strict=True))
    print('U entry radii',err.str(9),'threshold square',threshold.str(9),
          'HS square',square.str(9),flush=True)
    assert err<R('1e-70') and threshold<50 and square<R('2e53')
    # Include the direct term, midpoint error and the infinite operator tails.
    assert 9*(17+(R(8)*50).sqrt()+R('1e-50'))<334
    assert 9*(8+8*R('2e53').sqrt()+R('1e-50'))<R('4e28')


def anchor(Z,norm,t0,zg,l,L,g,norms):
    from einstein_seed_norm import COUNT
    price=6-t0-R(0,'1e-50')-COUNT*(zg+R(0,'1e-50'))+R(0,'1e-200')
    assert abs(price)>R('6e9')
    # Rebuild the E108 bound on the isolated anchor term.
    from einstein_band_response import anchor_gram
    from flint import arb_mat as M
    n=g.nrows()
    col=anchor_gram(n)*Z.transpose()
    scale=price/((Z*col)[0,0]+R(0,'3e-66'))
    A=L*M(n,1,col.entries()[1:])
    a=(A.transpose()*weighted_gram(n,norms)*A)[0,0]
    assert (a*scale**2).upper()<R('3e78')
    assert abs(scale)*R('3e-32').sqrt()<R('5e25')
    assert ((R('24e78').sqrt()+R('5e25')+1)/R('6e9'))<R('9e29')
    assert 334*R('9e29')+R('4e28')<R('3.1e32')
    inspect(Z,norm,t0,zg,l,L,g,norms)


if __name__=='__main__':
    if not __debug__ or sha256(TABLE.read_bytes()).hexdigest()!=DIGEST:
        raise RuntimeError('Use assertions and the E28 input table')
    ctx.dps=285
    run(TABLE,225,probe_family=lambda n:(),inspect=anchor,inspect_operator=operator)
