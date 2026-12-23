"""Run two separate precision chains and validate strict upper bounds at selected orders."""
from concurrent.futures import ProcessPoolExecutor
from decimal import Decimal
import json
import sys
from modular_bootstrap_fast import ROOT, extend
from modular_bootstrap_certificate import certify


def run(limit):
    precisions = [max(160,limit+60),max(240,limit*3//2+90)]
    with ProcessPoolExecutor(max_workers=2) as workers:
        jobs = [workers.submit(extend,64,d,limit) for d in precisions]
        chains = [j.result()['chain'] for j in jobs]
    selected = []
    for low, high in zip(*chains,strict=True):
        p = high['P']
        if p<=12:
            continue
        for field in ('levels_t','weights'):
            for x,y in zip(low[field],high[field],strict=True):
                if min(Decimal(x),Decimal(y))<=0 or abs(Decimal(x)-Decimal(y))>Decimal('1e-30')*Decimal(y):
                    raise ArithmeticError((p,field,x,y))
        if abs(Decimal(low['gap'])-Decimal(high['gap']))>Decimal('1e-30'):
            raise ArithmeticError((p,'gap'))
        if p%20==0 or p==limit:
            selected.append(dict(low=low,high=high))
    report = dict(c=64,precisions=precisions,guard_digits=30,selected=selected)
    dest = ROOT/f'high-p{limit}.json'
    dest.write_text(json.dumps(report,indent=2)+'\n')
    for case in selected:
        row = case['high']
        case['certificate'] = certify(64,row,max(240,7*row['P']))
        print(case['certificate'],flush=True)
    dest.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    run(int(sys.argv[1]))
