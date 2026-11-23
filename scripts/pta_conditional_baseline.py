"""Conditional 14-bin HD power-law quadrature, not a discovery statistic."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.special import logsumexp

ROOT = Path(__file__).resolve().parents[1]


def log_rms(log_a, gamma, frequencies):
    fyr = 1 / (365.25 * 86400)
    tspan = 1 / frequencies[0]
    return (log_a[..., None] - 0.5 * np.log10(12 * np.pi**2 * tspan)
            + 0.5 * (gamma[..., None] - 3) * np.log10(fyr)
            - 0.5 * gamma[..., None] * np.log10(frequencies))


def evaluate(x, grid, density):
    db = grid[1] - grid[0]
    edges = grid - db / 2
    edges = np.append(edges, edges[-1] + db / 2)
    idx = np.searchsorted(edges, x) - 1
    overflow = np.any(idx >= len(grid), axis=-1)
    idx = np.clip(idx, 0, len(grid) - 1)
    values = density[np.arange(density.shape[0]), idx].sum(axis=-1)
    values += density.shape[0] * np.log(db)
    return np.where(overflow, -np.inf, values)


def quantiles(axis, mass):
    cdf = np.cumsum(mass) - 0.5 * mass
    return np.interp([0.05, 0.5, 0.95], cdf, axis).tolist()


def summarize(n, grid, density, frequencies):
    a = -18 + (np.arange(n) + 0.5) * 7 / n
    g = (np.arange(n) + 0.5) * 7 / n
    aa, gg = np.meshgrid(a, g, indexing='ij')
    x = log_rms(aa, gg, frequencies)
    logp = evaluate(x, grid, density)
    floor = (x < grid[0]).any(axis=-1)
    results = {}
    for mode in ('official_clamp', 'support_restricted'):
        lp = np.where(floor, -np.inf, logp) if mode == 'support_restricted' else logp
        norm = logsumexp(lp)
        if not np.isfinite(norm):
            raise ValueError('No finite posterior support')
        mass = np.exp(lp - norm)
        assert np.isclose(mass.sum(), 1)
        edge = ((aa < -17.9) | (aa > -11.1) | (gg < 0.1) | (gg > 6.9))
        results[mode] = dict(
            log10_a_quantiles=quantiles(a, mass.sum(axis=1)),
            gamma_quantiles=quantiles(g, mass.sum(axis=0)),
            floor_mass=float(mass[floor].sum()),
            any_prior_edge_mass=float(mass[edge].sum()))
    return dict(points_per_axis=n, results=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--spatial-nuisance', action='store_true')
    args = parser.parse_args()
    raw = ROOT / 'data/raw/pta-kde-source-v1'
    payload = (raw / 'ceffyl_data.zip').read_bytes()
    receipt = json.loads((raw / 'receipt.json').read_text())
    digest = hashlib.sha256(payload).hexdigest()
    assert digest == receipt['sha256']
    prefix = 'ceffyl_data/30f_fs{hd}_ceffyl /'
    if args.spatial_nuisance:
        prefix = 'ceffyl_data/30f_fs{hd+mp+dp+cp}_ceffyl_hd-only/'
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        def array(name):
            return np.load(io.BytesIO(archive.read(prefix + name)), allow_pickle=False)
        grid = array('log10rhogrid.npy')
        density = array('density.npy')[0, :14]
        frequencies = array('freqs.npy')[:14]
    assert density.shape == (14, len(grid))
    assert np.isfinite(density).all() and np.isfinite(grid).all()
    assert np.allclose([grid[0], grid[-1]], [-9, -4])
    assert np.allclose(np.diff(grid), grid[1] - grid[0])
    runs = [summarize(n, grid, density, frequencies) for n in (350, 700)]
    differences = {}
    for mode in ('official_clamp', 'support_restricted'):
        lo, hi = (r['results'][mode] for r in runs)
        differences[mode] = {
            k: float(np.max(np.abs(np.array(lo[k]) - np.array(hi[k]))))
            for k in ('log10_a_quantiles', 'gamma_quantiles', 'floor_mass')}
    passed = all(d['log10_a_quantiles'] < 0.02 and d['gamma_quantiles'] < 0.02
                 and d['floor_mass'] < 0.005 for d in differences.values())
    report = dict(status='conditional_not_independently_validated',
                  archive_sha256=digest, prefix=prefix, bins=list(range(1, 15)),
                  assumptions=['Original production priors preserved in corrected rerun',
                               'Frequency-factorized KDE is adequate',
                               '365.25-day year convention'],
                  runs=runs, refinement_differences=differences,
                  numerical_convergence_passed=passed)
    report['frequency_min_hz'] = float(frequencies[0])
    report['frequency_max_hz'] = float(frequencies[-1])
    out = ROOT / 'data/derived/pta-conditional-baseline-v1'
    if args.spatial_nuisance:
        baseline_bytes = (out / 'results.json').read_bytes()
        baseline = json.loads(baseline_bytes)
        reference = baseline['runs'][-1]['results']['official_clamp']
        current = runs[-1]['results']['official_clamp']
        report['baseline_results_sha256'] = hashlib.sha256(baseline_bytes).hexdigest()
        report['shared_data_not_independent'] = True
        report['median_differences_from_baseline'] = {
            k: current[k][1] - reference[k][1]
            for k in ('log10_a_quantiles', 'gamma_quantiles')}
        out = ROOT / 'data/derived/pta-spatial-sensitivity-v1'
    out.mkdir(exist_ok=False)
    (out / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
