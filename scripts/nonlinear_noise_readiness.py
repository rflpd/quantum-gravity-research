"""Verify existing noise inputs and record unresolved transfer assumptions."""
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.linalg import cholesky, toeplitz

ROOT = Path(__file__).resolve().parents[1]


def main():
    path = ROOT / 'data/raw/physics-bridge-references/reviewed_subset/ringdown_220_10M_source.nc'
    manifest = json.loads((ROOT / 'data/index/gw250114_reference_subset_manifest.json').read_text())
    product, = [r for r in manifest['products'] if r['path'] == str(path.relative_to(ROOT))]
    with path.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    assert digest == product['sha256']
    audit_path = ROOT / 'data/index/gw250114_reference_noise_audit.json'
    audit_raw = audit_path.read_bytes()
    previous = json.loads(audit_raw)
    assert previous['published_result_sha256'] == digest
    with h5py.File(path, 'r') as f:
        acfs = f['constant_data/acf'][:]
        times = f['constant_data/time'][:]
        scale = f['constant_data/scale'][:]
        ifos = [v.decode() if isinstance(v, bytes) else str(v) for v in f['constant_data/ifo'][:]]
        settings = json.loads(f.attrs['config'])
    assert np.isfinite(acfs).all() and np.array_equal(scale, [1.])
    checks = []
    for ifo, acf, time in zip(ifos, acfs, times):
        dt = np.diff(time)
        assert np.allclose(dt, 1/4096, rtol=0, atol=1e-12)
        # Positive definiteness of a subwindow is necessary, not validation of
        # its transfer to differently conditioned, earlier data.
        factor = cholesky(toeplitz(acf[:122]), lower=True)
        checks.append(dict(detector=ifo, sample_interval=float(np.median(dt)),
                           subwindow_samples=122, cholesky_finite=bool(np.isfinite(factor).all())))
    result = dict(reference_sha256=digest, previous_noise_audit_sha256=hashlib.sha256(audit_raw).hexdigest(),
        reference_condition=settings['condition'], reference_target=settings['target'],
        covariance_checks=checks, retained_conditioning_discrepancies=previous['detector_checks'],
        status='NO_GO_FOR_EVENT_LEVEL_DISCRIMINANT',
        reasons=['Local reference-conditioning differences remain unresolved.',
                 'Transfer from later-start reference covariance to early nonlinear setup not verified.',
                 'Current stochastic parent-fit prescription is not an established nuisance-marginalized likelihood.',
                 'Released nonlinear production metadata does not match the current configuration.'],
        scope='Readiness check only; no new strain fit, PSD estimate, sensitivity or anomaly statistic')
    dest = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/noise_readiness.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if dest.exists():
        assert dest.read_text() == encoded
        print('Exact noise-readiness replay PASS')
    else:
        dest.write_text(encoded)
    print(result['status'], checks)


if __name__ == '__main__':
    main()
