"""E113. Finite moment control using continuous exterior inputs."""
from flint import arb as R, arb_mat as M, ctx
from einstein_seed_norm import COUNT
from einstein_spin_cost import combine, unpack, local

# Tuples of (spin, left-to-right grid index, sign).
PACKETS=[(0,102,1),(1,106,1),(2,21,1),(0,3,-1),(0,120,-1),(2,47,-1),(2,120,-1)]
NODES=[70,71,139,188,189,197,198]


def cell(index,width):
    z=R(index)/60-1
    return (z-width,z) if index==120 else (z-width,z+width)


def average(p,index,width):
    a,b=cell(index,width)
    q=p.integral()
    return (q(b)-q(a))/(b-a)


def equation(rows,q,width):
    values=combine(rows,{q-4:1} if q>=4 else {},int(q==0),[int(q==j) for j in range(1,4)])
    raw,tip,cols,err=values
    base=(raw+COUNT*(local(cols[0],0,R(11)/4,3)(R(-1))+R(0,err)))/R('1e26')
    outer=[local(c,j,6,9) for j,c in enumerate(cols)]
    row=[sign*average(outer[j],i,width)+R(0,err) for j,i,sign in PACKETS]
    row.extend(-int(q==j) for j in range(1,4))
    for k in NODES:
        x=R(k)/200
        row.append(-x**(q-4)*(1-x)**(16-q) if q>=4 else 0)
    return row, -base


def solve(width,rows):
    system=[equation(rows,q,width) for q in range(17)]
    A=M([a for a,b in system])
    rhs=M([[b] for a,b in system])
    C=A.mid().inv().mid()
    defect=C*A
    for i in range(17):
        defect[i,i]-=1
    assert max(sum(abs(v) for v in row) for row in defect.tolist())<R('1e-6')
    ans=(C*A).solve(C*rhs)
    assert (A*ans-rhs).contains(M(17,1))
    return ans.entries()


if __name__=='__main__':
    ctx.dps=215
    data=unpack()
    x=solve(R(1)/10000,data)
    assert all(v>0 for v in x)
    assert sum(x[:7])<R('11.30')
    print('external TV', (sum(x[:7])*10**26).str(10))
    print('weights, edges, moments in units of 1e26',*(v.str(7) for v in x))
