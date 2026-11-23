"""Strict parsing and descriptive comparison of released group summaries."""
import csv
import hashlib
import json
from pathlib import Path
import re
import numpy as np
from scripts.lattice_summary_replay import summary

NUMBER = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?'
AROUND = re.compile(r'Around\[\s*('+NUMBER+r')\s*,\s*('+NUMBER+r')\s*\]')


def parse_around(value):
    match = AROUND.fullmatch(value.strip())
    if match is None:
        raise ValueError('Only literal Around[mean,error] supported')
    mean, error = map(float, match.groups())
    if not np.isfinite([mean, error]).all() or error <= 0:
        raise ValueError('Finite mean and positive error required')
    return mean, error


def main():
    root = Path(__file__).resolve().parents[1]
    base = root/'data/raw/lattice-figure-pilot-v1'
    source = base/'Data Fig 3d.csv'
    receipt = json.loads((base/'receipts.json').read_text())
    expected = next(r['sha256'] for r in receipt['files'] if r['name'] == source.name)
    assert hashlib.sha256(source.read_bytes()).hexdigest() == expected
    blocks = root/'data/derived/lattice-summary-replay-v1/checks.json'
    paths = [source, blocks, Path(__file__), root/'scripts/lattice_summary_replay.py',
             root/'docs/lattice_group_protocol_20260925.md', root/'tests/test_lattice_group_check.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/lattice-group-check-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes), indent=2)+'\n')
    with source.open() as stream:
        rows = []
        for row in csv.reader(stream):
            assert len(row) == 2
            separation = float(row[0])
            assert np.isfinite(separation) and separation > 0
            mean, error = parse_around(row[1])
            rows.append(dict(separation_um=separation, mean=mean, error=error))
    assert len(rows) == 3
    combined = summary([r['mean'] for r in rows], [r['error'] for r in rows])
    prior = json.loads(blocks.read_text())
    # Suppress error rescaling: the released group's error conventions are unresolved.
    combined.pop('scaled_error')
    result = dict(rows=rows, descriptive_combination=combined,
                  mean_minus_block_mean=combined['mean']-prior['mean'],
                  mean_minus_published=combined['mean']-33.3,
                  error_minus_scaled_block_error=combined['standard_error']-prior['scaled_error'],
                  empirical_likelihood_qualified=False,
                  independent_dataset=False)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
