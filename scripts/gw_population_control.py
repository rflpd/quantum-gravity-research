"""Normalized artificial population on real injections; no scientific fit."""
import argparse
import hashlib
import json
from pathlib import Path
import unittest

import h5py
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp

from gw_selection_fetch import ROOT, RAW
from gw_selection_audit import detection, log_sums

OUT = ROOT / 'data/derived/gw-population-control-v1'
DRAW = ('lnpdraw_mass1_source_mass2_source_redshift_spin1_magnitude_spin1_polar_angle_'
        'spin1_azimuthal_angle_spin2_magnitude_spin2_polar_angle_spin2_azimuthal_angle')
PARAMS = ['mass1_source', 'mass2_source', 'redshift'] + [
    f'spin{i}_{p}' for i in (1, 2)
    for p in ('magnitude', 'polar_angle', 'azimuthal_angle')]


def density(rows):
    support = ((rows['mass2_source'] >= 10) & (rows['mass1_source'] <= 80)
               & (rows['mass2_source'] <= rows['mass1_source'])
               & (rows['redshift'] >= .01) & (rows['redshift'] <= .5))
    p = np.full(len(rows), 2 / 70**2 / .49)
    jac = np.ones(len(rows))
    for i in (1, 2):
        a, theta, phi = [rows[f'spin{i}_{v}'] for v in
                         ('magnitude', 'polar_angle', 'azimuthal_angle')]
        support &= (a > 0) & (a <= .8) & (theta > 0) & (theta < np.pi) & (phi >= 0) & (phi < 2*np.pi)
        p *= np.sin(theta) / (4*np.pi*.8)
        jac *= a*a*np.sin(theta)
    p[~support] = 0
    return p, support, jac


def normalization():
    mass = quad(lambda m1: quad(lambda m2: 2/70**2, 10, m1)[0], 10, 80)[0]
    z = quad(lambda _: 1/.49, .01, .5)[0]
    spin = (quad(lambda _: 1/.8, 0, .8)[0]
            * quad(lambda t: np.sin(t)/2, 0, np.pi)[0]
            * quad(lambda _: 1/(2*np.pi), 0, 2*np.pi)[0])
    return mass*z*spin**2


class Tests(unittest.TestCase):
    def test_normalization(self):
        self.assertAlmostEqual(normalization(), 1., places=12)

    def test_support_and_density(self):
        rows = np.zeros(3, dtype=[(n, 'f8') for n in PARAMS])
        rows['mass1_source'] = [30, 9, 20]
        rows['mass2_source'] = [20, 10, 30]
        rows['redshift'] = .2
        for i in (1, 2):
            rows[f'spin{i}_magnitude'] = .4
            rows[f'spin{i}_polar_angle'] = np.pi/2
            rows[f'spin{i}_azimuthal_angle'] = 1
        p, mask, jac = density(rows)
        np.testing.assert_array_equal(mask, [True, False, False])
        self.assertAlmostEqual(p[0], 2/70**2/.49/(4*np.pi*.8)**2)
        self.assertAlmostEqual(jac[0], .4**4)
        self.assertTrue(np.all(p[1:] == 0))


def run(verify=False):
    output = OUT / 'result.json'
    if output.exists() and not verify:
        raise RuntimeError('Immutable result exists')
    receipt = json.loads((ROOT/'data/derived/gw-selection-v1/receipt.json').read_text())
    assert receipt['status'] == 'VERIFIED'
    path = RAW / receipt['source']['key']
    with path.open('rb') as f:
        sha = hashlib.file_digest(f, 'sha256').hexdigest()
    assert sha == receipt['sha256']
    counts = dict(stored=0, support=0, selected_support=0)
    first = second = maximum = -np.inf
    direct = np.longdouble(0)
    coordinate_error = 0.
    with h5py.File(path, 'r') as h:
        searches = [s.decode() if isinstance(s, bytes) else str(s) for s in h.attrs['searches']]
        fars = [s+'_far' for s in searches]
        snr = 'semianalytic_observed_phase_maximized_snr_net'
        ds = h['events']
        for start in range(0, len(ds), 32768):
            r = ds.fields(PARAMS+[DRAW, 'weights', snr]+fars)[start:start+32768]
            assert all(np.all(np.isfinite(r[n])) for n in PARAMS)
            p, support, jac = density(r)
            selected = detection(r[snr], np.array([r[n] for n in fars]))
            lp = np.full(len(r), -np.inf)
            lp[support] = np.log(p[support])
            a, b = log_sums(lp, r[DRAW], r['weights'], selected)
            first, second = np.logaddexp(first, a), np.logaddexp(second, b)
            k = support & selected & (r['weights'] > 0)
            if np.any(k):
                lw = np.log(r['weights'][k])+lp[k]-r[DRAW][k]
                maximum = max(maximum, float(np.max(lw)))
                direct += np.sum(r['weights'][k].astype(np.longdouble)
                                 * p[k].astype(np.longdouble)
                                 * np.exp(-r[DRAW][k].astype(np.longdouble)))
                # Independent Cartesian target: uniform magnitude, isotropic direction.
                cart = np.full(k.sum(), 2/70**2/.49)
                for i in (1, 2):
                    cart /= 4*np.pi*.8*r[f'spin{i}_magnitude'][k]**2
                cart_ratio = np.log(cart) - (r[DRAW][k]-np.log(jac[k]))
                coordinate_error = max(coordinate_error, float(np.max(abs(cart_ratio-(lp[k]-r[DRAW][k])))))
            counts['stored'] += len(r)
            counts['support'] += int(support.sum())
            counts['selected_support'] += int((support & selected).sum())
        generated = float(h.attrs['total_generated'])
    error = float(abs(np.exp(np.longdouble(first))/direct-1))
    assert error < 1e-12 and coordinate_error < 1e-11
    assert abs(normalization()-1) < 1e-12
    result = dict(status='ARTIFICIAL_NORMALIZED_POPULATION_DIAGNOSTIC_NOT_INFERENCE',
                  counts=counts, normalization_quadrature=normalization(),
                  selection_estimate=float(np.exp(first)/generated),
                  concentration_ess_not_calibrated_variance=float(np.exp(2*first-second)),
                  largest_selected_weight_fraction=float(np.exp(maximum-first)),
                  independent_sum_relative_error=error,
                  max_polar_cartesian_logratio_error=coordinate_error,
                  complete_proposal_support_verified=False,
                  production_configuration_verified=False,
                  source_sha256=sha,
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  scope_sha256=hashlib.sha256((ROOT/'docs/gw_population_control_scope_20260924.md').read_bytes()).hexdigest())
    if verify:
        assert json.loads(output.read_text()) == result
        print('Exact population-control replay passed.')
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=['gw_population_control'])
    else:
        run(args.verify)
