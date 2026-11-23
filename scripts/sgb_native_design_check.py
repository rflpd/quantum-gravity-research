"""Compare a full compiled-kernel reconstruction with the frozen split design."""
import argparse
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
import sgb_extended_design as base
import sgb_split_design as prior
import sgb_native_split as native

OUT = base.ROOT/'data/derived/sgb-native-design-check-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    reference_path = prior.OUT/'design.npz'
    reference_report = json.loads((prior.OUT/'report.json').read_text())
    assert hashlib.sha256(reference_path.read_bytes()).hexdigest() == reference_report['array_sha256']
    native_report = json.loads((native.LIBRARY.parent/'report.json').read_text())
    for name, digest in native_report['hashes'].items():
        assert hashlib.sha256((base.ROOT/name).read_bytes()).hexdigest() == digest
    prior.MATRIX_PARTS = None
    with patch.object(prior, 'rows_product', native.rows_product), patch.object(base, 'block', prior.split_block):
        report, arrays = base.compute()
    with np.load(reference_path) as saved:
        assert set(saved.files) == set(arrays)
        checks = {key: dict(shape=list(value.shape), dtype=str(value.dtype),
                            exact=bool(np.array_equal(value, saved[key])))
                  for key, value in arrays.items()}
    paths = [Path(__file__), Path(native.__file__), Path(prior.__file__),
             native.LIBRARY, native.LIBRARY.parent/'report.json',
             reference_path, prior.OUT/'report.json']
    result = dict(checks=checks, passed=all(row['exact'] for row in checks.values()),
                  input_hashes=report['hashes'],
                  hashes={str(p.relative_to(base.ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Full degree26 reconstruction equivalence only; no new fit, convergence or physical validation.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(checks, indent=2), flush=True)
    assert result['passed'], 'Full compiled reconstruction differs from reference'


if __name__ == '__main__':
    main()
