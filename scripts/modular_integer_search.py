"""Candidate generation only. No diagnostic temperatures or proof logic."""
import json
from pathlib import Path
import sys
from flint import arb as R, arb_mat as M, ctx
from modular_gap_verify import DEST

SIZE = 122


def features(d, j):
    """Column and dimension derivative after removing exp(-2 pi d) from both."""
    p = 2*R.pi()
    t = d-R(21)/4
    x = 2*p*t
    f, df = [], []
    for a,n in ((0,159),(4,77)):
        prev,cur,dp,dc = R(1),1+a-x,R(0),-2*p
        fac,deriv = (2*j*j-t*t,-2*t) if a else (1,0)
        for k in range(1,n+1):
            if k%2:
                f.append(cur*fac)
                df.append((dc-p*cur)*fac+cur*deriv)
            z = 2*k+1+a-x
            prev,cur,dp,dc = cur,(z*cur-(k+a)*prev)/(k+1),dc,(z*dc-2*p*cur-(k+a)*dp)/(k+1)
    b = R(3)/4
    v,u = (p*(1-b)*t).exp(),(p*(1-1/b)*t).exp()/b
    f.append(v-u)
    df.append(p*(u/b-v*b))
    y = R(3).sqrt()/2
    a = (-1)**j*(p*(1-y)*t).exp()
    z = 2*p*y*t
    for val,der in ((1-z,-2*p*y),(z*z-2*z-1+(2*p*y*j)**2,4*p*y*(z-1))):
        f.append(a*val)
        df.append(a*(der-p*y*val))
    return f,df


def vacuum():
    q = (-2*R.pi()).exp()
    return M(SIZE,1,[a-2*q*b+q*q*c for a,b,c in zip(features(R(0),0)[0],
            features(R(1),1)[0],features(R(2),0)[0],strict=True)])


def initial(source=DEST/'full-80.json',paired=False):
    data = json.loads(source.read_text())
    ds = [R(i)/data['den'] for i,j in data['support']]
    js = [j//data['den'] for i,j in data['support']]
    table = M([features(d,j)[0] for d,j in zip(ds,js)]).transpose()
    weights = table.solve(-vacuum()).entries()
    counts = []
    for w,d,j in zip(weights,ds,js):
        unit = 2 if paired and j else 1
        k = (w*(2*R.pi()*d).exp()/unit+R(1)/2).floor().unique_fmpz()
        if k is None or k<1:
            raise ArithmeticError('rounding not resolved')
        counts.append(unit*int(k))
    return ds,js,counts


def solve(out,source=DEST/'full-80.json',paired=False):
    ctx.dps = 700
    ds,js,counts = initial(source,paired)
    start = ds[:]
    v = vacuum()
    for it in range(12):
        a,b = zip(*(features(d,j) for d,j in zip(ds,js)))
        w = [n*(-2*R.pi()*d).exp() for n,d in zip(counts,ds)]
        f = v+M(a).transpose()*M(SIZE,1,w)
        jac = M([[x*s for x in row] for row,s in zip(b,w)]).transpose()
        step = jac.mid().solve(-f.mid(),algorithm='approx').entries()
        mx = max(abs(x) for x in step)
        print(it,'max correction',mx.str(8),flush=True)
        if not mx< R(1)/24:
            raise ArithmeticError('step outside trust region')
        ds = [(d+x).mid() for d,x in zip(ds,step)]
        if not all(abs(d-c)<R(1)/24 for d,c in zip(ds,start)):
            raise ArithmeticError('outside trust region')
        if mx < R('1e-400'):
            packet = dict(radius='1e-330',points=[
                [d.str(440,radius=False),j,n] for d,j,n in zip(ds,js,counts)])
            with Path(out).open('x') as fp:
                json.dump(packet,fp,indent=2)
                fp.write('\n')
            return
    raise ArithmeticError('iteration cap')


if __name__=='__main__':
    solve(sys.argv[1])
