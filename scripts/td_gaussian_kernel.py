"""Explicit Gaussian convention for a conditional least-decoherence kernel."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import erf


def rate_kernel(x):
    if not np.isfinite(x) or x < 0:
        raise ValueError('Finite nonnegative separation ratio required')
    if x < .01:
        return (x*x/12-x**4/160+x**6/2688)/np.sqrt(np.pi)
    return 1/np.sqrt(np.pi)-erf(x/2)/x


def spectral_kernel(x):
    def integrand(q):
        y = q*x
        # Stable 1-sinc near zero avoids cancellation in the quadrature control.
        one_minus_sinc = y*y/6-y**4/120+y**6/5040 if abs(y)<.01 else 1-np.sinc(y/np.pi)
        return np.exp(-q*q)*one_minus_sinc*2/np.pi
    return quad(integrand,0,np.inf,epsabs=1e-14,epsrel=1e-11)[0]


def rate(mass, separation, sigma):
    if not np.isfinite([mass,separation,sigma]).all() or mass<0 or separation<0 or sigma<=0:
        raise ValueError('Physical finite mass, separation and positive sigma required')
    return 6.67430e-11*mass**2/1.054571817e-34*rate_kernel(separation/sigma)/sigma


def main():
    root=Path(__file__).resolve().parents[1]
    folder=root/'data/raw/td-original-sources-v1'
    receipt=json.loads((folder/'receipts.json').read_text())
    for row in receipt['sources']:
        assert hashlib.sha256((folder/(row['name']+'.pdf')).read_bytes()).hexdigest()==row['sha256']
    paths=[Path(__file__),folder/'receipts.json',root/'docs/td_gaussian_protocol_20260925.md',
           root/'tests/test_td_gaussian_kernel.py']
    hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out=root/'data/derived/td-gaussian-kernel-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,ratios=[.01,.1,1,10]),indent=2)+'\n')
    rows=[]
    for x in (.01,.1,1.,10.):
        analytic,numeric=rate_kernel(x),spectral_kernel(x)
        error=abs(analytic-numeric)/analytic
        rows.append(dict(ratio=x,analytic=float(analytic),spectral=float(numeric),
                         relative_error=float(error),passed=bool(analytic>0 and error<1e-8)))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    result=dict(rows=rows,passed=all(r['passed'] for r in rows),experimental_constraint=False)
    (out/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
