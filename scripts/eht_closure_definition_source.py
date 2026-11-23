"""Pin original closure-trace definition for convention checking."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

out = Path('data/raw/eht-closure-definition-v1')
out.mkdir(exist_ok=False)
url = 'https://arxiv.org/pdf/2010.00612'
with urllib.request.urlopen(url, timeout=30) as response:
    data = response.read(12000001)
    final_url = response.url
assert len(data) < 12000000 and data.startswith(b'%PDF-')
(out/'paper.pdf').write_bytes(data)
(out/'receipt.json').write_text(json.dumps(dict(url=url, final_url=final_url,
    bytes=len(data), sha256=hashlib.sha256(data).hexdigest()), indent=2)+'\n')
subprocess.run(['pdftotext','-layout',str(out/'paper.pdf'),str(out/'paper.txt')], check=True)
