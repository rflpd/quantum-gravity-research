"""Reconstruct published SPARC quality cuts without fitting or tuning them."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table


def select_points(speed, error):
    return (speed > 0) & (error < 0.1 * speed)


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/sparc-source-gate-v1'
    for r in json.loads((raw / 'receipts.json').read_text()):
        assert hashlib.sha256((raw / r['name']).read_bytes()).hexdigest() == r['sha256']
    names = ['Galaxy', 'T', 'D', 'e_D', 'f_D', 'Inc', 'e_Inc', 'L36',
             'e_L36', 'Reff', 'SBeff', 'Rdisk', 'SBdisk', 'MHI', 'RHI',
             'Vflat', 'e_Vflat', 'Q', 'Ref']
    catalog = Table.read(raw / 'SPARC_Lelli2016c.mrt', format='ascii.no_header',
                         data_start=98, names=names, guess=False)
    rows = []
    with zipfile.ZipFile(raw / 'Rotmod_LTG.zip') as archive:
        for galaxy in catalog:
            data = np.loadtxt(io.BytesIO(archive.read(str(galaxy['Galaxy'])+'_rotmod.dat')))
            keep_galaxy = bool(galaxy['Q'] != 3 and galaxy['Inc'] >= 30)
            keep = select_points(data[:, 1], data[:, 2]) if keep_galaxy else np.zeros(len(data), bool)
            rows.append(dict(galaxy=str(galaxy['Galaxy']), quality=int(galaxy['Q']),
                             inclination=float(galaxy['Inc']), keep_galaxy=keep_galaxy,
                             original_rows=len(data), retained_rows=int(keep.sum()),
                             retained_row_indices=np.flatnonzero(keep).tolist()))
    result = dict(galaxies_before=175, galaxies_after=sum(r['keep_galaxy'] for r in rows),
                  rows_after_galaxy_cuts=sum(r['original_rows'] for r in rows if r['keep_galaxy']),
                  rows_after_velocity_cut=sum(r['retained_rows'] for r in rows),
                  published_counts=[153,3149,2693],
                  rule='Q != 3; inclination >= 30 deg; Vobs > 0; errV < 0.1 Vobs',
                  membership=rows)
    result['count_reproduction_passed'] = [result['galaxies_after'], result['rows_after_galaxy_cuts'],
                                          result['rows_after_velocity_cut']] == result['published_counts']
    out = root / 'data/derived/sparc-selection-v1'
    out.mkdir(exist_ok=False)
    (out / 'selection.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'membership'}, indent=2))


if __name__ == '__main__':
    main()
