"""Exact cross-release correspondence for one preselected event, no fit."""
import hashlib
import io
import json
from pathlib import Path
import tarfile

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
EVENT = 'GW230601_224134'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    raw = ROOT / 'data/raw/gw-birefringence-v1'
    full = ROOT / 'data/raw/gw-birefringence-member-v1'
    inventory = json.loads((raw / 'inventory.json').read_text())
    receipt = json.loads((full / 'receipt.json').read_text())
    assert digest(raw / 'SSB.tar.gz') == inventory['sha256']
    assert digest(full / 'event.h5') == receipt['member_sha256']
    with tarfile.open(raw / 'SSB.tar.gz', 'r:gz') as archive:
        payload = archive.extractfile('SSB/ssb_posterior_samples_GWTC-4.0.h5').read()
    with h5py.File(io.BytesIO(payload), 'r') as handle:
        curated = handle[EVENT][:]
    with h5py.File(full / 'event.h5', 'r') as handle:
        group = handle['ssb_kv5_rerun_v1']
        complete = group['posterior_samples'][:]
        version = [v.decode() for v in group['version'][()]]
        packages = handle['version/packages'][()]
        package_matches = [str(row) for row in packages if 'bilby' in str(row).lower()]
    mapping = [('ra', 'ra'), ('dec', 'dec'), ('luminosity_distance', 'luminosity_distance'),
               ('ssb_coeff', 'ssb_coeff'), ('logL', 'log_likelihood'), ('kv5_eff', 'kv5')]
    checks = {}
    for left, right in mapping:
        a, b = curated[left], complete[right]
        same_shape = a.shape == b.shape
        checks[f'{left} == {right}'] = dict(exact=bool(same_shape and np.array_equal(a, b)),
                                           max_abs_difference=float(np.max(np.abs(a-b))) if same_shape else None)
    result = dict(event=EVENT, curated_samples=len(curated), full_samples=len(complete),
                  curated_archive_sha256=inventory['sha256'], full_sha256=receipt['member_sha256'],
                  same_order_checks=checks, version=version, package_matches=package_matches,
                  caveats=['No reordering or fitted transformation',
                           'One event only; correction weights not derived or validated',
                           'Same samples do not establish provenance for all other events'])
    path = ROOT / 'data/derived/gw-birefringence-v1/row_identity.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if path.exists():
        assert path.read_text() == encoded
        print('Exact cross-release replay PASS')
    else:
        path.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
