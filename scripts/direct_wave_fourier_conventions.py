"""Analytic finite-duration transform check; not black-hole physics evidence."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson


def signal(t):
    return (.7+.2j)*np.exp(-.5*((t-3.)/7.)**2)*np.exp(-.37j*t)


def transform(omega):
    offset = omega-.37
    return (.7+.2j)*np.sqrt(2*np.pi)*7*np.exp(-.5*(7*offset)**2)*np.exp(3j*offset)


def main():
    rows = []
    for samples in (4096, 8192):
        dt = 160/samples
        t = -80+dt*np.arange(samples)
        omega = 2*np.pi*np.fft.fftfreq(samples, dt)
        actual = samples*dt*np.fft.ifft(signal(t))*np.exp(-80j*omega)
        expected = transform(omega)
        error = float(np.linalg.norm(actual-expected)/np.linalg.norm(expected))
        reconstructed = np.fft.fft(actual*np.exp(80j*omega))/(samples*dt)
        inverse_error = float(np.linalg.norm(reconstructed-signal(t))/np.linalg.norm(signal(t)))
        assert error < 1e-11 and inverse_error < 1e-11
        rows.append(dict(samples=samples, forward_relative_l2=error, inverse_relative_l2=inverse_error))
    # Separate direct quadrature against the analytic spectrum, not an FFT roundtrip.
    omega = np.linspace(.37-12/7, .37+12/7, 10001)
    controls = []
    for t in (-5., 0., 10.):
        raw = simpson(transform(omega)*np.exp(-1j*omega*t), x=omega)
        canonical = simpson((2*np.pi*transform(omega))*np.exp(-1j*omega*t), x=omega)/(2*np.pi)
        target = 2*np.pi*signal(t)
        assert abs(raw-target)/abs(target) < 1e-11
        assert abs(canonical-target)/abs(target) < 1e-11
        wrong = raw/(2*np.pi)
        controls.append(dict(time=t, paper_raw_relative_error=float(abs(raw-target)/abs(target)),
                             canonical_converted_relative_error=float(abs(canonical-target)/abs(target)),
                             missing_conversion_relative_error=float(abs(wrong-target)/abs(target))))
    out = Path('data/derived/direct-wave-fourier-conventions-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Synthetic Gaussian-carrier convention control only; no source-sign proof',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  fft_checks=rows, direct_quadrature_checks=controls,
                  conclusion='Canonical spectrum = 2*pi * paper raw spectrum for the same reconstructed field')
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
