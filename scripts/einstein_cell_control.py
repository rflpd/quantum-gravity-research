"""E119. Signed packets for 60 normalized interval masses plus threshold."""
from flint import arb as R, arb_mat as M, ctx
from einstein_cell_cost import SEEDS, KEYS, COUNT, tables, direct, local, weighted_rows
from einstein_spin_points import observations

SCALE=10**26
ACTIVE=SEEDS['primal']['3/fixed']
SLACK=[a-1566 for a in ACTIVE if a>=1566]


def coordinate(t,j):
    return t if j else t.sqrt()


def packet(index):
    """Return spin, sign, cell (-1 outside), endpoints in u or sqrt(u)."""
    assert 0<=index<1566
    k=index%783
    if k<483:
        j,m=divmod(k,161)
        i=-1
        lo,hi=coordinate(R(4),j),R(9 if j else 3)
        x=lo+(hi-lo)*m/160
        d=(hi-lo)/2000000
        last=160
    else:
        j,h=divmod(k-483,100)
        i,m=divmod(h,5)
        x=coordinate(3+R(4*i+m)/80,j)
        lo=coordinate(3+R(i)/20,j)
        hi=coordinate(3+R(i+1)/20,j)
        d=(coordinate(R(4),j)-coordinate(R(3),j))/2000000
        last=4
    a=lo if m==0 else x-d
    b=hi if m==last else x+d
    assert (m==0 or lo<a) and a<b and (m==last or b<hi)
    return j,1 if index<783 else -1,i,a,b


def packets():
    return [packet(k) for k in ACTIVE if k<1566]


def row(table,key,windows):
    raw,_,cols,err=weighted_rows(table,[(key,R(1))])
    base=(raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err)))/SCALE
    integrals=[local(c,j,3,9).integral() for j,c in enumerate(cols)]
    out=[]
    for j,sign,i,a,b in windows:
        lo,hi=coordinate(R(3),j),coordinate(R(9),j)
        l,h=[(2*x-hi-lo)/(hi-lo) for x in (a,b)]
        p=integrals[j]
        v=(p(h)-p(l))/(h-l)
        if key==f'{i}/{j}':
            v+=direct(table,i,j)
        out.append(sign*v+R(0,err))
    return base,out


def solve():
    table=tables()
    windows=packets()
    A=[]
    rhs=[]
    assert len(ACTIVE)==61 and len(set(ACTIVE))==61 and all(0<=q<60 for q in SLACK)
    for q,key in enumerate(KEYS):
        base,v=row(table,key,windows)
        A.append(v+[-int(q==s) for s in SLACK])
        rhs.append([(R('1e-6') if q<60 else 0)-base])
    A,b=M(A),M(rhs)
    C=A.mid().inv().mid()
    D=C*A
    I=M(61,61)
    for i in range(61):
        I[i,i]=1
    defect=max(sum(abs(x) for x in r).upper() for r in (D-I).tolist())
    print('defect',defect.str(10))
    assert defect<R('0.01')
    x=D.solve(C*b)
    assert (A*x-b).contains(M(61,1))
    print('minimum',min(v.lower() for v in x.entries()).str(8))
    assert all(v>0 for v in x.entries())
    w=x.entries()[:len(windows)]
    print('variation upper', (sum(w)*SCALE).upper().str(12))
    assert sum(w)*SCALE<R("2.3043e25")
    return w


def challenge(w):
    windows=packets()
    points=observations()
    for j,_,_,a,b in windows:
        x=coordinate(R(301)/100,j)
        assert x<a or x>b
    values=[]
    for j in range(3):
        base,v=row(points,f'3.01/{j}',windows)
        values.append(SCALE*(base+sum(t*u for t,u in zip(v,w))))
    print('3.01',*(v.str(10) for v in values))
    assert values[0]<-R("1.31e26") and values[1]>R("6.99e24") and values[2]<-R("3.81e25")
    return values


if __name__=='__main__':
    ctx.dps=230
    challenge(solve())
