"""Strict finite-order upper certificates from proposed levels (python-flint 0.9).

Treat saved decimal nodes as exact input, independent of the Newton residual.
By construction the exact solution has prescribed zeros. Only the quotient
and vacuum signs need enclosures. See the accompanying research note.
"""
from flint import arb, arb_mat, arb_poly, ctx
from math import comb, factorial
from pathlib import Path
import hashlib
import json


def cover_halfline(poly):
    """Certify strict positivity in x>=0 by interval transformations."""
    degree = poly.degree()
    end = 1
    while end <= 2**20:
        tail = poly(arb_poly([end,1]))
        if tail.degree()==degree and all(tail[k]>0 for k in range(degree+1)):
            break
        end *= 2
    else:
        raise ArithmeticError('no positive tail')
    todo = [(arb(0),arb(end),0)]
    leaves = 0
    while todo:
        a,b,d = todo.pop()
        # (1+u)^degree p(a+(b-a)/(1+u)) for u>=0
        scaled = poly(arb_poly([a,b-a]))
        if scaled.degree()!=degree:
            raise ArithmeticError('degree')
        test = arb_poly(scaled.coeffs()[::-1])(arb_poly([1,1]))
        if all(test[k]>0 for k in range(degree+1)):
            leaves += 1
            continue
        mid = (a+b)/2
        if d>=60 or poly(mid)<0:
            raise ArithmeticError(('failed interval',d,mid.str(8),poly(mid).str(8)))
        todo.extend([(a,mid,d+1),(mid,b,d+1)])
    return dict(method='positive transformed coefficients',tail_start=end,leaves=leaves)


def certify(c, row, digits=240):
    ctx.dps = digits
    p = row['P']
    ts = list(map(arb, row['levels_t']))
    ts[0] += arb('1e-12')
    if 2*len(ts) != p or not all(t < u for t,u in zip(ts,ts[1:])):
        raise ValueError('invalid nodes')
    x = 4*arb.pi()
    powers = [(-x)**k/factorial(k) for k in range(2*p)]
    basis = [arb_poly([comb(k,j)*powers[j] for j in range(k+1)]) for k in range(1,2*p,2)]
    eq = [[b(t) for b in basis] for t in ts]
    eq += [[b.derivative()(t) for b in basis] for t in ts[1:]]
    # Fix highest Laguerre coefficient to -1. Use validated ball solve.
    coeff = arb_mat([r[:-1] for r in eq]).solve(arb_mat([[r[-1]] for r in eq]))
    poly = sum((coeff[i,0]*b for i,b in enumerate(basis[:-1])), -basis[-1])
    a = arb(c-1)/12
    q = (-2*arb.pi()).exp()
    vacuum = poly(-a)-2*q*poly(1-a)+q*q*poly(2-a)
    if not vacuum > 0:
        raise ArithmeticError(('vacuum unresolved', c, p, vacuum))
    quotient = poly
    for t in ts + ts[1:]:
        quotient, rem = divmod(quotient, arb_poly([-t,1]))
        if not rem[0].contains(0):
            raise ArithmeticError('inconsistent root')
    shifted = quotient(arb_poly([ts[0],1]))
    if shifted.degree()!=p:
        raise ArithmeticError('quotient degree')
    if all(shifted[k]>0 for k in range(p+1)):
        evidence = dict(minimum_coefficient_lower=str(min(
            shifted[k].lower() for k in range(p+1)).str(12)))
    else:
        evidence = cover_halfline(shifted)
        evidence['negative_coefficients'] = [k for k in range(p+1) if shifted[k]<0]
    upper = ((a+ts[0])*10**13).ceil().unique_fmpz()
    if upper is None or not a+ts[0] < arb(upper)/10**13:
        raise ArithmeticError('rounding')
    return dict(c=c,P=p,upper_numerator=str(upper),denominator=10**13,
                vacuum=str(vacuum.str(12)),**evidence,digits=digits)


if __name__=='__main__':
    root = Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'
    data = (root/'continuation-p20.json').read_bytes()
    cases = [certify(r['c'],row) for r in json.loads(data)['results']
             if r['dps']==100 for row in r['chain']]
    if len(cases)!=27:
        raise ValueError('incomplete')
    dest = root/'strict-p20.json'
    dest.write_text(json.dumps(dict(input_sha256=hashlib.sha256(data).hexdigest(),
                                    cases=cases),indent=2)+'\n')
    print([r for r in cases if r['P']==20])
