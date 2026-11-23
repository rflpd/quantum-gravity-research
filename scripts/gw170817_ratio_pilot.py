"""Provisional fixed-ratio likelihood diagnostic, not a calibrated GR test."""
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.integrate import quad
from scipy.stats import lognorm, norm

from gw170817_distance_audit import audit, RAW

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/gw170817-distance-v1/ratio_pilot.json'


def em_density():
    # Gaussian modulus error with independent Gaussian calibration offset,
    # marginalized under a flat distance prior on [1,100] Mpc.
    sigma = np.log(10)/5 * np.hypot(.08, .10)
    mean = np.log(10)/5 * (33.05-25)
    distribution = lognorm(sigma, scale=np.exp(mean+sigma*sigma))
    normalization = distribution.cdf(100)-distribution.cdf(1)

    def density(d):
        d = np.asarray(d)
        return distribution.pdf(d)/normalization * ((d >= 1) & (d <= 100))

    return density, distribution, normalization


def calculate():
    source = audit()
    paper_dir = ROOT / 'data/raw/gw170817-paper-v1'
    receipt = json.loads((paper_dir / 'receipt.json').read_text())
    assert hashlib.sha256((paper_dir / 'paper.pdf').read_bytes()).hexdigest() == receipt['sha256']
    with h5py.File(RAW / 'gw_and_skyloc_posteriors.hdf', 'r') as f:
        distance = f['samples/distance'][:]
    em, distribution, normalization = em_density()
    assert abs(quad(em, 1, 100, epsabs=1e-11)[0]-1) < 1e-9
    # Check that the transformed EM density is proportional to its original
    # likelihood; omitting the lognormal shift would insert a 1/d prior.
    points = np.array([25., 35., 40., 50., 60.])
    likelihood = norm.pdf(33.05, loc=5*np.log10(points)+25, scale=np.hypot(.08,.10))
    proportionality = em(points)/likelihood
    assert np.ptp(proportionality)/np.mean(proportionality) < 1e-12

    ratios = [.6, .8, 1., 1.2]
    quadrature_errors = []
    # Independent smooth-likelihood check of the 1/R change-of-variable factor.
    for r in ratios:
        direct = quad(lambda d: norm.pdf(r*d, 38, 8)*em(d), 1, 100,
                      epsabs=1e-12)[0]
        transformed = quad(lambda D: norm.pdf(D, 38, 8)*em(D/r)/r,
                           r, 100*r, epsabs=1e-12)[0]
        quadrature_errors.append(abs(direct-transformed))
    assert max(quadrature_errors) < 1e-11

    rows = []
    for r in ratios:
        w = em(distance/r)/r/distance**2
        assert np.isfinite(w).all() and np.all(w >= 0)
        assert np.count_nonzero(w) > 100
        # Intersect with the physical-distance prior before taking tail mass.
        lower, upper = np.clip([5/r, 80/r], 1, 100)
        em_missing = ((distribution.cdf(lower)-distribution.cdf(1)) +
                      (distribution.sf(upper)-distribution.sf(100))) / normalization
        assert 0 <= em_missing <= 1
        rows.append(dict(R=r, mean_weight=float(w.mean()),
                         weight_concentration_count=float(w.sum()**2/np.dot(w,w)),
                         em_mass_outside_GW_prior=float(em_missing)))
    reference = rows[2]['mean_weight']
    for row in rows:
        row['relative_to_R1'] = row.pop('mean_weight')/reference

    published = dict(distance_mpc=[23.43,39.84,47.78],
                     inclination_deg=[117.,145.5,170.6])
    observed = dict(distance_mpc=source['distance_mpc_q05_q50_q95'],
                    inclination_deg=source['inclination_deg_q05_q50_q95'])
    differences = {k: (np.array(observed[k])-v).tolist() for k,v in published.items()}
    return dict(source_sha256=source['source_sha256'], paper_sha256=receipt['sha256'],
                published_figure2_blue_quantiles=published,
                sample_minus_figure=differences,
                exact_figure_reproduction=False,
                figure_status='Close descriptive agreement; exceeds printed rounding. Cause unresolved.',
                assumptions=dict(modulus_mean=33.05, modulus_random_sigma=.08,
                                 modulus_calibration_sigma=.10,
                                 physical_distance_prior='Uniform [1,100] Mpc',
                                 GW_calibration='Nominal released run; not marginalized',
                                 inference='Fixed-R marginal-likelihood diagnostic only'),
                quadrature_change_of_variable_max_error=max(quadrature_errors),
                rows=rows,
                warnings=['Not a significance, Bayes factor, or posterior on R',
                          'Weight concentration is not independent MCMC ESS',
                          'Missing EM mass is not a bound on missing GW likelihood',
                          'No physical interpretation before calibration and reproduction issues resolved'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.check:
        assert json.loads(OUT.read_text()) == result
        print('Exact pilot replay PASS; scientific limitations retained')
    else:
        OUT.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
