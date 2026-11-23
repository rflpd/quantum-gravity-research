"""Complete-window MDEV diagnostic of released frequency samples."""
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'data/raw/cavity-source-pilot-v1/833000_s_874000_s_data_for_fig_2.txt'


def mdev(values, valid, m):
    """Unit-cadence discrete frequency MDEV; reject windows touching gaps."""
    values = np.asarray(values, dtype=float)
    valid = np.asarray(valid, dtype=bool)
    if m < 1 or int(m) != m or values.ndim != 1 or valid.shape != values.shape:
        raise ValueError('Invalid input')
    if not np.isfinite(values[valid]).all():
        raise ValueError('Nonfinite valid sample')
    kernel = np.convolve(np.ones(m), np.ones(m))
    kernel = np.pad(kernel, (m, 0)) - np.pad(kernel, (0, m))
    width = len(kernel)
    if len(values) < width:
        raise ValueError('No complete windows')
    mask_sum = np.r_[0, np.cumsum(~valid)]
    accepted = mask_sum[width:] == mask_sum[:-width]
    filtered = np.correlate(np.where(valid, values, 0), kernel, mode='valid') / m**2
    if not accepted.any():
        raise ValueError('No complete valid windows')
    return float(np.sqrt(np.mean(filtered[accepted]**2) / 2)), int(accepted.sum())


def main():
    body = INPUT.read_bytes()
    expected = '70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947'
    if hashlib.sha256(body).hexdigest() != expected:
        raise ValueError('Input identity changed')
    y = np.loadtxt(INPUT)
    rows = []
    for m in (1, 3, 10, 30, 50, 100, 200, 300, 1000):
        estimate, count = mdev(y, y != 0, m)
        rows.append({'tau_s': m, 'mdev': estimate, 'complete_windows': count})
    result = {'input_sha256': expected,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'status': 'diagnostic_only_counter_and_gap_convention_not_reproduced',
              'independent_window_count_claimed': False,
              'rows': rows}
    out = ROOT / 'data/derived/cavity-stability-pilot-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
