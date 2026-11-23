"""Predeclared 0.01 Hz geometry/nuisance comparison; masks only."""
import json
from pathlib import Path

import astropy.units as u
from astropy.time import Time
from astropy.utils import iers
import numpy as np

from cavity_geometry_audit import ROOT, location, sha


def compare(signal, nuisance):
    qs, r = np.linalg.qr(signal)
    assert np.linalg.matrix_rank(r) == signal.shape[1]
    qn = np.linalg.qr(nuisance)[0]
    residual = qs-qn@(qn.T@qs)
    direct = qs-nuisance@np.linalg.lstsq(nuisance, qs, rcond=None)[0]
    np.testing.assert_allclose(residual, direct, atol=2e-13, rtol=0)
    energies = np.linalg.svd(residual, compute_uv=False)**2
    assert min(energies) >= 0 and max(energies) <= 1+1e-12
    return sorted(float(x) for x in energies)


def main():
    prior = ROOT/'data/derived/cavity-daily-design-v1/checks.json'
    hashes = json.loads(prior.read_text())['hashes']
    times = []
    for name, expected in hashes.items():
        path = ROOT/name
        assert sha(path) == expected
        values = np.loadtxt(path)
        assert np.isfinite(values).all()
        start = int(path.name.split('_')[0])
        times.append((start+np.arange(len(values)))[values != 0])
    t = np.sort(np.concatenate(times))
    iers.conf.auto_download = False
    with iers.earth_orientation_table.set(iers.IERS_B.open(iers.IERS_B_FILE)):
        utc = Time('2019-07-06T00:00:00', scale='utc')+t*u.s
        a = location(51.4268, -.3442, 24).get_gcrs_posvel(utc)[0].xyz
        b = location(52.295, 10.4578, 75).get_gcrs_posvel(utc)[0].xyz
        baseline = (a-b).to_value(u.m).T
    directions = baseline/np.linalg.norm(baseline, axis=1)[:, None]
    carrier = np.column_stack([np.cos(2*np.pi*.01*t), np.sin(2*np.pi*.01*t)])
    signal = np.column_stack([directions*carrier[:, j, None] for j in range(2)])
    day = np.column_stack([np.ones(len(t)), np.cos(2*np.pi*t/86400), np.sin(2*np.pi*t/86400)])
    solar = np.column_stack([day*carrier[:, j, None] for j in range(2)])
    covariance = np.linalg.inv(signal.T@signal)
    correlation = covariance/np.sqrt(np.outer(np.diag(covariance), np.diag(covariance)))
    coef = np.arange(1., 7.)
    np.testing.assert_allclose(np.linalg.lstsq(signal, signal@coef, rcond=None)[0], coef, atol=1e-11)
    same = compare(signal, signal)
    assert max(same) < 1e-24
    results = {'scope': 'Coherent geometry pilot; equal independent unit noise only; not calibrated instrument covariance or physical sensitivity',
               'frequency_hz': .01, 'samples': len(t), 'span_s': int(np.ptp(t)),
               'coordinate_assumption': 'Sign-corrected author sites; exact cavity survey unverified',
               'unmodulated_carrier_residual_energy': compare(signal, carrier),
               'solar_modulated_carrier_residual_energy': compare(signal, solar),
               'same_span_control': same,
               'coefficient_order': ['x_cos', 'y_cos', 'z_cos', 'x_sin', 'y_sin', 'z_sin'],
               'unit_noise_coefficient_covariance': covariance.tolist(),
               'coefficient_correlation': correlation.tolist(),
               'signal_design_condition': float(np.linalg.cond(signal)),
               'script_sha256': sha(Path(__file__)), 'geometry_helper_sha256': sha(ROOT/'scripts/cavity_geometry_audit.py'),
               'iers_b_sha256': sha(Path(iers.IERS_B_FILE)), 'input_hashes': hashes}
    out = ROOT/'data/derived/cavity-carrier-gate-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps({k: v for k, v in results.items() if 'covariance' not in k and 'correlation' not in k}, indent=2))


if __name__ == '__main__':
    main()
