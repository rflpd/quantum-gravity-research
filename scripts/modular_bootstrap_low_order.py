"""P=2 bootstrap baseline; not the new optimal large-c result.

Conventions: hexagon:2611.00174v1 section 2.2. Construct the vacuum-null
cubic, then perturb it to strict vacuum positivity. Positive leading
coefficient and all polynomial roots locate the final sign change.
"""
import json
from pathlib import Path
import mpmath as mp


def solve(c, dps):
    with mp.workdps(dps):
        c = mp.mpf(c)
        a = (c - 1) / 12
        def laguerre(k, x):
            return mp.fsum((-1)**j * mp.binomial(k, j) * x**j / mp.factorial(j) for j in range(k + 1))
        def vacuum(k):
            return mp.fsum(w * mp.exp(-2 * mp.pi * j) * laguerre(k, 4 * mp.pi * (j-a)) for j, w in enumerate((1, -2, 1)))
        v1, v3 = vacuum(1), vacuum(3)
        ratio = v3/v1
        assert v1 > 0
        outputs = []
        for eps in (mp.mpf(0), mp.mpf('1e-12')):
            r = ratio + eps
            poly = [mp.mpf(1)/6, -mp.mpf(3)/2, 3-r, r-1]
            roots = mp.polyroots(poly, maxsteps=1000, error=False)
            real = [mp.re(z) for z in roots if abs(mp.im(z)) < mp.mpf('1e-40')]
            assert real, 'No real root found'
            x = max(real)
            scale = mp.fsum(abs(q*x**(3-i)) for i,q in enumerate(poly))
            assert abs(mp.polyval(poly,x))/scale < mp.mpf('1e-45')
            # Independent vacuum evaluation using the reconstructed polynomial.
            vac = mp.fsum(w*mp.exp(-2*mp.pi*j)*mp.polyval(poly,4*mp.pi*(j-a)) for j,w in enumerate((1,-2,1)))
            assert abs(vac-eps*v1)/max(1,abs(v3)) < mp.mpf('1e-45')
            if eps: assert vac > 0
            gap = a + x/(4*mp.pi)
            assert gap < c/6 + mp.mpf('.4737')
            outputs.append({'epsilon':str(eps),'gap':str(gap),'scaled_vacuum':str(vac),'roots_x':[str(z) for z in roots]})
        return {'c':str(c),'dps':dps,'solutions':outputs}


if __name__ == '__main__':
    rows = [solve(c,dps) for c in (4,12,64,256,1024) for dps in (60,100)]
    with mp.workdps(110):
        for i in range(0,len(rows),2):
            for j in range(2):
                assert abs(mp.mpf(rows[i]['solutions'][j]['gap'])-mp.mpf(rows[i+1]['solutions'][j]['gap'])) < mp.mpf('1e-40')
    report={'scope':'P=2 baseline only; numerical root checks, not interval proof',
            'central_result_reproduced':False,'mpmath_version':mp.__version__,'results':rows}
    path=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap/low-order.json'
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps([{'c':r['c'],'dps':r['dps'],'gap':r['solutions'][0]['gap']} for r in rows],indent=2))
