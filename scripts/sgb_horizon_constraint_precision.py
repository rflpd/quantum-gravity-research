"""Evaluate physical horizon combinations and angular derivatives at high precision."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_spectral_precision_audit import polynomial_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-radial-crosscheck-v1/report.json'
OUT = ROOT/'data/derived/sgb-horizon-constraint-precision-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    data = json.loads(INPUT.read_text())
    rows = []
    with mp.workdps(80):
        a = mp.mpf(float(.85))
        p = mp.mpf(float(1+np.sqrt(1-.85**2)))
        for fit in data['rows']:
            if fit['n'] not in (18,26) or fit['scheme']!='frame_r4':
                continue
            coeff = np.array(fit['coefficients']).reshape(4,fit['n']+1,fit['lmax']//2+1)
            values = [[mp.fsum(mp.mpf(float(v)) for v in field[:,j]) for j in range(field.shape[1])]
                      for field in coeff]
            radial = [[-2/p*mp.fsum(i*i*mp.mpf(float(v)) for i,v in enumerate(field[:,j]))
                       for j in range(field.shape[1])] for field in coeff]

            def combinations(u):
                polys = polynomial_jets(u,fit['lmax'],'legendre')
                h = [mp.fsum(v*polys[2*j][0] for j,v in enumerate(field)) for field in values]
                hr = [mp.fsum(v*polys[2*j][0] for j,v in enumerate(field)) for field in radial]
                def K(r):
                    sigma = r*r+a*a*u*u
                    return 4*a*a*r*r*(1-u*u)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-u*u)))
                k = K(p)
                kp = mp.diff(K,p)
                a0 = (p*p+a*a*u*u)*2*(p-1)/(4*p*p)
                a1 = -hr[0]+kp*(2*h[1]-h[3])+k*(2*hr[1]-hr[3])
                return (-h[0]+k*(2*h[1]-h[3]),a/(2*p)*(h[1]-h[3]),
                        (p-1)/(4*p)*(a1/a0-h[2]))

            reference = combinations(mp.mpf(0))
            samples = []
            for u in (mp.mpf('.3'),mp.mpf('.97'),mp.mpf('.998'),mp.mpf(1)):
                entry = dict(u=float(u))
                for k,name in enumerate(('null_lapse','omega1','kappa1')):
                    fn = lambda v:combinations(v)[k]
                    entry[name] = dict(value=float(fn(u)),
                                       relative_to_equator=float(fn(u)-reference[k]),
                                       first_u=float(mp.diff(fn,u)),second_u=float(mp.diff(fn,u,2)))
                samples.append(entry)
            grid = [mp.mpf(int(i))/100 for i in range(101)]
            all_values = [combinations(u) for u in grid]
            rows.append(dict(n=fit['n'],lmax=fit['lmax'],samples=samples,
                grid_max_null=float(max(abs(v[0]) for v in all_values)),
                grid_omega_range=float(max(v[1] for v in all_values)-min(v[1] for v in all_values)),
                grid_kappa_range=float(max(v[2] for v in all_values)-min(v[2] for v in all_values)),
                normalized_fit_boundary_error=fit['boundary_error']))
        root_mismatch = float(p-(1+mp.sqrt(1-a*a)))
    paths = (Path(__file__),INPUT,ROOT/'scripts/sgb_spectral_precision_audit.py',ROOT/'scripts/sgb_rotating_clustered.py')
    nodes = dict(equispaced=np.linspace(-1,1,29),
                 chebyshev=np.cos(np.pi*np.arange(29)/28),
                 gauss=np.polynomial.legendre.leggauss(29)[0])
    conditioning = {name:float(np.linalg.cond(np.polynomial.legendre.legvander(u,28)[:,::2]))
                    for name,u in nodes.items()}
    report = dict(rows=rows,saved_radius_minus_exact_root=root_mismatch,
                  degree28_even_boundary_sampling_conditions=conditioning,
                  scope='80-digit evaluation of frozen binary64 coefficients. Horizon angular function values/derivatives, not an attribution of residual poles or exact global constraint certificate.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
