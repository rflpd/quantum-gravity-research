"""Numerical dual reconstruction from saved continuation candidates.

Positive coefficients after shifting the deflated polynomial to the first
root suffice for its positivity on the half-line. This checks the numerical
polynomial, not rounding-error enclosures or an exact extremal functional.
"""
import hashlib
import argparse
import json
from pathlib import Path
import mpmath as mp


def audit(c,dps,row):
    with mp.workdps(dps):
        P=row['P']; levels=list(map(mp.mpf,row['levels_t']))
        basis=[[(-1)**j*mp.binomial(k,j)*(4*mp.pi)**j/mp.factorial(j) for j in range(k,-1,-1)] for k in range(1,2*P,2)]
        def value(i,t,derivative=False):
            p=basis[i]
            if derivative:p=[z*(len(p)-j-1) for j,z in enumerate(p[:-1])]
            return mp.polyval(p,t)
        conditions=[(levels[0],False)]+[(t,d) for t in levels[1:] for d in (False,True)]
        A=mp.matrix([[value(i,t,d) for i in range(P-1)] for t,d in conditions])
        alpha=list(mp.lu_solve(A,mp.matrix([value(P-1,t,d) for t,d in conditions])))+[-mp.mpf(1)]
        poly=[mp.fsum(alpha[k]*([mp.mpf(0)]*(2*P-len(basis[k]))+basis[k])[i] for k in range(P)) for i in range(2*P)]
        scale=max(map(abs,poly));q=poly;errors=[]
        for t in [levels[0]]+[t for t in levels[1:] for _ in range(2)]:
            out=[q[0]]
            for z in q[1:]:out.append(z+t*out[-1])
            errors.append(abs(out[-1])/scale);q=out[:-1]
        assert max(errors)<mp.mpf('1e-30')
        ascending=list(reversed(q));t=levels[0]
        shifted=[mp.fsum(ascending[j]*mp.binomial(j,k)*t**(j-k) for j in range(k,len(q))) for k in range(len(q))]
        a=(mp.mpf(c)-1)/12
        vacuum=mp.fsum(w*mp.exp(-2*mp.pi*j)*mp.polyval(poly,j-a) for j,w in enumerate((1,-2,1)))
        assert abs(vacuum)/scale<mp.mpf('1e-30')
        return {'c':c,'dps':dps,'P':P,'positive_shifted_coefficients':all(x>0 for x in shifted),
                'shifted_coefficients':[str(x) for x in shifted],
                'max_scaled_division_remainder':str(max(errors)),
                'scaled_vacuum_residual':str(abs(vacuum)/scale)}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-order',type=int,default=8)
    args=parser.parse_args()
    if args.max_order<4 or args.max_order%2:parser.error('max-order must be even and at least4')
    root=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'
    suffix='' if args.max_order==8 else f'-p{args.max_order}'
    data=(root/f'continuation{suffix}.json').read_bytes();source=json.loads(data)
    rows=[audit(chain['c'],chain['dps'],row) for chain in source['results'] for row in chain['chain'] if 'gap' in row]
    assert all(r['positive_shifted_coefficients'] for r in rows), 'Sufficient positivity check failed; investigate, do not relax'
    for c in (4,12,64):
        for P in range(4,args.max_order+1,2):
            pair=[r for r in rows if r['c']==c and r['P']==P]
            assert len(pair)==2
            with mp.workdps(110):
                assert max(abs(mp.mpf(x)/mp.mpf(y)-1) for x,y in zip(pair[0]['shifted_coefficients'],pair[1]['shifted_coefficients']))<mp.mpf('1e-25')
    report={'scope':'Numerical dual checks; exact sign with rounding residuals remains unproved','input_sha256':hashlib.sha256(data).hexdigest(),'results':rows}
    (root/f'dual-continuation{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'cases_passed':len(rows),'orders':sorted(set(r['P'] for r in rows)),'scope':report['scope']}))
