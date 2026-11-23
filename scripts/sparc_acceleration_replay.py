"""Frozen RAR acceleration reconstruction; no fit or inferred galaxy labels."""
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import zipfile

from astropy import units as u
from astropy.table import Table
import numpy as np


def accelerations(data):
    data = np.asarray(data, dtype=float)
    if data.ndim != 2 or data.shape[1] != 8 or not np.isfinite(data).all():
        raise ValueError('Expected finite eight-column rotation data')
    if np.any(data[:, 0] <= 0):
        raise ValueError('Radius must be positive')
    components = data[:, 3:6]
    force = np.sum(components * np.abs(components) * [1., .5, .7], axis=1)
    conversion = ((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
    return np.column_stack((force/data[:, 0], data[:, 1]**2/data[:, 0])) * conversion


def rounded_counts(values):
    return Counter(tuple(f'{float(x):.2f}' for x in row) for row in values)


def compare_counts(left, right):
    a, b = rounded_counts(left), rounded_counts(right)
    keys = sorted(set(a) | set(b))
    return dict(matched_multiplicity=sum(min(a[k], b[k]) for k in keys),
                cells=[dict(log_gbar=k[0], log_gobs=k[1], reconstructed=a[k],
                            published=b[k]) for k in keys],
                ambiguous_shared_cells=sum(a[k] > 0 and b[k] > 0 and
                                           max(a[k], b[k]) > 1 for k in keys))


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw / 'receipts.json').read_text())
    for record in receipts:
        assert hashlib.sha256((raw / record['name']).read_bytes()).hexdigest() == record['sha256']
    membership_path = root / 'data/derived/sparc-selection-v1/selection.json'
    selection = json.loads(membership_path.read_text())
    records, logs = [], []
    with zipfile.ZipFile(raw / 'Rotmod_LTG.zip') as archive:
        for galaxy in selection['membership']:
            data = np.loadtxt(io.BytesIO(archive.read(galaxy['galaxy']+'_rotmod.dat')))
            acceleration = accelerations(data)
            for index in galaxy['retained_row_indices']:
                pair = acceleration[index]
                valid = bool(np.all(pair > 0))
                logpair = np.log10(pair).tolist() if valid else None
                records.append(dict(galaxy=galaxy['galaxy'], row_index=index,
                                    radius_kpc=float(data[index, 0]),
                                    acceleration_si=pair.tolist(), log_pair=logpair))
                if valid:
                    logs.append(logpair)
    rar = Table.read(raw / 'RAR.mrt', format='ascii.cds')
    published = np.column_stack([rar['gbar'], rar['gobs']])
    result = compare_counts(logs, published)
    result.update(reconstructed_rows=len(records), positive_rows=len(logs),
                  published_rows=len(published),
                  reconstructed_unmatched=len(logs)-result['matched_multiplicity'],
                  published_unmatched=len(published)-result['matched_multiplicity'],
                  disk_ml=.5, bulge_ml=.7,
                  unit_conversion=((u.km/u.s)**2/u.kpc).to(u.m/u.s**2),
                  selection_sha256=hashlib.sha256(membership_path.read_bytes()).hexdigest(),
                  rule='Exact two-decimal log acceleration cells, multiplicities retained',
                  limitations='No error-column comparison or unique identity inference; input rounding not propagated',
                  inputs=receipts, reconstructed=records)
    out = root / 'data/derived/sparc-acceleration-replay-v1'
    out.mkdir(exist_ok=False)
    (out / 'comparison.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('cells', 'reconstructed', 'inputs')}, indent=2))


if __name__ == '__main__':
    main()
