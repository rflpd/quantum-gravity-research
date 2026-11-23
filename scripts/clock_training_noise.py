"""Frozen training-only descriptive diagnostics; never convert held-out values."""
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np

from clock_alpha_contract import COEFFICIENTS
from clock_mask_injections import ROOT, masks

SPLIT = 2201767.488


def selected_values(lines, wanted, scale, expected_fields=5):
    found = {}
    for number, line in enumerate(lines, 1):
        line = line.strip()
        if not line or line.startswith(b'#'):
            continue
        fields = line.split()
        if len(fields) != expected_fields:
            raise ValueError(f'Unexpected field count at line {number}')
        time, flag = float(fields[0]), float(fields[2])
        if not np.isfinite(time) or flag not in [0, 1, 2]:
            raise ValueError(f'Invalid time/flag at line {number}')
        tick = round(time*1e6)
        if abs(time*1e6-tick) >= .0001:
            raise ValueError(f'Off-grid time at line {number}')
        if tick not in wanted:
            continue
        if flag == 0 or tick in found or (tick-60000000000)*.0864 >= SPLIT:
            raise ValueError(f'Selection invariant failed at line {number}')
        with localcontext() as ctx:
            ctx.prec = 60
            value = float(Decimal(fields[1].decode('ascii'))/Decimal(scale))
        if not np.isfinite(value):
            raise ValueError(f'Invalid selected measurement at line {number}')
        found[tick] = value
    return found


def summary(t, y):
    median = np.median(y)
    days = (t-t.mean())/86400.
    design = np.column_stack([np.ones(len(t)), days])
    offset, slope = np.linalg.lstsq(design, y, rcond=None)[0]
    residual = y-design@np.array([offset, slope])
    return {'count': len(t), 'span_seconds': float(np.ptp(t)),
            'median': float(median), 'MAD_scaled': float(1.4826*np.median(abs(y-median))),
            'standard_deviation_ddof1': float(np.std(y, ddof=1)),
            'offset_at_mean_time': float(offset), 'slope_per_day': float(slope),
            'residual_standard_deviation_ddof1': float(np.std(residual, ddof=1)),
            'residual_MAD_scaled': float(1.4826*np.median(abs(residual-np.median(residual))))}, residual


def structure(t, y, residual):
    dt = t[None, :]-t[:, None]
    result = []
    for lag in [600, 1800, 3600, 7200, 14400, 28800]:
        i, j = np.where((dt >= .8*lag)&(dt <= 1.2*lag))
        result.append({'lag_seconds': lag, 'pair_count': len(i),
                       'mean_square_difference_raw': float(np.mean((y[j]-y[i])**2)) if len(i) else None,
                       'mean_square_difference_detrended': float(np.mean((residual[j]-residual[i])**2)) if len(i) else None})
    return result


def main():
    times, archive_hash = masks()
    contract = ROOT/'data/derived/clock-alpha-contract-v1/checks.json'
    scales = json.loads(contract.read_text())['stored_comparator_row_scales']
    archive = ROOT/'data/raw/clock-network-2023-v1/campaign.zip'
    results = {}
    with zipfile.ZipFile(archive) as z:
        for pair, t, expected in zip(COEFFICIENTS, times, [930, 2027]):
            t = t[t < SPLIT]
            ticks = np.rint(t/.0864).astype(np.int64)+60000000000
            assert len(ticks) == expected
            wanted = set(map(int, ticks))
            values = {}
            for entry in z.infolist():
                if entry.filename.split('/')[0] != pair or not entry.filename.endswith('.dat'):
                    continue
                with z.open(entry) as stream:
                    chunk = selected_values(stream, wanted, scales[pair],
                                            7 if pair.startswith('NPL_') else 5)
                assert not values.keys()&chunk.keys()
                values.update(chunk)
            assert values.keys() == wanted
            y = np.array([values[int(tick)] for tick in ticks])
            all_summary, residual = summary(t, y)
            midpoint = (t[0]+t[-1])/2
            halves = [summary(t[selection], y[selection])[0]
                      for selection in [t < midpoint, t >= midpoint]]
            results[pair] = {'full_training': all_summary, 'training_halves': halves,
                             'structure_functions': structure(t, y, residual),
                             'training_first_last_mjd': (ticks[[0, -1]]/1e6).tolist(),
                             'selected_tick_sha256': hashlib.sha256(ticks.astype('<i8').tobytes()).hexdigest(),
                             'normalized_training_values_sha256': hashlib.sha256(y.astype('<f8').tobytes()).hexdigest()}
    result = {'scope': 'Real training-only descriptive diagnostics, no spectrum, no physical inference',
              'split_seconds_since_MJD60000': SPLIT, 'late_amplitudes_converted': 0,
              'archive_sha256': archive_hash, 'contract_sha256': hashlib.sha256(contract.read_bytes()).hexdigest(),
              'protocol_sha256': hashlib.sha256((ROOT/'docs/clock_training_noise_protocol_20260925.md').read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'mask_script_sha256': hashlib.sha256((ROOT/'scripts/clock_mask_injections.py').read_bytes()).hexdigest(),
              'results': results}
    out = ROOT/'data/derived/clock-training-noise-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
