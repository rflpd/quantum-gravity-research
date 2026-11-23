"""Retrospective training-only shared versus daily variance prediction."""
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.special import gammaln
from scipy.stats import t as student

from clock_training_noise import ROOT, SPLIT, masks, selected_values

KAPPA = .01
ALPHA = 3.
BETA = 2.


def posterior(groups):
    n = sum(len(g) for g in groups)
    means = [float(g.mean()) if len(g) else 0. for g in groups]
    kappas = [KAPPA+len(g) for g in groups]
    centers = [len(g)*m/k for g, m, k in zip(groups, means, kappas)]
    b = BETA+.5*sum(float(np.sum((g-m)**2))+KAPPA*len(g)/k*m*m
                     for g, m, k in zip(groups, means, kappas))
    a = ALPHA+n/2
    logevidence = (-n/2*np.log(2*np.pi)+.5*sum(np.log(KAPPA/k) for k in kappas)
                   +ALPHA*np.log(BETA)-a*np.log(b)+gammaln(a)-gammaln(ALPHA))
    return a, b, kappas, centers, float(logevidence)


def assess(training, validation, shared):
    if shared:
        post = posterior(training)
        joint = posterior([np.concatenate([a, b]) for a, b in zip(training, validation)])[-1]-post[-1]
        params = [(post[0], post[1], k, m) for k, m in zip(post[2], post[3])]
    else:
        posts = [posterior([g]) for g in training]
        joint = sum(posterior([np.concatenate([a, b])])[-1]-p[-1]
                    for a, b, p in zip(training, validation, posts))
        params = [(p[0], p[1], p[2][0], p[3][0]) for p in posts]
    intervals = []
    for values, (a, b, k, m) in zip(validation, params):
        radius = student.ppf(.975, 2*a)*np.sqrt(b/a*(1+1/k))
        intervals.append({'count': len(values), 'outside_marginal_95': int(np.sum(abs(values-m)>radius)),
                          'predictive_center_scaled': m, 'predictive_halfwidth_scaled': float(radius)})
    return {'joint_log_predictive_density_scaled_units': float(joint), 'per_day': intervals,
            'outside_total': sum(v['outside_marginal_95'] for v in intervals)}


def main():
    pair = 'NPL_YbE3-NPL_Sr1'
    ts, digest = masks()
    ticks = np.rint(ts[0][ts[0] < SPLIT]/.0864).astype(np.int64)+60000000000
    wanted = set(map(int, ticks))
    receipt = ROOT/'data/derived/clock-training-noise-v1/checks.json'
    prior = json.loads(receipt.read_text())['results'][pair]
    contract = json.loads((ROOT/'data/derived/clock-alpha-contract-v1/checks.json').read_text())
    values, train, validation, boundaries = {}, [], [], []
    with zipfile.ZipFile(ROOT/'data/raw/clock-network-2023-v1/campaign.zip') as z:
        for name in sorted(z.namelist()):
            if name.split('/')[0] != pair or not name.endswith('.dat'):
                continue
            with z.open(name) as stream:
                chunk = selected_values(stream, wanted, contract['stored_comparator_row_scales'][pair], 7)
            if not chunk:
                continue
            assert not values.keys()&chunk.keys()
            values.update(chunk)
            kt = np.array(sorted(chunk), dtype=np.int64)
            y = np.array([chunk[int(k)] for k in kt])/1e-15
            # Integer midpoint of observed daily training span; no amplitude-dependent split.
            first = 2*kt < int(kt[0])+int(kt[-1])
            assert first.any() and (~first).any()
            train.append(y[first])
            validation.append(y[~first])
            boundaries.append({'member': name, 'midpoint_tick_twice': int(kt[0])+int(kt[-1]),
                               'fit_count': int(first.sum()), 'check_count': int((~first).sum())})
    assert values.keys() == wanted
    original = np.array([values[int(k)] for k in ticks])
    assert hashlib.sha256(original.astype('<f8').tobytes()).hexdigest() == prior['normalized_training_values_sha256']
    shared, daily = assess(train, validation, True), assess(train, validation, False)
    result = {'scope': 'Retrospective reuse of previously summarized training values; iid conditional Gaussian assumption, no final holdout access',
              'prior': {'mean': 0, 'kappa': KAPPA, 'inverse_gamma_shape': ALPHA, 'inverse_gamma_scale': BETA,
                        'measurement_unit': '1e-15 fractional comparator'},
              'boundaries': boundaries, 'shared_variance': shared, 'daily_variance': daily,
              'daily_minus_shared_log_predictive': daily['joint_log_predictive_density_scaled_units']-shared['joint_log_predictive_density_scaled_units'],
              'archive_sha256': digest, 'training_receipt_sha256': hashlib.sha256(receipt.read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'reader_sha256': hashlib.sha256((ROOT/'scripts/clock_training_noise.py').read_bytes()).hexdigest()}
    out = ROOT/'data/derived/clock-daily-predictive-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
