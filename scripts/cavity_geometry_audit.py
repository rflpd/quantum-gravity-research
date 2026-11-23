"""Independent, mask-only sensitivity audit of the published geometry notebook."""
import hashlib
import json
from pathlib import Path

import astropy
import astropy.units as u
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CYG = np.array([.46, -.49, .74])


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def location(lat, lon, height):
    return EarthLocation.from_geodetic(lon*u.deg, lat*u.deg, height*u.m)


def geometry(seconds, longitude):
    times = Time('2019-07-06T00:00:00', scale='utc') + np.asarray(seconds)*u.s
    npl = location(51.4268, longitude, 24)
    ptb = location(52.2950, 10.4578, 75)
    delta = (npl.get_gcrs_posvel(times)[0].xyz - ptb.get_gcrs_posvel(times)[0].xyz).to_value(u.m)
    length = np.linalg.norm(delta, axis=0)
    terrestrial = np.linalg.norm((npl.itrs.cartesian.xyz-ptb.itrs.cartesian.xyz).to_value(u.m))
    if np.max(abs(length/terrestrial-1)) > 1e-12:
        raise ValueError('Rotation changed baseline length')
    return CYG @ (delta/length), terrestrial


def main():
    iers.conf.auto_download = False
    table = iers.IERS_B.open(iers.IERS_B_FILE)
    notebook = ROOT/'data/raw/cavity-author-geometry-v1/calc_dailymod_ECI.ipynb'
    data = ROOT/'data/raw/cavity-source-pilot-v1/833000_s_874000_s_data_for_fig_2.txt'
    assert sha(notebook) == 'aa455807ac9281724aa2f6834b01df2345c65fa23d63b490623b433b36fc2aa9'
    assert sha(data) == '70759da49017feb4ef1da026b6b6e2fe69ea6e5745db62bffe529f61c38a1947'
    values = np.loadtxt(data)
    assert values.shape == (41001,) and np.isfinite(values).all()
    mask = values != 0
    # Notebook's end-exclusive 15:23 to 02:47 minute grid, not archive endpoints.
    minute_grid = np.arange(9*86400+15*3600+23*60, 10*86400+2*3600+47*60, 60)
    seconds = np.arange(833000, 874001)
    rows = []
    with iers.earth_orientation_table.set(table):
        for longitude in [.3442, -.3442]:
            minute, baseline = geometry(minute_grid, longitude)
            full, _ = geometry(seconds, longitude)
            rows.append({'npl_longitude_deg': longitude, 'baseline_m': float(baseline),
                         'notebook_minute_mean': float(minute.mean()),
                         'full_second_mean': float(full.mean()),
                         'valid_second_mean': float(full[mask].mean()),
                         'valid_second_rms': float(np.sqrt(np.mean(full[mask]**2))),
                         'valid_min': float(full[mask].min()), 'valid_max': float(full[mask].max())})
    # These compare implementation-independent geometrical facts, not signal recovery.
    east = location(0, 90, 0).itrs.cartesian.xyz.to_value(u.m)
    np.testing.assert_allclose(east, [0, 6378137, 0], atol=1e-8)
    assert mask.sum() == 28804
    assert all(abs(r['valid_second_mean']) <= r['valid_second_rms'] <= np.linalg.norm(CYG) for r in rows)
    result = {'scope': 'geometry and development mask only; no holdout amplitudes or likelihood',
              'source_commit': '4832c565e35ef8c4cf4629480b109bf8715b7e17',
              'notebook_sha256': sha(notebook), 'data_sha256': sha(data),
              'script_sha256': sha(Path(__file__)), 'astropy_version': astropy.__version__,
              'iers_b_sha256': sha(Path(iers.IERS_B_FILE)),
              'frame_assumption': 'rounded author ECI direction treated as GCRS; historical backend unspecified',
              'direction_norm': float(np.linalg.norm(CYG)),
              'notebook_saved_output': -.41509007919670454,
              'minute_samples': len(minute_grid), 'valid_samples': int(mask.sum()),
              'rows': rows,
              'limitations': ['West-longitude case changes sign only; exact cavity coordinates not independently established.',
                              'Mean and RMS are not interchangeable coupling estimators.',
                              'No calibrated noise, carrier, stochastic halo response or confidence limit.']}
    out = ROOT/'data/derived/cavity-geometry-audit-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
