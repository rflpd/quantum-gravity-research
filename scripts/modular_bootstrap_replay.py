"""Check saved bounds and independently separate the fixed spin moments."""
import json
from math import comb, factorial
from flint import arb, arb_mat, arb_poly, ctx
from modular_bootstrap_certificate import certify
from modular_bootstrap_fast import ROOT


def separate(row):
    # Direct power coefficients, no radial recurrence or affine elimination.
    p = row['P']
    ts = list(map(arb, row['levels_t']))
    ws = list(map(arb, row['weights']))
    a, q = arb(63)/12, (-2*arb.pi()).exp()
    powers = [(-4*arb.pi())**k/factorial(k) for k in range(p)]
    basis = [arb_poly([comb(m+4,m-k)*powers[k] for k in range(m+1)])
             for m in range(1,p-2,2)]
    # A polynomial zero at all but levels 14 and n. Normalize at 14.
    anchor = 13
    values = arb_mat([[b(t) for b in basis] for t in ts[:-1]])
    coeff = values.solve(arb_mat([[int(i==anchor)] for i in range(len(ts)-1)]))
    pol = sum((coeff[i,0]*b for i,b in enumerate(basis)),arb_poly([0]))
    # Vacuum is the product of (1-q_L)(1-q_R), evaluated term by term.
    vac = arb(0)
    for left in (0,1):
        for right in (0,1):
            t, j = left+right-a, left-right
            vac += (-q)**(left+right)*(2*j*j-t*t)*pol(t)
    # Even allow |J| up to Delta, ignoring the stronger twist cut.
    lo, hi = vac, vac
    for i in (anchor,len(ts)-1):
        t, factor = ts[i], ws[i]*pol(ts[i])
        ends = [-factor*t*t, factor*(2*(t+a)**2-t*t)]
        if not (factor>0 or factor<0):
            raise ArithmeticError('unresolved sign')
        lo += min(ends)
        hi += max(ends)
    if not (lo>0 or hi<0):
        raise ArithmeticError(('no separation',p,lo,hi))
    return dict(P=p, lower=lo.str(12), upper=hi.str(12))


if __name__=='__main__':
    data = json.loads((ROOT/'high-p100.json').read_text())
    if [case['high']['P'] for case in data['selected']] != [20,40,60,80,100]:
        raise ValueError('incomplete')
    for case in data['selected']:
        row = case['high']
        check = certify(64,row,800)
        for key in ('upper_numerator','denominator','P','c'):
            if check[key]!=case['certificate'][key]:
                raise ValueError(key)
        print('Replayed gap',check['P'],check['upper_numerator'],flush=True)
    ctx.dps = 800
    results = [dict(precision=key,**separate(case[key])) for case in data['selected'][1:]
               for key in ('low','high')]
    print(*results,sep='\n')
    (ROOT/'spin-separation-p100.json').write_text(json.dumps(results,indent=2)+'\n')
