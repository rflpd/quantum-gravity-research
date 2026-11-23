"""Timing/flags-only audit; measurement and uncertainty columns are not parsed."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
STAR = ['NPL_YbE3-PTB_Yb_CombKnoten', 'NPL_YbE3-INRIM_ITYb1', 'SYRTE_Hg-NPL_YbE3']


def main():
    source = ROOT/'data/raw/clock-network-2023-v1'
    archive = source/'campaign.zip'
    with archive.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    assert digest == json.loads((source/'receipt.json').read_text())['sha256']
    channels, headers = {}, {}
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            if not entry.filename.endswith('.dat'):
                continue
            assert entry.file_size < 20*1024**2
            payload = z.read(entry)
            headers[entry.filename] = [line.decode() for line in payload.splitlines() if line.startswith(b'#')]
            pair = entry.filename.split('/')[0]
            values = np.loadtxt(io.BytesIO(payload), usecols=(0, 2), ndmin=2)
            assert np.isfinite(values).all()
            assert np.isin(values[:, 1], [0, 1, 2]).all()
            channels.setdefault(pair, []).append(values)
    rows, strict, experimental = [], {}, {}
    for pair, chunks in sorted(channels.items()):
        values = np.concatenate(chunks)
        seconds = (values[:, 0]-60000)*86400
        rounded = np.rint(seconds).astype(np.int64)
        error = float(np.max(abs(seconds-rounded)))
        ticks = np.rint(values[:, 0]*1e6).astype(np.int64)
        assert np.max(abs(values[:, 0]*1e6-ticks)) < .0001
        stamps = np.sort(ticks)
        duplicate = int(len(stamps)-len(np.unique(stamps)))
        assert duplicate == 0, f'Duplicate timestamps: {pair}'
        valid = np.sort(ticks[values[:, 1] == 2])
        strict[pair] = valid
        experimental[pair] = np.sort(ticks[values[:, 1] != 0])
        rows.append({'pair': pair, 'files': len(chunks), 'rows': len(values),
                     'flag_counts': {str(flag): int(np.count_nonzero(values[:, 1] == flag)) for flag in [0, 1, 2]},
                     'max_grid_rounding_error_s': error, 'duplicates': duplicate,
                     'min_mjd': float(values[:, 0].min()), 'max_mjd': float(values[:, 0].max()),
                     'ptb_sr3_quarantine': 'PTB_Sr3' in pair})
    overlap = strict[STAR[0]]
    for pair in STAR[1:]:
        overlap = np.intersect1d(overlap, strict[pair], assume_unique=True)
    all_flags_overlap = experimental[STAR[0]]
    for pair in STAR[1:]:
        all_flags_overlap = np.intersect1d(all_flags_overlap, experimental[pair], assume_unique=True)
    result = {'scope': 'Strict flag2 timestamp coincidence only; shared clock and links are not independent detectors',
              'archive_sha256': digest, 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'channels': rows, 'star_pairs': STAR, 'star_coincident_samples': len(overlap),
              'star_flag1_or_2_coincident_samples': len(all_flags_overlap),
              'timestamp_quantum_s': .0864,
              'star_first_last_mjd': [float(overlap[0]/1e6), float(overlap[-1]/1e6)] if len(overlap) else None,
              'timing_warning': 'Grid coincidence does not establish physical simultaneity without counter lag/time-scale metadata.'}
    out = ROOT/'data/derived/clock-network-coverage-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    (out/'headers.json').write_text(json.dumps(headers, indent=2)+'\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'channels'}, indent=2))
    for row in rows:
        print(row['pair'], row['flag_counts'], row['max_grid_rounding_error_s'])


if __name__ == '__main__':
    main()
