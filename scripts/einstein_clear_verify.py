"""Rebuild a square fixed-gap system using explicit Laguerre coefficients."""
import json
from pathlib import Path
from flint import arb as R,arb_mat as M,ctx
from modular_spin_verify import tests,evaluate
from modular_gap_verify import extra

ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'


def check(data,full):
    ctx.dps = 1100
    rows = tests(80)
    den = data['den']
    if (data['full'] is not full or data['P']!=80 or data['paired'] is not False
            or type(den)!=int or den<=0):
        raise ValueError('configuration')
    pts = []
    for i,k in data['support']:
        if (type(i)!=int or type(k)!=int or k<0 or k%den or
                4*(i-k)<21*den or (4*i<=33*den and (i!=8*den or k))):
            raise ValueError('bad support')
        pts.append((R(i)/den,k//den))
    if len(pts)!=119+3*int(full) or pts[0]!=(R(8),0):
        raise ValueError('wrong size or missing scalar')
    def column(d,j):
        return [evaluate(a,f,d,j) for a,f in rows]+(extra(d,j) if full else [])
    q = (-2*R.pi()).exp()
    vac = [sum(row) for row in zip(*[
        [(-q)**(i+k)*x for x in column(R(i+k),i-k)]
        for i in (0,1) for k in (0,1)],strict=True)]
    a = M([column(d,j) for d,j in pts]).transpose()
    b = M(len(pts),1,[-v for v in vac])
    w = a.solve(b)
    if not all(x>0 and x.is_finite() for x in w.entries()):
        raise ArithmeticError('positivity')
    if not all(x.contains(0) and x.is_finite() for x in (a*w-b).entries()):
        raise ArithmeticError('residual')
    return (w[0,0]*(16*R.pi()).exp(),min(w.entries()),pts[1][0])


if __name__=='__main__':
    for full,name in enumerate(('s','st')):
        path = ROOT/f'clear-{name}.json'
        if path.exists():
            print(name,[x.str(24) for x in check(json.loads(path.read_text()),bool(full))])
