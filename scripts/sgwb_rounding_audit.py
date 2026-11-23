"""Bound text-rounding effects without changing the fixed SGWB replay mask."""
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def half_last_place(token):
    return float(Decimal(5).scaleb(Decimal(token).as_tuple().exponent - 1))


def mean_envelope(y, sigma, dy, ds):
    if np.any(sigma <= ds):
        raise ValueError('Uncertainty interval crosses zero')
    low_w, high_w = (sigma+ds)**-2, (sigma-ds)**-2
    products = np.array([(y-dy)*low_w, (y-dy)*high_w,
                         (y+dy)*low_w, (y+dy)*high_w])
    low_n = math.fsum(np.min(products, axis=0))
    high_n = math.fsum(np.max(products, axis=0))
    low_d, high_d = math.fsum(low_w), math.fsum(high_w)
    ratios = [n/d for n in (low_n, high_n) for d in (low_d, high_d)]
    return [min(ratios)-1e-20, max(ratios)+1e-20]


def main():
    raw = ROOT / 'data/raw/sgwb-o4a-replay-v1'
    path = raw / 'C_O4a_HL.txt'
    receipt = json.loads((raw / 'receipt.json').read_text())
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    if sha != receipt['sha256']:
        raise ValueError('Input checksum mismatch')
    rows = [line.split() for line in path.read_text().splitlines()
            if line.strip() and not line.startswith('#')]
    selected = [r for r in rows if float(r[3]) == 1 and 20 <= float(r[0]) <= 1726]
    y = np.array([float(r[1]) for r in selected])
    sigma = np.array([float(r[2]) for r in selected])
    dy = np.array([half_last_place(r[1]) for r in selected])
    ds = np.array([half_last_place(r[2]) for r in selected])
    interval = mean_envelope(y, sigma, dy, ds)
    weights = sigma**-2
    mean = math.fsum(weights*y)/math.fsum(weights)
    original = json.loads((ROOT / 'data/derived/sgwb-o4a-replay-v1/checks.json').read_text())
    if abs(mean-original['mean']) > 1e-22:
        raise AssertionError('Summation implementations disagree')
    published_rounding = [-2.25e-9, -2.15e-9]
    intersects = interval[0] <= published_rounding[1] and interval[1] >= published_rounding[0]
    result = {'scope': 'Conditional round-to-nearest printed-decimal envelope; not a physical error interval',
              'rows_unchanged': len(selected), 'fsum_mean': mean,
              'mean_rounding_envelope': interval,
              'published_rounding_interval': published_rounding,
              'rounding_can_explain_mismatch': intersects,
              'input_sha256': sha,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = ROOT / 'data/derived/sgwb-rounding-audit-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
