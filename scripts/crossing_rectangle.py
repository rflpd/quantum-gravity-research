"""Rational checks for the crossing rectangle note. No spectrum is assumed."""
from fractions import Fraction as Q
from math import factorial, isqrt


def check_constants():
    """Check sufficient inequalities using 3.14 < pi < 22/7."""
    def require(value):
        if not value:
            raise ArithmeticError('insufficient margin')

    # Positive Taylor terms and a geometric upper bound on the tail.
    def exp_bounds(x):
        s = sum(x**k / factorial(k) for k in range(101))
        return s, s + x**101 / factorial(101) / (1 - x / 102)

    p_min, p_max = Q(628, 100), Q(44, 7)
    require(exp_bounds(Q(11, 16))[1] < 2)  # 33/48
    require(exp_bounds(Q(7, 10))[0] > 2)
    require(exp_bounds(p_min * Q(11, 4) * Q(7, 12))[0] > 4)
    require(exp_bounds(p_min * Q(19, 20))[0] > 100)
    require(exp_bounds(p_min * Q(21, 4) * Q(19, 20))[0] * Q(99, 100)**2 > 2**44)

    # The other variable stays real in each ellipse argument.
    def axes(rho, half_width):
        return (half_width*(rho+Q(1, rho))/2, half_width*(rho-Q(1, rho))/2)

    x, y = Q(1, 10), Q(1, 20)
    ax, bx = axes(4, x)
    ay, by = axes(5, y)
    for lo, hi, imag in [(1-y-bx, 1+y+bx, ax), (1-ay, 1+ay, x+by)]:
        require(lo > Q(3, 4) and hi < Q(4, 3) and lo > imag)
        require(hi / (hi**2 + imag**2) > Q(3, 4))
    require((2**67 + 2**66) * Q(7, 3) < 2**(25+44))

    # Real extrema at the rectangle corners or x=0.
    require(Q(105, 100) / (Q(105, 100)**2 + Q(1, 10)**2) > Q(94, 100))
    require(Q(20, 19) < Q(11, 10))
    require(2 * p_min * Q(19, 100) > 2 * Q(7, 10))
    require(Q(3, 2) * p_max < 14 * Q(11, 16))
    require((1 + Q(11, 10)) * (1 + Q(11, 10)*p_max) * 2**22 < 2**27)


def uniform_bound(n, node_error):
    """Supremum bound on |S defect| / 2**44 given the heat cap and grid."""
    if type(n) is not int or n < 2 or not isinstance(node_error, (int, Q)) or node_error < 0:
        raise ValueError('need n >= 2 and a nonnegative rational node error')
    # Round the operator norm up to an integer for fully rational output.
    norm = 1 + isqrt(2*n - 2)
    def error(rho):
        return Q(4 * 2**25, (rho-1)*rho**(n-1))
    return error(4) + norm*error(5) + norm**2*node_error


if __name__ == '__main__':
    check_constants()
    for size in (24, 32, 40, 48, 64):
        upper = uniform_bound(size, Q(2**29, 4**size))
        print(size, 'approx.', format(float(upper), '.6g'), 'exact', upper)
