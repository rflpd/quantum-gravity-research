"""Acquire one selected EPTA chain, validate ZIP CRC, inspect TAR safely."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import tarfile
import zipfile

from scripts.epta_remote_inventory import RangeReader


def main():
    root = Path(__file__).resolve().parents[1]
    metadata = json.loads((root / 'data/raw/epta-release-gate-v1/metadata.json').read_text())
    entry, = metadata['files']
    reader = RangeReader(entry['links']['self'], entry['size'], budget=32*1024**2)
    out = root / 'data/raw/epta-dr2new-powerlaw-v1'
    out.mkdir(exist_ok=False)
    name = 'chains/DR2new/hd_pl.tar.gz'
    row = dict(url=reader.url, member=name, utc=datetime.now(timezone.utc).isoformat(),
               whole_zip_md5_verified=False)
    try:
        with zipfile.ZipFile(reader) as archive:
            info = archive.getinfo(name)
            if info.file_size > 24*1024**2:
                raise ValueError('Member too large')
            payload = archive.read(name)
            row.update(zip_crc32=info.CRC, zip_crc_verified=True)
        (out / 'hd_pl.tar.gz').write_bytes(payload)
        row.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        with tarfile.open(fileobj=io.BytesIO(payload), mode='r:gz') as archive:
            members = archive.getmembers()
            if sum(m.size for m in members) > 256*1024**2:
                raise ValueError('Uncompressed size cap exceeded')
            inventory = [dict(name=m.name, bytes=m.size, regular=m.isfile()) for m in members]
            (out / 'inventory.json').write_text(json.dumps(inventory, indent=2)+'\n')
            print(json.dumps(inventory, indent=2))
    except Exception as error:
        row['error'] = str(error)
    row.update(transferred_bytes=reader.transferred, requests=reader.requests)
    (out / 'receipt.json').write_text(json.dumps(row, indent=2)+'\n')
    print(json.dumps({k:v for k,v in row.items() if k != 'requests'}))


if __name__ == '__main__':
    main()
