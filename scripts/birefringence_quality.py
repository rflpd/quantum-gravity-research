"""Frozen descriptive checks; no likelihood fit or event ranking for discovery."""
import hashlib
import io
import json
from pathlib import Path
import tarfile

import h5py
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def weight_metrics(weights):
    w = np.asarray(weights, dtype=float)
    if w.ndim != 1 or not w.size or not np.all(np.isfinite(w)) or np.any(w < 0):
        raise ValueError('Invalid weights')
    peak = float(w.max())
    if peak <= 0:
        raise ValueError('Zero total weight')
    scaled = w / peak
    p = scaled / scaled.sum()
    ess = float(1 / np.dot(p, p))
    return dict(ess=ess, ess_fraction=ess / len(w),
                largest_normalized_weight=float(p.max()), zero_count=int((w == 0).sum()))


def main():
    raw = ROOT / 'data/raw/gw-birefringence-v1'
    out = ROOT / 'data/derived/gw-birefringence-v1'
    schema = json.loads((out / 'schema.json').read_text())
    with (raw / 'SSB.tar.gz').open('rb') as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == schema['archive_sha256']
    with tarfile.open(raw / 'SSB.tar.gz', 'r:gz') as archive:
        member = archive.getmember('SSB/ssb_posterior_samples_GWTC-4.0.h5')
        assert member.size < 64*1024**2
        payload = archive.extractfile(member).read()
    assert hashlib.sha256(payload).hexdigest() == schema['hdf_sha256']
    rows = {}
    with h5py.File(io.BytesIO(payload), 'r') as handle:
        for event in schema['selected_events']:
            data = handle[event][:]
            finite = {name: bool(np.isfinite(data[name]).all()) for name in data.dtype.names}
            checks = dict(all_finite=all(finite.values()),
                          ra_radians=bool(((data['ra'] >= 0) & (data['ra'] <= 2*np.pi)).all()),
                          dec_radians=bool((np.abs(data['dec']) <= np.pi/2).all()),
                          distance_positive=bool((data['luminosity_distance'] > 0).all()))
            try:
                metrics = weight_metrics(data['weights'])
                checks['weights_valid'] = True
            except ValueError as error:
                metrics = dict(error=str(error))
                checks['weights_valid'] = False
            support = {}
            for name in ('ssb_coeff', 'kv5_eff'):
                values = data[name]
                support[name] = dict(negative=int((values < 0).sum()),
                                     zero=int((values == 0).sum()),
                                     minimum=float(values.min()), maximum=float(values.max()))
            rows[event] = dict(samples=len(data), finite_columns=finite,
                               checks=checks, weights=metrics, observed_support=support)
    result = dict(hdf_sha256=schema['hdf_sha256'], events=rows,
                  all_integrity_checks_pass=all(all(r['checks'].values()) for r in rows.values()),
                  total_samples=sum(r['samples'] for r in rows.values()),
                  caveats=['ESS measures correction-weight concentration, not chain independence',
                           'Observed support is not prior support; no units inferred from extrema',
                           'No event posterior inference or discovery statistic computed'])
    destination = out / 'quality.json'
    encoded = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if destination.exists():
        assert destination.read_text() == encoded
        print('Exact data-quality replay PASS')
    else:
        destination.write_text(encoded)
    valid = [r['weights']['ess_fraction'] for r in rows.values() if r['checks']['weights_valid']]
    print(json.dumps(dict(events=len(rows), total_samples=result['total_samples'],
                         integrity_pass=result['all_integrity_checks_pass'],
                         ess_fraction_range=[min(valid), max(valid)] if valid else None,
                         negative_counts={name: sum(r['observed_support'][name]['negative'] for r in rows.values())
                                          for name in ('ssb_coeff', 'kv5_eff')}), indent=2))


if __name__ == '__main__':
    main()
