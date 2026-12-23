"""Independent midpoint Newton continuation. Uses python-flint 0.9.0."""
from flint import arb, arb_mat, ctx
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'


def basis(t, p):
    step = 4*arb.pi()
    x = step*t
    prev, cur = arb(1), 1-x
    deriv = -step
    values, slopes = [], []
    for k in range(1, 2*p):
        if k%2:
            values.append(cur.mid())
            slopes.append(deriv.mid())
        # L'_{k+1}(x) = L'_k(x) - L_k(x)
        deriv = (deriv-step*cur).mid()
        prev, cur = cur, (((2*k+1-x)*cur-k*prev)/(k+1)).mid()
    return values, slopes


def refine(c, ts):
    n = len(ts)
    p = 2*n
    a = arb(c-1)/12
    q = (-2*arb.pi()).exp()
    vac = arb_mat([basis(j-a,p)[0] for j in range(3)]).transpose()*arb_mat([[-1],[2*q],[-q*q]])
    for it in range(24):
        cols = []
        for t in ts:
            values, slopes = basis(t,p)
            # Include an exponential envelope in the interpolation basis.
            shift = 2*arb.pi()*((a/t).sqrt()-1)
            cols.extend([values, [(d+shift*v).mid() for d,v in zip(slopes, values)]])
        sol = arb_mat(cols).transpose().solve(vac,algorithm='approx')
        ws = [sol[2*i,0].mid() for i in range(n)]
        dt = [(sol[2*i+1,0]/w).mid() for i,w in enumerate(ws)]
        if not all(d.is_finite() for d in dt) or max(map(abs,dt))>3:
            raise ValueError('large step')
        if max(map(abs,dt)) < arb('1e-44') and min(ws)>0:
            residual = max(abs((sum(w*col[k] for w,col in zip(ws,cols[::2]))-vac[k,0])/vac[k,0]) for k in range(p))
            if residual < arb('1e-35'):
                return ts, ws, it+1, residual
        ts = [(t+d).mid() for t,d in zip(ts,dt)]
        if min(ts)<=0 or not all(x<y for x,y in zip(ts,ts[1:])):
            raise ValueError('level order')
    raise ValueError('no convergence')


def predict(last, older):
    # Extrapolate each edge from its own side, blending in the interior.
    n = len(last)
    out = []
    for i in range(n+1):
        left = 2*last[i]-older[i] if i<n-1 else None
        right = 2*last[i-1]-older[i-2] if i>=2 else None
        if left is None or right is None:
            out.append(left if right is None else right)
        else:
            f = arb(i)/n
            out.append(((1-f)*left+f*right).mid())
    return out


def extend(c, dps, limit):
    ctx.dps = dps + 30
    saved = json.loads((ROOT/'continuation-p12.json').read_text())['results']
    row = next(r for r in saved if r['c']==c and r['dps']==min(dps,100))
    history = row['chain'].copy()
    levels = [list(map(arb,x['levels_t'])) for x in row['chain'][-2:]]
    for p in range(14, limit+1, 2):
        seed = predict(levels[-1],levels[-2])
        ts,ws,it,res = refine(c,seed)
        levels.append(ts)
        fmt = lambda v: v.mid().str(dps,radius=False)
        history.append(dict(P=p, levels_t=list(map(fmt,ts)), weights=list(map(fmt,ws)),
                            gap=fmt(ts[0]+arb(c-1)/12), residual=str(res), steps=it))
        if p%10==0:
            print(c,dps,p,it,float(ts[0]+arb(c-1)/12),float(res),flush=True)
    return dict(c=c,dps=dps,guard_digits=30,chain=history)


def complete20():
    from decimal import Decimal
    source = ROOT/'continuation-p20-partial-20261123.json'
    rows = json.loads(source.read_text())['results']
    if [(r['c'],r['dps']) for r in rows] != [(4,60),(4,100),(12,60)]:
        raise ValueError('unexpected checkpoint')
    rows.extend(extend(c,dps,20) for c,dps in [(12,100),(64,60),(64,100)])
    for low, high in zip(rows[::2],rows[1::2]):
        for r in (low,high):
            if [k['P'] for k in r['chain']] != list(range(4,21,2)):
                raise ValueError('incomplete chain')
        for x,y in zip(low['chain'],high['chain']):
            for key in ('levels_t','weights'):
                for l,h in zip(x[key],y[key],strict=True):
                    if Decimal(l)<=0 or abs(Decimal(l)-Decimal(h))>Decimal('1e-30')*Decimal(h):
                        raise ValueError((x['P'],key,l,h))
            if abs(Decimal(x['gap'])-Decimal(y['gap']))>Decimal('1e-30'):
                raise ValueError('precision mismatch')
    result=dict(scope='Three saved chains plus three continued from P12 with FLINT midpoint arithmetic',results=rows)
    (ROOT/'continuation-p20.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    if len(sys.argv)==1:
        complete20()
    else:
        extend(*map(int,sys.argv[1:]))
