"""Frozen all-row weighted summary; no selection or new-physics fit."""
import csv
import hashlib
import json
from pathlib import Path
import numpy as np


def summary(values, errors):
    y, s = np.asarray(values, float), np.asarray(errors, float)
    if y.ndim != 1 or s.shape != y.shape or len(y) < 2 or not np.isfinite(y).all() or not np.isfinite(s).all() or np.any(s <= 0):
        raise ValueError('Finite paired data and positive uncertainties required')
    w = 1/s**2
    mean = float(np.sum(w*y)/np.sum(w))
    se = float(np.sqrt(1/np.sum(w)))
    chi = float(np.sum(((y-mean)/s)**2)/(len(y)-1))
    return dict(n=len(y), mean=mean, standard_error=se,
                reduced_chi_squared=chi, scaled_error=float(se*np.sqrt(chi)))


def main():
    root = Path(__file__).resolve().parents[1]
    base = root/'data/raw/lattice-figure-pilot-v1'
    receipts = json.loads((base/'receipts.json').read_text())
    for row in receipts['files']:
        assert hashlib.sha256((base/row['name']).read_bytes()).hexdigest() == row['sha256']
    paths = [base/'Data Fig 3a.csv', base/'Data Fig 3b.csv', base/'receipts.json',
             Path(__file__), root/'docs/lattice_replay_protocol_20260925.md',
             root/'data/raw/lattice-methods-arxiv-v1/manuscript.pdf']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/lattice-summary-replay-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, excluded_rows=0), indent=2)+'\n')
    with (base/'Data Fig 3a.csv').open() as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == ['Mean Value (nm/s^2)', 'Std (nm/s^2)']
        data = np.array([[float(r[k]) for k in reader.fieldnames] for r in reader])
    result = summary(data[:, 0], data[:, 1])
    with (base/'Data Fig 3b.csv').open() as stream:
        count = sum(int(r['Number']) for r in csv.DictReader(stream))
    result.update(histogram_total=count, preprint_count=552,
                  count_matches_preprint=result['n'] == 552,
                  mean_rounding_match=abs(result['mean']-33.3) <= .05,
                  error_rounding_match=abs(result['scaled_error']-5.6) <= .05,
                  chi_rounding_match=abs(result['reduced_chi_squared']-1.06) <= .005,
                  interpretation='Conditional summary replay, not likelihood qualification')
    np.savez_compressed(out/'blocks.npz', values=data[:, 0], errors=data[:, 1],
                        normalized_residuals=(data[:, 0]-result['mean'])/data[:, 1])
    result['archive_sha256'] = hashlib.sha256((out/'blocks.npz').read_bytes()).hexdigest()
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
