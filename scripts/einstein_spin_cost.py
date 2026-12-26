"""E111. Whole-interval tests on the unanchored spin responses."""
from pathlib import Path
import json
from hashlib import sha256
from flint import arb as R, arb_poly as Poly, ctx
from einstein_repair import basis
from einstein_anchor_cost import expand, WEIGHTS, MULT

TABLE=Path(__file__).resolve().parents[1]/'data/derived/einstein/spin-12-24.json'
SCALAR=({1:'85063668610',2:'71681876243',9:'61451684.191',10:'29767488.416'},-17476362764000000)
SPIN=({0:'34017289594',7:'672082034.37',8:'200094267.85',12:'13406.184024'},-5874740137700000)



def unpack(path=TABLE):
    data=json.loads(Path(path).read_text())
    assert len(data['norms'])==3 and all(R(x)<R('1e72') for x in data['norms'])
    return data['rows']


def combine(rows,weights,mult,edges=(0,0,0)):
    factors=[('threshold',R(mult))]+[('edge'+str(i),R(v)) for i,v in enumerate(edges)]
    factors.extend((str(12+i),v) for i,v in enumerate(expand(weights)))
    assert len(edges)==3 and all(R(v)>=0 for v in edges)
    return weighted_rows(rows,factors)


def weighted_rows(rows,factors):
    assert sum(abs(a) for _,a in factors)<R('1e23')
    # E28 and E34 absolute errors also cover E109 leakage, per column.
    err=R('1e-100')+sum(abs(a)*R('1e-50' if k=='threshold' else '1e-27') for k,a in factors)
    mult=sum((a for k,a in factors if k=='threshold'),R(0))
    raw=sum(a*R(rows[k]['raw']) for k,a in factors)-6*R(mult)
    tip=sum(a*R(rows[k]['tip']) for k,a in factors)
    coeff=[]
    for j in range(3):
        vals=[R(0)]*225
        for k,a in factors:
            if a.is_zero():
                continue
            row=rows[k]['spins'][j]
            assert len(row)==225
            vals=[x+a*R(y) for x,y in zip(vals,row)]
        coeff.append((R(mult)*[-1,2,4][j],vals))
    return raw+R(0,err),tip+R(0,err),coeff,err


def local(col,j,lo,hi):
    """Represent in z on [-1,1], affine in sqrt(u) or in u."""
    constant,values=col
    cs=[v/w for v,w in zip(values,basis(j,R(9),len(values)))]
    if j==0:
        power=[constant]+[R(0)]*(2*len(cs)-2)
        for i,c in enumerate(cs):
            power[max(1,2*i)]=c
        a,b=R(lo).sqrt(),R(hi).sqrt()
        return Poly(power)(Poly([(b+a)/2,(b-a)/2]))
    v=Poly([(R(hi)+lo)/(2*j),(R(hi)-lo)/(2*j)])
    # Clenshaw summation with polynomial argument.
    a,b=Poly([0]),Poly([0])
    for c in reversed(cs[1:]):
        a,b=2*v*a-b+c,a
    return v*a-b+cs[0]+constant


def limits(poly,err,pieces):
    if pieces<1:
        raise ValueError('positive partition required')
    derivative=poly.derivative()
    left,right=[],[]
    r=R(1)/pieces
    for i in range(pieces):
        z=R(2*i+1)/pieces-1
        value=poly(z)+R(0,err+r*abs(derivative(R(z,r))))
        left.append(value.lower())
        right.append(value.upper())
    return min(left),max(right)


def floors():
    from einstein_band import functional,positive_interval
    with ctx.workdps(1120):
        h,v=functional(100)
        g,p=R(11)/4,2*R.pi()
        assert v<0 and h(g)>0 and positive_interval(p*h-h.derivative(),g,R(3))
        assert -v*(8*p).exp()/h(g)<R('2.381e20')
        return [(h(g+R(i)/4096)*(-p*i/4096).exp()/h(g)).lower() for i in range(1,1025)]


def verify():
    rows=unpack()
    floor=floors()
    results=[]
    for (weights,mult),rate,cut,goal in [
            ((WEIGHTS,MULT),102600,'1.003','4.06e25'),
            (SCALAR,75100,'1.005','2.25e26'),
            (SPIN,28900,'1.002','7.88e25')]:
        raw,tip,cols,err=combine(rows,weights,mult)
        assert tip < rate*floor[-1]
        caps=[]
        for j,col in enumerate(cols):
            band=local(col,j,R(11)/4,3)
            slope=band.derivative()
            for i,h in enumerate(floor):
                z,r=R(2*i+1)/1024-1,R(1)/1024
                val=band(z)+R(0,err+r*abs(slope(R(z,r))))
                assert val < rate*h
                if weights is WEIGHTS:
                    assert [val < -70000,val > 70,val < -15][j]
            if weights is SPIN or j==0:
                lo,hi=limits(local(col,j,6,9),err,1024)
                caps.append(max(-lo,hi))
        assert max(caps) < R(cut)
        deficit=-raw-rate*R('2.381e20')
        assert deficit/R(cut)>R(goal)
        print('rate, raw, caps, guaranteed cost',rate,raw.str(12),
              *(v.str(8) for v in caps),(deficit/R(cut)).str(10))
        results.append(deficit/R(cut))
    return results


if __name__=='__main__':
    ctx.dps=240
    verify()
