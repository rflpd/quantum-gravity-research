#!/usr/bin/env python3
"""Archive the CCR and entropy approximation sources without changing old receipts."""

import argparse
from datetime import datetime, timezone
import json
import subprocess
import urllib.request

from entropy_remainder_bounds import ROOT, sha

RAW = ROOT / 'data/raw/holographic-continuum-domain-v1'
DERIVED = ROOT / 'data/derived/holographic-continuum-domain-v1'
SOURCES = {'math-ph-0511030v2': 'math-ph/0511030v2',
           '1805.02050v1': '1805.02050v1'}


def sources(fetch=False):
    records = []
    for name, identifier in SOURCES.items():
        pdf, receipt = RAW / (name + '.pdf'), RAW / (name + '.json')
        extracted = DERIVED / (name + '.txt')
        url = 'https://arxiv.org/pdf/' + identifier
        if fetch and not receipt.exists():
            if pdf.exists() or extracted.exists():
                raise FileExistsError('Inspect unreceipted source before retrying')
            with urllib.request.urlopen(url, timeout=60) as response:
                payload, resolved = response.read(8 * 1024**2 + 1), response.url
            if not payload.startswith(b'%PDF') or len(payload) > 8 * 1024**2:
                raise ValueError('Expected PDF no larger than 8 MiB')
            RAW.mkdir(parents=True, exist_ok=True)
            DERIVED.mkdir(parents=True, exist_ok=True)
            with pdf.open('xb') as stream:
                stream.write(payload)
            result = subprocess.run(['pdftotext', '-layout', str(pdf), str(extracted)],
                                    check=True, capture_output=True, text=True)
            record = dict(id=identifier, url=url, resolved_url=resolved,
                          retrieved_utc=datetime.now(timezone.utc).isoformat(),
                          bytes=len(payload), sha256=sha(pdf),
                          text_sha256=sha(extracted), extraction_stderr=result.stderr)
            with receipt.open('x') as stream:
                stream.write(json.dumps(record, indent=2) + '\n')
        record = json.loads(receipt.read_text())
        if (record['url'] != url or record['id'] != identifier
                or record['sha256'] != sha(pdf)
                or record['text_sha256'] != sha(extracted)
                or record['bytes'] != pdf.stat().st_size):
            raise AssertionError('Source receipt mismatch')
        records.append(record)
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
