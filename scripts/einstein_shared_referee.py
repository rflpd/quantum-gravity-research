"""Independent Arb contraction check for the 15-temperature packet.

Run from the repository root after checking the research allowance.
The preconditioner R is a fixed dyadic matrix. If ||I-RJ(X)||_inf = q < 1,
R is nonsingular and x -> x - R F(x) is contractive on X. A displacement
at the center strictly below (1-q) times the radius proves self-mapping.
"""
import json
from pathlib import Path
from time import monotonic

from flint import arb, arb_mat, ctx


def require(condition, message):
    if not condition:
        raise ValueError(message)


def laguerre(x, alpha, last):
    """Yield odd Laguerre polynomials and derivatives with respect to x."""
    prev, cur = arb(0), arb(1)
    dprev, dcur = arb(0), arb(0)
    for i in range(last):
        a = 2*i + 1 + alpha - x
        b = i + alpha
        nxt = (a*cur - b*prev)/(i+1)
        dnxt = (a*dcur - cur - b*dprev)/(i+1)
        if i % 2 == 0:
            yield nxt, dnxt
        prev, cur = cur, nxt
        dprev, dcur = dcur, dnxt


def column(d, j, count, p, ks, derivative=False, vacuum=False):
    """One additive contribution or the derivative in its own dimension."""
    t = d - arb(21)/4
    x = 2*p*t
    weight = count*(-p*d).exp()
    out = []
    for alpha, last, factor, slope in [(0, 159, arb(1), 0),
                                       (4, 77, 2*j*j-t*t, -2*t)]:
        for poly, dp in laguerre(x, alpha, last):
            value = factor*poly
            if derivative:
                value = slope*poly + factor*2*p*dp - p*value
            out.append(weight*value)

    b = arb(3)/4
    left = (p*(1-b)*t).exp()
    right = (p*(1-1/b)*t).exp()/b
    out.append(weight*(p*(right/b-b*left) if derivative else left-right))

    y = arb(3).sqrt()/2
    z = 2*p*y
    u = z*t
    prefactor = weight*((-1)**j)*(p*(1-y)*t).exp()
    for f, df in [(1-u, -z), (u*u-2*u-1+(z*j)**2, 2*z*(u-1))]:
        out.append(prefactor*(df-p*y*f if derivative else f))

    extra = [arb(0)]*(3*len(ks))
    if not vacuum and j < 3:
        for i, k in enumerate(ks):
            rate = -p*k/40
            value = (count if j == 0 else count//2)*(rate*t).exp()
            extra[3*i+j] = rate*value if derivative else value
    return out + extra


def infinity_norm(matrix):
    return max(sum(abs(a) for a in row).upper() for row in matrix.tolist())


def main():
    start = monotonic()
    ctx.dps = 650
    packet = json.loads(Path('data/derived/einstein/shared-integer-15.json').read_text(),
                        parse_float=str)
    ks = list(range(17, 31)) + [32]
    require(packet['ks'] == ks and len(packet['targets']) == 45, 'targets')
    radius = arb(packet['radius'])
    require(radius > 0, 'radius')
    points = packet['points']
    size = len(points)
    require(size == 167, 'number of points')
    p = 2*arb.pi()
    box = []
    for d, j, n in points:
        require(type(j) is int and j >= 0 and type(n) is int and n > 0
                and (j == 0 or n % 2 == 0), 'spin or count')
        interval = arb(d) + arb(0, radius.upper())
        require(interval >= 8 and interval-j >= arb(21)/4, 'dimension bound')
        box.append((interval, j, n))
    print('size', size, 'radius', radius.str(8),
          'min d', min(d.lower() for d, j, n in box).str(12),
          'min d-J', min((d-j).lower() for d, j, n in box).str(12))
    residual = [arb(0)]*122 + [-arb(v) for v in packet['targets']]
    for d, j, n in [(0, 0, 1), (1, 1, -2), (2, 0, 1)]:
        terms = column(arb(d), j, n, p, ks, vacuum=True)
        residual = [a+b for a, b in zip(residual, terms, strict=True)]
    for d, j, n in points:
        terms = column(arb(d), j, n, p, ks)
        residual = [a+b for a, b in zip(residual, terms, strict=True)]
    f = arb_mat(size, 1, residual)
    jac = arb_mat([column(d, j, n, p, ks, derivative=True)
                   for d, j, n in box]).transpose()
    print('max absolute center residual', infinity_norm(f).str(10))
    identity = arb_mat(size, size)
    for i in range(size):
        identity[i, i] = 1
    # The approximate solve only proposes a matrix. All checks use Arb balls.
    r = jac.mid().solve(identity, algorithm="approx").mid()
    delta = infinity_norm(r*f)
    print("midpoint defect", infinity_norm(identity-r*jac.mid()).str(10))
    print("widest Jacobian entry radius", max(v.rad() for v in jac.entries()).str(10))
    q = infinity_norm(identity - r*jac)
    ratio = (delta/radius + q).upper()
    print('center displacement', delta.str(10), 'contraction bound', q.str(10),
          'image/radius', ratio.str(10), 'seconds', round(monotonic()-start, 3))
    require(q < 1 and ratio < 1, 'inconclusive contraction test')
    print('PASS, unique root in box. Distance upper bound',
          (delta/(1-q)).upper().str(10))


if __name__ == '__main__':
    main()
