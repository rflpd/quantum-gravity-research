"""E116. Move the external seed to (4,9], preserving the E115 tests."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_seed_norm import COUNT
from einstein_spin_cost import expand, combine, weighted_rows, local, unpack
from einstein_spin_points import observations, WITNESSES

# Active columns from a grid search. Indices 0:600 and 600:1200
# correspond to the two signs, each with 200 cells per input spin.
INDICES=[4,31,32,104,185,186,400,600,614,679,804,823,824,902,1004,1021,1088,1089,1195]
PACKETS=[((i%600)//200,i%200-99,1 if i<600 else -1) for i in INDICES]
SLACK=[3,4,5,6,7,21]
NODES=[1,63,64,127,128,146,188,195,196,199]
SCALE=10**26


def interval(i,width):
    z=R(i)/100
    return z-width,z if i==100 else z+width


def packet_row(cols,err,width):
    polys=[local(c,j,4,9).integral() for j,c in enumerate(cols)]
    result=[]
    for j,i,sign in PACKETS:
        a,b=interval(i,width)
        assert -1<a<b and b<=1
        result.append(sign*(polys[j](b)-polys[j](a))/(b-a)+R(0,err))
    return result


def system(width,slack):
    points=observations()
    keys=['threshold','edge0','edge1','edge2']+list(points)
    rows=unpack()|points
    A=[]
    B=[]
    for q in range(35):
        raw,_,cols,err=(weighted_rows(rows,[(keys[q],R(1))]) if q<22 else
                        combine(rows,{q-22:1},0))
        # The direct scalar term is positive, below exp(-24*pi) per unit.
        extra=R('2e-33') if q>=22 else R(0)
        base=(raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err)))/SCALE
        row=packet_row(cols,err+extra,width)
        row.extend(-int(i==q) for i in SLACK)
        for node in NODES:
            x=R(node)/200
            row.append(-x**(q-22)*(1-x)**(34-q) if q>=22 else 0)
        A.append(row)
        B.append([(slack if 1<=q<22 else R(0))-base])
    return M(A),M(B)


def solve(width,slack):
    A,b=system(width,slack)
    C=A.mid().inv().mid()
    D=C*A
    for i in range(35):
        D[i,i]-=1
    defect=max(sum(abs(x) for x in row).upper() for row in D.tolist())
    print('defect',defect.str(5))
    assert defect<R('5e-7')
    ans=(C*A).solve(C*b)
    assert (A*ans-b).contains(M(35,1))
    return ans.entries()


def frozen_probes():
    """A single allowed column suffices to invalidate the E115 caps."""
    rows=unpack()|observations()
    u=R(4001)/1000
    x=(-2*R.pi()*(u-3)).exp()
    for w in json.loads(WITNESSES.read_text()):
        weights={int(k):v for k,v in w['weights'].items()}
        factors=[(str(12+i),v) for i,v in enumerate(expand(weights))]
        factors.extend((k,R(v)) for k,v in w['points'].items())
        factors.append(('threshold',R(w['mult'])))
        _,_,cols,err=weighted_rows(rows,factors)
        direct=sum(R(v)*x**(12+k)*(1-x)**(12-k) for k,v in weights.items())
        vals=[local(c,j,u,9)(R(-1))+R(0,err)+(0 if j else direct)
              for j,c in enumerate(cols)]
        print('response at 4.001',*(v.str(9) for v in vals))
        assert any(abs(v)>700 for v in vals)


def certified():
    values=solve(R('1e-6'),R('1e-9'))
    assert all(v>0 for v in values)
    variation=sum(values[:len(PACKETS)])*SCALE
    assert variation<R('2.921e27')
    print('exterior variation',variation.str(10))
    return values


if __name__=='__main__':
    ctx.dps=220
    frozen_probes()
    print(*(v.str(7) for v in certified()))
