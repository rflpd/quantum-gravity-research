"""Strict subset parser and descriptive replay for the pinned one-day product."""
from datetime import datetime, timedelta
from decimal import Decimal
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def parse_clock(lines):
    header, series = [], {}
    in_header = True
    origin = datetime(2024, 2, 4)
    for number, line in enumerate(lines, 1):
        if in_header:
            header.append(line.rstrip())
            if 'END OF HEADER' in line:
                in_header = False
            continue
        a = line.split()
        if not a:
            continue
        if a[0] not in ['AS', 'AR'] or len(a) != 11 or int(a[8]) != 2:
            raise ValueError(f'Unsupported record layout at line {number}')
        if a[0] != 'AS' and a[1] != 'USN7':
            continue
        second = Decimal(a[7])
        if second != int(second) or not 0 <= second < 60:
            raise ValueError('Unsupported fractional/leap-second epoch')
        stamp = datetime(*map(int, a[2:7]))+timedelta(seconds=int(second))
        tick = int((stamp-origin).total_seconds())
        if tick < 0 or tick > 86400 or tick % 30:
            raise ValueError('Off-grid epoch')
        bias, error = [float(s.replace('D', 'E')) for s in a[9:11]]
        if not np.isfinite([bias, error]).all() or error < 0:
            raise ValueError('Invalid clock value/error')
        key = a[0]+':'+a[1]
        records = series.setdefault(key, {})
        if tick in records:
            raise ValueError('Duplicate epoch: possible discontinuity requires separate handling')
        records[tick] = (bias, error)
    if in_header or not any('3.00' in h and 'RINEX VERSION / TYPE' in h for h in header):
        raise ValueError('Missing header or unsupported version')
    if not any(h.strip().startswith('GPS') and 'TIME SYSTEM ID' in h for h in header):
        raise ValueError('Unsupported time system')
    if not any(h.startswith('USN7') and 'ANALYSIS CLK REF' in h for h in header):
        raise ValueError('Unexpected reference')
    return header, series


def weighted_series(frequencies):
    centered = frequencies-frequencies.mean(axis=1, keepdims=True)
    variance = np.var(centered, axis=1)
    if not np.all(np.isfinite(variance)&(variance > 0)):
        raise ValueError('Degenerate variance')
    weights = (1/variance)/sum(1/variance)
    return weights@centered, weights


def main():
    raw = ROOT/'data/raw/gps-product-pilot-v1'
    receipt = json.loads((raw/'receipt.json').read_text())
    record = next(r for r in receipt if 'CLK.CLK' in r['name'])
    path = raw/record['name']
    assert hashlib.sha256(path.read_bytes()).hexdigest() == record['sha256']
    with gzip.open(path, 'rt', encoding='ascii') as stream:
        header, series = parse_clock(stream)
    grid = list(range(0, 86401, 30))
    good, excluded = [], {}
    for key, records in sorted(series.items()):
        if not key.startswith('AS:'):
            continue
        if sorted(records) == grid:
            good.append(key)
        else:
            excluded[key] = {'missing_seconds': sorted(set(grid)-records.keys())}
    assert len(good) == 31 and list(excluded) == ['AS:G05']
    bias = np.array([[series[key][t][0] for t in grid] for key in good])
    frequencies = np.diff(bias, axis=1)/30.
    average, weights = weighted_series(frequencies)
    covariance = np.cov(frequencies, bias=True)
    empirical_variance = float(weights@covariance@weights)
    np.testing.assert_allclose(empirical_variance, np.var(average), rtol=1e-12, atol=0)
    reference = series.get('AR:USN7', {})
    reference_bias = np.array([r[0] for r in reference.values()])
    result = {'scope': 'Descriptive one-day processed-product replay, not calibrated physical inference or original-file replication',
              'complete_satellites': good, 'excluded_from_replay_not_deleted': excluded,
              'weights': dict(zip(good, weights.tolist())),
              'average_fractional_std': float(np.std(average)),
              'naive_independent_variance': float(np.sum(weights**2*np.diag(covariance))),
              'empirical_cross_covariance_variance': empirical_variance,
              'reference_records': len(reference),
              'reference_nonzero_bias_count': int(np.count_nonzero(reference_bias)),
              'header_comments': [h for h in header if 'COMMENT' in h],
              'source_sha256': record['sha256'],
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = ROOT/'data/derived/gps-clock-replay-v1'
    out.mkdir(exist_ok=False)
    # Positive-frequency spectrum is descriptive, not a peak significance test.
    np.savez(out/'descriptive.npz', frequency_hz=np.fft.rfftfreq(2880, 30),
             amplitude=2*abs(np.fft.rfft(average))/2880,
             frequency_covariance=covariance, weights=weights)
    result['array_sha256'] = hashlib.sha256((out/'descriptive.npz').read_bytes()).hexdigest()
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
