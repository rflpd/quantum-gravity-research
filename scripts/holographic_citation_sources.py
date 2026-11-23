#!/usr/bin/env python3
"""Archive the primary sources used in the bounded citation comparison."""

import argparse
from datetime import datetime, timezone
import json
import subprocess
import urllib.request

from entropy_remainder_bounds import ROOT, sha

RAW = ROOT/'data/raw/holographic-citation-audit-v1'
DERIVED = ROOT/'data/derived/holographic-citation-audit-v1'
SOURCES = {
    '2107.07516v3': 'https://arxiv.org/pdf/2107.07516v3',
    '2606.17625v1': 'https://arxiv.org/pdf/2606.17625v1',
    '1811.05052v2': 'https://arxiv.org/pdf/1811.05052v2',
    '2106.05533v3': 'https://arxiv.org/pdf/2106.05533v3',
    'JHEP11-2023-097': 'https://scoap3-prod-backend.s3.cern.ch/media/files/81436/10.1007/JHEP11%282023%29097_a.pdf',
}


def sources(fetch=False):
    rows = []
    for identifier, url in SOURCES.items():
        pdf, receipt = RAW/(identifier+'.pdf'), RAW/(identifier+'.receipt.json')
        extracted = DERIVED/(identifier+'.txt')
        if fetch and not receipt.exists():
            if pdf.exists() or extracted.exists():
                raise FileExistsError('Inspect unreceipted source: '+identifier)
            with urllib.request.urlopen(url, timeout=60) as response:
                payload, resolved = response.read(8*1024**2+1), response.url
            if not payload.startswith(b'%PDF') or len(payload) > 8*1024**2:
                raise ValueError('Expected PDF of at most 8 MiB')
            RAW.mkdir(parents=True, exist_ok=True)
            DERIVED.mkdir(parents=True, exist_ok=True)
            with pdf.open('xb') as stream:
                stream.write(payload)
            process = subprocess.run(['pdftotext', '-layout', str(pdf), str(extracted)],
                                     check=True, capture_output=True, text=True)
            record = dict(id=identifier, url=url, resolved_url=resolved,
                          retrieved_utc=datetime.now(timezone.utc).isoformat(),
                          bytes=len(payload), sha256=sha(pdf), text_sha256=sha(extracted),
                          extraction_stderr=process.stderr)
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2)+'\n')
        record = json.loads(receipt.read_text())
        if (record['id'] != identifier or record['url'] != url or record['sha256'] != sha(pdf)
                or record['bytes'] != pdf.stat().st_size or record['text_sha256'] != sha(extracted)):
            raise AssertionError('Source receipt mismatch: '+identifier)
        rows.append(record)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
