"""Cross-check the two saved continuation histories and final spectra."""
from decimal import Decimal as D
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'
runs = [json.loads((root/f'tail-{d}.json').read_text()) for d in (240,320)]
for d,r in zip((240,320),runs,strict=True):
    if (r['c'],r['digits'])!=(64,d) or [s['P'] for s in r['history']]!=list(range(102,201,2)):
        raise ValueError('wrong run or missing order')
    if [s['P'] for s in r['adjacent']]!=[198,200]:
        raise ValueError('missing spectra')
    if any(x['gap']!=y['gap'] for x,y in zip(r['adjacent'],r['history'][-2:])):
        raise ValueError('inconsistent final gaps')
for lo,hi in zip(*(r['history'] for r in runs),strict=True):
    if not abs(D(lo['gap'])-D(hi['gap']))<D('1e-30'):
        raise ArithmeticError(('gap',lo['P']))
for lo,hi in zip(*(r['adjacent'] for r in runs),strict=True):
    for k in ('levels_t','weights'):
        if len(lo[k])!=lo['P']//2:
            raise ValueError('length')
        for a,b in zip(map(D,lo[k]),map(D,hi[k]),strict=True):
            if not (a>0 and b>0 and abs(a-b)<D('1e-30')*b):
                raise ArithmeticError((lo['P'],k))
print('50 paired numerical gaps, two final spectra passed. P=200',hi['gap'][:24])
