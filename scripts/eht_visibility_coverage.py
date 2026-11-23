"""Read-only coverage diagnostics; preserve nonconformant original FITS bytes."""
import hashlib
import json
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.time import Time


def main():
    root = Path('data/raw/eht-visibilities-v1')
    out = Path('data/derived/eht-visibility-coverage-v1')
    out.mkdir(exist_ok=False)
    rows = []
    sources = json.loads((root/'receipts.json').read_text())['sources']
    assert len(sources) == 8
    for source in sources:
        path = root/source['name']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256']
        row = dict(name=source['name'], source_path=source['path'],
                   fits_verification_error=source.get('error'))
        with fits.open(path) as hdus:
            d = hdus[0].data
            # Astropy sums duplicate DATE random parameters, applying each PZERO.
            t = np.asarray(d.par('DATE'), dtype=float)
            x = d.data.reshape(len(t), -1, 4, 3)
            assert x.shape[1] == 1
            x = x[:, 0]
            valid = np.isfinite(x).all(axis=2) & (x[:, :, 2] > 0)
            row.update(rows=len(t), utc_range=Time([t.min(), t.max()], format='jd').isot.tolist(),
                       span_hours=float(np.ptp(t)*24),
                       unique_timestamps=len(np.unique(t)),
                       integration_seconds=np.unique(d.par('INTTIM')).tolist(),
                       positive_finite_rows_by_correlation=dict(zip(['RR','LL','RL','LR'],
                           valid.sum(axis=0).tolist())),
                       all_four_valid_rows=int(valid.all(axis=1).sum()),
                       stations=hdus['AIPS AN'].data['ANNAME'].tolist(),
                       frequency_reference_hz=hdus[0].header['CRVAL4'])
        rows.append(row)
        print(json.dumps(row), flush=True)
    (out/'report.json').write_text(json.dumps(dict(files=rows,
        limitations=['Positive weight is not an SNR or closure-trace sensitivity test.',
                     'Calibration variants are not independent observations.',
                     'Frequency reference is not necessarily band center; inspect AIPS FQ.',
                     'FITS structural errors retained, not silently repaired.'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')


if __name__ == '__main__':
    main()
