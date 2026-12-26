"""E79 and E81. An all-support upper bound for spin magnitude two."""
from flint import arb as R, arb_poly as P, ctx
from einstein_mixed import (ROOT, GAP, T, blocks, cover, decimal, fixed, high, json,
                            low, vacuum, verify)
from einstein_low_spin import selfdual


def base():
    witness=json.loads((ROOT/'two-cap.json').read_text())
    radial=low(45)
    modes={(m,f.degree()):(m,f) for m,f in radial}
    rows=[modes[tuple(pair)] for pair in witness['rows']]
    coef=[decimal(c) for c in witness['c']]
    B=blocks(rows,coef)
    # Tail coefficient by coefficient on z=1-2j²/t².
    u,v=P([1]),T
    angular=[]
    for i,f in enumerate(B):
        angular.append(((T**(2*i)*f)(T+15),u))
        u,v=v,2*T*v-u
    tail=sum(cover(sum(f[k]*h for f,h in angular),R(-1),R(1)) for k in range(46))
    compact=sum(cover(fixed(B,j),max(GAP,R(j)),R(15)) for j in range(15))
    V=sum(x*y for x,y in zip(vacuum(rows),coef,strict=True))
    print('compact, tail',compact,tail,flush=True)
    return B,V


def upper(V,f):
    p=2*R.pi()
    cover(p*f-f.derivative(),GAP,R(3))
    if not (V<0 and f(3)>0):
        raise ArithmeticError('sign')
    result=-V*(p*R(33)/4).exp()/f(3)
    count=result.floor().unique_fmpz()
    if count is None:
        raise ArithmeticError('integer ceiling')
    print('V, normalized minimum, count',V.str(14),(f(3)*(-p/4).exp()).str(14),
          result.str(30),int(count),flush=True)
    return int(count)


def combined(B,V,high_rows):
    rows=low(11)+high_rows
    vals=[decimal(s) for s in json.loads((ROOT/'mixed.json').read_text())]
    v,loss,_,_,_=verify(rows,vals)
    H=blocks(rows,vals)
    scale=R(73)/100
    def mix(j):
        return fixed(B,j)+scale*fixed(H,j)
    pieces=cover(mix(1),GAP,R(3))
    print('mixed pieces',pieces,flush=True)
    return upper(V+scale*v,mix(2))


if __name__=='__main__':
    ctx.dps=700
    B,V=base()
    upper(V,fixed(B,2))
    print('thermal',(selfdual()*(6*R.pi()).exp()).str(25))
    combined(B,V,high())
