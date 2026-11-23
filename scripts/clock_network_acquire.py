"""Acquire one named archive; inspect metadata only, never execute contents."""
import hashlib
import json
import shutil
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT/'data/raw/clock-network-metadata-v1/16539534.json'
    metadata = json.loads(source.read_text())
    item, = metadata['files']
    assert item['key'] == 'March 2023 campaign results.zip'
    assert item['size'] == 87204378 < 90*1024**2
    assert shutil.disk_usage(ROOT).free > 100*1024**3+item['size']
    out = ROOT/'data/raw/clock-network-2023-v1'
    out.mkdir(exist_ok=False)
    url = item['links']['self']
    receipt = {'utc': datetime.now(timezone.utc).isoformat(), 'url': url,
               'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'publisher': item, 'status': 'STARTED'}
    receipt_path = out/'receipt.json'
    receipt_path.write_text(json.dumps(receipt, indent=2)+'\n')
    partial = out/'campaign.zip.part'
    md5, sha = hashlib.md5(), hashlib.sha256()
    total = 0
    start = time.monotonic()
    try:
        with urlopen(url, timeout=30) as response, partial.open('xb') as target:
            while chunk := response.read(1024**2):
                total += len(chunk)
                if total > item['size'] or time.monotonic()-start > 180:
                    raise ValueError('Acquisition cap exceeded')
                target.write(chunk)
                md5.update(chunk)
                sha.update(chunk)
        assert total == item['size']
        assert 'md5:'+md5.hexdigest() == item['checksum']
        archive = out/'campaign.zip'
        partial.rename(archive)
        receipt.update(status='VERIFIED', bytes=total, md5=md5.hexdigest(), sha256=sha.hexdigest())
        rows, inventory = [], []
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                inventory.append({'name': entry.filename, 'bytes': entry.file_size, 'crc32': entry.CRC})
                if entry.filename.lower().endswith(('.yml', '.yaml')):
                    assert entry.file_size < 65536
                    payload = z.read(entry)
                    # Keep original bytes under local numeric names; no archive path extraction.
                    name = f'metadata_{len(rows):03d}.yml'
                    (out/name).write_bytes(payload)
                    rows.append({'archive_member': entry.filename, 'local_name': name,
                                 'sha256': hashlib.sha256(payload).hexdigest(),
                                 'parsed': yaml.safe_load(payload)})
        (out/'inventory.json').write_text(json.dumps(inventory, indent=2)+'\n')
        (out/'metadata.json').write_text(json.dumps(rows, indent=2, default=str)+'\n')
        receipt['metadata_files'] = len(rows)
        receipt['archive_members'] = len(inventory)
    except Exception as error:
        receipt.update(status='FAILED', error=str(error), received_bytes=total)
        raise
    finally:
        receipt_path.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
