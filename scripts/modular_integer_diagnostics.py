"""Out-of-sample S checks for one precommitted box, with independent vacuum."""
import hashlib
import json
from flint import arb as R, ctx
from modular_integer_verify import CASE, parse

SHA = 'a027ff4f6581a16f40084aa0b1c44eccd7fc85cbe7e1dccbbc4226068025acb5'


def diagnostic():
    raw = CASE.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError('expected frozen input 72caa07')
    ctx.dps = 540
    pts,r = parse(json.loads(raw))
    p = 2*R.pi()
    shift = R(21)/4
    delta = R(0,r.upper())

    def trace(y):
        vac = (1-(-p*y).exp())**2
        primaries = sum(n*(-p*y*(d+delta)).exp() for d,j,n in pts)
        return (vac+primaries)*(p*(y-1)*shift).exp()

    for i,k in ((2,3),(4,5)):
        b = R(i)/k
        a,c = trace(b),trace(1/b)/b
        diff = a-c
        yield dict(b=f'{i}/{k}',residual=diff.str(20),relative=(diff/(a+c)).str(20),
                   excludes_box=not diff.contains(0))


if __name__=='__main__':
    print(json.dumps(list(diagnostic()),indent=2))
