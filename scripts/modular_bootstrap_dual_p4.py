"""Numerical P4 dual positivity audit. This is not interval certification.

Remove the expected simple/double roots, then check every real stationary
point of the remaining quartic on the half-line, rather than sampling a grid.
"""
import json
from pathlib import Path
import mpmath as mp
from modular_bootstrap_primal_p4 import solve


def audit(c,dps):
    row=solve(c,dps)
    with mp.workdps(dps):
        t,u=map(mp.mpf,row['levels_t'])
        def coeff(k):
            return [(-1)**j*mp.binomial(k,j)*(4*mp.pi)**j/mp.factorial(j) for j in range(k,-1,-1)]
        basis=[coeff(k) for k in (1,3,5,7)]
        def val(k,x):return mp.polyval(basis[k],x)
        def deriv(k,x):return mp.polyval([z*(len(basis[k])-i-1) for i,z in enumerate(basis[k][:-1])],x)
        matrix=mp.matrix([[val(k,t) for k in range(3)],[val(k,u) for k in range(3)],[deriv(k,u) for k in range(3)]])
        alpha=list(mp.lu_solve(matrix,mp.matrix([val(3,t),val(3,u),deriv(3,u)])))+[-mp.mpf(1)]
        poly=[mp.fsum(alpha[k]*([mp.mpf(0)]*(8-len(basis[k]))+basis[k])[i] for k in range(4)) for i in range(8)]
        scale=max(abs(z) for z in poly)
        remainders=[]
        q=poly
        for root in (t,u,u):
            out=[q[0]]
            for z in q[1:]:out.append(z+root*out[-1])
            remainders.append(abs(out[-1])/scale);q=out[:-1]
        assert max(remainders)<mp.mpf('1e-35')
        critical=mp.polyroots([q[i]*(4-i) for i in range(4)],maxsteps=1000)
        points=[t]+[mp.re(z) for z in critical if abs(mp.im(z))<mp.mpf('1e-35') and mp.re(z)>=t]
        minimum=min(mp.polyval(q,x) for x in points)
        assert q[0]>0 and minimum>0
        a=(mp.mpf(c)-1)/12
        vacuum=mp.fsum(w*mp.exp(-2*mp.pi*j)*mp.polyval(poly,j-a) for j,w in enumerate((1,-2,1)))
        assert abs(vacuum)/scale<mp.mpf('1e-35')
        return {'c':c,'dps':dps,'gap_candidate':row['gap_candidate'],
                'laguerre_coefficients':[str(z) for z in alpha],
                'quartic_coefficients':[str(z) for z in q],
                'quartic_critical_points':[str(z) for z in critical],
                'quartic_halfline_minimum':str(minimum),
                'max_scaled_division_remainder':str(max(remainders)),
                'scaled_vacuum_residual':str(abs(vacuum)/scale)}


if __name__=='__main__':
    rows=[audit(c,dps) for c in (4,12,64) for dps in (60,100)]
    with mp.workdps(110):
        for i in range(0,len(rows),2):
            assert abs(mp.mpf(rows[i]['quartic_halfline_minimum'])/mp.mpf(rows[i+1]['quartic_halfline_minimum'])-1)<mp.mpf('1e-35')
    path=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap/dual-p4.json'
    path.write_text(json.dumps({'scope':'Numerical extremal dual, not strict or interval-certified bound','central_result_reproduced':False,'results':rows},indent=2)+'\n')
    print(json.dumps([{'c':r['c'],'dps':r['dps'],'minimum':r['quartic_halfline_minimum']} for r in rows],indent=2))
