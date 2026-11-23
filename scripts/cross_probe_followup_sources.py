"""Small receipted source acquisition for the approved cross-probe follow-up."""
import gzip
import json
import shutil
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from cross_probe_fetch import ROOT, sha, validate

RAW=ROOT/'data/raw/cross-probe-followup-v1'
INDEX=ROOT/'data/index/cross_probe_followup_sources_v1.json'
CONFIG=ROOT/'config/cross_probe_followup_sources_v1.json'


def payload(name):
    return gzip.decompress((RAW/(name+'.gz')).read_bytes())


def main():
    sources=json.loads(CONFIG.read_text())
    RAW.mkdir(parents=True,exist_ok=True)
    old=json.loads(INDEX.read_text()) if INDEX.exists() else {'sources':[]}
    receipts={r['id']:r for r in old['sources']}
    for item in sources:
        name=item['id']
        path=RAW/(name+'.gz')
        recovered=path.exists() and name not in receipts
        if path.exists() and not recovered:
            data=payload(name)
            assert sha(data)==receipts[name]['sha256']
            assert sha(path.read_bytes())==receipts[name]['compressed_sha256']
            print(name,'cache verified',flush=True)
            continue
        cap=item.get('max_bytes',2*1024**2)
        if sum(r['bytes'] for r in receipts.values())+cap>64*1024**2:
            raise RuntimeError('Payload budget')
        if shutil.disk_usage(ROOT).free<100*1024**3+cap:
            raise RuntimeError('Disk floor')
        if recovered:
            if 'git_blob_sha1' not in item:
                raise RuntimeError('Unpinned orphan cache')
            data=payload(name)
            resolved=None
        else:
            req=urllib.request.Request(item['url'],headers={'User-Agent':'reproducible-local-research/1'})
            with urllib.request.urlopen(req,timeout=90) as response:
                data=response.read(cap+1)
                resolved=response.url
        if len(data)>cap:
            raise RuntimeError('Per-source byte limit')
        if 'git_blob_sha1' in item:
            validate(data,item.get('bytes',len(data)),item['git_blob_sha1'])
        packed=gzip.compress(data,mtime=0)
        if sum(r['retained_bytes'] for r in receipts.values())+len(packed)>50*1024**2:
            raise RuntimeError('Storage budget')
        path.write_bytes(packed)
        receipts[name]=dict(item,resolved_url=resolved,bytes=len(data),
            sha256=sha(data),compressed_sha256=sha(packed),retained_bytes=len(packed),
            accessed_utc=None if recovered else datetime.now(timezone.utc).isoformat(),
            verified_utc=datetime.now(timezone.utc).isoformat(),
            recovered_verified_orphan=recovered,path=str(path.relative_to(ROOT)))
        result=dict(sources=list(receipts.values()),
            acquired_source_bytes=sum(r['bytes'] for r in receipts.values()),
            cumulative_acquisition_bytes=2316617622+sum(r['bytes'] for r in receipts.values()),
            retained_source_bytes=sum(r['retained_bytes'] for r in receipts.values()))
        temp=INDEX.with_suffix('.tmp')
        temp.write_text(json.dumps(result,indent=2)+'\n')
        temp.replace(INDEX)
        print(name,'download verified',len(data),flush=True)


if __name__=='__main__':
    main()
