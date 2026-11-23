"""Fixed-scale TD noise for ideal concentric half-duty wedge annuli."""
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import jv, erfcx


def vertical_integral(q, ratio):
    # Integrate the known narrow Lorentzian analytically; remainder is smooth.
    def remainder(u):
        z = u*ratio/2
        difference = (-z*z/3+2*z**4/45-z**6/315+2*z**8/14175-2*z**10/467775
                      if abs(z)<.1 else np.sinc(z/np.pi)**2-1)
        return np.exp(-u*u)*difference/(q*q+u*u)
    return np.pi*erfcx(q)/q + 2*quad(remainder, 0., 9., points=[q], epsabs=1e-10, epsrel=1e-9)[0]


def rule(low, high, order):
    x, w = leggauss(order)
    return low+(high-low)*(x+1)/2, w*(high-low)/2


def annulus(n, inner, outer, qorder, rorder, cutoff=8., maxmode=1500):
    sigma, height, contrast = 1e-4, 5.4e-5, 19.3e3
    q, wq = rule(0., cutoff, qorder)
    x, wx = rule(inner/sigma, outer/sigma, rorder)
    vertical = np.array([vertical_integral(v, height/sigma) for v in q])
    weight = wq*q*np.exp(-q*q)*vertical
    modes = []
    for m in range(n, maxmode+1, 2*n):
        radial = jv(m, q[:, None]*x[None, :]) @ (wx*x)
        value = 8/np.pi*contrast**2*n**2*sigma**3*height**2*np.dot(weight, radial**2)
        modes.append(dict(m=m, I_kg2_per_m=float(value)))
    return dict(n=n, inner_m=inner, outer_m=outer, qorder=qorder, rorder=rorder,
                cutoff=cutoff, maxmode=maxmode, modes=modes,
                I_kg2_per_m=sum(row['I_kg2_per_m'] for row in modes))


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/td-annulus-kernel-v3'
    out.mkdir(exist_ok=False)
    rows = []
    for order, radial in [(768, 160), (1152, 240)]:
        for n, inner, outer in [(18, .0235, .026), (120, .013, .023)]:
            row = annulus(n, inner, outer, order, radial)
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='modes'}), flush=True)
            (out/f'n{n}-q{order}.json').write_text(json.dumps(row, indent=2)+'\n')
    low = sum(r['I_kg2_per_m'] for r in rows[:2])
    high = sum(r['I_kg2_per_m'] for r in rows[2:])
    tail = sum(v['I_kg2_per_m'] for r in rows[2:] for v in r['modes'] if v['m']>1000)
    psd = 2*6.67430e-11*1.054571817e-34*high
    paths = [Path(__file__), root/'docs/td_annulus_protocol_20260925.md',
             root/'data/raw/lee-followup-v1/rotational-csl-v2.html']
    report = dict(sigma_m=1e-4, height_m=5.4e-5, contrast_kg_m3=19.3e3,
                  I_low=low, I_high=high, relative_order_change=abs(high-low)/high,
                  fraction_above_mode1000=tail/high, one_sided_psd=psd,
                  ratio_to_conditional_budget=psd/8.386349200992e-31,
                  passed=abs(high-low)/high<.001 and tail/high<1e-5,
                  experimental_limit=False,
                  hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report), flush=True)
    if not report['passed']:
        raise RuntimeError('Convergence gate failed; retained all outputs')


if __name__ == '__main__':
    main()
