"""E63. Test rising opposite temperature at each spin with all rounding choices."""
from math import isqrt
from flint import arb as R, ctx
from einstein_packet import energy_tail, rule
from einstein_twist import projected, selfdual
from einstein_delay_probe import enclosed


def first(j, l, r, multiple=1):
    """First vacuum image alone at the prescribed nodes, or a denser control."""
    p = 2*R.pi()
    a, b = p*R(10.5).sqrt(), p*R(6.5).sqrt()

    def kernel(y):
        return (a*y).cosh()-(b*y).cosh()

    q = R(0)
    for m in range(9):
        n = multiple*(32+isqrt(1 << j.bit_length())+m*m)
        for u, w in rule(n, ctx.prec):
            s = m+u
            x = (j+s*s).sqrt()
            q += 4*w*kernel(x)*kernel(s)/x*(-p*(l*j+(l+r)*s*s)).exp()
    return q


def check(j, denominator=4, control=False, repair=False):
    D = (R(8)*j/21).sqrt()
    l, r, p = 1/(2*D), D/denominator, R.pi()
    M = 16*(j+1)
    z, = projected(l, r, M, [j], selfdual())
    terms = enclosed(j, 9)
    val = sum(c*(-p*(l+r)*d).exp() for d, c in terms)
    a = 2*p*R(10.5).sqrt()
    err = 64*(j+1)*(a*R(j).sqrt()).exp()*energy_tail(l+r)
    v = (val+R(0, err.upper()))*(-2*p*l*j).exp()
    q = first(j, l, r)
    if not (z > 0 and v > 0 and q > 0 and abs(v-z) > 0):
        raise ArithmeticError('inconclusive')
    print(j, denominator, 'radius', (z.rad()/z.mid()).str(7),
          'gap', ((v-z)/v).str(11), 'other terms', abs(v/q-1).str(6), flush=True)
    if j == 2047 and denominator == 4 and not abs(v/q-1) < R('1e-160'):
        raise ArithmeticError('review interval')
    if control:
        f = first(j, l, r, 4)
        if not z.contains(f):
            raise ArithmeticError('first-image control')
        print('dense first image fraction of radius', (abs(z.mid()-f)/z.rad()).str(7))
    if repair:
        new = enclosed(j, 9, factor=8)
        total = sum(c*(-p*(l+r)*d).exp() for d, c in new)
        updated = (total+R(0, err.upper()))*(-2*p*l*j).exp()
        fraction = abs(updated-z.mid())/z.rad()
        print('E65 radius fraction', fraction.str(9), flush=True)
        if not fraction < 1:
            raise ArithmeticError('dense interval')
    return (v-z)/v


if __name__ == '__main__':
    for spin, digits in ((1023, 240), (2047, 345), (4095, 460), (3071, 395)):
        ctx.dps = digits
        check(spin, 5 if spin == 3071 else 4, control=spin != 3071, repair=True)
        if spin == 1023:
            check(spin, 8, repair=True)
