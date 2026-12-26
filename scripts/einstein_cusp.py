"""E69–70. Modular null control and threshold response on Poisson lattices."""
from flint import arb as R, ctx
from einstein_links import heights, weights, response


def gaussian_tail(a, limit):
    """Two-sided sum over |n| > limit of exp(-a*n^2)."""
    b = limit+1
    return 2*(-a*b*b).exp()/(1-(-a*(2*b+1)).exp())


def null_control(offset, radius, limit=26):
    """Contract spins >22 before any comparison with zero."""
    ys = heights(offset)
    links = weights(ys, {0: 1})
    matrix = response(ys, links, limit**2+1)
    total, wrong, error = R(0), R(0), R(0)
    norm = 2*sum(abs(w) for _, w in links)
    for y, row in zip(ys, matrix, strict=True):
        a, b = R.pi()*y/radius**2, R.pi()*y*radius**2
        n = [(-a*k*k).exp() for k in range(limit+1)]
        m = [(-b*k*k).exp() for k in range(limit+1)]
        t = 4*sum(n[i]*m[k]*row[i*k] for i in range(1, limit+1)
                  for k in range((22//i)+1, limit+1))
        total += y.sqrt()*t
        wrong += t
        error += norm*(gaussian_tail(a, limit)*(1+(R.pi()/b).sqrt())
                       + gaussian_tail(b, limit)*(1+(R.pi()/a).sqrt()))
    if not (abs(total)+error < R('1e-42') and abs(wrong) > error):
        raise ArithmeticError((total, wrong, error))
    return abs(total)+error, abs(wrong)-error, norm


def analytic_bounds():
    """Outward enclosures of constants in the E69 comparison."""
    p = 2*R.pi()
    alpha = p*(R(21)/2).sqrt()
    x = R(23).sqrt()
    # CLM arithmetic bootstrap on Y>=.86
    z = (-p*R('.86')).exp()
    contraction = 2*z/(1-z)
    k_lower = (-p/4*R('.5').cosh()).exp()/2
    bound = 90/(k_lower-contraction)
    # First image versus all other terms at positive real quadrature nodes
    ratio = 8000*512*x**10*(-alpha*x/2).exp()
    mass = (alpha*x).exp()/(4096*x**13)
    # Ellipse with parameter 16 about a unit cell
    b = alpha/(2*R(72).sqrt())
    c = p*R('.23')
    r = (b-c).exp()
    h = R(1)/256
    peak = (alpha*R(72).sqrt()-49*b-23*c+alpha**2/(4*(2*c-b))
            +32*p*R('.327'))
    # Sum (23+l+2*(m+5)^2) r^l h^m
    poly = (73+r/(1-r)+20*h/(1-h)+2*h*(1+h)/(1-h)**2)/((1-r)*(1-h))
    err = 5*40000*peak.exp()*poly/16**144
    return bound, ratio, mass, err


def high_control(n, q, cutoff=22):
    """sqrt(y) times high square lattice at x=1/q, y=1/n^2."""
    if n < 1 or q < 1 or cutoff < 0:
        raise ValueError
    y = R(1)/n**2
    # Direct product grouped by residues. Remove both axes once.
    v = [(-R.pi()*y*k*k).exp() for k in range(7*n+1)]
    bins = [sum(v[r::q])-(r == 0) for r in range(q)]
    phase = [(2*R.pi()*r/q).cos() for r in range(q)]
    full = sum(u*w*phase[i*j % q] for i, u in enumerate(bins)
               for j, w in enumerate(bins))
    low = sum(v[i]*v[j]*phase[i*j % q] for i in range(1, min(cutoff, 7*n)+1)
              for j in range(1, min(cutoff//i, 7*n)+1))
    err = 2*y*gaussian_tail(R.pi()*y, 7*n)*(1+n)
    return 4*y*(full-low)+R(0, err.upper())


def scalar_check(limit=256):
    """Check the scalar slope against a direct sum with a proved tail."""
    phi = list(range(limit+1))
    mu = [1]*(limit+1)
    for d in range(2, limit+1):
        if phi[d] == d:
            for k in range(d, limit+1, d):
                phi[k] -= phi[k]//d
                mu[k] *= -1
            for k in range(d*d, limit+1, d*d):
                mu[k] = 0
    direct = sum(R(phi[k]-mu[k])/k**3 for k in range(1, limit+1))
    # 0 <= phi(k)-mu(k) <= k for k>1.
    factor = 34*R.pi()
    return (factor*(R(2).zeta()-1)/R(3).zeta(),
            factor*direct, factor*(direct+R(1)/limit))


if __name__ == "__main__":
    ctx.dps = 210
    for off in (0, 1):
        print('absolute upper, wrong lower, norm',
              *(x.str(9) for x in null_control(off, R(2+off)/2)), flush=True)
    ctx.dps = 60
    print('zeta, ratio, node, quadrature', *(v.str(9) for v in analytic_bounds()))
    print('cusp, lower, upper', *(v.str(9) for v in scalar_check()))
    for q in (1, 2, 3):
        print('q', q, *(high_control(n, q).str(10) for n in (64, 256, 1024)))
