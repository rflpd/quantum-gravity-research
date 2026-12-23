"""Reserved E8 diagonal test with total contribution for every spin."""
import hashlib
import json
from flint import arb as R,ctx
from einstein_infinite import sums,STOP
from einstein_infinite_check import CASE
from modular_integer_verify import parse
from einstein_tail import vacuum


def diagnostic(cut=STOP):
    raw = CASE.read_bytes()
    if hashlib.sha256(raw).hexdigest()!='a10c4d51b156bbab530095da85ec114f7408fe89a301c1f96d9715ea934e67ee':
        raise ValueError('expected frozen E8 packet')
    ctx.dps = 440
    pts,radius = parse(json.loads(raw),126)
    b = R(1)/16
    box = R(0,radius.upper())
    def finite(y):
        return vacuum(y,y)+sum(n*(-2*R.pi()*y*(d+box-R(21)/4)).exp() for d,j,n in pts)
    hot,cold = sums([(b,b),(1/b,1/b)],cut)
    core = finite(b)
    target = (finite(1/b)+cold)/b
    return core/target,hot/target,(core+hot)/target


if __name__=='__main__':
    print([x.str(15) for x in diagnostic()])
