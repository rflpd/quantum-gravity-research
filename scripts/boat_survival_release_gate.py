"""Inspect a deposited spectral table without manufacturing a likelihood."""
import hashlib
import json
from pathlib import Path

import numpy as np


def main():
    raw = Path('data/raw/boat-survival-gate-v1')
    record = json.loads((raw / 'record.json').read_text())
    entry = next(f for f in record['files'] if f['key'] == 'boat_data_5_14.csv')
    payload = (raw / 'spectrum.csv').read_bytes()
    checksum = 'md5:' + hashlib.md5(payload).hexdigest()
    assert checksum == entry['checksum']
    table = np.genfromtxt(raw / 'spectrum.csv', names=True)
    assert table.dtype.names == ('e_ref', 'e2dnde', 'e2dnde_errn', 'e2dnde_errp')
    assert all(np.all(np.isfinite(table[n]) & (table[n] > 0)) for n in table.dtype.names)
    assert np.all(np.diff(table['e_ref']) > 0)
    report = {
        'record_id': record['id'], 'publisher_checksum_verified': checksum,
        'rows': len(table), 'columns': table.dtype.names,
        'energy_range_TeV': [float(table['e_ref'].min()), float(table['e_ref'].max())],
        'points_above_30_TeV': int(np.sum(table['e_ref'] > 30)),
        'scope': 'Processed spectral points with asymmetric errors, not count-level likelihood',
        'metadata_files': [f['key'] for f in record['files']],
    }
    out = Path('data/derived/boat-survival-release-gate-v1')
    out.mkdir(exist_ok=False)
    (out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
