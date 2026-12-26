"""E131. Spin-one window with moving dimensions and paired integer counts."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_first_check import ROOT, polynomials, values
from einstein_occupation_spin import MODES
from einstein_occupation_controls import angular
from einstein_occupation_common import common
from einstein_spinning import angle
from einstein_tail import mass
from modular_integer_verify import parse, norm


def comparison(x,y,d,j,n,derive=False):
    def term(u,v):
        p=2*R.pi()
        z=n*v.sqrt()*(p*u*j).cos()*(-p*v*(d-R(21)/4)).exp()
        return -p*v*z if derive else z
    a=x*x+y*y
    return term(x,y)-term(-x/a,y/a)


def column(d,j,n,low,high,derive=False):
    p=2*R.pi()
    t=d-R(21)/4
    z=values(d,j,n,low,derive)[:-3]+angular(d,j,n,derive)
    weight=n*(-p*d).exp()
    dh={0:R(0),2:2*t,4:4*t**3-16*t*j*j}
    for m,f,_,_ in high:
        h=angle(m,t,j)
        v=f(t)*h
        if derive:
            v=f.derivative()(t)*h+f(t)*dh[m]-p*v
        z.append(weight*v)
    z.append((-p*R(21)/4).exp()*comparison(R(5)/16,R(11)/16,d,j,n,derive))
    assert len(z)==171
    return z


def validate(points,box):
    counts=[]
    for d,j,n in points:
        x=d+box
        assert j>=0 and (j==0 or n%2==0)
        assert x>=8 and x>=R(21)/4+j
        if R(901)/100<x<R(999)/100:
            assert j==1
            counts.append(n)
        else:
            assert x<R(901)/100 or x>R(999)/100
    assert len(counts)==1
    return counts[0]


def check(packet):
    points,r=parse(packet,171)
    box=R(0,r.upper())
    count=validate(points,box)
    low,high=polynomials(MODES),common()
    vacuum=[(R(i+k),i-k,(-1)**(i+k)) for i in (0,1) for k in (0,1)]
    vals=[column(d,j,n,low,high) for d,j,n in vacuum+points]
    F=M(171,1,[sum(row) for row in zip(*vals,strict=True)])
    jac=M([column(d+box,j,n,low,high,True) for d,j,n in points]).transpose()
    I=M(171,171)
    for i in range(171):
        I[i,i]=1
    C=jac.mid().solve(I,algorithm='approx').mid()
    defect,err=norm(I-C*jac),norm(C*F)
    print('count',count,'defect',defect.str(8),'error',err.str(8),flush=True)
    assert defect<1 and err+defect*r<r
    return vacuum,[(d+box,j,n) for d,j,n in points]


def challenge(vacuum,points):
    x,y,cut=R(7)/24,R(17)/24,R(32001)/1000
    assert all(d<cut or d>=cut for d,j,n in points)
    z=sum(comparison(x,y,d,j,n) for d,j,n in vacuum+points if d<cut)
    b=R(1)/2
    tail=mass(b)*sum(v.sqrt()*(-2*R.pi()*(v-b)*(cut-R(21)/4)).exp()
                     for v in (y,y/(x*x+y*y)))
    print('reserved',z.str(10),'tail',tail.str(9))
    return abs(z)>tail


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=685
    packet=json.loads((ROOT/'occupation-moving.json').read_text())
    assert challenge(*check(packet))
