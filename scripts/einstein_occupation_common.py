"""E126. Universal spin constraints using 46 shared double roots."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_spinning import basis, angle
from einstein_mixed import fixed, blocks, T, ROOT
from einstein_rotation import cover
from einstein_occupation_spin import maximum
from modular_integer_verify import decimal


def common():
    with ctx.workdps(1200):
        return basis(3)


def check(rows,weights,target):
    assert target in ('01','012') and len(weights)==len(rows)==24
    w=list(map(decimal,weights))
    B=blocks([(m,q) for m,f,q,v in rows],w)
    full=blocks([(m,f) for m,f,q,v in rows],w)
    V=sum(v*x for x,(_,_,_,v) in zip(w,rows))
    assert V>0
    # Cover every angle for t>=12 in z=1-2(J/t)^2.
    C=[(f*T**(2*i))(T+12) for i,f in enumerate(B)]
    tail=sum(cover(C[0][k]+C[1][k]*T+C[2][k]*(2*T*T-1),R(-1),R(1))
             for k in range(1+max(f.degree() for f in C)))
    lo,hi=R(94)/25,R(237)/50
    pieces=0
    caps=[]
    for j in range(12):
        f=fixed(B,j)
        if str(j) in target:
            pieces+=cover(f,R(11)/4,lo)+cover(f,hi,R(12))
            # The common factor may be removed only for signs.
            caps.append(maximum(fixed(full,j),lo,hi))
        else:
            pieces+=cover(f,max(R(11)/4,R(j)),R(12))
    assert all(c>0 for c in caps)
    bounds=[(V/c).lower() for c in caps]
    print(target,'vacuum',V.str(10),'pieces',pieces,tail,'counts',*(z.str(12) for z in bounds))
    return bounds


def control(rows,points,spin):
    """E127. Exact positive real masses for just the 24 common rows."""
    assert len(points)==len(rows)==24
    selected=[]
    for i,(t,j) in enumerate(points):
        assert type(t)==type(j)==int and j>=0 and t>=max(275,100*j)
        if 376<t<474:
            assert j==spin
            selected.append(i)
    assert selected
    A=M([[angle(m,R(t)/100,j)*f(R(t)/100) for t,j in points] for m,f,_,_ in rows])
    b=M(24,1,[-v for m,f,_,v in rows])
    x=A.solve(b)
    assert all(y>0 for y in x.entries()) and (A*x-b).contains(M(24,1))
    count=sum(x[i,0]*(2*R.pi()*(R(points[i][0])/100+R(21)/4)).exp() for i in selected)
    print('real window count',spin,count.str(12))
    return count


def verify():
    rows=common()
    controls=json.loads((ROOT/'occupation-common-nodes.json').read_text())
    for j in range(2):
        assert control(rows,controls[str(j)],j)>R('2e24')
    data=json.loads((ROOT/'occupation-common.json').read_text())
    for key,lower in [('01',['1.1308e23','1.4516e23']),('012',['1.6868e23','2.0227e23','4.6946e23'])]:
        values=check(rows,data[key],key)
        assert all(x>R(y) for x,y in zip(values,lower,strict=True))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=480
    verify()
