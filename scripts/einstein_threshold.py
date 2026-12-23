"""Shifted BTZ pilot. Search statuses are never certificates."""
import argparse
import json
from pathlib import Path
import time
from flint import arb,ctx
import modular_spin_pilot as spin
from modular_gap_verify import DEST,check
from modular_spin_verify import check as scheck
from modular_integer_verify import CASE,parse

ROOT = DEST.parent/'einstein'


def audit():
    for p in (20,40,80):
        for path in (spin.ROOT/f'control-{p}-12.json',DEST/f'thermal-{p}.json',DEST/f'full-{p}.json'):
            data = json.loads(path.read_text())
            den = data['den']
            twists = [d-abs(j) for d,j in data['support']]
            print(path.name,len(twists),sum(4*x<21*den for x in twists),min(twists),den)
    ctx.dps = 500
    pts,r = parse(json.loads(CASE.read_text()))
    z = [d-abs(j)+arb(0,r.upper()) for d,j,n in pts]
    if any((v-arb(21)/4).contains(0) for v in z):
        raise ValueError('boundary')
    print('integer',len(z),sum(x<arb(21)/4 for x in z),min(z).str(18))


def grid(p,den,restricted,relax):
    if den%4 or restricted or relax:
        raise ValueError('unexpected grid')
    return [(i,j*den) for i in range(8*den,(p+16)*den+1)
            for j in (0,(4*i-21*den)//(4*den))]


def validate(data,mode):
    den = data['den']
    if any(4*(d-abs(j))<21*den for d,j in data['support']):
        raise ValueError('censored atom')
    if mode=='S':
        result = scheck(data)
        del result['self_dual_weights']
        return result
    return check(data,'full')


def trial(p,den,mode):
    if mode=='S':
        return spin.trial(p,den,False,grid_fn=grid)
    from modular_gap_search import propose
    return propose(p,True,den,twist=True)


def paired(path):
    from modular_integer_verify import verify
    data = json.loads(path.read_text())
    ctx.dps = 820
    pts,r = parse(data)
    twist = min(d-abs(j)-r for d,j,n in pts)
    if not twist>=arb(21)/4 or any(j<0 or (j and n%2) for d,j,n in pts):
        raise ValueError('twist or pairing')
    return dict(verify(data),twist_lower=twist.str(25))


if __name__=='__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode',choices=['S','ST','audit','paired'])
    ap.add_argument('p',nargs='?',type=int,choices=[20,40,80])
    ap.add_argument('--den',type=int,default=12)
    ap.add_argument('--output',type=Path,default=ROOT)
    ap.add_argument('--verify',action='store_true')
    args = ap.parse_args()
    if args.mode=='audit':
        audit()
    elif args.mode=='paired':
        path = args.output/'paired.json'
        if not args.verify:
            from modular_integer_search import solve
            solve(path,args.output/'ST-80-12.json',paired=True)
        print(paired(path))
    else:
        start = time.monotonic()
        path = args.output/f'{args.mode}-{args.p}-{args.den}.json'
        if not args.verify:
            path.parent.mkdir(parents=True,exist_ok=True)
            if path.exists():
                raise FileExistsError(path)
            data = trial(args.p,args.den,args.mode)
            with path.open('x') as fp:
                json.dump(data,fp,indent=2)
                fp.write('\n')
        data = json.loads(path.read_text())
        print(path.name,{k:v for k,v in data.items() if k not in ('support','coeff')},flush=True)
        if 'support' in data:
            print(validate(data,args.mode))
        print('seconds',time.monotonic()-start)
