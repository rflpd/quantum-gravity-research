"""E60. Compare individual spin traces with the projected intervals of E59."""
from flint import arb as R, ctx
from einstein_packet import energy_tail, levels
from einstein_twist import projected, selfdual, budget


def probes():
    for k in range(29):
        yield R(7)/40, 1+R(k)/14
    yield R(21)/100, R(19)/10
    yield R(11)/50, R(46)/25
    yield R(33)/200, R(21)/10


def check(data, l, r):
    p = R.pi()
    a = 2*p*R(10.5).sqrt()
    vals = projected(l, r, 512, data, selfdual())
    masses, worst = {}, R(0)
    for (j, terms), target in zip(data.items(), vals, strict=True):
        rate = -p*(l+r)
        y = sum(c*(rate*d).exp() for d, c in terms)
        err = 64*(j+1)*(a*R(j).sqrt()).exp()*energy_tail(l+r)
        masses[j] = (y+R(0, err.upper()))*(-2*p*l*j).exp()
        delta = abs(masses[j]-target.mid())/target.rad()
        if not delta < 1:
            raise ArithmeticError((j, l, r, delta))
        worst = max(worst, delta.upper())
    return masses, worst


def run():
    data = {j: levels(j, 9) for j in range(23, 130)}
    for lo, hi, required in [(0, 1, 2), (1, R(7)/2, 3)]:
        counts = [sum(lo < d < hi for d, _ in data[j]) for j in range(45, 130)]
        if min(counts) < required:
            raise ArithmeticError('offsets')
        print('minimum nodes', min(counts))
    for i, (l, r) in enumerate(probes()):
        masses, worst = check(data, l, r)
        print(i, 'max fraction of radius', worst.str(8))
        if i == 29:
            for s, t in [(23, 82), (31, 99), (45, 74)]:
                ratio = sum(masses[j] for j in range(s, t+1))/budget(l, r)
                print(s, t, ratio.str(24))


if __name__ == '__main__':
    ctx.dps = 85
    run()
