"""Freeze two sourced alpha responses and inspect their masks only."""
from decimal import Decimal, localcontext
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
COEFFICIENTS = {'NPL_YbE3-NPL_Sr1': '-6.01',
                'PTB_Yb1E2_CombYb-PTB_Yb_CombKnoten': '6.95'}


def main():
    raw = ROOT/'data/raw/clock-network-2023-v1'
    archive = raw/'campaign.zip'
    with archive.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    assert digest == json.loads((raw/'receipt.json').read_text())['sha256']
    metadata = {r['parsed'][0]['name']: r['parsed'][0] for r in json.loads((raw/'metadata.json').read_text())}
    times = {p: [] for p in COEFFICIENTS}
    with zipfile.ZipFile(archive) as z:
        for entry in z.infolist():
            pair = entry.filename.split('/')[0]
            if pair not in times or not entry.filename.endswith('.dat'):
                continue
            assert entry.file_size < 20*1024**2
            data = np.loadtxt(io.BytesIO(z.read(entry)), usecols=(0, 2), ndmin=2)
            assert np.isfinite(data).all() and np.isin(data[:, 1], [0, 1, 2]).all()
            ticks = np.rint(data[:, 0]*1e6).astype(np.int64)
            assert np.max(abs(data[:, 0]*1e6-ticks)) < .0001
            times[pair].append(ticks[data[:, 1] != 0])
    times = {p: np.unique(np.concatenate(v)) for p, v in times.items()}
    overlap = np.intersect1d(*times.values(), assume_unique=True)
    with localcontext() as ctx:
        ctx.prec = 60
        scales = {p: str(Decimal(metadata[p]['nu0B'])/Decimal(str(metadata[p]['sB']))) for p in times}
        ratio = str(Decimal('6.95')/Decimal('-6.01'))
    response = np.array([-6.01, 6.95])
    null = 1/response*np.array([1., -1.])
    np.testing.assert_allclose(null@response, 0, atol=1e-15)
    assert null[0] != 0 and null[1] != 0
    result = {'scope': 'Spatially uniform alpha variation; low-frequency matched-response assumption only; no amplitudes',
              'response_source': 'https://arxiv.org/pdf/2301.03433v1, Eq4 and paragraph below',
              'normalized_fractional_response': COEFFICIENTS,
              'stored_comparator_row_scales': scales,
              'PTB_over_NPL_signed_response': ratio,
              'null_weights_on_normalized_data': null.tolist(),
              'valid_nonzero_flag_counts': {p: len(t) for p, t in times.items()},
              'coincident_microday_tags': len(overlap),
              'coincident_first_last_mjd': [float(overlap[0]/1e6), float(overlap[-1]/1e6)] if len(overlap) else None,
              'archive_sha256': digest,
              'metadata_sha256': hashlib.sha256((raw/'metadata.json').read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = ROOT/'data/derived/clock-alpha-contract-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
