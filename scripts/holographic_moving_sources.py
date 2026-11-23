#!/usr/bin/env python3
"""Archive the modular-flow prior-art source in a separate immutable batch."""

import argparse
from datetime import datetime, timezone
import json
import subprocess
import urllib.request

from holographic_quench_sources import ROOT, sha

RAW = ROOT/'data/raw/holographic-moving-entropy-v1'
DERIVED = ROOT/'data/derived/holographic-moving-entropy-v1'
IDENTIFIER = '1705.01486v3'


def source(fetch=False):
    pdf, receipt = RAW/(IDENTIFIER+'.pdf'), RAW/(IDENTIFIER+'.json')
    extracted = DERIVED/(IDENTIFIER+'.txt')
    if fetch and not receipt.exists():
        if pdf.exists() or extracted.exists():
            raise FileExistsError('Unreceipted source requires inspection')
        url = 'https://arxiv.org/pdf/'+IDENTIFIER
        with urllib.request.urlopen(url, timeout=60) as response:
            payload, resolved = response.read(8*1024**2+1), response.url
        if not payload.startswith(b'%PDF') or len(payload)>8*1024**2:
            raise ValueError('Expected PDF of at most 8 MiB')
        RAW.mkdir(parents=True, exist_ok=True)
        DERIVED.mkdir(parents=True, exist_ok=True)
        with pdf.open('xb') as stream:
            stream.write(payload)
        subprocess_result = subprocess.run(['pdftotext', '-layout', str(pdf), str(extracted)],
                                           check=True, capture_output=True, text=True)
        record = dict(id=IDENTIFIER, url=url, resolved_url=resolved,
                      retrieved_utc=datetime.now(timezone.utc).isoformat(),
                      bytes=len(payload), sha256=sha(pdf), text_sha256=sha(extracted),
                      extraction_command=['pdftotext', '-layout', str(pdf.relative_to(ROOT)),
                                          str(extracted.relative_to(ROOT))],
                      extraction_stderr=subprocess_result.stderr)
        with receipt.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt.read_text())
    if (record['id'] != IDENTIFIER or record['sha256'] != sha(pdf)
            or record['text_sha256'] != sha(extracted) or record['bytes'] != pdf.stat().st_size):
        raise AssertionError('Source receipt mismatch')
    return record


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(source(args.fetch), indent=2))
