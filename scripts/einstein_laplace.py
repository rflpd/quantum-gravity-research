"""CLM scalar Laplace probes for a protected high cutoff, E34."""
from pathlib import Path
import sys
import json
from flint import arb as R,ctx
from einstein_band_response import run


def probes(n, stop=21):
    for y in range(12,stop):
        p = 2*R.pi()*y
        # ∫_3^∞ exp(-p(t-3)) b_{0,n}(t) dt/t
        obs = [(R.pi()/p).sqrt()*(3*p).sqrt().erfc()*(3*p).exp(), 1/p]
        for k in range(2,n):
            obs.append((R(3)**(k-1)+(k-1)*obs[-1])/p)
        yield y,obs


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.dps = 285
    saved = {}
    def collect(y,base,edge,polys):
        saved[y] = dict(base=base.str(40), edge=edge.str(40),
                        polys=[[c.str(40) for c in p.coeffs()] for p in polys])
    run(sys.argv[1],225,probes,collect)
    with Path(sys.argv[2]).open("x") as f:
        json.dump(saved,f)


if __name__ == '__main__':
    main()
