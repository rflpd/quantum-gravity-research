"""Compare printed response conventions; no empirical physics inference."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.stats import skewnorm


def main():
    source = Path('data/raw/xenon-calibration-v1/calibration.pdf')
    expected = '383c2bea69bfe528f6d29775335340f1322d537482c4efcc8b8070dc8d7a2fe7'
    assert hashlib.sha256(source.read_bytes()).hexdigest() == expected
    # Figure23 values transcribed from rendered PDF, not extracted curve points.
    a, b, c, d = .3842, .00477, 1.72, -1.169
    rows = []
    for energy in (2.82, 41.5, 163.9, 236.1):
        width_formula = a/np.sqrt(energy)+b
        shape_formula = c*energy**d
        for width_axis in (False, True):
            for shape_axis in (False, True):
                width = width_formula*(energy if width_axis else 1)
                shape = shape_formula*(energy if shape_axis else 1)
                distribution = skewnorm(shape, scale=width)
                mean, variance = distribution.stats(moments='mv')
                derived = width**2*(1-2*shape**2/(np.pi*(1+shape**2)))
                assert abs(variance-derived) < 1e-12
                # Independent quadrature of the printed Eq13 density form.
                mass = quad(distribution.pdf, -12*width, 12*width, epsabs=1e-11)[0]
                second = quad(lambda x: (x-mean)**2*distribution.pdf(x),
                              -12*width, 12*width, epsabs=1e-10)[0]
                assert abs(mass-1) < 1e-10 and abs(second-variance) < 1e-8
                printed_variance = width**2*(1-2*shape**2/(np.pi*(1+shape**2)**2))
                rows.append(dict(energy_kev=energy, width_formula_is_relative=width_axis,
                    shape_formula_is_divided_by_energy=shape_axis,
                    width_kev=float(width), shape=float(shape),
                    sigma_over_energy=float(np.sqrt(variance)/energy),
                    printed_eq15_sigma_over_energy=float(np.sqrt(printed_variance)/energy)))
    out = Path('data/derived/xenon-skew-convention-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Internal source-convention diagnostic, not detector validation or discovery',
        source_sha256=expected, rows=rows,
        decision='Do not choose a calibrated response solely from ambiguous labels; no parameter fit',
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(rows[:4], indent=2))


if __name__ == '__main__':
    main()
