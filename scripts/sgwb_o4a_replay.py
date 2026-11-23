"""Fixed alpha=0 historical reproduction, not a current new-physics search."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://dcc.ligo.org/public/0204/G2502630/001/C_O4a_HL.txt'


def estimate(values, sigma):
    if not np.isfinite(values).all() or not np.isfinite(sigma).all() or np.any(sigma <= 0):
        raise ValueError('Invalid included data')
    weight = sigma**-2
    return float(np.sum(weight*values)/np.sum(weight)), float(np.sum(weight)**-0.5)


def main():
    raw = ROOT / 'data/raw/sgwb-o4a-replay-v1'
    out = ROOT / 'data/derived/sgwb-o4a-replay-v1'
    raw.mkdir(exist_ok=False)
    out.mkdir(exist_ok=False)
    with urllib.request.urlopen(URL, timeout=30) as response:
        data = response.read(4*1024**2+1)
        status = response.status
    if status != 200 or len(data) > 4*1024**2:
        raise ValueError('Download gate')
    (raw / 'C_O4a_HL.txt').write_bytes(data)
    receipt = {'url': URL, 'status': status, 'utc': datetime.now(timezone.utc).isoformat(),
               'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    (raw / 'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    table = np.loadtxt(io.BytesIO(data))
    if table.ndim != 2 or table.shape[1] != 4:
        raise ValueError('Schema mismatch')
    f, y, sigma, mask = table.T
    if not np.isfinite(f).all() or not np.all(np.diff(f) > 0) or not np.isin(mask, [0, 1]).all():
        raise ValueError('Frequency/mask gate')
    use = (mask == 1) & (f >= 20) & (f <= 1726)
    mean, error = estimate(y[use], sigma[use])
    # Match only the historical O4a alpha=0 row, not the updated O1-O4a row.
    matches = abs(mean/1e-9 - (-2.2)) <= 0.051 and abs(error/1e-9 - 5.8) <= 0.051
    result = {'scope': 'Historical alpha=0 reproduction; superseded cuts, no discovery inference',
              'rows': len(f), 'included': int(use.sum()), 'masked': int((mask == 0).sum()),
              'frequency_bounds': [float(f[0]), float(f[-1])],
              'mean': mean, 'sigma': error, 'published_mean': -2.2e-9,
              'published_sigma': 5.8e-9, 'matches_rounded_table_II': matches,
              'paper': 'https://dcc.ligo.org/public/0200/P2500349/009/isotropic_stochastic_paper_resubmitted_3.pdf',
              'input_sha256': receipt['sha256'],
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out / 'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
