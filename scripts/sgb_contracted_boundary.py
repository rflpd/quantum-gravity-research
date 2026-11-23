"""Horizon profiles using radial contraction and explicit angular product jets."""
import mpmath as mp
from sgb_factored_infinity import layout, size
from sgb_spectral_precision_audit import polynomial_jets
from sgb_native_horizon import K


def add(*terms):
    return [mp.fsum(values) for values in zip(*terms)]


def scale(v, c):
    return [c*x for x in v]


def product(v, w):
    return [v[0]*w[0], v[1]*w[0]+v[0]*w[1],
            v[2]*w[0]+2*v[1]*w[1]+v[0]*w[2]]


def derivatives(fn, u):
    return [fn(u), mp.diff(fn, u), mp.diff(fn, u, 2)]


class BoundaryProfiles:
    """Precision-local cache: instantiate inside each mp.workdps context."""

    def __init__(self, parameters, n, lmax, p, a, root):
        if len(parameters) != size(n, lmax):
            raise ValueError('Wrong parameter count')
        self.precision = mp.mp.prec
        self.a, self.root, self.lmax = a, root, lmax
        x = p/root
        radial = polynomial_jets(2*x-1, n-1, 'chebyshev')
        self.blocks = []
        offset = 1
        for (nr, na), power in zip(layout(n, lmax), (2, 1, 2, 2)):
            values, slopes = [], []
            for j in range(na):
                b = mp.fsum(mp.mpf(parameters[offset+i*na+j])*radial[i][0] for i in range(nr))
                bx = mp.fsum(mp.mpf(parameters[offset+i*na+j])*2*radial[i][1] for i in range(nr))
                values.append(x**power*b)
                slopes.append(-x*x/p*(power*x**(power-1)*b+x**power*bx))
            self.blocks.append((values, slopes))
            offset += nr*na
        c = mp.mpf(parameters[0])
        self.blocks[0][0][0] -= c/root
        self.blocks[0][1][0] += c/root**2
        self.blocks[1][0][0] -= c/2
        self.blocks[2][0][0] += c*(1-1/root)
        self.blocks[2][1][0] += c/root**2
        self.reference = tuple(v[0] for v in self.quantities(mp.mpf(0)))

    def quantities(self, u):
        angular = polynomial_jets(u, self.lmax, 'legendre')
        fields = [[[mp.fsum(c*angular[2*j][d] for j, c in enumerate(coeffs))
                    for d in range(3)] for coeffs in block] for block in self.blocks]
        axis = [1-u*u, -2*u, mp.mpf(-2)]
        fields[3] = [add(c, product(axis, e)) for c, e in zip(fields[2], fields[3])]
        (h1, r1), (h2, r2), (h3, _), (h4, r4) = fields
        a, p = self.a, self.root
        k = derivatives(lambda v: K(a, p, v), u)
        kr = derivatives(lambda v: mp.diff(lambda r: K(a, r, v), p), u)
        combo = add(scale(h2, 2), scale(h4, -1))
        null = add(scale(h1, -1), product(k, combo))
        a1 = add(scale(r1, -1), product(kr, combo), product(k, add(scale(r2, 2), scale(r4, -1))))
        inva0 = derivatives(lambda v: 2*p*p/((p*p+a*a*v*v)*(p-1)), u)
        kappa = scale(add(product(inva0, a1), scale(h3, -1)), (p-1)/(4*p))
        return null, kappa, add(h2, scale(h4, -1))

    def profiles(self, u):
        if mp.mp.prec != self.precision:
            raise ValueError('Rebuild boundary cache after precision changes')
        a, p = self.a, self.root
        null, kappa, omega = self.quantities(u)
        kappa[0] -= self.reference[1]
        slope = product([2*(p*p+a*a*u*u)/p, 4*a*a*u/p, 4*a*a/p], kappa)
        e = scale(omega, -1)
        e[0] += self.reference[2]
        k = derivatives(lambda v: K(a, p, v), u)
        kr = derivatives(lambda v: mp.diff(lambda r: K(a, r, v), p), u)
        return null, slope, (e, scale(product(k, e), 2), scale(product(kr, e), 2)), self.reference
