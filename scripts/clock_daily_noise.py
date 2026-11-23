"""NPL training-only daily dispersion audit, preserving original file boundaries."""
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np

from clock_training_noise import ROOT, SPLIT, masks, selected_values, summary


def decompose(groups):
    all_values = np.concatenate(groups)
    mean = np.mean(all_values)
    within = sum(float(np.sum((g-g.mean())**2)) for g in groups)
    between = sum(float(len(g)*(g.mean()-mean)**2) for g in groups)
    total = float(np.sum((all_values-mean)**2))
    np.testing.assert_allclose(within+between, total, rtol=1e-12, atol=0)
    return {'within_sum_squares': within, 'between_sum_squares': between,
            'total_sum_squares': total, 'between_fraction': between/total}


def main():
    pair = 'NPL_YbE3-NPL_Sr1'
    ts, digest = masks()
    t = ts[0][ts[0] < SPLIT]
    ticks = np.rint(t/.0864).astype(np.int64)+60000000000
    wanted = set(map(int, ticks))
    prior_path = ROOT/'data/derived/clock-training-noise-v1/checks.json'
    prior = json.loads(prior_path.read_text())['results'][pair]
    contract = json.loads((ROOT/'data/derived/clock-alpha-contract-v1/checks.json').read_text())
    values, daily, groups = {}, [], []
    with zipfile.ZipFile(ROOT/'data/raw/clock-network-2023-v1/campaign.zip') as z:
        for entry in sorted(z.infolist(), key=lambda e: e.filename):
            if entry.filename.split('/')[0] != pair or not entry.filename.endswith('.dat'):
                continue
            with z.open(entry) as stream:
                chunk = selected_values(stream, wanted, contract['stored_comparator_row_scales'][pair], 7)
            if not chunk:
                continue
            assert not values.keys()&chunk.keys()
            values.update(chunk)
            kt = np.array(sorted(chunk), dtype=np.int64)
            y = np.array([chunk[int(k)] for k in kt])
            seconds = (kt-60000000000)*.0864
            stats, _ = summary(seconds, y)
            stats.update({'archive_member': entry.filename, 'archive_crc32': entry.CRC,
                          'max_selected_gap_seconds': float(np.max(np.diff(seconds))) if len(y)>1 else None,
                          'mean': float(y.mean()),
                          'max_abs_deviation_from_median': float(np.max(abs(y-np.median(y))))})
            daily.append(stats)
            groups.append(y)
    assert values.keys() == wanted
    y = np.array([values[int(k)] for k in ticks])
    assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest() == prior['normalized_training_values_sha256']
    result = {'scope': 'Descriptive NPL daily training audit; no samples removed, no significance or signal fit',
              'archive_sha256': digest, 'training_receipt_sha256': hashlib.sha256(prior_path.read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'reader_sha256': hashlib.sha256((ROOT/'scripts/clock_training_noise.py').read_bytes()).hexdigest(),
              'daily_summaries': daily, 'variance_decomposition': decompose(groups)}
    out = ROOT/'data/derived/clock-daily-noise-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    for day in daily:
        print(day['archive_member'], day['count'], 'std', day['standard_deviation_ddof1'],
              'MAD', day['MAD_scaled'], 'gap', day['max_selected_gap_seconds'])
    print('decomposition', result['variance_decomposition'])


if __name__ == '__main__':
    main()
