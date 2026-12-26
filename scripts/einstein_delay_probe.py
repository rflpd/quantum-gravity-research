"""E62. Reuse E60 enclosures, allowing every perturbation of at most two copies."""
from functools import partial
from math import isqrt
from flint import arb as R, ctx
from einstein_delay import samples
from einstein_packet_cost import aggregate, inspect
from einstein_packet_probe import check, probes


def enclosed(j, stop, factor=1):
    n0 = 32+factor*isqrt(1 << j.bit_length())
    return [(d, c+R(0, 2)) for m in range(stop) for d, c in samples(j, m, n0+m*m)]


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--factor', type=int, choices=(1, 8), default=1)
    generate = partial(enclosed, factor=parser.parse_args().factor)
    ctx.dps = 85
    data = {j: generate(j, 9) for j in range(23, 130)}
    out = [check(data, l, r)[1] for l, r in probes()]
    print(len(data)*len(out), 'worst interval fraction', max(out).str(10), flush=True)
    inspect(aggregate(generate=generate))
