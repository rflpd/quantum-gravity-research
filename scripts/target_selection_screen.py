"""Bounded qualification screen, not an observational discovery test."""
import argparse
from datetime import datetime, timezone
import gzip
import hashlib
import io
import json
from pathlib import Path
import shutil
import urllib.request
import unittest

import numpy as np
from scipy.linalg import solve_triangular

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/target-selection-v1'
RAW = ROOT / 'data/raw/target-selection-v1'
SOURCES = {
    'desi_release.html': 'https://data.desi.lbl.gov/doc/papers/dr2/',
    'tgr_paper_dcc.html': 'https://dcc.ligo.org/LIGO-P2500781/public/',
    'tgr_release.html': 'https://dcc.ligo.org/LIGO-P2600410/public/',
    'cosmology_dcc.html': 'https://dcc.ligo.org/LIGO-P2600018/public/',
    'cosmology_release.json': 'https://zenodo.org/api/records/20378418',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def acquire():
    RAW.mkdir(parents=True, exist_ok=True)
    receipt = RAW / 'receipts.json'
    if receipt.exists():
        entries = json.loads(receipt.read_text())
        for row in entries:
            if digest(RAW / row['file']) != row['sha256']:
                raise ValueError('Source receipt mismatch')
        return entries
    if any(RAW.iterdir()):
        raise RuntimeError('Partial acquisition: inspect before resuming')
    entries, total = [], 0
    for name, url in SOURCES.items():
        if shutil.disk_usage(ROOT).free < 100 * 1024**3 + 4 * 1024**2:
            raise RuntimeError('Disk floor')
        with urllib.request.urlopen(url, timeout=60) as response:
            data = response.read(4 * 1024**2 - total + 1)
            final_url = response.url
        total += len(data)
        if total > 4 * 1024**2:
            raise RuntimeError('Payload cap exceeded; do not retry automatically')
        path = RAW / name
        path.write_bytes(data)
        entries.append(dict(file=name, url=url, final_url=final_url,
                            retrieved_utc=datetime.now(timezone.utc).isoformat(),
                            bytes=len(data), sha256=digest(path)))
    receipt.write_text(json.dumps(entries, indent=2) + '\n')
    return entries


def residual(signal, nuisance):
    # Normalize columns so rank tolerance is insensitive to parameter units.
    norms = np.linalg.norm(nuisance, axis=0)
    a = nuisance[:, norms > 0] / norms[norms > 0]
    u, s, _ = np.linalg.svd(a, full_matrices=False)
    rank = int(np.sum(s > (s[0] * 1e-10 if len(s) else 0)))
    q = u[:, :rank]
    return signal - q @ (q.T @ signal), rank


def shape(z, kinds, om=.3, w0=-1., wa=0., order=96):
    nodes, weights = np.polynomial.legendre.leggauss(order)

    def e(x):
        a = 1 + x
        de = a**(3*(1+w0+wa)) * np.exp(-3*wa*x/a)
        return np.sqrt(om*a**3 + (1-om)*de)

    dm = z/2 * ((1/e(z[:, None]*(nodes+1)/2)) @ weights)
    dh = 1/e(z)
    values = {'DM_over_rs': dm, 'DH_over_rs': dh,
              'DV_over_rs': (z*dm*dm*dh)**(1/3)}
    return np.array([values[k][i] for i, k in enumerate(kinds)])


def bao_screen(step=1e-4, order=96):
    raw = ROOT / 'data/raw/cross-probe-v1'
    rows = np.loadtxt(io.BytesIO(gzip.decompress((raw/'bao_mean.gz').read_bytes())), dtype=str)
    cov = np.loadtxt(io.BytesIO(gzip.decompress((raw/'bao_cov.gz').read_bytes())))
    z, y, kinds = rows[:, 0].astype(float), rows[:, 1].astype(float), rows[:, 2]
    l = np.linalg.cholesky(cov)
    white = lambda x: solve_triangular(l, x, lower=True)
    p = np.array([.3, -1., 0.])
    f = shape(z, kinds, *p, order=order)
    amp = float(white(f) @ white(y) / (white(f) @ white(f)))
    jac = [white(amp*f)]  # derivative with respect to log amplitude
    for i in range(3):
        delta = np.eye(3)[i]*step
        jac.append(white(amp*(shape(z, kinds, *(p+delta), order=order)
                             - shape(z, kinds, *(p-delta), order=order))/(2*step)))
    projected, rank = residual(jac[-1], np.array(jac[:-1]).T)
    return dict(reference=p.tolist(), amplitude=amp, nuisance_rank=rank,
                sigma_wa_fixed_nuisance=float(1/np.linalg.norm(jac[-1])),
                sigma_wa_profiled=float(1/np.linalg.norm(projected)),
                retained_information_fraction=float(projected@projected/(jac[-1]@jac[-1])),
                measurements=len(y))


def run():
    if (OUT/'screen.json').exists():
        raise RuntimeError('Immutable output exists; use --test for verification')
    entries = acquire()
    result = {'status': 'QUALIFICATION_SCREEN_NOT_DISCOVERY', 'bao': bao_screen(),
              'bao_half_step': bao_screen(5e-5), 'bao_order_192': bao_screen(order=192)}
    z = np.array([.01, .1, .5, 1.])
    derivative = 1-(1+z)**(-2.5)
    r, rank = residual(derivative, np.eye(len(z)))
    result['gw_structural_control'] = dict(z=z.tolist(), fixed_n=2.5,
        dlog_distance_dXi_at_GR=derivative.tolist(),
        free_event_distance_nuisance_rank=rank, residual_norm=float(np.linalg.norm(r)),
        dn_derivative_at_GR=0., empirical_covariance=False)
    paths = [ROOT/'data/raw/cross-probe-v1'/n for n in ('bao_mean.gz', 'bao_cov.gz')]
    paths += [ROOT/'data/derived/black_hole_ringdown_forecast/summary.json', Path(__file__)]
    result['input_sha256'] = {str(p.relative_to(ROOT)): digest(p) for p in paths}
    result['new_source_bytes'] = sum(e['bytes'] for e in entries)
    result['cumulative_source_bytes'] = 2317436466 + result['new_source_bytes']
    result['source_receipts_sha256'] = digest(RAW/'receipts.json')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/'screen.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


class Tests(unittest.TestCase):
    def test_projection(self):
        n = np.array([[1., 0.], [1., 1.], [1., 2.]])
        s = np.array([3., 1., 4.])
        r, rank = residual(s, n)
        self.assertEqual(rank, 2)
        np.testing.assert_allclose(n.T@r, 0., atol=1e-13)
        np.testing.assert_allclose(residual(s, n*[1e-9, 1e9])[0], r, atol=1e-13)

    def test_absorbed_signal(self):
        np.testing.assert_allclose(residual(np.arange(4.), np.eye(4))[0], 0.)

    def test_lcdm_limit(self):
        from cross_probe_analysis import bao_shape
        z = np.array([.2, .5, 2.3])
        kinds = np.array(['DM_over_rs', 'DH_over_rs', 'DV_over_rs'])
        np.testing.assert_allclose(shape(z, kinds), bao_shape(z, kinds, .3), rtol=1e-12)

    def test_finite_difference_and_quadrature(self):
        base = bao_screen()['sigma_wa_profiled']
        self.assertAlmostEqual(base, bao_screen(5e-5)['sigma_wa_profiled'], places=5)
        self.assertAlmostEqual(base, bao_screen(order=192)['sigma_wa_profiled'], places=9)

    def test_artifact_replay(self):
        result = json.loads((OUT/'screen.json').read_text())
        self.assertEqual(result['bao'], bao_screen())
        for path, expected in result['input_sha256'].items():
            self.assertEqual(digest(ROOT/path), expected)
        self.assertEqual(digest(RAW/'receipts.json'), result['source_receipts_sha256'])
        for row in json.loads((RAW/'receipts.json').read_text()):
            self.assertEqual(digest(RAW/row['file']), row['sha256'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=['target_selection_screen'])
    else:
        run()
