"""Descriptive domain screen of published Kerr-conditional MCMC draws."""
import argparse
import hashlib
import json
from pathlib import Path
import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw231123-sample-v1'
OUT = ROOT / 'data/derived/gw231123-sample-screen-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    receipts = json.loads((RAW / 'receipt.json').read_text())
    for r in receipts:
        data = (RAW / r['name']).read_bytes()
        assert len(data) == r['bytes']
        assert hashlib.sha256(data).hexdigest() == r['sha256']
        assert 'md5:' + hashlib.md5(data).hexdigest() == r['publisher_checksum']
    with h5py.File(RAW / 'offset-12.0_modes-220_210.nc', 'r') as f:
        config = json.loads(f.attrs['config'])
        posterior = f['posterior']
        x = posterior['chi'][:]
        assert x.shape == (4, 1000) and np.isfinite(x).all()
        assert ((x >= 0) & (x <= .99)).all()
        assert not any(k in posterior for k in ('df', 'dg'))
        summary = dict(
            meaning='Descriptive equal-draw summaries of published Kerr-conditional MCMC, not a new physical coupling posterior',
            source_receipts=receipts, config=config,
            versions={k: str(f.attrs[k]) for k in ('ringdown_version', '_NCProperties')},
            sampler_metadata={k: str(v) for k, v in posterior.attrs.items()},
            spin_quantile_probabilities=[.05, .5, .95],
            spin_quantiles=np.quantile(x, [.05, .5, .95]).tolist(),
            draws=int(x.size),
            fraction_above_085=float(np.mean(x > .85)),
            fraction_above_0849=float(np.mean(x > .849)),
            chain_fractions_above_085=np.mean(x > .85, axis=1).tolist(),
            divergences=int(np.count_nonzero(f['sample_stats/diverging'][:])),
            independent_convergence_check='Not performed; fractions describe stored draws, not independent sample counts',
            posterior_variables=list(posterior),
            decision='HOLD_GW231123_METRICS_PRODUCTION: high-spin GR-neighborhood coverage missing; no clipping or extrapolation')
    if args.verify:
        assert json.loads(OUT.read_text()) == summary
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps({k: summary[k] for k in ('spin_quantiles', 'fraction_above_085',
                     'chain_fractions_above_085', 'divergences', 'decision')}))


if __name__ == '__main__':
    main()
