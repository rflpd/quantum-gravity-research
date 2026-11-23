"""Reproduce conditional thermal-noise scales; no spectral data fit."""
import hashlib
import json
import math
from pathlib import Path

KB = 1.380649e-23


def structural_psd(f_hz, inertia, omega0, quality, temperature):
    if not all(math.isfinite(v) and v > 0 for v in (f_hz, inertia, omega0, quality, temperature)):
        raise ValueError('Positive finite physical inputs required')
    return 4 * KB * temperature * inertia * omega0**2 / (quality * 2 * math.pi * f_hz)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/derived/lee-noise-conventions-v1'
    out.mkdir(exist_ok=False)
    inertia, omega0, quality, temperature = 91.7e-7, .0184, 1000., 300.
    rows = []
    for harmonic in (18, 36, 54, 120):
        frequency = harmonic * omega0 / (36 * 2 * math.pi)
        noise = structural_psd(frequency, inertia, omega0, quality, temperature)
        rows.append(dict(harmonic=harmonic, f_hz=frequency, omega_rad_s=2*math.pi*frequency,
                         one_sided_psd_N2m2_per_Hz=noise,
                         one_sided_psd_fNm2_per_Hz=noise/1e-30))
    assert math.isclose(rows[0]['one_sided_psd_N2m2_per_Hz']/rows[-1]['one_sided_psd_N2m2_per_Hz'], 120/18)
    assert math.isclose(structural_psd(.01, inertia, omega0, quality, temperature),
                        2*structural_psd(.02, inertia, omega0, quality, temperature))
    paths = ['scripts/lee_noise_conventions.py', 'tests/test_lee_noise_conventions.py',
             'data/raw/short-range-response-v1/lee2020.pdf',
             'data/raw/short-range-author-sources-v1/lee-thesis.pdf',
             'data/raw/lee-followup-v1/rotational-csl-v2.html']
    report = dict(inertia_kg_m2=inertia, omega0_rad_s=omega0,
                  f0_hz=omega0/(2*math.pi), period_s=2*math.pi/omega0,
                  quality_assumed_in_figure=quality, temperature_assumed_K=temperature,
                  rows=rows, confidence_limit=False, measured_psd_extracted=False,
                  hashes={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
