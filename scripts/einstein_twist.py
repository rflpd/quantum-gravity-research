"""E59. Enclose a signed spin by tilting the two chiral temperatures before DFT."""
import json
from flint import arb as R, acb as C, arb_poly as Poly, ctx
from einstein_mixed import ROOT
from einstein_low_spin import selfdual
from einstein_rank import inertia
from einstein_chiral_cap import budget
from einstein_tail import vacuum


def remainder(x, y, fixed):
    """Upper bound on the absolute dual primary trace for Re(L)=x, Re(R)=y."""
    u = min(R(1), x.lower())
    v = min(R(1), y.lower())
    if not (u > 0 and v > 0):
        raise ValueError('dual temperature')
    return (vacuum(1/u, 1/v)+fixed)/(u*v).sqrt()-vacuum(u, v)


def projected(l, r, M, spins, fixed):
    if not (0 < l < R(1)/2 and r >= 1 and M >= 4 and M%2 == 0):
        raise ValueError('parameters')
    if not all(type(j) is int and 2 <= j <= M-2 for j in spins):
        raise ValueError('direct vacuum residue')
    vals = []
    err = R(0)
    for k in range(M//2+1):
        x = R(k)/M
        a, b = C(l, -x), C(r, x)
        s, t = 1/a, 1/b
        pref = 1/a.sqrt()/b.sqrt()
        vals.append(vacuum(s, t)*pref)
        mult = 1 if k in (0, M//2) else 2
        err += mult*remainder(s.real, t.real, fixed)*abs(pref)
    # The dual vacuum contribution alone need not be periodic in x.
    # Choose +1/2 as representative of the Nyquist sample.
    coeff = C.dft(vals+[z.conjugate() for z in vals[-2:0:-1]])
    high, low = budget(l/2, r), budget(l, r/2)
    pi = R.pi()
    for j in spins:
        plus = high*(-pi*l*(j+M)).exp()
        minus = low*(-pi*r*(M-j)).exp()
        if not abs(coeff[j].imag) <= err:
            raise ArithmeticError('imaginary residual')
        yield coeff[j].real/M+R(0, (err/M+plus+minus).upper())


def sequence(l, r0, h, n, M, spins):
    """Moments k=0 through 2n for each requested signed orientation."""
    if not h > 0 or n < 1:
        raise ValueError('moments')
    fixed = selfdual()
    out = {j: [] for j in spins}
    for k in range(2*n+1):
        values = projected(l, r0+k*h, M, out, fixed)
        for j, v in zip(out, values, strict=True):
            out[j].append(v)
    return out


def rank(m, h, A, B):
    """Positive index of a certified lower matrix for A < t−j < B."""
    n = (len(m)-1)//2
    if not (len(m) == 2*n+1 and n >= 1 and h > 0 and 0 <= A < B):
        raise ValueError('interval or moments')
    a, b = (-R.pi()*h*A).exp(), (-R.pi()*h*B).exp()
    z = [(a+b)*m[i+1]-m[i+2]-a*b*m[i] for i in range(2*n-1)]
    return inertia([z[i:i+n] for i in range(n)])


def verify(l, r0, h, n, M, start, end, cases):
    moments = sequence(l, r0, h, n, M, range(start, end+1))
    for A, B, required in cases:
        ranks = [rank(m, h, A, B) for m in moments.values()]
        print(start, end, 'ranks', min(ranks), max(ranks), 'minimum first at',
              start+ranks.index(min(ranks)), flush=True)
        if min(ranks) < required or len(ranks) != end-start+1:
            raise ArithmeticError('rank claim')


def filter_rule(c, h, l, r):
    """Upper bound on the positive part of the polynomial with its thermal weight."""
    a = (-R.pi()*h/12).exp()
    f = Poly([R(x) for x in c])
    g = f*f*Poly([-a, 1+a, -1])
    x = Poly([1, a-1])
    z = g(x)
    limit = R(0)
    for k in range(256):
        u = R(2*k+1, 1)/512
        value = z(u)*(((l+r)/h)*x(u).log()).exp()
        if not value.is_finite():
            raise ArithmeticError('filter cap')
        limit = max(limit, value.upper())
    if not limit > 0:
        raise ArithmeticError('filter')
    return g.coeffs(), limit


def ratio(m, l, j, rule):
    """Certified count divided by exp(2πaD)/(100D), D=sqrt(2j/a)."""
    coefficients, limit = rule
    D = (R(8)*j/21).sqrt()
    value = sum(v*x for v, x in zip(coefficients, m, strict=True)).lower()
    return value*(2*R.pi()*(l*j-R(21)/4*D)).exp()*D*100/limit


def counts(l, r, h, M, first, end, c):
    moments = sequence(l, r, h, len(c), M, range(first, end+1))
    rule = filter_rule(c, h, l, r)
    bounds = {j: ratio(m, l, j, rule) for j, m in moments.items()}
    if not all(v > 1 for v in bounds.values()):
        raise ArithmeticError('count threshold')
    j = min(bounds, key=lambda k: bounds[k].lower())
    print(first, end, 'least certified ratio', bounds[j].str(12), 'at', j, flush=True)


def concentration():
    """Post-fit localization at the E58 held-out pair. Fractions relative to U."""
    l, r = R(21)/100, R(19)/10
    U = budget(l, r)
    D = vacuum(1/l, 1/r)/(l*r).sqrt()-vacuum(l, r)
    js = range(23, 100)
    pieces = dict(zip(js, projected(l, r, 512, js, selfdual()), strict=True))
    result = []
    for start, end, lower, higher in [(23, 82, '0.98902048', '0.98902050'),
                                      (31, 99, '0.99962138', '0.99962140'),
                                      (45, 74, '0.88613117', '0.88613119')]:
        part = sum(pieces[j] for j in range(start, end+1))
        if not (0 < D and part/U > R(lower) and part/D < R(higher)):
            raise ArithmeticError('concentration')
        result.append((part/U, part/D))
    return result


if __name__ == '__main__':
    ctx.dps = 115
    verify(R(7)/40, R(1), R(1)/14, 14, 512, 45, 129,
           [(0, 1, 2), (1, R(7)/2, 3)])
    target = [(0, R(1)/12, 1)]
    verify(R(9)/100, R(2), R(1)/10, 24, 768, 170, 399, target)
    verify(R(13)/200, R(3), R(1)/8, 18, 1536, 400, 947, target)

    c1, c2 = json.loads((ROOT/'twist-directions.json').read_text())
    counts(R(9)/100, R(2), R(1)/10, 768, 161, 399, c1)
    counts(R(13)/200, R(3), R(1)/8, 1536, 400, 947, c2)
    for a, b in concentration():
        print('fraction', a.str(12), b.str(12))
