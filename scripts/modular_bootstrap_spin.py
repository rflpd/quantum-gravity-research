"""Can a fixed thermal quadrature satisfy the first even angular harmonic?
This is a necessary-condition diagnostic on rounded nodes, not a CFT test.
"""
import json
from flint import arb, arb_mat, ctx
from modular_bootstrap_fast import ROOT


def radial(t, n):
    x = 4*arb.pi()*t
    prev, cur = arb(1), 5-x
    values = []
    for k in range(1,2*n-2):
        if k%2:
            values.append(cur)
        prev,cur = cur, ((2*k+5-x)*cur-(k+4)*prev)/(k+1)
    return values


def check(row, integer, cone=True):
    n = row['P']//2
    ts = list(map(arb,row['levels_t']))
    ws = list(map(arb,row['weights']))
    a = arb(63)/12
    q = (-2*arb.pi()).exp()
    minus_vac = arb_mat([radial(j-a,n) for j in range(3)]).transpose()*arb_mat(
        [[a*a],[2*q*(2-(1-a)**2)],[q*q*(2-a)**2]])
    # Unknowns X=E[J^2]. Solve n-1 equations for n unknowns.
    mat = arb_mat([radial(t,n) for t in ts]).transpose()
    rhs = mat*arb_mat([[w*t*t] for w,t in zip(ws,ts)])+minus_vac
    cols = [[2*w*mat[k,i] for k in range(n-1)] for i,w in enumerate(ws)]
    sol = arb_mat(cols[1:]).transpose().solve(arb_mat(
        [[rhs[k,0],-cols[0][k]] for k in range(n-1)]))
    limits = ts if cone else [t+a for t in ts]
    cap = [t.floor()**2 if integer else t*t for t in limits]
    lower,upper = [arb(0)],[cap[0]]
    for i in range(n-1):
        off, slope = sol[i,0],sol[i,1]
        if not (slope>0 or slope<0):
            raise ArithmeticError('unresolved slope')
        ends = [-off/slope,(cap[i+1]-off)/slope]
        if slope<0:
            ends.reverse()
        lower.append(ends[0])
        upper.append(ends[1])
    lo,hi = max(lower),min(upper)
    if not (lo>hi or all(l<h for l in lower for h in upper)):
        raise ArithmeticError('unresolved intersection')
    return dict(P=row['P'],integer=integer,cone=cone,feasible=bool(lo<hi),
                first_spin_squared_lower=str(lo.str(12)),first_spin_squared_upper=str(hi.str(12)))


if __name__=='__main__':
    data = json.loads((ROOT/'high-p100.json').read_text())
    ctx.dps = 520
    rows = [dict(precision=key,**check(r[key],integer,cone)) for r in data['selected']
            for key in ('low','high') for integer in (False,True) for cone in (False,True)]
    print(*rows[4::8],sep='\n')
    (ROOT/'spin-p100.json').write_text(json.dumps(rows,indent=2)+'\n')
