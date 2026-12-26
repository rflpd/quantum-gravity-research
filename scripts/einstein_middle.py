"""E85. Count the five lightest spin sectors from a finite middle interval."""
import json
from math import factorial
from pathlib import Path
from flint import arb as R, arb_mat as M, ctx

from einstein_rank import thermal, selfdual

ROOT=Path(__file__).resolve().parents[1]/'data/derived/einstein'
FILE=ROOT/'census-weights.json'
ORDER=60


def points():
    for i in range(26):
        for k in range(9):
            x=R(k)/16
            y=R(1)/2+R(i)*3/100
            d=x*x+y*y
            yield x,y,-x/d,y/d


def weights(path=FILE):
    rows=json.loads(path.read_text())
    if len(rows)!=234 or any(len(r)!=5 for r in rows):
        raise ValueError('weights')
    return [[R(v) for v in row] for row in rows]


def phase(x,j,odd):
    v=2*R.pi()*x*j
    return v.sin() if odd else v.cos()


def coeff(x,y,j,odd):
    # On the low band z=8t-23 lies in [-1,1].
    p=2*R.pi()
    vals=[y.sqrt()*(-p*y*R(23)/8).exp()*phase(x,j,odd)]
    for k in range(1,ORDER):
        vals.append(vals[-1]*(-p*y/8)/k)
    return vals


def remainder(y):
    p=2*R.pi()
    return y.sqrt()*(-p*y*R(11)/4).exp()*(p*y/8)**ORDER/factorial(ORDER)


def audit(rows,odd):
    pts=list(points())
    w=M([r[3:] if odd else r[:3] for r in rows])
    absw=M([[abs(z) for z in row] for row in w.tolist()])
    if any(not R('.499')<h<R('2.001') for x,y,u,v in pts for h in (y,v)):
        raise ArithmeticError('grid')
    # Exact height range follows from 1/2 <= y <= 5/4 and 0 <= x <= 1/2.
    loss=M([[remainder(y)+remainder(v) for x,y,u,v in pts]])*absw
    mass=selfdual()*(6*R.pi()).exp()
    errors=[]
    for j in range(int(odd),3):
        a=M([[b-c for b,c in zip(coeff(x,y,j,odd),coeff(u,v,j,odd),strict=True)]
             for x,y,u,v in pts])
        response=a.transpose()*w
        for k in range(w.ncols()):
            residue=sum(abs(response[i,k]-int(i==0 and k+odd==j)) for i in range(ORDER))
            errors.append((residue+loss[0,k])*mass)
    norm=max(z.upper() for z in (M([[1]*len(pts)])*absw).entries())
    low=max(z.upper() for z in errors)
    b=R(21)/100
    omitted=2*R(2).sqrt()*thermal(b,selfdual())*(-2*R.pi()*(R(1)/2-b)*120).exp()*norm
    total=low+omitted+norm*R('1e-21')
    print('odd',odd,'norm, low, omitted, total',*(z.str(9) for z in (norm,low,omitted,total)))
    if not (norm<R('8e19') and low<R('.008') and omitted<R('3e-6') and total<R('.09')):
        raise ArithmeticError('inadequate resolution')
    return low,omitted,norm,total


def project(rows,values):
    """Input pairs are the real and imaginary parts of K(Sz)-K(z)."""
    if len(values)!=234 or len(rows)!=234:
        raise ValueError('grid size')
    return [sum(row[j]*v[int(j>=3)] for row,v in zip(rows,values,strict=True)) for j in range(5)]


def signed(values):
    s,a,b,c,d=values
    return {-2:(b-d)/2,-1:(a-c)/2,0:s,1:(a+c)/2,2:(b+d)/2}


def recover(rows,values):
    """Use exactly the audited matrix and propagate any extra ball radii."""
    even=audit(rows,False)[3]
    odd=audit(rows,True)[3]
    raw=project(rows,values)
    return signed([x+R(0,(even if k<3 else odd).upper()) for k,x in enumerate(raw)])


def strip_middle():
    # E58 paired example. Retain only its middle region including box radii.
    from einstein_strip import integers
    pts=integers(json.loads((ROOT/'strip-88.json').read_text()))
    levels=[(-R(21)/4,0,1),(-R(17)/4,1,-2),(-R(13)/4,0,1)]
    for t,j,n in pts:
        u=t+R(0,R('1e-220'))
        if u<3 or u>=120:
            continue
        if not 3<=u<120:
            raise ValueError('ambiguous input')
        levels.append((u,j,n))
    def trace(x,y):
        p=2*R.pi()
        return y.sqrt()*sum(n*(-p*t*y).exp()*(p*j*x).cos() for t,j,n in levels)
    return [(trace(u,v)-trace(x,y),R(0)) for x,y,u,v in points()]


if __name__=='__main__':
    ctx.dps=170
    bounds=recover(weights(),strip_middle())
    print('E58 middle',[(j,v.str(12)) for j,v in bounds.items()])
