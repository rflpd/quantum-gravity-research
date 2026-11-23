"""Bounded sequential acquisition of two published propagation posteriors."""
import hashlib
import json
from pathlib import Path
import shutil
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT/'data/raw/target-selection-v1/cosmology_release.json').read_text())
    keys = [f'icarogw_fullpop_spectral_xi0_{s}.json' for s in ('narrow','wide')]
    sources = [next(f for f in manifest['files'] if f['key']==k) for k in keys]
    total = sum(f['size'] for f in sources)
    assert total <= 85*1024**2
    assert shutil.disk_usage(ROOT).free-total > 100*1024**3
    out = ROOT/'data/raw/gw-xi-priors-v1'
    if out.exists():
        raise RuntimeError('Inspect existing files; no automatic retry')
    out.mkdir(parents=True)
    records = []
    for source in sources:
        partial = out/(source['key']+'.partial')
        md5, sha = hashlib.md5(), hashlib.sha256()
        n = 0
        start = time.monotonic()
        receipt = dict(source=source, status='STARTED')
        try:
            with urlopen(source['links']['self'], timeout=60) as response, partial.open('xb') as f:
                for chunk in iter(lambda:response.read(1024**2), b''):
                    if n+len(chunk)>source['size'] or time.monotonic()-start>600:
                        raise RuntimeError('Acquisition cap exceeded')
                    f.write(chunk); n+=len(chunk); md5.update(chunk); sha.update(chunk)
            assert n==source['size'] and 'md5:'+md5.hexdigest()==source['checksum']
            partial.rename(out/source['key'])
            receipt['status']='VERIFIED'
        finally:
            receipt.update(bytes=n, sha256=sha.hexdigest(), md5=md5.hexdigest())
            records.append(receipt)
            result = dict(files=records, complete=len(records)==2 and all(r['status']=='VERIFIED' for r in records),
                          cumulative_retained_source_bytes=3628502579+sum(r['bytes'] for r in records))
            (out/'receipt.json').write_text(json.dumps(result,indent=2)+'\n')
            print(source['key'],receipt['status'],n,flush=True)


if __name__=='__main__':
    main()
