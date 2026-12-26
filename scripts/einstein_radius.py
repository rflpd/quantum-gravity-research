"""E72. Necessary density relation for arbitrary signed circle mixtures."""
from flint import arb as R, ctx


def envelope(j, t):
    """Return the increasing leading term and the increasing error bound."""
    if j < 1 or not (t >= j):
        raise ValueError("energy below spin")
    alpha = 2*R.pi()*(R(21)/2).sqrt()
    beta = 2*R.pi()*(R(13)/2).sqrt()
    x, s = ((t+j)/2).sqrt(), ((t-j)/2).sqrt()

    def diff(v):
        return (alpha*v).cosh()-(beta*v).cosh()

    lead = 2*diff(x)*diff(s)
    tail = 8000*R(j).sqrt()+8*alpha**2*t*(alpha*(x+s)/2).exp()
    return lead, tail


def density(j, t):
    """Signed MWK coefficient relative to dt/sqrt(t^2-j^2)."""
    lead, tail = envelope(j, t)
    return lead+R(0, tail.upper())


def energy(j, r):
    """j*cosh(log r), with r positive."""
    return j*(r+1/r)/2


def contrast(r):
    """r=exp(v), for the two inverse images log(2) +/- v."""
    if not (1 <= r < 2):
        raise ValueError("extra branch or invalid offset")
    a = density(1, energy(1, 2*r))
    b = density(1, energy(1, 2/r))
    c = density(2, energy(2, r))
    return a, b, c, a+b-c


def strip(r):
    """Lower bound throughout exp(v) in [1,r], by monotonicity."""
    if not (1 < r < 2):
        raise ValueError("outside two-branch regime")
    low, _ = envelope(1, energy(1, 2/r))
    _, error = envelope(1, energy(1, 2*r))
    first = low-error
    second = density(2, energy(2, r))
    return first.lower(), second.upper(), (2*first-second).lower()


def large_contrast(a):
    """Scaled M2 - M1 - M1, with a=sqrt(2 exp(v))>2. Raise dps for large a."""
    if not a > 2:
        raise ValueError("use v > log 2")
    r = a*a/2
    c = R.pi()*((R(21)/2).sqrt()+(R(13)/2).sqrt())
    d = R.pi()*((R(21)/2).sqrt()-(R(13)/2).sqrt())
    gap = density(2, energy(2, r))-density(1, energy(1, 2*r))-density(1, energy(1, r/2))
    return gap*a**2/(c*a).cosh(), -3*d**2


if __name__ == '__main__':
    ctx.dps = 70
    for r in (R(1), R(101)/100):
        print('r, first, second, edge, discrepancy')
        print(*(z.str(12) for z in (r, *contrast(r))))
    print('strip lower, upper, difference', *(v.str(11) for v in strip(R(101)/100)))
    ctx.dps = 190
    for a in (6, 30, 120):
        print('A, scaled difference, limit', a, *(v.str(10) for v in large_contrast(R(a))))
