"""Lead cross-check of E59 counts with the referee DFT and new filter enclosures."""
from pathlib import Path
import json
from flint import arb_poly as Poly
from einstein_twist_referee import arb as R, upper, fourier, pi, one
from einstein_uniform import certify, core, errors


def filter_bound(coefficients, l, r, h):
    f = Poly([R(x) for x in coefficients])
    a = (-pi*h/12).exp()
    g = f*f*Poly([-a, 1+a, -1])
    # On x=a+(1-a)u use a translated Taylor majorant for f alone.
    z = Poly([a, 1-a])
    u = Poly([0, 1])
    v = f(z)
    limit = R(0)
    for i in range(512):
        mid = R(2*i+1)/1024
        max_f = sum(abs(c)/1024**k for k, c in enumerate(v(u+mid).coeffs()))
        edge = R(i+1)/512
        weight = (((l+r)/h)*z(edge).log()).exp()
        val = max_f**2*(1-a)**2*edge*(1-R(i)/512)*weight
        limit = max(limit, val.upper())
    if not limit > 0:
        raise ArithmeticError('limit')
    return g.coeffs(), limit


def compare(c, M, l, r, h, start, end):
    F, E = fourier(M, l, r, h, len(c))
    g, limit = filter_bound(c, l, r, h)
    if len(g) != len(F):
        raise ValueError('degree')
    lo, hi = [], []
    for j in range(start, end+1):
        z = (21*one/(8*(M+j))).sqrt()
        if not 0 < z < l:
            raise ArithmeticError('alias')
        tail = M*upper(z, one)*(-2*pi*(l-z)*(M+j)).exp()
        tail += M*upper(l, one/2)*(-2*pi*(r-one/2)*(M-j)).exp()
        main = sum(k*row[j].real for k, row in zip(g, F, strict=True))
        loss = sum(abs(k)*(e+tail) for k, e in zip(g, E, strict=True))
        D = (8*one*j/21).sqrt()
        scale = (2*pi*(l*j-21*D/4)).exp()*D/M
        lower = (main-loss)*scale/limit
        higher = (F[-1][j].real+E[-1]+tail)*scale*(pi*(l+r+2*len(c)*h)/12).exp()
        if not lower > one/100 or not higher < 71*one/10:
            raise ArithmeticError((j, lower, higher))
        lo.append(lower.lower())
        hi.append(higher.upper())
    print(start, end, min(lo).str(12), max(hi).str(12), flush=True)


if __name__ == '__main__':
    src = Path(__file__).resolve().parents[1]/'data/derived/einstein/twist-directions.json'
    first, second = json.loads(src.read_text())
    compare(first, 768, R(9)/100, R(2), R(1)/10, 161, 399)
    compare(second, 1536, R(13)/200, R(3), R(1)/8, 400, 947)
    lower = certify(verbose=False)
    r = R(10)
    maximum = (core(r, 2048, 4)[1]+sum(errors(r)))*(pi*(r+one/19)/12).exp()
    if not (lower > one/100 and maximum < 71*one/10):
        raise ArithmeticError('uniform range')
    print('948 onward', lower.str(12), maximum.str(12))
