"""Differentiate the actual tail stress, rather than defining its divergence."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.fft import fft2, ifft2
from holographic_bulk_preparation_tail import TailContraction, tail_moments
from holographic_bulk_regulated_quantum_ward import NORMAL
from holographic_bulk_heat_preparation import cap_filter


def spatial_divergence(calc, z):
    _, V, _ = tail_moments(z, calc.p, calc.weight, 24)
    result = np.zeros((calc.size, calc.size))
    for start in range(0, len(calc.weights), 8):
        sl = slice(start, start+8)
        phase = np.exp(-1j*((calc.bx[sl, None, None]+calc.length/2)*calc.kx+
                           (calc.by[sl, None, None]+calc.length/2)*calc.ky))
        heat = ifft2(phase*np.exp(-.16**2*calc.p**2/2)).real/calc.d**2
        mask = np.stack([cap_filter(calc.xy, int(s)) for s in calc.signs[sl]])
        f = heat*mask[:, None, :]
        fh = fft2(f)
        div = f*ifft2(-calc.p**2*fh*V).real
        for k in (calc.kx, calc.ky):
            div += ifft2(1j*k*fh).real*ifft2(1j*k*fh*V).real
        result -= np.sqrt(2)*NORMAL*z*np.einsum('b,bij->ij', calc.weights[sl], div)
    return result


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-preparation-tail-divergence-v1'
    out.mkdir(parents=True, exist_ok=False)
    calc = TailContraction(source=8, size=129)
    rows = []
    for z in (.03, .16, .28):
        center = calc.preparation_tensor(z)[0]
        div_space = spatial_divergence(calc, z)
        A = calc.fields(z)[1]
        expected = np.sqrt(2)*z**5*A/2
        scale = np.maximum(np.max(abs(expected), axis=(1, 2)), 1e-14)
        for step in (1e-5, 5e-6):
            plus = calc.preparation_tensor(z+step)[0]
            minus = calc.preparation_tensor(z-step)[0]
            plus[1:] *= z+step
            minus[1:] *= z-step
            measured = z**4*(plus-minus)/(2*step)
            measured[0] += z**4*div_space
            measured[1:] -= z**4*center[1:]
            row = dict(z=z, step=step,
                       component_relative=(np.max(abs(measured-expected), axis=(1, 2))/scale).tolist())
            rows.append(row)
            with (out/f'z{z:.2f}-step{step}.json').open('x') as stream:
                json.dump(row, stream, indent=2, allow_nan=False)
            print(json.dumps(row), flush=True)
    maximum = max(v for row in rows for v in row['component_relative'])
    paths = ['scripts/holographic_bulk_preparation_tail_divergence.py',
             'scripts/holographic_bulk_preparation_tail.py',
             'data/derived/holographic-bulk-preparation-tail-v1/report.json']
    report = dict(rows=rows, max_relative=maximum, threshold=1e-6, passed=bool(maximum < 1e-6),
                  scope='Actual tail tensor derivative at fixed source8/grid129/regulator; not gravity.',
                  sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
    if not report['passed']:
        raise SystemExit('Actual tail divergence gate failed; report retained.')


if __name__ == '__main__':
    main()
