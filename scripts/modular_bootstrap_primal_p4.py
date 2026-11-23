"""Four-moment primal candidate; dual positivity is still unverified.

Weights absorb exp(-2*pi*(t+a)); they are positive rescalings of degeneracies.
Source conventions: hexagon:2611.00174v1 equations (2.5)-(2.6).
"""
import json
from pathlib import Path
import mpmath as mp


def solve(c, dps):
    with mp.workdps(dps):
        a = (mp.mpf(c)-1)/12
        orders = (1,3,5,7)
        def L(k,t):
            return mp.fsum((-1)**j*mp.binomial(k,j)*(4*mp.pi*t)**j/mp.factorial(j) for j in range(k+1))
        v = [mp.fsum(w*mp.exp(-2*mp.pi*j)*L(k,j-a) for j,w in enumerate((1,-2,1))) for k in orders]
        def equations(t,u,w,z):
            return tuple((v[i]+w*L(k,t)+z*L(k,u))/v[i] for i,k in enumerate(orders))
        t,u = a+mp.mpf('.55'), 2*a+mp.mpf('1.5')
        weights = mp.lu_solve(mp.matrix([[L(k,t),L(k,u)] for k in orders[:2]]),mp.matrix([-v[0],-v[1]]))
        r = mp.findroot(equations,(t,u,*weights),tol=mp.mpf('1e-45'),maxsteps=80)
        assert r[0] < r[1] and r[0] > -a and r[2] > 0 and r[3] > 0
        residual=max(abs(x) for x in equations(*r))
        assert residual < mp.mpf('1e-40')
        return {'c':c,'dps':dps,'levels_t':[str(x) for x in r[:2]],
                'rescaled_weights':[str(x) for x in r[2:]],'gap_candidate':str(a+r[0]),
                'max_scaled_moment_residual':str(residual)}


if __name__ == '__main__':
    rows=[solve(c,dps) for c in (4,12,64) for dps in (60,100)]
    with mp.workdps(110):
        for i in range(0,len(rows),2):
            assert abs(mp.mpf(rows[i]['gap_candidate'])-mp.mpf(rows[i+1]['gap_candidate'])) < mp.mpf('1e-35')
    report={'scope':'P=4 positive primal moments; no dual positivity or optimality certificate',
            'central_result_reproduced':False,'results':rows,'mpmath_version':mp.__version__}
    dest=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap/primal-p4.json'
    dest.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows,indent=2))
