"""Audit fixed historical mask and perform a current summary-only consistency check."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.error
import urllib.request

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main():
    raw = ROOT / 'data/raw/sgwb-o4a-replay-v1'
    path = raw / 'C_O4a_HL.txt'
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    if sha != json.loads((raw / 'receipt.json').read_text())['sha256']:
        raise ValueError('Checksum mismatch')
    a = np.loadtxt(path)
    f, y, sigma, mask = a.T
    weights = sigma**-2
    low = (f >= 20) & (f <= 300)
    result = {
        'scope': 'Historical exclusion inventory and current published-summary algebra only',
        'input_sha256': sha, 'rows': len(f),
        'masked_count': int(np.sum(mask == 0)),
        'masked_percent': float(100*np.mean(mask == 0)),
        'low_band_masked_percent': float(100*np.mean(mask[low] == 0)),
        'nonfinite_by_column': np.sum(~np.isfinite(a), axis=0).tolist(),
        'nonpositive_sigma_count': int(np.sum(sigma <= 0)),
        'zero_inverse_variance_count': int(np.sum(weights == 0)),
        'nonfinite_inverse_variance_count': int(np.sum(~np.isfinite(weights))),
        'zero_point_estimate_count': int(np.sum(y == 0)),
        'warning': 'No undocumented finite sentinel values are inferred or removed.',
    }
    # Frozen alpha=0 Table III entries, P2600217-v10, in units of 1e-9.
    # Separate revised O1-O4a and O4b-O4c1 summaries, not overlapping totals.
    means, errors = np.array([1.1, 0.3]), np.array([4.8, 4.9])
    w = errors**-2
    combined = float(np.sum(w*means)/np.sum(w))
    combined_error = float(np.sum(w)**-0.5)
    result['current_summary_check'] = {
        'source': 'P2600217-v10 Table III alpha=0; rounded published inputs, not raw-data replay',
        'units': '1e-9', 'means': means.tolist(), 'errors': errors.tolist(),
        'combined': combined, 'combined_sigma': combined_error,
        'published_combined': 0.7, 'published_combined_sigma': 3.4,
        'matches_printed_precision': abs(combined-.7) < .05 and abs(combined_error-3.4) < .05,
        'difference_in_sigma': float((means[0]-means[1])/np.sqrt(np.sum(errors**2))),
        'assumption': 'Independent Gaussian summary errors; no additional calibration/systematic covariance reconstructed',
    }
    out = ROOT / 'data/derived/sgwb-exclusion-audit-v1'
    out.mkdir(exist_ok=False)
    receipts = []
    for name, url in [
        ('directory.html', 'https://dcc.ligo.org/public/0204/G2502630/001/'),
        ('readme_astro.md', 'https://dcc.ligo.org/public/0204/G2502630/001/readme_astro.md'),
    ]:
        item = {'url': url, 'utc': datetime.now(timezone.utc).isoformat()}
        try:
            with urllib.request.urlopen(url, timeout=30) as response:
                data = response.read(1024**2+1)
                item['status'] = response.status
            if len(data) > 1024**2:
                raise ValueError('Size cap')
            (out / name).write_bytes(data)
            item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        except urllib.error.HTTPError as error:
            item.update(status=error.code, error=str(error))
        except Exception as error:
            item['error'] = str(error)
        receipts.append(item)
    result['source_checks'] = receipts
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (out / 'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
