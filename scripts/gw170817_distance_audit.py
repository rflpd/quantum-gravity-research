"""Offline integrity and prior-shape audit; no new physical inference."""
import argparse
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw170817-distance-v1'
OUT = ROOT / 'data/derived/gw170817-distance-v1/audit.json'


def audit():
    receipt = json.loads((RAW / 'receipt.json').read_text())
    assert receipt['complete']
    for record in receipt['files']:
        data = (RAW / record['name']).read_bytes()
        assert len(data) == record['expected_bytes']
        assert hashlib.sha256(data).hexdigest() == record['sha256']
        assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest() == record['expected_git_blob']
    with h5py.File(RAW / 'gw_and_skyloc_posteriors.hdf', 'r') as f:
        samples = {k: v[:] for k, v in f['samples'].items()}
        assert {v.shape for v in samples.values()} == {(15444,)}
        assert all(np.isfinite(v).all() for v in samples.values())
        d, i = samples['distance'], samples['inclination']
        assert np.all((d >= 5) & (d <= 80))
        assert np.all((i > 0) & (i < np.pi))
        assert f.attrs['approximant'] == 'TaylorF2'
        assert bool(f.attrs['posterior_only'])
        assert np.allclose(np.degrees([f.attrs['ra'], f.attrs['dec']]),
                           [197.450374, -23.381495], atol=1e-5, rtol=0)
        p = f['likelihood_stats/prior'][:]
        # Constant-density mass/spin/time factors drop out of this residual.
        residual = p - 2*np.log(d) - np.log(np.sin(i))
        spread = float(np.ptp(residual))
        assert spread < 1e-8
        wrong_distance = float(np.ptp(p - np.log(np.sin(i))))
        wrong_orientation = float(np.ptp(p - 2*np.log(d)))
        assert wrong_distance > 1 and wrong_orientation > 1
        return dict(
            source_sha256=receipt['files'][1]['sha256'], rows=len(d),
            columns=sorted(samples),
            distance_mpc_q05_q50_q95=np.quantile(d, [.05,.5,.95]).tolist(),
            distance_mpc_min_max=[float(d.min()),float(d.max())],
            inclination_deg_q05_q50_q95=np.quantile(np.degrees(i), [.05,.5,.95]).tolist(),
            logprior_residual_range=spread,
            negative_controls_residual_ranges=dict(flat_distance=wrong_distance,
                                                  flat_inclination=wrong_orientation),
            distance_prior='D^2 within [5,80] Mpc, paper and stored prior shape',
            inclination_prior='sin(i), paper and stored prior shape',
            calibration='Separate sensitivity runs in paper; not certified marginalized here',
            figure_summary_reproduction='Pending: browser PDF screenshot failed',
            checks='PASS; no independent MCMC convergence or physics test')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = audit()
    if args.check:
        assert json.loads(OUT.read_text()) == result
        print('Exact offline replay PASS')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
