"""High-precision coefficient and between-node audit of infinity conditions."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from sgb_spectral_precision_audit import polynomial_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-asymptotic-constraint-audit-v1/report.json'
INPUTS = [ROOT/f'data/derived/sgb-fixed-weight-angular-v1/degree-{n}.json' for n in (22,26,30)]
INPUTS += [ROOT/'data/derived/sgb-angular-density-fit-v1/degree-30.json']


def audit(fit,digits):
    with mp.workdps(digits):
        n,lmax = fit['n'],fit['lmax']
        p = mp.mpf(float(1+np.sqrt(1-.85**2)))
        coeff = np.array(fit['coefficients']).reshape(4,n+1,lmax//2+1)
        value = [[mp.fsum(mp.mpf(float(v))*(-1)**i for i,v in enumerate(field[:,j]))
                  for j in range(lmax//2+1)] for field in coeff]
        dx = [[mp.fsum(mp.mpf(float(v))*2*(-1)**(i+1)*i*i for i,v in enumerate(field[:,j]))
               for j in range(lmax//2+1)] for field in coeff]
        add = lambda a,b,factor=1: [v+factor*w for v,w in zip(a,b)]
        constant = value[2].copy()
        constant[0] -= mp.fsum(v*mp.legendre(2*j,0) for j,v in enumerate(value[2]))
        conditions = dict(H1_infinity=value[0],H2_minus_p_H3x_half=add(value[1],dx[2],-p/2),
                          H3_plus_p_H3x=add(value[2],dx[2],p),H4_plus_p_H3x=add(value[3],dx[2],p),
                          H3_constant=constant,p_H1x_plus_H3=add(value[2],dx[0],p),
                          p_H4x_plus_H3=add(value[2],dx[3],p))
        maxima = {name:[mp.mpf(0)]*3 for name in conditions}
        locations = {name:[mp.mpf(0)]*3 for name in conditions}
        for j in range(501):
            u = mp.mpf(j)/500
            polys = polynomial_jets(u,lmax,'legendre')
            for name,c in conditions.items():
                for k in range(3):
                    v = abs(mp.fsum(v*polys[2*i][k] for i,v in enumerate(c)))
                    if v>maxima[name][k]:
                        maxima[name][k],locations[name][k] = v,u
        checks,rows = [],[]
        for index,(name,c) in enumerate(conditions.items()):
            nodes = (np.cos(np.pi*np.arange(lmax+3)/(lmax+2)) if index<4 else np.linspace(-1,1,lmax+3))
            fn = lambda u: mp.fsum(v*mp.legendre(2*i,u) for i,v in enumerate(c))
            node_max = max(abs(fn(mp.mpf(float(u)))) for u in nodes)
            bounds = [mp.fsum(abs(v) for v in c),
                      mp.fsum(abs(v)*ell*(ell+1)/2 for v,ell in zip(c,range(0,lmax+1,2))),
                      mp.fsum(abs(v)*(ell-1)*ell*(ell+1)*(ell+2)/8 for v,ell in zip(c,range(0,lmax+1,2)))]
            assert all(v<=b+mp.mpf('1e-60') for v,b in zip(maxima[name],bounds))
            for u in (mp.mpf('.137'),mp.mpf('.997'),mp.mpf(1)):
                polys = polynomial_jets(u,lmax,'legendre')
                for k in range(3):
                    checks.append(abs(mp.diff(fn,u,k)-mp.fsum(v*polys[2*i][k] for i,v in enumerate(c))))
            rows.append(dict(condition=name,original_node_max=float(node_max),
                             grid_max_value_du_duu=list(map(float,maxima[name])),
                             grid_argmax_u=list(map(float,locations[name])),
                             global_bounds_value_du_duu=list(map(float,bounds)),
                             legendre_coefficients=list(map(float,c))))
        assert max(checks)<mp.mpf('1e-60')
        nodes = dict(equispaced=np.linspace(-1,1,lmax+3),chebyshev=np.cos(np.pi*np.arange(lmax+3)/(lmax+2)))
        conditioning = {name:float(np.linalg.cond(np.polynomial.legendre.legvander(u,lmax)[:,::2])) for name,u in nodes.items()}
        return dict(n=n,lmax=lmax,conditions=rows,sampling_condition=conditioning)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    rows = []
    for path in INPUTS:
        fit = json.loads(path.read_text())['rows'][0]
        low,high = audit(fit,90),audit(fit,110)
        assert low==high, 'Precision variants differ at reported binary64 precision'
        high['input'] = str(path.relative_to(ROOT))
        rows.append(high)
    paths = [Path(__file__),ROOT/'scripts/sgb_spectral_precision_audit.py',ROOT/'scripts/sgb_rotating_clustered.py']+INPUTS
    report = dict(rows=rows,precision_digits=[90,110],
                  scope='Fixed saved coefficients at x=0; compact-radius derivatives and angular polynomials. Bounds from Legendre endpoint derivative bounds evaluated at high precision, not outward-rounded interval certificates or physical error estimates.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Asymptotic audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    for row in rows:
        print(json.dumps(dict(input=row['input'],sampling_condition=row['sampling_condition'],
                              conditions=[{k:v for k,v in c.items() if k!='legendre_coefficients'} for c in row['conditions']]),indent=2),flush=True)


if __name__=='__main__':
    main()
