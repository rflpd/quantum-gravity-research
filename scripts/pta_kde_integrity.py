"""Check downloaded KDE grids; no model fitting or discovery statistic."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from scipy.integrate import trapezoid


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/pta-kde-source-v1'
    data = (raw / 'ceffyl_data.zip').read_bytes()
    receipt = json.loads((raw / 'receipt.json').read_text())
    assert hashlib.sha256(data).hexdigest() == receipt['sha256']
    rows = []
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for name in archive.namelist():
            if not name.endswith('/density.npy'):
                continue
            prefix = name.removesuffix('density.npy')
            def read_array(filename):
                return np.load(io.BytesIO(archive.read(prefix + filename)), allow_pickle=False)
            logp = read_array('density.npy')
            grid = read_array('log10rhogrid.npy')
            frequencies = read_array('freqs.npy')
            assert logp.shape == (1, 30, len(grid))
            assert frequencies.shape == (30,)
            assert np.isfinite(logp).all() and np.isfinite(grid).all()
            assert np.isfinite(frequencies).all()
            assert (np.diff(grid) > 0).all() and (np.diff(frequencies) > 0).all()
            assert (frequencies > 0).all()
            assert np.allclose(frequencies / frequencies[0], np.arange(1, 31), rtol=1e-12)
            masses = trapezoid(np.exp(logp[0]), grid, axis=-1)
            rows.append(dict(prefix=prefix, grid_bounds=[float(grid[0]), float(grid[-1])],
                             frequency_min_hz=float(frequencies[0]),
                             frequency_max_hz=float(frequencies[-1]),
                             finite_log_density_entries=int(logp.size),
                             integrated_pdf_min=float(masses.min()),
                             integrated_pdf_max=float(masses.max()),
                             max_normalization_error=float(np.max(np.abs(masses-1)))))
    assert len(rows) == 3
    out = root / 'data/derived/pta-kde-integrity-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(rows, indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
