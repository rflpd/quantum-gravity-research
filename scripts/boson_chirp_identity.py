"""Audit an approximate chirp invariant; no observational inference."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def derivatives(a, b, u, tau):
    """Derivatives of f0 + a/u + b/u**2, u=1+t/tau."""
    return ((-a/u**2-2*b/u**3)/tau,
            (2*a/u**3+6*b/u**4)/tau**2,
            (-6*a/u**4-24*b/u**5)/tau**3)


def ratio(a, b, u, tau):
    d1, d2, d3 = derivatives(a, b, u, tau)
    if d2 == 0:
        raise ValueError('Undefined ratio at zero second derivative')
    return d1*d3/d2**2


def main():
    source = ROOT/'data/raw/boson-chirp-sources-v1/superrad-0.3.0-py3-none-any.whl'
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != 'be93cc8d31d9784741e7a8857ddca456d9b09c715ed14a52f4877fb5268be962':
        raise ValueError('Pinned wheel hash mismatch')
    rows = []
    with zipfile.ZipFile(source) as wheel:
        data = np.load(io.BytesIO(wheel.read('superrad/data/vector_freqshift_m1_interp.npz')),
                       allow_pickle=False)
        for target in (0.15, 0.2, 0.25):
            index = int(np.argmin(abs(data['alpha']-target)))
            alpha, lin, quad = (float(data[key][index]) for key in
                                ('alpha', 'lin_shift', 'quad_shift'))
            # q is a fixed illustrative cloud/BH mass ratio, not a measured remnant.
            q = 0.05
            a, b = lin*q, quad*q*q
            r = b/a
            j = ratio(a, b, 1., 1.)
            expected = 1.5*(1-r*r/(1+3*r)**2)
            if not np.isclose(j, expected, rtol=1e-13, atol=1e-15):
                raise AssertionError('Closed form disagrees with derivatives')
            rows.append(dict(target_alpha=target, table_alpha=alpha, q=q,
                             linear_coefficient=lin, quadratic_coefficient=quad,
                             quadratic_over_linear=r, J=j, J_minus_1p5=j-1.5))
    out = ROOT/'data/derived/boson-chirp-identity-v1'
    out.mkdir(exist_ok=False)
    result = dict(wheel_sha256=digest, rows=rows, interpretation=
                  'Published coefficient illustration, not data, full evolution, or new physics')
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
