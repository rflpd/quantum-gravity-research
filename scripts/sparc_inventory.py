"""Cross-check labelled SPARC tables without fitting an acceleration law."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw / 'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw / r['name']).read_bytes()).hexdigest() == r['sha256']
    # This file's published byte offsets do not match its whitespace table.
    names = ['Galaxy', 'T', 'D', 'e_D', 'f_D', 'Inc', 'e_Inc', 'L36',
             'e_L36', 'Reff', 'SBeff', 'Rdisk', 'SBdisk', 'MHI', 'RHI',
             'Vflat', 'e_Vflat', 'Q', 'Ref']
    catalog = Table.read(raw / 'SPARC_Lelli2016c.mrt', format='ascii.no_header',
                         data_start=98, names=names, guess=False)
    assert len(catalog) == 175 and len(set(catalog['Galaxy'])) == 175
    rows = []
    with zipfile.ZipFile(raw / 'Rotmod_LTG.zip') as archive:
        for name in archive.namelist():
            galaxy = name.removesuffix('_rotmod.dat')
            assert galaxy in catalog['Galaxy']
            data = np.loadtxt(io.BytesIO(archive.read(name)))
            assert data.ndim == 2 and data.shape[1] == 8 and np.isfinite(data).all()
            assert (data[:, 0] > 0).all() and (data[:, 2] > 0).all()
            rows.append(dict(galaxy=galaxy, rows=len(data),
                             negative_gas_entries=int((data[:, 3] < 0).sum())))
    assert {r['galaxy'] for r in rows} == set(catalog['Galaxy'])
    rar = Table.read(raw / 'RAR.mrt', format='ascii.cds')
    bins = Table.read(raw / 'RARbins.mrt', format='ascii.cds')
    result = dict(galaxies=len(catalog), rotation_rows=sum(r['rows'] for r in rows),
                  rar_rows=len(rar), rar_bin_count=len(bins),
                  rar_bin_total=int(np.sum(bins['N'])), galaxy_inventory=rows,
                  rar_has_galaxy_labels=False, likelihood_qualified=False,
                  metadata_parser='Astropy whitespace table, data_start=98; CDS offsets fail')
    out = root / 'data/derived/sparc-inventory-v1'
    out.mkdir(exist_ok=False)
    (out / 'inventory.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'galaxy_inventory'}, indent=2))


if __name__ == '__main__':
    main()
