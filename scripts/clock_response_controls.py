"""Synthetic response controls, not a calibration of the released clocks."""
import hashlib
import json
from pathlib import Path

import numpy as np


def main():
    # Deliberately hypothetical one-pole responses expose the unity-response error.
    frequency = np.array([1e-4, 1e-3, 5e-3])
    tau = np.array([30., 100.])
    response = 1 / (1 + 2j * np.pi * frequency[:, None] * tau)
    k = np.array([-6.01, 6.95])
    amplitude = .8 + .6j
    signal = response * k * amplitude
    naive_null = signal[:, 0] / k[0] - signal[:, 1] / k[1]
    corrected_null = signal[:, 0] / (k[0] * response[:, 0]) - signal[:, 1] / (k[1] * response[:, 1])
    np.testing.assert_allclose(corrected_null, 0, atol=1e-14)
    assert np.all(abs(naive_null) > .01)
    single_site = signal.copy()
    single_site[:, 1] = 0
    single_null = single_site[:, 0] / (k[0] * response[:, 0])
    np.testing.assert_allclose(single_null, amplitude, atol=1e-14)
    # Forward modeling is equivalent here without dividing noisy data by small H.
    forward_null = response[:, 1] * signal[:, 0] / k[0] - response[:, 0] * signal[:, 1] / k[1]
    np.testing.assert_allclose(forward_null, 0, atol=1e-14)
    result = {
        'scope': 'Synthetic algebra only; hypothetical transfer functions, no measured amplitudes or calibrated sensitivity',
        'frequency_hz': frequency.tolist(),
        'hypothetical_tau_seconds_NPL_PTB': tau.tolist(),
        'naive_null_magnitude_per_unit_alpha': abs(naive_null).tolist(),
        'corrected_null_max_abs': float(max(abs(corrected_null))),
        'forward_null_max_abs': float(max(abs(forward_null))),
        'single_site_control_null_magnitude': abs(single_null).tolist(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out = Path(__file__).resolve().parents[1] / 'data/derived/clock-response-controls-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
