"""Descriptive instrumental sinusoid at one frozen frequency on training only."""
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np

from clock_training_noise import ROOT, SPLIT, masks, selected_values, COEFFICIENTS
from clock_noise_profile import innovations


def design(t):
    phase = 2*np.pi*1e-4*t
    return np.column_stack([np.ones(len(t)), (t-t.mean())/86400., np.cos(phase), np.sin(phase)])


def fit_fixed(t, y, model):
    x = design(t)
    w, _ = innovations(t, np.column_stack([y, x]), model['OU_variance_fraction'], model['tau_seconds'])
    beta = np.linalg.lstsq(w[:, 1:], w[:, 0], rcond=None)[0]
    covariance = np.linalg.inv(w[:, 1:].T@w[:, 1:])*model['total_sigma_fractional']**2
    return beta, covariance


def main():
    times, digest = masks()
    original_path = ROOT/'data/derived/clock-training-noise-v1/checks.json'
    original = json.loads(original_path.read_text())
    profile_path = ROOT/'data/derived/clock-noise-profile-v1/checks.json'
    profile = json.loads(profile_path.read_text())
    contract_path = ROOT/'docs/clock_fixed_fit_contract_20260925.md'
    scale = json.loads((ROOT/'data/derived/clock-alpha-contract-v1/checks.json').read_text())['stored_comparator_row_scales']
    results = {}
    with zipfile.ZipFile(ROOT/'data/raw/clock-network-2023-v1/campaign.zip') as z:
        for pair, t in zip(COEFFICIENTS, times):
            t = t[t < SPLIT]
            ticks = np.rint(t/.0864).astype(np.int64)+60000000000
            wanted, values = set(map(int, ticks)), {}
            for name in z.namelist():
                if name.split('/')[0] == pair and name.endswith('.dat'):
                    with z.open(name) as stream:
                        chunk = selected_values(stream, wanted, scale[pair], 7 if pair.startswith('NPL_') else 5)
                    assert not values.keys()&chunk.keys()
                    values.update(chunk)
            assert values.keys() == wanted
            y = np.array([values[int(k)] for k in ticks])
            assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest() == original['results'][pair]['normalized_training_values_sha256']
            fits = []
            for model in profile['results'][pair]['all_grid_fits']:
                if model['delta_nll'] > 2 and model['OU_variance_fraction'] != 0:
                    continue
                beta, covariance = fit_fixed(t, y, model)
                row = {'frozen_noise_model': model, 'coefficients': beta.tolist(),
                       'conditional_covariance': covariance.tolist(),
                       'conditional_standard_errors': np.sqrt(np.diag(covariance)).tolist(),
                       'amplitude_fractional': float(np.hypot(*beta[2:])),
                       'phase_radians_cos_omega_t_minus_phase': float(np.arctan2(beta[3], beta[2]))}
                fits.append(row)
                print(pair, model['OU_variance_fraction'], model['tau_seconds'], 'cos/sin', beta[2:],
                      'conditional_SE', np.sqrt(np.diag(covariance))[2:], flush=True)
            results[pair] = fits
    payload = {'scope': 'Descriptive fixed-frequency instrumental training fit only; no calibrated significance or physical inference',
               'frequency_hz': 1e-4, 'coefficient_order': ['offset', 'slope_per_day', 'cosine', 'sine'],
               'archive_sha256': digest, 'contract_sha256': hashlib.sha256(contract_path.read_bytes()).hexdigest(),
               'training_receipt_sha256': hashlib.sha256(original_path.read_bytes()).hexdigest(),
               'noise_profile_sha256': hashlib.sha256(profile_path.read_bytes()).hexdigest(),
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'whitening_script_sha256': hashlib.sha256((ROOT/'scripts/clock_noise_profile.py').read_bytes()).hexdigest(),
               'results': results}
    out = ROOT/'data/derived/clock-fixed-fit-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(payload, indent=2)+'\n')


if __name__ == '__main__':
    main()
