"""Integer populations at fixed first energy. Verify final packets separately."""
import json
from pathlib import Path
import sys
from flint import arb as R, arb_mat as M, ctx
from einstein_first_search import BLOCKS, DEN, column


def starting_point(support,den=DEN,blocks=BLOCKS,extra=None,background=None):
    size = 3+sum((n+1)//2 for _,n in blocks)
    if extra:
        size += len(extra(R(0),0))
    def col(d,j):
        return column(d,j,blocks)+(extra(d,j) if extra else [])
    if len(support)!=size or support[0][0]!=8*den:
        raise ValueError('square solve with fixed level required')
    points = [(R(i)/den,j) for i,j in support]
    p = 2*R.pi()
    q = (-p).exp()
    V = M(size,1,[x-2*q*y+q*q*z for x,y,z in zip(col(R(0),0),col(R(1),1),
                                                    col(R(2),0),strict=True)])
    if background is not None:
        V += M(size,1,background)
    A = M([col(d,j) for d,j in points]).transpose()
    # Add one movable atom so that fixing the first count leaves a square
    # Jacobian. Trace the positive segment of the affine family of weights.
    # Keep the E44 displacement independent of the support grid spacing.
    extras = [(d+R(1)/24,j) for d,j in points[1:6]]
    sol = A.solve(M([(-V).entries()]+[col(d,j) for d,j in extras]).transpose())
    w,*rays = sol.transpose().tolist()
    if not all(x>0 for x in w):
        raise ArithmeticError('real solve')
    print('first real count',(w[0]*(8*p).exp()).str(16),flush=True)
    for atom,v in zip(extras,rays):
        if v[0].contains(0):
            continue
        limit = min((x/y).lower() for x,y in zip(w,v) if y>0)
        unit = 2 if points[0][1] else 1
        count = ((w[0]-v[0]*limit/2)*(8*p).exp()/unit+R(1)/2).floor().unique_fmpz()
        if count is None or count<1:
            continue
        h = unit*int(count)
        step = (w[0]-h*(-8*p).exp())/v[0]
        new = [x-y*step for x,y in zip(w,v)]+[step]
        if all(x>0 for x in new):
            break
    else:
        raise ArithmeticError('no positive segment')
    js = [j for _,j in points]+[atom[1]]
    ds = [d for d,_ in points]+[atom[0]]
    ns = []
    for d,j,x in zip(ds,js,new):
        unit = 2 if j else 1
        count = (x*(p*d).exp()/unit+R(1)/2).floor().unique_fmpz()
        if count is None or count<1:
            raise ArithmeticError('rounding')
        ns.append(unit*int(count))
    assert ns[0]==h
    fixed = V + M(size,1,col(R(8),js[0]))*(h*(-8*p).exp())
    return ds[1:],js,ns,fixed


def derivative(d,j,blocks=BLOCKS):
    t = d-R(21)/4
    p = 2*R.pi()
    prev,cur = R(1),2*j*j-t*t
    dprev,dcur = R(0),-2*t
    out = []
    for m,n in blocks:
        a,b,da,db = R(1),1+2*m-2*p*t,R(0),-2*p
        for k in range(1,n+1):
            if k%2:
                out.append((dprev-p*prev)*b+prev*db)
            z = 2*k+1+2*m-2*p*t
            a,b,da,db = b,(z*b-(k+2*m)*a)/(k+1),db,(z*db-2*p*b-(k+2*m)*da)/(k+1)
        dprev,dcur = dcur,2*(2*j*j-t*t)*dcur-4*t*cur-t**4*dprev-4*t**3*prev
        prev,cur = cur,2*(2*j*j-t*t)*cur-t**4*prev
    z = p*R(3).sqrt()
    b = R(3)/4
    out.append(p*((p*(1-1/b)*t).exp()/b**2-b*(p*(1-b)*t).exp()))
    a = (-1)**j*((p-z/2)*t).exp()
    out.extend([a*(-z-z/2*(1-z*t)),a*(2*z*(z*t-1)-z/2*((z*t)**2-2*z*t-1+(z*j)**2))])
    return out


def solve(source,dest,den=DEN,blocks=BLOCKS,extra=None,background=None):
    ctx.dps = 1550
    ds,js,ns,fixed = starting_point(json.loads(Path(source).read_text()),int(den),blocks,extra,background)
    size = len(ds)
    starts = ds[:]
    def evaluate(d,j,derive=False):
        base = (derivative if derive else column)(d,j,blocks)
        return base+(extra(d,j,derive) if extra else [])
    for it in range(12):
        w = [n*(-2*R.pi()*d).exp() for d,n in zip(ds,ns[1:])]
        B = M([evaluate(d,j) for d,j in zip(ds,js[1:])]).transpose()
        F = fixed+B*M(size,1,w)
        J = M([[x*s for x in evaluate(d,j,True)] for d,j,s in zip(ds,js[1:],w)]).transpose()
        step = J.mid().solve(-F.mid(),algorithm='approx').entries()
        mx = max(abs(x) for x in step)
        print('step',it,mx.str(8),flush=True)
        ds = [(d+x).mid() for d,x in zip(ds,step)]
        if not all(abs(d-c)<R(1)/48 for d,c in zip(ds,starts)):
            raise ArithmeticError('trust region')
        if mx<R('1e-420'):
            packet = dict(fixed=[8,js[0],ns[0]],radius='1e-350',
                          points=[[d.str(490,radius=False),j,n] for d,j,n in zip(ds,js[1:],ns[1:])])
            with Path(dest).open('x') as f:
                json.dump(packet,f,indent=1)
                f.write('\n')
            return
    raise ArithmeticError('no convergence')


if __name__=='__main__':
    solve(*sys.argv[1:])
