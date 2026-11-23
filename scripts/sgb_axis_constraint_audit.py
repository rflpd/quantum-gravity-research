"""Audit the axis polynomial of frozen fits, including global derivative bounds."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_spectral_precision_audit import polynomial_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-axis-constraint-audit-v1/report.json'
INPUTS = [ROOT/f'data/derived/{name}/report.json' for name in
          ('sgb-chebyshev-boundary-fit-v1','sgb-kappa-coefficient-fit-v1')]


def evaluate(row,digits):
    with mp.workdps(digits):
        n,lmax = row['n'],row['lmax']
        fields = np.array(row['coefficients']).reshape(4,n+1,lmax//2+1)
        # P_even(+/-1)=1: sum each field separately in high precision.
        c = [mp.fsum(mp.mpf(float(v)) for v in fields[2,i])-
             mp.fsum(mp.mpf(float(v)) for v in fields[3,i]) for i in range(n+1)]
        def jets(x):
            basis = polynomial_jets(2*x-1,n,'chebyshev')
            return [mp.fsum(c[i]*basis[i][k]*2**k for i in range(n+1)) for k in range(3)]
        # |T_i|<=1, |T_i'|<=i^2, |T_i''|<=(i^4-i^2)/3 on [-1,1].
        bounds = [mp.fsum(abs(v) for v in c),
                  mp.fsum(abs(v)*2*i*i for i,v in enumerate(c)),
                  mp.fsum(abs(v)*4*(mp.mpf(i)**4-i*i)/3 for i,v in enumerate(c))]
        maxima = [mp.mpf(0)]*3
        locations = [mp.mpf(0)]*3
        for j in range(1001):
            x = mp.mpf(j)/1000
            for k,v in enumerate(jets(x)):
                if abs(v)>maxima[k]:
                    maxima[k],locations[k] = abs(v),x
        assert all(v<=b+mp.mpf('1e-60') for v,b in zip(maxima,bounds))
        sampled = max(abs(jets(mp.mpf(float(x)))[0]) for x in np.linspace(0,1,n+1))
        # Independent Chebyshev implementation checks the collapsed polynomial.
        checks = []
        for x in (mp.mpf('.137'),mp.mpf('.9997'),mp.mpf(1)):
            direct = lambda t: mp.fsum(v*mp.chebyt(i,2*t-1) for i,v in enumerate(c))
            checks.extend(abs(v-mp.diff(direct,x,k)) for k,v in enumerate(jets(x)))
        assert max(checks)<mp.mpf('1e-55')
        return dict(n=n,lmax=lmax,coefficient_abs_sum=float(bounds[0]),
                    global_bounds_value_dx_dxx=list(map(float,bounds)),
                    grid_max_value_dx_dxx=list(map(float,maxima)),
                    grid_argmax_x=list(map(float,locations)),
                    original_node_value_max=float(sampled),
                    horizon_value_dx_dxx=list(map(float,jets(mp.mpf(1)))),
                    coefficients=list(map(float,c)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    rows = []
    for path in INPUTS:
        row = json.loads(path.read_text())['rows'][0]
        low,high = evaluate(row,70),evaluate(row,90)
        assert low==high, '70/90 digit results differ at reported binary64 precision'
        high['input'] = str(path.relative_to(ROOT))
        n = row['n']
        high['sampling_condition'] = {
            'equispaced':float(np.linalg.cond(np.polynomial.chebyshev.chebvander(np.linspace(-1,1,n+1),n))),
            'chebyshev':float(np.linalg.cond(np.polynomial.chebyshev.chebvander(np.cos(np.pi*np.arange(n+1)/n),n)))}
        rows.append(high)
    paths = [Path(__file__),ROOT/'scripts/sgb_spectral_precision_audit.py',
             ROOT/'scripts/sgb_rotating_clustered.py']+INPUTS
    report = dict(rows=rows,precision_digits=[70,90],
                  scope='H3-H4 on both axes, fixed binary64 fits. Analytic Chebyshev bounds evaluated at high precision, not interval arithmetic. x derivatives, not invariant curvature errors.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
