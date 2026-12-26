"""E68. Finite control of reconstruction from high spin with the self-dual lattice."""
from math import gcd
from flint import arb as R, ctx


def interpolation(k, x):
    """Doubled real part of positive modes plus the constant term."""
    m = 2*k+1
    for b in range(m):
        t = R(b)/m
        a = (1+2*sum((2*j*R.pi()*(x-t)).cos() for j in range(1, k+1)))/m
        yield t, m//gcd(m, b), a


def orbit(X, Y, n):
    t = n+X
    return -t/(t*t+Y*Y), Y/(t*t+Y*Y)


def lattice(x, y, cutoff, low=-1):
    """Enclose the trace of the square lattice above a fixed absolute spin."""
    rate = R.pi()*y
    a = [(-rate*i*i).exp() for i in range(cutoff+1)]
    c = [R(1), (2*R.pi()*x).cos()]
    while len(c) <= cutoff*cutoff:
        i = len(c)
        c.append((2*i*R.pi()*x).cos() if i % 16 < 2 else 2*c[1]*c[-1]-c[-2])
    out = 1+4*sum(a[1:]) if low < 0 else R(0)
    for i in range(1, cutoff+1):
        out += 4*a[i]*sum(a[j]*c[i*j] for j in range(1, cutoff+1) if i*j > low)
    # Union of two coordinate tails, integral bound for the other coordinate.
    m = cutoff+1
    tail = 4*(-rate*m*m).exp()/(1-(-rate*(2*m+1)).exp())*(1+1/y.sqrt())
    return y.sqrt()*(out+R(0, tail.upper()))


def control(n=18, k=2):
    X, Y = R(1)/7, R(5)/4
    x, y = orbit(X, Y, n)
    target = lattice(X, Y, 12)
    vals = list(interpolation(k, x))
    recovered = lattice(x, y, 6*n, k)
    error = R(0)
    for t, q, a in vals:
        h = 1/(q*q*y)
        recovered += a*(h.sqrt()-lattice(t, y, 6*n, k))
        r = (-R.pi()*h).exp()
        error += abs(a)*h.sqrt()*((1+2*r/(1-r))**2-1)
    if not abs(recovered-target) < error:
        raise ArithmeticError('reconstruction')
    return target, recovered, error


if __name__ == '__main__':
    ctx.dps = 90
    print(*(z.str(22) for z in control()))
