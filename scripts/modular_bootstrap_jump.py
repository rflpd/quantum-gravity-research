"""Predict a new order by local interpolation in fractional node rank."""
from pathlib import Path
import json
import sys
from flint import arb, ctx
from modular_bootstrap_fast import ROOT, refine


def evaluate(levels, index, target, jump):
    n = len(levels)
    # Preserve fixed left and right indices near the endpoints.
    fraction = min(1,max(0,(index/(target-1)-0.1)/0.8))
    rank = index - jump*fraction
    left = max(0,min(n-8,int(rank)-3))
    x = arb(rank-left)
    # Newton forward polynomial on eight adjacent levels.
    values = levels[left:left+8]
    total = values[0]
    coeff = arb(1)
    for k in range(1,8):
        values = [b-a for a,b in zip(values,values[1:])]
        coeff = coeff*(x-k+1)/k
        total += coeff*values[0]
    return total.mid()


def jump(older,last,p):
    size=p//2
    gap=size-len(last)
    distance=len(last)-len(older)
    delta=arb(gap)/distance
    out=[]
    for i in range(size):
        u = evaluate(last,i,size,gap)
        v = evaluate(older,i,size,gap+distance)
        out.append((u+delta*(u-v)).mid())
    return out


def solve(rows,p,digits):
    levels = [list(map(arb,r['levels_t'])) for r in rows]
    ts,ws,steps,res = refine(64,jump(*levels,p))
    fmt = lambda x:x.mid().str(digits,radius=False)
    print(digits,p,steps,fmt(ts[0]+arb(63)/12)[:24],flush=True)
    return dict(P=p,gap=fmt(ts[0]+arb(63)/12),levels_t=list(map(fmt,ts)),
                weights=list(map(fmt,ws)),steps=steps,residual=res.str(10))


def run(digits,validate):
    ctx.dps = digits+30
    if validate:
        pair = json.loads((ROOT/'tail-320.json').read_text())['adjacent']
        target = json.loads((ROOT/'holdout-320.json').read_text())['history']
        row = solve(pair,224,digits)
        compare = next(r for r in target if r['P']==224)
        if not abs(arb(row['gap'])-arb(compare['gap']))<arb('1e-30'):
            raise ArithmeticError('validation')
        print('agrees with consecutive continuation')
        return
    path = ROOT/f'long-{digits}.json'
    if path.exists():
        report=json.loads(path.read_text())
    else:
        pair=json.loads((ROOT/'holdout-320.json').read_text())['adjacent']
        report=dict(c=64,digits=digits,adjacent=pair,history=[])
    for p in range(report['adjacent'][-1]['P']+24,409,24):
        pair=report['adjacent']
        try:
            row = solve(pair,p,digits)
        except (ValueError,ZeroDivisionError):
            half=solve(pair,p-12,digits)
            row=solve([pair[-1],half],p,digits)
            row['via']=p-12
        report['history'].append({k:v for k,v in row.items() if k not in ('levels_t','weights')})
        report['adjacent']=[pair[-1],row]
        tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(report,indent=2)+'\n')
        tmp.replace(path)

if __name__=='__main__':
    run(int(sys.argv[1]),'--validate' in sys.argv)
