"""Produce a packet or verify with all infinitely many fixed atoms included."""
import json
import sys
from pathlib import Path
from flint import arb as R,ctx
from einstein_infinite import ROOT,added,low_error,temps,STOP
from einstein_joint_verify import extended,check_domain
from modular_integer_verify import verify

CASE = ROOT/'infinite.json'


def check(data,cut=STOP):
    if data.get('extension')!='paired-ceil-64-v1':
        raise ValueError('unknown series')
    check_domain(data)
    ctx.dps = 440
    rows = added(cut)
    # Added thermal S rows in the independent verifier include sqrt(l*r).
    fixed = [R(0,low_error().upper())]*122
    fixed += [x*(l*r).sqrt() for x,(l,r) in zip(rows,temps(),strict=True)]
    return verify(data,126,extended,fixed)


if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--search':
        from einstein_joint_search import solve
        ctx.dps = 440
        solve(Path(sys.argv[2]),added())
    else:
        print(check(json.loads((Path(sys.argv[1]) if len(sys.argv)>1 else CASE).read_text())))
