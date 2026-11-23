"""Period and two-band discrimination scales; no observational axion fit."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy import constants as sc


def main():
    # Frequencies from indexed official release README, not inspected UVFITS.
    frequencies = np.array([227.1, 229.1])*1e9
    wavelength_squared = (sc.c/frequencies)**2
    difference = wavelength_squared[0]-wavelength_squared[1]
    # For chi_i=A+RM*lambda_i^2 with independent equal sigma on chi_i.
    weights = np.array([-wavelength_squared[1], wavelength_squared[0]])/difference
    assert abs(weights.sum()-1) < 1e-12
    assert abs(weights @ wavelength_squared) < 1e-16
    amplification = float(np.linalg.norm(weights))
    periods = [dict(mass_energy_ev=m, period_days=sc.h/(m*sc.e)/86400)
               for m in (1e-22, 1e-21, 1e-20)]
    out = Path('data/derived/eht-axion-cadence-gate-v1')
    out.mkdir(exist_ok=False)
    report = dict(scope='Published-frequency/cadence feasibility only; not measured constraints',
        frequencies_ghz=(frequencies/1e9).tolist(), periods=periods,
        achromatic_angle_noise_amplification=amplification,
        achromatic_estimator_weights=weights.tolist(),
        assumptions=['Local unwrapped EVPA model; modulo-pi ambiguities not solved.',
                     'Equal independent per-band angle noise; real covariance not known.',
                     'Same underlying polarization structure across both frequencies.',
                     'Rest-frame mass-period conversion; no cloud binding/redshift correction.'],
        decision='Two nearby bands alone give weak Faraday/achromatic separation; spatial/time model needed',
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
