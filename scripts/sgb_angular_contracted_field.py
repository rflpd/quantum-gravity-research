"""Precision-local angular contraction for repeated native radial evaluation."""
import mpmath as mp
from sgb_factored_infinity import layout, size
from sgb_spectral_precision_audit import polynomial_jets


class AngularField:
    def __init__(self, parameters, n, lmax, p, u):
        if len(parameters) != size(n, lmax):
            raise ValueError('Wrong parameter count')
        self.precision = mp.mp.prec
        self.n, self.p, self.u = n, mp.mpf(p), mp.mpf(u)
        self.c = mp.mpf(parameters[0])
        angular = polynomial_jets(self.u, lmax, 'legendre')
        self.blocks = []
        offset = 1
        for nr, na in layout(n, lmax):
            self.blocks.append([[mp.fsum(mp.mpf(parameters[offset+i*na+j])*angular[2*j][d]
                                        for j in range(na)) for d in range(3)] for i in range(nr)])
            offset += nr*na

    def jets(self, x):
        if mp.mp.prec != self.precision:
            raise ValueError('Rebuild angular cache after precision changes')
        x = mp.mpf(x)
        p, u, c = self.p, self.u, self.c
        radial = polynomial_jets(2*x-1, self.n-1, 'chebyshev')
        orders = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))
        fields = []
        for block, power in zip(self.blocks, (2, 1, 2, 2)):
            v = [mp.fsum(row[du]*2**dx*radial[i][dx] for i, row in enumerate(block))
                 for dx, du in orders]
            f, d = x**power, power*x**(power-1)
            dd = mp.mpf(0) if power == 1 else mp.mpf(2)
            fields.append([f*v[0], d*v[0]+f*v[1], f*v[2],
                           dd*v[0]+2*d*v[1]+f*v[3], d*v[2]+f*v[4], f*v[5]])
        A, B, C, E = fields
        A[0] -= c*x/p
        A[1] -= c/p
        B[0] -= c/2
        C[0] += c*(1-x/p)
        C[1] -= c/p
        w = 1-u*u
        axis = [w*E[0], w*E[1], w*E[2]-2*u*E[0], w*E[3],
                w*E[4]-2*u*E[1], w*E[5]-4*u*E[2]-2*E[0]]
        out = []
        for v, dx, du, dxx, dxu, duu in (A, B, C, [v+z for v, z in zip(C, axis)]):
            out.extend((v, -x*x/p*dx, du, (x**4*dxx+2*x**3*dx)/p**2, -x*x/p*dxu, duu))
        return out
