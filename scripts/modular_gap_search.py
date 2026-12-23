"""Propose supports only. Validate the resulting square equations separately."""
import argparse
import json
import time
from pathlib import Path
from flint import arb, ctx
import numpy as np
from scipy.optimize import linprog
from modular_spin_pilot import features, whiten
from modular_gap_verify import DEST


def vector(d,j,p,full):
    pi = arb.pi()
    t = d-arb(21)/4
    row = features(d,j,p)+[(pi*t/2).exp()-arb(4)/3*(-2*pi*t/3).exp()]
    if full:
        z = 2*pi*arb(3).sqrt()
        a = (-1)**j*((2*pi-z/2)*t).exp()
        row.extend([a*(1-z*t),a*((z*t)**2-2*z*t-1+(z*j)**2)])
    return row


def propose(p,full,den=12,twist=False):
    ctx.dps = 6*p+100
    q = (-2*arb.pi()).exp()
    rows = [[u-2*q*v+q*q*w for u,v,w in zip(
        vector(arb(0),0,p,full),vector(arb(1),1,p,full),
        vector(arb(2),0,p,full),strict=True)]]
    support = []
    for i in range(8*den,(p+16)*den+1):
        d = arb(i)/den
        cap = (4*i-21*den)//(4*den) if twist else (i-1)//den
        dist = (d-arb(21)/4).sqrt()-(arb(21)/4).sqrt()
        scale = (-2*arb.pi()*dist*dist).exp()
        # Affine in J² within parity. Keep both endpoints of each parity.
        for j in ([0,1,cap-1,cap] if full else [0,cap]):
            support.append([i,j*den])
            rows.append([(x*scale).mid() for x in vector(d,j,p,full)])
    table,_ = whiten(rows)
    opts = dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9)
    sol = linprog(np.ones(len(support)),A_eq=table[1:].T,b_eq=-table[0],
                  method='highs-ds',options=opts)
    out = dict(P=p,den=den,status=sol.message,grid=len(support))
    if sol.success:
        out['support'] = [support[i] for i in np.flatnonzero(sol.x>0)]
    return out


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('p',type=int,choices=[20,40,80])
    parser.add_argument('mode',choices=['thermal','full'])
    parser.add_argument('--output',type=Path,default=DEST)
    args = parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    path = args.output/f'{args.mode}-{args.p}.json'
    if path.exists():
        raise FileExistsError(path)
    start = time.monotonic()
    out = propose(args.p,args.mode=='full')
    with path.open('x') as f:
        f.write(json.dumps(out,indent=2)+'\n')
    print(path.name,out['status'],len(out.get('support',[])),round(time.monotonic()-start,3))
