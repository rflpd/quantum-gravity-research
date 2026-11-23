"""Training-only bounded white+OU likelihood and conditional stationarity check."""
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np

from clock_training_noise import selected_values, masks, ROOT, COEFFICIENTS, SPLIT
from clock_gls_controls import interval


def innovations(t, values, fraction, tau):
    state = np.zeros(values.shape[1])
    variance = fraction
    out = np.empty_like(values)
    logdet = 0.
    for i in range(len(t)):
        if i:
            rho = np.exp(-(t[i]-t[i-1])/tau)
            state *= rho
            variance = rho*rho*variance+fraction*(-np.expm1(-2*(t[i]-t[i-1])/tau))
        total = variance+1-fraction
        error = values[i]-state
        out[i] = error/np.sqrt(total)
        gain = variance/total
        state += gain*error
        variance *= 1-gain
        logdet += np.log(total)
    return out, logdet


def fit(t, y, fraction, tau):
    x = np.column_stack([np.ones(len(t)), (t-t.mean())/86400])
    w, logdet = innovations(t, np.column_stack([y, x]), fraction, tau)
    beta = np.linalg.lstsq(w[:, 1:], w[:, 0], rcond=None)[0]
    residual = w[:, 0]-w[:, 1:]@beta
    variance = residual@residual/len(t)
    nll = .5*(len(t)*(np.log(2*np.pi*variance)+1)+logdet)
    return {'OU_variance_fraction': fraction, 'tau_seconds': tau,
            'total_sigma_fractional': float(np.sqrt(variance)*1e-15),
            'mean_coefficients_in_1e-15_units': beta.tolist(), 'nll_scaled_units': float(nll)}


def stationarity(t, y, model, seed=20261002):
    rng = np.random.default_rng(seed)
    fraction, tau = model['OU_variance_fraction'], model['tau_seconds']
    trials = 2048
    latent = np.empty((len(t), trials))
    latent[0] = rng.normal(size=trials)
    for i, dt in enumerate(np.diff(t), 1):
        rho = np.exp(-dt/tau)
        latent[i] = rho*latent[i-1]+np.sqrt(-np.expm1(-2*dt/tau))*rng.normal(size=trials)
    noise = np.sqrt(fraction)*latent+np.sqrt(1-fraction)*rng.normal(size=latent.shape)
    x = np.column_stack([np.ones(len(t)), (t-t.mean())/86400])
    draws = noise*(model['total_sigma_fractional']/1e-15)+ (x@model['mean_coefficients_in_1e-15_units'])[:, None]
    first = t < (t[0]+t[-1])/2
    observed = float(abs(np.log(np.var(y[first], ddof=1)/np.var(y[~first], ddof=1))))
    statistic = abs(np.log(np.var(draws[first], axis=0, ddof=1)/np.var(draws[~first], axis=0, ddof=1)))
    return {'observed_abs_log_variance_ratio': observed,
            'conditional_exceedance': interval(int(np.sum(statistic >= observed)), trials)}


def main():
    times, archive_hash = masks()
    previous_path = ROOT/'data/derived/clock-training-noise-v1/checks.json'
    previous = json.loads(previous_path.read_text())
    contract = json.loads((ROOT/'data/derived/clock-alpha-contract-v1/checks.json').read_text())
    results = {}
    with zipfile.ZipFile(ROOT/'data/raw/clock-network-2023-v1/campaign.zip') as z:
        for pair, t in zip(COEFFICIENTS, times):
            t = t[t < SPLIT]
            ticks = np.rint(t/.0864).astype(np.int64)+60000000000
            values = {}
            for name in z.namelist():
                if name.split('/')[0] == pair and name.endswith('.dat'):
                    with z.open(name) as stream:
                        chunk = selected_values(stream, set(map(int, ticks)), contract['stored_comparator_row_scales'][pair],
                                                7 if pair.startswith('NPL_') else 5)
                    assert not values.keys()&chunk.keys()
                    values.update(chunk)
            assert values.keys() == set(map(int, ticks))
            y = np.array([values[int(tick)] for tick in ticks])
            assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest() == previous['results'][pair]['normalized_training_values_sha256']
            assert hashlib.sha256(ticks.astype('<i8').tobytes()).hexdigest() == previous['results'][pair]['selected_tick_sha256']
            y = y/1e-15
            grid = [(0., 600.)]+[(f, tau) for f in [.05, .1, .2, .4, .7, .9, .99]
                                for tau in [600., 1800., 6000., 18000., 60000., 180000.]]
            fits = [fit(t, y, f, tau) for f, tau in grid]
            best = min(fits, key=lambda r: r['nll_scaled_units'])
            for model in fits:
                model['delta_nll'] = model['nll_scaled_units']-best['nll_scaled_units']
                if model['delta_nll'] <= 2:
                    model['stationarity'] = stationarity(t, y, model)
            results[pair] = {'grid_best': best, 'white_boundary': fits[0], 'all_grid_fits': fits}
            supported = [m['stationarity']['conditional_exceedance']['fraction'] for m in fits if 'stationarity' in m]
            print(pair, 'best', best, 'stationarity_range', [min(supported), max(supported)], flush=True)
    result = {'scope': 'Training-only coarse-grid phenomenological likelihood; conditional simulation checks, not discovery significance',
              'grid_delta_nll_2_is_not_confidence_region': True,
              'simulation_seed': 20261002, 'simulation_parameters_not_refitted': True,
              'archive_sha256': archive_hash, 'training_receipt_sha256': hashlib.sha256(previous_path.read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'reader_sha256': hashlib.sha256((ROOT/'scripts/clock_training_noise.py').read_bytes()).hexdigest(),
              'results': results}
    out = ROOT/'data/derived/clock-noise-profile-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')


if __name__ == '__main__':
    main()
