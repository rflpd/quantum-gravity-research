"""Acquire immutable, hash-checked, losslessly compressed cross-probe inputs."""
import gzip
import hashlib
import json
import shutil
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/cross-probe-v1'
INDEX = ROOT / 'data/index/cross_probe_sources_v1.json'
BAO = 'https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/'
SN = 'https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/c447f0fea703fcd0fff57de5000947b5ca81286b/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/'
SOURCES = [
    ('bao_mean', BAO+'desi_gaussian_bao_ALL_GCcomb_mean.txt', 472, '8aff444fdb42c0946342aa0011ab287eda097c4c'),
    ('bao_cov', BAO+'desi_gaussian_bao_ALL_GCcomb_cov.txt', 2547, 'fd8e5697ab61379b07b52efb781ea6713417a4d9'),
    ('sn_table', SN+'Pantheon+SH0ES.dat', 579283, 'cce857db0c15e9ce7a0e0ce77452b6ff62af969a'),
    ('sn_full', SN+'Pantheon+SH0ES_STAT+SYS.cov', 33284960, 'd1a1498154e7ba826df14bdbef35ebcb7f5efba1'),
    ('sn_stat', SN+'Pantheon+SH0ES_STATONLY.cov', 31827416, 'bd0fef3f25150a3aee5100b3f35c895cbdf63235'),
    ('sn_calib', SN+'sytematic_groupings/Pantheon+SH0ES_122221_CALIB.cov', 33316040, '38cc5d54c5e6a3b763561cc61557b76881d4dc81'),
    ('sn_readme', SN+'README', 4056, '8d2d0b9af0633573b4d1c190e44adcd135bbec85'),
]


def sha(payload):
    return hashlib.sha256(payload).hexdigest()


def validate(payload, size, blob):
    if len(payload) != size:
        raise ValueError('Source size mismatch')
    actual = hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
    if actual != blob:
        raise ValueError('Publisher Git blob mismatch')


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    old = json.loads(INDEX.read_text()) if INDEX.exists() else {'sources': []}
    receipts = {r['id']: r for r in old['sources']}
    assert sum(s[2] for s in SOURCES) <= 128*1024**2
    for name, url, size, blob in SOURCES:
        path = RAW / (name+'.gz')
        if shutil.disk_usage(ROOT).free < 100*1024**3 + size:
            raise RuntimeError('Free disk floor')
        cached = path.exists()
        if cached:
            if name not in receipts:
                raise RuntimeError('Orphan cache requires explicit audit')
            payload = gzip.decompress(path.read_bytes())
        else:
            request = urllib.request.Request(url, headers={'User-Agent': 'local-reproducible-cosmology/1'})
            with urllib.request.urlopen(request, timeout=120) as response:
                payload = response.read(size+1)
                resolved = response.url
        validate(payload, size, blob)
        packed = gzip.compress(payload, compresslevel=6, mtime=0)
        if not cached:
            retained = sum(p.stat().st_size for p in RAW.glob('*.gz'))
            if retained+len(packed) > 50*1024**2:
                raise RuntimeError('Retained source cap')
            path.write_bytes(packed)
            receipts[name] = dict(id=name, url=url, resolved_url=resolved,
                accessed_utc=datetime.now(timezone.utc).isoformat(), bytes=size,
                git_blob_sha1=blob, sha256=sha(payload), compressed_sha256=sha(packed),
                retained_bytes=len(packed), path=str(path.relative_to(ROOT)))
        else:
            assert sha(payload) == receipts[name]['sha256']
            assert sha(path.read_bytes()) == receipts[name]['compressed_sha256']
        result = dict(sources=list(receipts.values()),
            acquired_source_bytes=sum(r['bytes'] for r in receipts.values()),
            cumulative_acquisition_bytes=2217602848+sum(r['bytes'] for r in receipts.values()),
            retained_source_bytes=sum(r['retained_bytes'] for r in receipts.values()),
            contract_sha256=sha((ROOT/'docs/cross_probe_contract_20260922.md').read_bytes()))
        tmp = INDEX.with_suffix('.tmp')
        tmp.write_text(json.dumps(result, indent=2)+'\n')
        tmp.replace(INDEX)
        print(name, 'verified cache' if cached else 'download verified', size, flush=True)


if __name__ == '__main__':
    main()
