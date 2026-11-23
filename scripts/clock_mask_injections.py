"""Fixed-frequency synthetic diagnostic on deterministically thinned real masks."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.stats import chi2

from clock_alpha_contract import COEFFICIENTS, ROOT


def masks():
    archive = ROOT / 'data/raw/clock-network-2023-v1/campaign.zip'
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert digest == json.loads(archive.with_name('receipt.json').read_text())['sha256']
    result = []
    with zipfile.ZipFile(archive) as z:
        for pair in COEFFICIENTS:
            chunks = []
            for entry in z.infolist():
                if entry.filename.split('/')[0] == pair and entry.filename.endswith('.dat'):
                    d = np.loadtxt(io.BytesIO(z.read(entry)), usecols=(0, 2), ndmin=2)
                    assert np.isfinite(d).all() and np.isin(d[:, 1], [0, 1, 2]).all()
                    chunks.append(np.rint(d[d[:, 1] != 0, 0] * 1e6).astype(np.int64))
            ticks = np.unique(np.concatenate(chunks))
            # Integer microdays; bins anchored to MJD 60000, not nearest seconds.
            bins = ((ticks - 60000000000) * 864) // 6000000
            _, first = np.unique(bins, return_index=True)
            result.append((ticks[first] - 60000000000) * .0864)
    return result, digest


def residualize(x, nuisance):
    return x - nuisance @ np.linalg.lstsq(nuisance, x, rcond=None)[0]


def ou(t, rng, trials):
    out = np.empty((len(t), trials))
    out[0] = rng.normal(size=trials)
    for i, delta in enumerate(np.diff(t), 1):
        rho = np.exp(-delta / 3000.)
        out[i] = rho * out[i-1] + np.sqrt(-np.expm1(-2 * delta / 3000.)) * rng.normal(size=trials)
    return out


def main():
    times, digest = masks()
    frequency = 1e-4
    designs, unity, nuisance = [], [], []
    for t, k, tau in zip(times, map(float, COEFFICIENTS.values()), [30., 100.]):
        n = np.column_stack([np.ones(len(t)), (t - t.mean()) / np.ptp(t)])
        phasor = np.exp(2j * np.pi * frequency * t)
        h = 1 / (1 + 2j * np.pi * frequency * tau)
        designs.append(residualize(k * np.column_stack([(h * phasor).real, -(h * phasor).imag]), n))
        unity.append(residualize(k * np.column_stack([phasor.real, -phasor.imag]), n))
        nuisance.append(n)
    x = np.vstack(designs)
    xu = np.vstack(unity)
    gram = x.T @ x
    inverse = np.linalg.inv(gram)
    a = np.array([.8, .6])
    recovered = inverse @ x.T @ (x @ a)
    np.testing.assert_allclose(recovered, a, atol=1e-12)
    wrong = np.linalg.lstsq(xu, x @ a, rcond=None)[0]
    single = np.concatenate([designs[0] @ a, np.zeros(len(times[1]))])
    single_residual = single - x @ (inverse @ x.T @ single)
    assert np.linalg.norm(single_residual) > .1 * np.linalg.norm(single)
    # Separate site fits recover the injected amplitudes without enforcing coherence.
    site_estimates = [np.linalg.lstsq(d, d @ a, rcond=None)[0] for d in designs]
    np.testing.assert_allclose(site_estimates, np.tile(a, (2, 1)), atol=1e-12)
    rng = np.random.default_rng(20260925)
    trials = 1024
    nominal = float(chi2.ppf(.95, 2))
    stats = {}
    union = np.unique(np.concatenate(times))
    for model in ['white', 'correlated_OU']:
        if model == 'white':
            noise = rng.normal(size=(len(x), trials))
        else:
            common = ou(union, rng, trials)
            noise = np.vstack([
                (common[np.searchsorted(union, t)] + ou(t, rng, trials)) / np.sqrt(2.)
                for t in times
            ])
        # x is orthogonal to separate site offsets/slopes; no noise detrending needed.
        score = x.T @ noise
        q = np.sum(score * (inverse @ score), axis=0)
        threshold = float(np.quantile(q[:512], .95))
        stats[model] = {
            'nominal_white_threshold': nominal,
            'nominal_exceedances_of_1024': int(np.sum(q > nominal)),
            'training_512_empirical_95pct_threshold': threshold,
            'heldout_512_exceedances_empirical_threshold': int(np.sum(q[512:] > threshold)),
        }
    result = {
        'scope': 'Synthetic, thinned real masks; no observed amplitudes; not production significance calibration',
        'frequency_hz': frequency, 'bin_seconds_first_valid_only': 600,
        'site_counts': dict(zip(COEFFICIENTS, map(len, times))),
        'hypothetical_response_tau_seconds': [30, 100],
        'colored_noise': 'stationary unit-variance OU, tau=3000s, common+independent equal variance; not fitted',
        'seed': 20260925, 'trials_per_model': trials,
        'matched_recovery': recovered.tolist(),
        'unity_fit_to_mismatched_response': wrong.tolist(),
        'single_site_unexplained_energy_fraction': float(single_residual @ single_residual / (single @ single)),
        'noise_checks': stats,
        'archive_sha256': digest,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'numpy_version': np.__version__,
    }
    out = ROOT / 'data/derived/clock-mask-injections-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
