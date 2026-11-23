"""Descriptive fixed-cut summaries; no claim of qualified posterior recovery."""
import hashlib
import json
from pathlib import Path
import tarfile
import numpy as np


def describe(samples, names):
    return {name: np.quantile(samples[:, i], [.05, .5, .95]).tolist()
            for i, name in enumerate(names)}


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/epta-dr2new-powerlaw-v1'
    source = raw / 'hd_pl.tar.gz'
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == json.loads((raw / 'receipt.json').read_text())['sha256']
    with tarfile.open(source) as archive:
        parameters = archive.extractfile('hd_pl/pars.txt').read().decode().splitlines()
        chain = np.loadtxt(archive.extractfile('hd_pl/chain_1.txt'))
    names = ['gw_hd_gamma', 'gw_hd_log10_A']
    samples = chain[:, [parameters.index(name) for name in names]]
    assert np.isfinite(chain[:, :len(parameters)]).all()
    assert ((samples[:, 0] >= 0) & (samples[:, 0] <= 7)).all()
    assert ((samples[:, 1] >= -18) & (samples[:, 1] <= -10)).all()
    cuts = []
    for fraction in (0, .25, .5):
        start = int(len(samples)*fraction)
        cuts.append(dict(discard_fraction=fraction, start_row=start,
                         rows=len(samples)-start, quantiles=describe(samples[start:], names)))
    blocks = [dict(rows=len(block), quantiles=describe(block, names))
              for block in np.array_split(samples, 4)]
    differences = {name: float(np.ptp([cut['quantiles'][name][1] for cut in cuts]))
                   for name in names}
    report = dict(source_sha256=digest, status='descriptive_only_processing_unqualified',
                  quantile_probabilities=[.05,.5,.95], cuts=cuts, consecutive_blocks=blocks,
                  median_range_across_cuts=differences, published_reproduction_claimed=False)
    out = root / 'data/derived/epta-chain-diagnostics-v1'
    out.mkdir(exist_ok=False)
    (out / 'results.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
