"""Compare independent-order continuation against known calibration cases."""
from decimal import Decimal as D
from concurrent.futures import ProcessPoolExecutor
import json
from modular_bootstrap_fast import ROOT, extend


def run(c):
    first,second = [extend(c,d,80)['chain'] for d in (130,200)]
    points=[]
    for lo,hi in zip(first,second,strict=True):
        p = lo['P']
        if p<=12:
            continue
        if abs(D(lo['gap'])-D(hi['gap']))>=D('1e-30'):
            raise ArithmeticError(('disagreement',c,p))
        if p%20==0:
            points.append(dict(P=p, gap=hi['gap'][:32]))
    errors = [D(r['gap']) - (1 if c==4 else 2) for r in points]
    if not all(x>y>0 for x,y in zip(errors,errors[1:])):
        raise ArithmeticError(('calibration',c,errors))
    return dict(c=c,points=points,errors=list(map(str,errors)))


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(run,(4,12)))
    print(rows)
    (ROOT/'anchors-p80.json').write_text(json.dumps(rows,indent=2)+'\n')
