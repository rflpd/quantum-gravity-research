"""Recover the scalar response functions and band boundary densities, E38."""
import json
from pathlib import Path
import sys

from flint import arb as R, arb_mat as M, ctx
from einstein_band_response import extend, run
from einstein_laplace import probes


def generate(filename, output):
    n = 225
    data = {}

    def save(name, raw, response):
        data[name] = [raw.str(90), [x.str(90) for x in response.entries()]]

    def inspect(Z, norm, t0, zg, l, L, g, norms):
        save('threshold', t0, Z)
        data['norm'] = norm.str(90)
        data['zg'] = zg.str(90)
        # At t=3 the continued exterior equals l or L, opposite to the
        # clearing density. Neither direct seed touches this edge.
        for j in range(3):
            row = M(1,3*n,[int(i==j) for i in range(3) for _ in range(n)])
            save('edge'+str(j), (row*l)[0,0], extend(row*L,0))

    def probe_family(size):
        for y, obs in probes(size, 25):
            yield y, obs

    def response(name, raw, P):
        save(str(name), raw, P)

    run(filename,n,probe_family,inspect=inspect,observe=response)
    with Path(output).open('x') as f:
        json.dump(data,f)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ctx.dps = 285
    generate(sys.argv[1],sys.argv[2])
