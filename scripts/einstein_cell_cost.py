"""E118. Bounds on the variation of arbitrary signed overlapping inputs."""
from hashlib import sha256
import json
from flint import arb as R, arb_poly as Poly, ctx
from einstein_cell_replay import CELLS, COUNT
from einstein_spin_cost import unpack, weighted_rows, local, limits

KEYS=[f'{i}/{j}' for i in range(20) for j in range(3)]+['threshold']
SEEDS=json.loads(CELLS.with_name('cell-candidates.json').read_text())


def tables():
    if not __debug__ or sha256(CELLS.read_bytes()).hexdigest()!=(
            '36a0364bff23b45d5fa0dd7202eb4fdc2eb149aed7d1a72e6eab350bf9ace38f'):
        raise RuntimeError('check cells and assertions')
    return unpack(CELLS)|unpack()


def direct(table,i,j):
    width=R(table[f'{i}/{j}']['width'])
    assert width>0
    return 1/(width*(2 if j else 1))


def cap(p,err,n):
    lo,hi=limits(p,err,n)
    return max(-lo,hi)


def bound(table,left,mode,thermal=None):
    assert mode in ("fixed","free") and left in (3,4,6)
    if thermal is not None:
        y=[R(x) for x in thermal.weights[f"{left}/{mode}"]]
        assert len(y)==61
    else:
        y=list(map(R,SEEDS['dual'][f'{left}/{mode}']))
        assert len(y)==61 and all(v>=0 for v in y[:60])
    raw,tip,cols,err=weighted_rows(table,list(zip(KEYS,y)))
    band=[R(0),tip.upper()]
    if thermal is not None:
        rates=thermal.cell_rates(table,y)
        if mode=="free":
            rates.append((tip/thermal.h3).upper())
    exterior=[]
    inner=[]
    for j,col in enumerate(cols):
        p=local(col,j,R(11)/4,3)
        if not j:
            anchor=p(R(-1))+R(0,err)
        if mode=='free':
            if thermal is None:
                band.append(limits(p,err,1024)[1])
            else:
                rates.append(thermal.rate(p,err))
        outer=local(col,j,max(4,left),9)
        for k in range(16):
            piece=outer(Poly([R(2*k-15)/16,R(1)/16]))
            exterior.append(cap(piece,err,256))
        if left==3:
            for i in range(20):
                # Each closed branch encloses both endpoints, even the
                # excluded left one. This also covers limits at u=3,4.
                p=local(col,j,3+R(i)/20,3+R(i+1)/20)
                inner.append(cap(p+y[3*i+j]*direct(table,i,j),err,256))
    if thermal is None:
        upper=(raw+(COUNT*anchor if mode=='fixed' else R('1.028e21')*max(band))).upper()
    else:
        rate=max(rates)
        assert rate>=0
        upper=(raw+rate*R('2.381e20')+(COUNT*(anchor-rate) if mode=='fixed' else 0)).upper()
        print("thermal rate",rate.str(10))
    maximum=max(exterior+inner)
    assert upper<0 and maximum>0
    cost=(-upper/maximum).lower()
    print(left,mode,'abs caps',*(v.str(8) for v in [max(exterior),max(inner,default=R(0))]),
          'cost',cost.str(10),flush=True)
    return cost


if __name__=='__main__':
    ctx.dps=220
    data=tables()
    for a in (3,4,6):
        for mode in ('fixed','free'):
            target={3:('2.304e25','1.370e25'),4:('7.34e28','7.03e27'),6:('6.05e31','7.48e30')}
            assert bound(data,a,mode)>R(target[a][int(mode=='free')])
