"""E57. Population ceilings from unequal chiral temperatures and bin exclusions."""
import json

from flint import arb as R, ctx

from einstein_balance import parity
from einstein_low_spin import selfdual
from einstein_prefix import ROOT, SHIFT, bounds, control, real, sizes, totals
from einstein_rank import thermal
from einstein_tail import vacuum


def budget(l, r):
    """Upper bound for the unnormalized primary trace at l,r."""
    if not 0 < l <= r:
        raise ValueError('chiral temperatures')
    dual = vacuum(1/l, 1/r) + thermal(1/r, selfdual())
    return dual/(l*r).sqrt()-vacuum(l, r)


def cap(l, r, j, t):
    """For either chosen sign, bound copies at signed spin ≥ j and energy ≤ t."""
    if type(j) is not int or j < 0 or not t >= j:
        raise ValueError('region')
    return budget(l, r)*(R.pi()*((l+r)*t-(r-l)*j)).exp()


def displacement(l, r, j, t, copies):
    """Cost of keeping the entire group with a fixed spin or a fixed energy ceiling."""
    z = copies/cap(l, r, j, t)
    return z, z.log()/(R.pi()*(l+r)), z.log()/(R.pi()*(r-l))


def ratios(which):
    groups = []
    for x, j, c in json.loads((ROOT/f'{which}.json').read_text()):
        if j != 20 and j < 84:
            continue
        if c%2 or c <= 0:
            raise ValueError('pair count')
        t = R(x)+R('1e-220')
        l, r = (R(7)/20, R(17)/10) if j == 20 else (R(7)/40, R(9)/4)
        groups.append((j, *displacement(l, r, j, t, c//2)))
    return groups


def parity_ratio(N, counts):
    """All listed copies may move to the top of their bins. Ignore all even spins."""
    b = R(11)/16
    upper = parity([], b)[-1]
    weight = sum(c*(-2*R.pi()*(real(SHIFT)+b*real(bounds(N, i, j)[1]))).exp()
                 for (i, j), c in counts.items() if j%2)
    return weight/upper


def check():
    A, B = R(7)/20, R(17)/10
    C, D = R(7)/40, R(9)/4
    for l, r, j, t, limit in ((A, B, 20, 22, '5.463e49'),
                              (C, D, 84, 86, '1.047e91'),
                              (C, D, 87, 89, '2.834e92')):
        z = cap(l, r, j, R(t))
        if not 0 < z < R(limit):
            raise ArithmeticError('ceiling')
        print('cap', j, t, z.str(12))
    for case in ('oriented-88', 'oriented-90', 'mixed-88', 'mixed-89', 'mixed-90'):
        data = ratios(case)
        if [j == 20 for j, *_ in data] != ([True, False] if case.startswith('oriented') else [False]):
            raise ArithmeticError('support')
        for j, ratio, energy, spin in data:
            a, b, c = ('60000', '1.71', '2.59') if j == 20 else ('9e25', '7.85', '9.17')
            if not (ratio > R(a) and energy > R(b) and spin > R(c)):
                raise ArithmeticError('displacement')
            print(case, j, ratio.str(10), energy.str(10), spin.str(10))


def replay(N):
    for case in (88, 90):
        data = control(N, case)
        scores = totals(N, data)
        odds = parity_ratio(N, data)
        box = cap(R(7)/20, R(17)/10, 20, R(22))
        copies = sum(c for (i, j), c in data.items() if j >= 20 and bounds(N, i, j)[1] <= 22)
        if not (min(scores.values()) >= 0 and odds > R('1.20') and copies > 12000*box):
            raise ArithmeticError('prefix result')
        print(N, case, len(scores), len(data), min(scores.values())/sizes(N)[1],
              odds.str(10), (copies/box).str(10), flush=True)


if __name__ == '__main__':
    ctx.dps = 120
    check()
    for order in (25, 27):
        replay(order)
