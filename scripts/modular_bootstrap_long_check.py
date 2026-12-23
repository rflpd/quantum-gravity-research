"""Check two numerical spectra and the registered six-point tail estimates."""
import json
import mpmath as mp
from modular_bootstrap_forecast import ROOT, fit


def audit(first,second):
    orders=list(range(264,409,24))
    for chain,digits in zip((first,second),(320,480)):
        if (chain['c'],chain['digits'])!=(64,digits):
            raise ValueError('settings')
        if [r['P'] for r in chain['history']]!=orders:
            raise ValueError('incomplete')
        if [r['P'] for r in chain['adjacent']]!=[384,408]:
            raise ValueError('wrong spectra')
        if any(a['gap']!=b['gap'] for a,b in zip(chain['history'][-2:],chain['adjacent'])):
            raise ValueError('mismatched history')
    tolerance=mp.mpf('1e-30')
    gaps={r['P']:r['gap'] for r in second['history']}
    if not all(mp.mpf(gaps[a])>mp.mpf(gaps[b]) for a,b in zip(orders,orders[1:])):
        raise ArithmeticError('nondecreasing thermal bound')
    for lo in first['history']:
        if abs(mp.mpf(lo['gap'])-mp.mpf(gaps[lo['P']]))>=tolerance:
            raise ArithmeticError('gap disagreement')
    for lo,hi in zip(first['adjacent'],second['adjacent']):
        for row in (lo,hi):
            levels = list(map(mp.mpf,row['levels_t']))
            if not all(x<y for x,y in zip(levels,levels[1:])):
                raise ArithmeticError('level ordering')
        for field in ('levels_t','weights'):
            if len(lo[field])!=lo['P']//2:
                raise ValueError('wrong length')
            for x,y in zip(map(mp.mpf,lo[field]),map(mp.mpf,hi[field]),strict=True):
                if not (x>0 and y>0 and abs(x-y)<tolerance*y):
                    raise ArithmeticError((field,lo['P']))
        if abs(mp.mpf(hi['gap'])-mp.mpf(hi['levels_t'][0])-mp.mpf('5.25'))>=tolerance:
            raise ArithmeticError('gap normalization')
    return gaps


def main():
    mp.mp.dps=60
    gaps=audit(*(json.loads((ROOT/f'long-{d}.json').read_text()) for d in (320,480)))
    fits={}
    values=[]
    for end in (384,408):
        limits={key:fit(gaps,end,s,24) for key,s in [('free',None),('half','0.5'),('one','1')]}
        values.append(mp.mpf(limits['free']['D']))
        spread=[mp.mpf(r['D']) for r in limits.values()]
        fits[str(end)]=dict(models=limits,spread=mp.nstr(max(spread)-min(spread),18))
    drift=abs(values[0]-values[1])
    passed=max(drift,*[abs(v-mp.mpf('8.086588')) for v in values])<mp.mpf('0.0000005')
    result=dict(fits=fits,drift=mp.nstr(drift,18),display_match=bool(passed))
    print(json.dumps(result,indent=2))
    (ROOT/'long-check.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
