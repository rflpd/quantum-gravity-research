"""Compare released static metadata without reading posterior/evidence values."""
import configparser
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/nonlinear-release-v1'


def plain(value):
    if isinstance(value, bytes):
        return value.decode()
    if isinstance(value, np.ndarray):
        return [plain(v) for v in value.tolist()]
    if isinstance(value, np.generic):
        return plain(value.item())
    if isinstance(value, list):
        return [plain(v) for v in value]
    return value


def main():
    receipt = json.loads((RAW / 'receipt.json').read_text())
    source = RAW / 'H1L1-INFERENCE_TGR4.hdf'
    with source.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == receipt['sha256']
    config_path = ROOT / 'data/raw/nonlinear-ringdown-inventory-v1/config/inference-test-amplitude4.ini'
    cp = configparser.ConfigParser(interpolation=None)
    cp.read(config_path)
    excluded = {'log_evidence', 'dlog_evidence'}
    with h5py.File(source, 'r') as f:
        attrs = {k: plain(f.attrs[k]) for k in f.attrs if k not in excluded}
        groups = list(f)
        columns = list(f['samples'])
        # Dataset descriptors do not read their numerical payloads.
        shapes = {k: list(f['samples'][k].shape) for k in columns}
    differences = []
    for key, value in cp['static_params'].items():
        if key not in attrs:
            differences.append(dict(key=key, config=value, release=None, reason='MISSING_RELEASE_ATTRIBUTE'))
            continue
        actual = attrs[key]
        equal = (actual == float(value)) if isinstance(actual, (int, float)) else actual == value
        if not equal:
            differences.append(dict(key=key, config=value, release=actual, reason='VALUE_DIFFERS'))
    variables_match = set(cp['variable_params']) == set(attrs['variable_params'])
    result = dict(source_sha256=receipt['sha256'], config_sha256=hashlib.sha256(config_path.read_bytes()).hexdigest(),
        attributes=attrs, groups=groups, sample_columns=columns, sample_shapes=shapes,
        static_differences=differences, variable_names_match=variables_match,
        posterior_values_read=False, evidence_values_read=False,
        status='PRODUCTION_PROVENANCE_MISMATCH' if differences else 'STATIC_METADATA_MATCH_ONLY')
    dest = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/release_metadata.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if dest.exists():
        assert dest.read_text() == encoded
        print('Exact metadata replay PASS')
    else:
        dest.write_text(encoded)
    print(json.dumps(dict(status=result['status'], differences=differences,
                         variable_names_match=variables_match), indent=2))


if __name__ == '__main__':
    main()
