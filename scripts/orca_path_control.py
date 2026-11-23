"""Independent geometry/column diagnostic, not an oscillation solver."""
import hashlib
import json
from pathlib import Path
import re

import numpy as np
from scipy.integrate import quad


def main():
    source = Path('data/raw/orca-propagation-sources-v1/src/PREM.jl')
    payload = source.read_bytes()
    assert hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest() == '400fa6816de710da10c553493af3536ed578a4ce'
    layers = []
    for lo, hi, coefficients in re.findall(r'Layer\("[^"]+", ([\d.]+), ([\d.]+), Polynomial\(\[([^\]]+)\]\)\)', payload.decode()):
        layers.append((float(lo), float(hi), [float(v) for v in coefficients.split(',')]))
    assert len(layers) == 11
    radius, depth = 6371., 2.
    rdet = radius - depth

    def length(c):
        return -rdet * c + np.sqrt(radius ** 2 - rdet ** 2 * (1 - c ** 2))

    def density(s, c):
        r = np.sqrt(rdet ** 2 + s ** 2 + 2 * rdet * s * c)
        for lo, hi, coefficients in layers:
            if lo <= r < hi:
                return np.polynomial.polynomial.polyval(r / radius, coefficients)
        raise ValueError('Point outside Earth')

    np.testing.assert_allclose([length(1), length(-1), length(0)],
                               [depth, 2 * radius - depth, np.sqrt(radius ** 2 - rdet ** 2)], rtol=1e-14)
    bins = json.loads(Path('data/raw/orca-release-v1/bins_433kt-y_v0.5.json').read_text())
    centers = (np.array(bins['cosT_true_bins'][:-1]) + bins['cosT_true_bins'][1:]) / 2
    rows = []
    for c in centers:
        total = length(c)
        breaks = [0., total]
        for _, boundary, _ in layers:
            disc = boundary ** 2 - rdet ** 2 * (1 - c ** 2)
            if disc > 0:
                for root in [-rdet * c - np.sqrt(disc), -rdet * c + np.sqrt(disc)]:
                    if 0 < root < total:
                        breaks.append(float(root))
        breaks = sorted(set(breaks))
        column = sum(quad(lambda s: density(s, c), lo, hi, epsabs=1e-7, epsrel=1e-11)[0]
                     for lo, hi in zip(breaks[:-1], breaks[1:]))
        checks = {}
        for samples in [20, 100, 1000]:
            edges = np.linspace(0, total, samples)
            estimate = np.sum([density(s, c) for s in (edges[:-1] + edges[1:]) / 2]) * total / (samples - 1)
            checks[str(samples)] = dict(column=float(estimate), relative_error=float((estimate - column) / column))
        rows.append(dict(cosine=float(c), length_km=float(total),
                         reference_column_g_cm3_km=column, samples=checks))
    summary = {str(n): max(abs(r['samples'][str(n)]['relative_error']) for r in rows) for n in [20, 100, 1000]}
    report = dict(scope='Integrated density only; no propagation or probability-error bound', rows=rows,
        maximum_absolute_relative_column_error=summary, source_sha256=hashlib.sha256(payload).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    out = Path('data/derived/orca-path-control-v1')
    out.mkdir(exist_ok=False)
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
