"""E5 verifier. Independent column formula and original explicit Laguerre basis."""
import json
from pathlib import Path
from flint import arb as R,ctx
from modular_integer_verify import column,verify,parse

CASE = Path(__file__).resolve().parents[1]/'data/derived/einstein/joint.json'


def trace(d,j,n,l,r):
    # Reduced trace, paired orientation. j=0 applies also to unsplit scalars.
    p = R.pi()
    return n*(-p*(l+r)*(d-R(21)/4)).exp()*(p*(r-l)*j).cosh()


def extended(d,j,n,basis,derivative=False):
    result = column(d,j,n,basis,derivative)
    for l,r in [(R(1)/17,R(16)),(R(1)/17,R(8)),(R(1)/18,R(8)),(R(1)/8,R(1)/8)]:
        a = trace(d,j,n,l,r)*(l*r).sqrt()
        b = trace(d,j,n,1/l,1/r)
        result.append(R.pi()*((1/l+1/r)*b-(l+r)*a) if derivative else a-b)
    return result


def check_domain(data):
    ctx.dps = 820
    pts,r = parse(data,126)
    total = 0
    for d,j,n in pts:
        if j<0 or (j and n%2) or not d-r-j>=R(21)/4:
            raise ValueError('pairing or twist')
        if j and d+r<1024 and d+r-j<R(16)/3:
            total += n//2
    return total


def check(data):
    count = check_domain(data)
    return dict(verify(data,126,extended),strip_per_sign_at_least=count)


if __name__=='__main__':
    print(check(json.loads(CASE.read_text())))
