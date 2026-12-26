"""E117 response of the E116 control on intervals excluded from fitting."""
from hashlib import sha256
from flint import arb as R, ctx
from einstein_spin_cost import unpack, TABLE, weighted_rows, local
from einstein_relocate import COUNT, PACKETS, SCALE, packet_row, certified

CELLS=TABLE.with_name('spin-cells.json')


def response(table,key,weights):
    raw,_,cols,err=weighted_rows(table,[(key,R(1))])
    base=raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err))
    # No direct terms, since all input intervals start above four.
    return base+SCALE*sum(w*v for w,v in zip(weights,packet_row(cols,err,R('1e-6'))))


def verify():
    if not __debug__ or sha256(CELLS.read_bytes()).hexdigest() != (
            '36a0364bff23b45d5fa0dd7202eb4fdc2eb149aed7d1a72e6eab350bf9ace38f'):
        raise RuntimeError('check cell table and enable assertions')
    table=unpack(CELLS)
    weights=certified()[:len(PACKETS)]
    holdout=response(table,'holdout',weights)
    print('holdout',holdout.str(10))
    assert holdout>R('7e22')
    failures=[set() for _ in range(3)]
    for i in range(20):
        values=[response(table,f'{i}/{j}',weights) for j in range(3)]
        print(i,*(v.str(6) for v in values))
        for j,v in enumerate(values):
            assert v>0 or v<0
            if v<0:
                failures[j].add(i)
    assert failures==[{2,5,6,7,8,9},{1,5,6,7,8,9},{2,3,4,10,11,12,13,14,15}]
    print('negative cells',sum(map(len,failures)))


if __name__=='__main__':
    ctx.dps=230
    verify()
