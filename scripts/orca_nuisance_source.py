"""Acquire the cited author thesis from its public INSPIRE repository copy."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


def main():
    out = Path('data/raw/orca-nuisance-source-v1')
    out.mkdir(exist_ok=False)
    url = 'https://inspirehep.net/files/4de795366e5595050fd87876166ac621'
    with urllib.request.urlopen(url,timeout=45) as response:
        payload = response.read(35000001)
    assert len(payload)<=35000000 and payload.startswith(b'%PDF-')
    target = out/'chau-thesis.pdf'
    target.write_bytes(payload)
    subprocess.run(['pdftotext','-layout',str(target),str(out/'chau-thesis.txt')],check=True)
    report = dict(url=url,inspire_record='2688049',bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest(),
        text_sha256=hashlib.sha256((out/'chau-thesis.txt').read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        original_host_status='HAL web tool returned Anubis Access Denied; not retried or bypassed')
    (out/'receipt.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
