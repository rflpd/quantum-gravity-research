"""E74–76. Enclose a forced finite part of the cusp expansion using Arb."""
from flint import acb as C, arb as R, ctx
from einstein_low_spin import selfdual


def kernel(x, r=0):
    """K_ir(x) with the common exponential removed."""
    return (C(x).bessel_k(C(0, r))*x.exp()).real


def term(j, u, bound, alpha, beta):
    root = R(j).sqrt()
    a, b = root*(u/2).cosh(), root*(u/2).sinh()
    if bound:
        return 8000*R(j).sqrt()+8*alpha**2*j*u.cosh()*(alpha*(a+b)/2).exp()
    return 2*((alpha*a).cosh()-(beta*a).cosh())*((alpha*b).cosh()-(beta*b).cosh())


def vacuum_continuum(y):
    """Normalized MWK contribution to the spin-one Hecke minus wave signal."""
    if not y >= 5:
        raise ValueError("outside tail proof")
    x = 2*R.pi()*y
    alpha, beta = (2*R.pi()*(R(k)/2).sqrt() for k in (21, 13))
    h = R(2).log()
    # Signed central value from the first image. Integrate the error
    # envelope separately and split at the absolute-value crease.
    def segment(lo, hi, sign, bound):
        def f(v, analytic):
            response = (term(1, v+h, bound, alpha, beta)+term(1, sign*(v-h), bound, alpha, beta)
                        + (1 if bound else -1)*term(2, v, bound, alpha, beta))
            return ((1-v.cosh())*x).exp()*response
        return C.integral(f, lo, hi, abs_tol=R('1e-12'), rel_tol=R('1e-25')).real

    central, err = (segment(0, h, -1, flag)+segment(h, 3, 1, flag)
                    for flag in (False, True))
    rate = x-13
    tail = 3*10**5*(10/rate+1/rate**2)*(x-10*rate).exp()
    div = kernel(x)
    if not (div > 0 and err > 0 and central.is_finite()):
        raise ArithmeticError('integral')
    return central/div, (err+tail)/div


def primary_budget(y):
    """Bounds on subtracted spin one and added spin two after normalizing."""
    if not y >= 5:
        raise ValueError("gap monotonicity")
    p, g = 2*R.pi(), R(11)/4
    x = p*y
    w = (g*g-1).sqrt()
    scale = selfdual()*(p*g).exp()/(2*kernel(x))
    a, b = (5*g-3*w)/4, (5*g+3*w)/4
    return scale*((x*(1-a)).exp()+(x*(1-b)).exp()), scale*(x*(1-g/2)).exp()


def signal(y):
    mid, err = vacuum_continuum(y)
    sub, add = primary_budget(y)
    return mid, err, sub, add, (mid-err-sub).lower(), (mid+err+add).upper()


def wave_bound(theta):
    """Uniform bound on sqrt(y) times all absolute thermal masses at y*cos theta."""
    if not (0 < theta < R.pi()/2):
        raise ValueError("time outside strip")
    p = 2*R.pi()
    b = theta.cos()
    low = R(3).sqrt()/2*b
    fixed = selfdual()
    primary = ((p*R(21)/(4*low)).exp()+fixed)/(low*b).sqrt()
    lattice = 6*(2+1/low.sqrt())/b.sqrt()
    def completion(share, power):
        geometric = (-p*share*low).exp()
        return ((p*R(21)*power/(4*(1-share)*low)).exp()
                * (1+geometric)/(1-geometric)/(2*b*share).sqrt())
    # The q>=2 and continued part are bounded with 3/4 of the first exponent.
    return primary+lattice+2*completion(R('.02'), 1)+9000*completion(R('.2'), R(9)/16)


def spectral_error(y, r, theta):
    """Normalized omitted spectral tail for real frequencies above r."""
    if not (y >= 2 and r >= 2 and theta*r >= 2):
        raise ValueError('outside trace estimate')
    x = 2*R.pi()*y
    return 12*wave_bound(theta)*R(r+1).sqrt()*(x-theta*r).exp()/kernel(x)


WINDOWS = ((12, 145, '1'), (10, 130, '1'), (16, 170, '1'),
           (7, 99, '1'), (8, 120, '1'), (80, 500, '1.3'),
           (160, 920, '1.3'), (100, 620, '1.3'), (240, 1350, '1.3'))


def window(height, limit, angle):
    y = R(height)
    *_, lo, hi = signal(y)
    err = spectral_error(y, limit, R(angle))
    if not (err > 0 and err.is_finite()):
        raise ArithmeticError('spectral tail')
    return lo, hi, err, (lo-err).lower(), (hi+err).upper()


def comparison():
    """Relative error before the turning point for r<=120."""
    p = 2*R.pi()
    x, z = 8*p, 80*p
    # For x<r<=120, exp(-r + r^2/z) decreases in r.
    return (R(1).exp()*(R.pi()/(2*R(1).cos())).sqrt()
            * (x*x/z-x*R(1).cos()).exp())


if __name__ == '__main__':
    ctx.dps = 180
    print('y R angle full_lower full_upper tail partial_lower partial_upper')
    for line in WINDOWS:
        print(*line, *(v.str(10) for v in window(*line)))
    print('comparison', comparison().str(10))
