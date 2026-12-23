"""Compare the precommitted E5 box against two unused equations."""
import hashlib
import json
from flint import arb as R,ctx
from einstein_joint_verify import CASE,parse,trace
from einstein_tail import vacuum


def probes():
    ctx.dps = 530
    raw = CASE.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='57f3f769884df5796cb5d3f6156e933297a1febcb3846971cc0ad40999ea70c7':
        raise ValueError('expected frozen a18ca50 packet')
    pts,radius = parse(json.loads(raw),126)
    box = R(0,radius.upper())
    def z(l,r):
        return vacuum(l,r)+sum(trace(d+box,j,n,l,r) for d,j,n in pts)
    for l,r in [(R(1)/17,R(12)),(R(1)/10,R(1)/10)]:
        a = z(l,r)
        b = z(1/l,1/r)/(l*r).sqrt()
        yield a,b


if __name__=='__main__':
    for a,b in probes():
        print('residual',(a-b).str(12),'ratio',(a/b).str(12),'relative',((a-b)/(a+b)).str(12))
