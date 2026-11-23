"""Conditional gradient coherence, without loading measurement amplitudes."""
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss

C = 299792458.
SIGMA = 220000./np.sqrt(2)
WIND = 220000.


def analytic(f, lag):
    a = np.pi*f*lag/C**2
    z = 1-2j*a*SIGMA**2
    characteristic = z**(-1.5)*np.exp(1j*a*WIND**2/z)
    return np.array([characteristic/z,
                     characteristic*(SIGMA**2/z+WIND**2/z**2)/(SIGMA**2+WIND**2)])


def quadrature(f, lag, order):
    x, w = hermgauss(order)
    v = np.sqrt(2)*SIGMA*x
    w = w/np.sqrt(np.pi)
    a = np.pi*f*lag/C**2
    transverse0 = w@np.exp(1j*a*v*v)
    transverse2 = w@(v*v*np.exp(1j*a*v*v))
    parallel0 = w@np.exp(1j*a*(v+WIND)**2)
    parallel2 = w@((v+WIND)**2*np.exp(1j*a*(v+WIND)**2))
    return np.array([transverse2*transverse0*parallel0/SIGMA**2,
                     transverse0**2*parallel2/(SIGMA**2+WIND**2)])


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/cavity-daily-design-v1/checks.json'
    span = json.loads(source.read_text())['span_s']
    rows = []
    max_error = 0.
    for lag in [41000., span]:
        for f in [1/41000., .001, .01, .1, .5]:
            value = analytic(f, lag)
            for order in [32, 64]:
                error = float(np.max(abs(value-quadrature(f, lag, order))))
                max_error = max(max_error, error)
                assert error < 1e-10
            np.testing.assert_allclose(analytic(f, -lag), value.conj(), atol=1e-14)
            assert np.max(abs(value)) <= 1+1e-14
            rows.append({'frequency_hz': f, 'lag_s': lag,
                         'transverse_correlation_magnitude': float(abs(value[0])),
                         'parallel_correlation_magnitude': float(abs(value[1])),
                         'parallel_minus_transverse_phase_rad': float(np.angle(value[1]/value[0]))})
    np.testing.assert_allclose(analytic(.5, 0), [1, 1], atol=1e-14)
    result = {'scope': 'Untruncated isotropic Gaussian velocities plus constant wind; no orbital motion, noise or data fit',
              'sigma_component_m_s': SIGMA, 'wind_m_s': WIND,
              'span_source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'max_quadrature_error': max_error, 'rows': rows}
    out = root/'data/derived/cavity-coherence-gate-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
