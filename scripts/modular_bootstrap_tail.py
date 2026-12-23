"""Continue from P=100 with resumable adjacent-pair checkpoints."""
import json
import sys
from flint import arb, ctx
from modular_bootstrap_fast import ROOT, predict, refine


def run(limit, digits, holdout=False):
    if limit % 2 or limit < 102:
        raise ValueError('expected even order above 100')
    ctx.dps = digits + 30
    path = ROOT / f'tail-{digits}.json'
    if holdout:
        if (digits,limit)!=(320,240) or not (ROOT/'forecast-p200.json').is_file():
            raise ValueError('expected frozen forecast and registered run')
        path = ROOT/'holdout-320.json'
    if path.exists():
        report = json.loads(path.read_text())
        if report['digits'] != digits or report['c'] != 64:
            raise ValueError('unexpected checkpoint')
    elif holdout:
        report = json.loads((ROOT/'tail-320.json').read_text())
        if report['adjacent'][-1]['P']!=200:
            raise ValueError('expected P200')
        report['history'] = []
    else:
        pair = json.loads((ROOT/'high-p100.json').read_text())['selected'][-1]
        # P98 is absent from the stored sparse series. Rebuild the adjacent seeds.
        from modular_bootstrap_fast import extend
        seeds = extend(64,160,100)['chain'][-2:]
        if abs(arb(seeds[-1]['gap']) - arb(pair['high']['gap'])) > arb('1e-30'):
            raise ArithmeticError('seed mismatch')
        report = dict(c=64,digits=digits,guard_digits=30,adjacent=seeds,history=[])
    levels = [list(map(arb,row['levels_t'])) for row in report['adjacent']]
    for p in range(report['adjacent'][-1]['P']+2,limit+1,2):
        ts,ws,it,res = refine(64,predict(levels[-1],levels[-2]))
        levels = [levels[-1],ts]
        def fmt(v):
            return v.mid().str(digits,radius=False)
        info = dict(P=p,gap=fmt(ts[0]+arb(63)/12),steps=it,residual=str(res.str(8)))
        report['history'].append(info)
        current = dict(**info,levels_t=list(map(fmt,ts)),weights=list(map(fmt,ws)))
        report['adjacent'] = [report['adjacent'][-1],current]
        temp = path.with_suffix('.tmp')
        temp.write_text(json.dumps(report,indent=2)+'\n')
        temp.replace(path)
        if p%10==0:
            print(digits,p,info['gap'][:24],it,flush=True)


if __name__=='__main__':
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3:]==['--holdout'])
