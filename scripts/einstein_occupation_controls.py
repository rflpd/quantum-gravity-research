"""E124. Validate integer controls at the E123 truncation and challenge them."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_first_check import ROOT, polynomials, values
from einstein_tail import mass
from einstein_occupation_spin import MODES
from modular_integer_verify import parse, norm


def angular(d,j,n,derive):
    p=2*R.pi()
    t=d-R(21)/4
    def trace(x,y):
        v=n*y.sqrt()*(p*x*j).cos()*(-p*(y*t+R(21)/4)).exp()
        return -p*y*v if derive else v
    result=[]
    for y8 in (6,5,4):
        for x8 in ((2,4,3,1) if y8==6 else (4,2,3,1)):
            den=R(x8*x8+y8*y8)
            result.append(trace(R(x8)/8,R(y8)/8)-trace(-8*x8/den,8*y8/den))
    return result


def verify(packet,spin,extended=False):
    basis=polynomials(MODES)
    size=sum(map(len,basis.values()))+(12 if extended else 0)
    def evaluate(d,j,n,derive=False):
        z=values(d,j,n,basis,derive)[:-3]
        return z+angular(d,j,n,derive) if extended else z
    pts,r=parse(packet,size)
    box=R(0,r.upper())
    a,b=R(901)/100,R(999)/100
    counts=[]
    for d,j,n in pts:
        assert j>=0 and (not j or n%2==0) and d+box>R(21)/4+j
        if a<d+box<b:
            assert j==spin
            counts.append(n)
        else:
            assert d+box<a or d+box>b
    assert counts and size==(146 if extended else 134)
    vac=[(R(i+k),i-k,(-1)**(i+k)) for i in (0,1) for k in (0,1)]
    rows=[evaluate(*atom) for atom in vac+pts]
    residual=M(size,1,[sum(z) for z in zip(*rows,strict=True)])
    jac=M([evaluate(d+box,j,n,True) for d,j,n in pts]).transpose()
    eye=M(size,size)
    for i in range(size):
        eye[i,i]=1
    C=jac.mid().solve(eye,algorithm='approx').mid()
    L=norm(eye-C*jac)
    err=norm(C*residual)
    print(spin,'count',sum(counts),'defect',L.str(6),'error',err.str(6),flush=True)
    assert L<1 and err+L*r<r
    return vac,[(d+box,j,n) for d,j,n in pts]


def challenge(vac,pts,cut,extended=False):
    atoms=vac+[(d,j,n) for d,j,n in pts if d<cut]
    assert all(d<cut or d>=cut for d,j,n in pts)
    p=2*R.pi()
    a=R(21)/4
    def channel(x,y):
        return y.sqrt()*sum(n*(p*x*j).cos()*(-p*y*(d-a)).exp() for d,j,n in atoms)
    x,y=(R(5)/16,R(11)/16) if extended else (R(1)/4,R(3)/4)
    h=x*x+y*y
    residual=channel(x,y)-channel(-x/h,y/h)
    b=R(1)/2
    bound=mass(b)*sum(z.sqrt()*(-p*(z-b)*(cut-a)).exp() for z in (y,y/h))
    print('cut',str(cut) if type(cut) is int else cut.str(8),'residual',residual.str(9),'tail',bound.str(8),flush=True)
    return abs(residual)>bound


def run(spin,extended):
    path=ROOT/f"occupation-{'angle' if extended else 'base'}-{spin}.json"
    vac,pts=verify(json.loads(path.read_text()),spin,extended)
    assert challenge(vac,pts,32 if extended else 24,extended)


if __name__=='__main__':
    import sys
    if not __debug__:
        raise RuntimeError('enable assertions')
    ctx.dps=740
    for spin in range(3):
        run(spin,'--extended' in sys.argv)
