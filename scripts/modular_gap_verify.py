"""Check finite gap controls with ball arithmetic. No optimiser input except nodes."""
import json
import sys
from fractions import Fraction
from flint import arb, arb_mat, ctx
from modular_spin_verify import ROOT, tests, evaluate

DEST = ROOT.parent/'gap-consistency'


def extra(d, j, shift=arb(21)/4):
    t = d - shift
    pi = arb.pi()
    b = arb(3)/4
    thermal = (2*pi*(1-b)*t).exp() - (2*pi*(1-1/b)*t).exp()/b
    y = arb(3).sqrt()/2
    phase = (-1)**j * (2*pi*(1-y)*t).exp()
    slope = 1/(2*y) - 2*pi*t
    curvature = slope*slope - 1/(2*y*y) + (2*pi*j)**2
    return [thermal, phase*2*y*slope, phase*4*y*y*curvature]


def lattice():
    # Self-dual circle, c=1. Strip oscillators exactly, including at the vacuum.
    ctx.dps = 110
    rows = [arb(0)]*3
    for m in range(-10,11):
        for n in range(-10,11):
            d = arb(m*m+n*n)/2
            w = (-2*arb.pi()*d).exp()
            rows = [r+w*x for r,x in zip(rows,extra(d,m*n,0),strict=True)]
    if not all(abs(r)<arb('1e-90') for r in rows):
        raise ArithmeticError(rows)
    return [r.str(8) for r in rows]


def check(data, mode):
    p = data['P']
    if p not in (20,40,80) or mode not in ('old','thermal','full'):
        raise ValueError('unknown test')
    ctx.dps = 10*p+120
    den = data['den']
    if type(den) is not int or den<=0:
        raise ValueError('bad denominator')
    points = []
    for d,j in data['support']:
        if (type(d) is not int or type(j) is not int or j%den or
                d<8*den or abs(j)>=d):
            raise ValueError('bad atom')
        points.append((arb(d)/den,j//den))
    basis = tests(p)
    size = len(basis)+{'old':0,'thermal':1,'full':3}[mode]
    if len(points)!=size:
        raise ValueError('not square')
    def vec(d,j):
        return [evaluate(a,b,d,j) for a,b in basis]+extra(d,j)
    q = (-2*arb.pi()).exp()
    terms = [([(-q)**(l+r)*x for x in vec(arb(l+r),l-r)])
             for l in (0,1) for r in (0,1)]
    vacuum = [sum(row) for row in zip(*terms,strict=True)]
    columns = [vec(d,j) for d,j in points]
    mat = arb_mat([col[:size] for col in columns]).transpose()
    rhs = arb_mat([vacuum[:size]]).transpose()
    weights = mat.solve(-rhs)
    ws = [weights[k,0] for k in range(size)]
    if not all(w>0 and w.is_finite() for w in ws):
        raise ArithmeticError('unverified positivity')
    residuals = [v+sum(w*c[i] for w,c in zip(ws,columns,strict=True))
                 for i,v in enumerate(vacuum)]
    if not all(r.contains(0) and r.is_finite() for r in residuals[:size]):
        raise ArithmeticError('residual')
    gap = min(Fraction(d,den) for d,j in data['support'])
    return dict(P=p,mode=mode,atoms=size,digits=ctx.dps,gap=str(gap),
                smallest=min(ws).str(14),
                W=sum((w for (d,j),w in zip(points,ws) if d<9 and j),arb(0)).str(14),
                omitted_residuals=[r.str(14) for r in residuals[size:]])


def verify(p,mode):
    path = ROOT/f'control-{p}-12.json' if mode=='old' else DEST/f'{mode}-{p}.json'
    data = json.loads(path.read_text())
    if data['P']!=p:
        raise ValueError('wrong order')
    return check(data,mode)


if __name__=='__main__':
    print('lattice',lattice(),flush=True)
    for p in (20,40,80):
        for mode in sys.argv[1:] or ('old','thermal','full'):
            print(json.dumps(verify(p,mode)),flush=True)
