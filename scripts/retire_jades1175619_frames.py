"""Retire three full frames from the rejected X-ray-counterpart promotion."""
import argparse
import csv
import json
import os
from pathlib import Path
import shlex
from urllib.request import Request, urlopen
import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.nddata import Cutout2D
from astropy.wcs import WCS
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/retention/jades1175619-retired-v1'
PREFIX = 'data/raw/jades-1175619-nircam/'
NAMES = [f'jw01181-o007_t008_nircam_clear-{band}_i2d.fits' for band in ('f277w', 'f356w', 'f444w')]


def persist(path, record):
    with path.open('x') as stream:
        json.dump(record, stream, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--delete', action='store_true', required=True)
    parser.parse_args()
    if OUT.exists():
        raise FileExistsError('Preserve retirement history')
    with (ROOT / 'data/retention/retention_ledger.csv').open() as stream:
        ledger = {r['path']: r for r in csv.DictReader(stream)}
    kept = [ROOT / 'docs/jades_1175619_candidate_note.md',
            ROOT / 'data/index/jades_1175619_nircam_photometry.csv',
            ROOT / 'data/index/jades_photometric_frontier_xray_crossmatch_r3arcsec.csv',
            ROOT / 'scripts/make_jades_1175619_cutout.py',
            ROOT / PREFIX / 'downloaded_jades_1175619_products.csv']
    kept += sorted((ROOT / 'data/derived/jades_1175619_cutouts').glob('*.png'))
    if len(kept) != 9 or not all(p.is_file() for p in kept):
        raise ValueError('Required evidence missing')
    OUT.mkdir()
    records = []
    for name in NAMES:
        relative = PREFIX + name
        path = ROOT / relative
        row = ledger[relative]
        if path.is_symlink() or not path.is_file() or row['retention_recommendation'] != 'review_reclaim_candidate':
            raise ValueError('Unexpected raw file')
        uri = 'mast:JWST/product/' + name
        if row['source_uri'] != uri:
            raise ValueError('Source mismatch')
        url = 'https://mast.stsci.edu/api/v0.1/Download/file?uri=' + uri
        with urlopen(Request(url, method='HEAD'), timeout=30) as response:
            if response.status != 200:
                raise ValueError('Redownload endpoint unavailable')
            headers = dict(response.headers)
        stat = path.stat()
        sha = digest(path)
        reduced = OUT / name.replace('_i2d.fits', '_local12arcsec.fits')
        with fits.open(path, memmap=True) as original:
            science = original['SCI']
            crop = Cutout2D(science.data, SkyCoord(189.213159*u.deg, 62.1817925*u.deg),
                            12*u.arcsec, wcs=WCS(science.header), mode='strict', copy=True)
            ys, xs = crop.slices_original
            hdus = [fits.PrimaryHDU(header=original[0].header.copy())]
            names = []
            for hdu in original[1:]:
                if hdu.data is not None and hdu.data.ndim == 2 and hdu.data.shape == science.data.shape:
                    header = hdu.header.copy()
                    header.update(crop.wcs.to_header(relax=True))
                    hdus.append(fits.ImageHDU(data=hdu.data[ys, xs].copy(), header=header, name=hdu.name))
                    names.append(hdu.name)
            fits.HDUList(hdus).writeto(reduced, checksum=True)
            with fits.open(reduced, checksum=True) as check:
                for extension in names:
                    if not np.array_equal(check[extension].data, original[extension].data[ys, xs], equal_nan=True):
                        raise ValueError('Cutout pixel mismatch')
        records.append(dict(path=relative, bytes=stat.st_size, allocated_bytes=stat.st_blocks*512,
                            sha256=sha, source_uri=uri, url=url, head_response_headers=headers,
                            restore_command='curl --fail --location --output ' + shlex.quote(relative) + ' ' + shlex.quote(url),
                            cutout=str(reduced.relative_to(ROOT)), cutout_sha256=digest(reduced),
                            retained_extensions=names, crop_bounds_yx=[ys.start, ys.stop, xs.start, xs.stop]))
    persist(OUT / 'retirement.json', dict(reason='Rejected X-ray-counterpart promotion: neighboring-source contamination',
            limits='Not a claim that the target or full-field data have no other scientific value; re-download before reanalysis outside cutouts.',
            files=records, kept_evidence={str(p.relative_to(ROOT)): digest(p) for p in kept},
            raw_reanalysis_requires_restore=True))
    with (OUT / 'deletion_events.jsonl').open('x') as events:
        for record in records:
            path = ROOT / record['path']
            if path.stat().st_size != record['bytes'] or digest(path) != record['sha256']:
                raise ValueError('File changed since retirement manifest')
            path.unlink()
            events.write(json.dumps(dict(path=record['path'], deleted=True, sha256=record['sha256'])) + '\n')
            events.flush()
            os.fsync(events.fileno())
    if any((ROOT / r['path']).exists() for r in records):
        raise ValueError('Deletion incomplete')
    persist(OUT / 'completed.json', dict(deleted_files=len(records), deleted_bytes=sum(r['bytes'] for r in records),
                                        kept_cutout_bytes=sum((ROOT / r['cutout']).stat().st_size for r in records)))
    print((OUT / 'completed.json').read_text())


if __name__ == '__main__':
    main()
