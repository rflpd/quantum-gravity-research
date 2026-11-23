#!/usr/bin/env python3
"""Separate versioned source batch; preserve the pinned static-source module."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/holographic-quantum-quench-v1'
DERIVED = ROOT / 'data/derived/holographic-quantum-quench-v1'
IDS = ('1611.03163v1', '2004.15010v3', '2404.03252v2', '2409.01406v2', '2604.19860v1')
MAX_BYTES = 8 * 1024**2


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    rows = []
    for identifier in IDS:
        pdf, receipt = RAW / (identifier + '.pdf'), RAW / (identifier + '.json')
        extracted = DERIVED / (identifier + '.txt')
        if fetch and not receipt.exists():
            if pdf.exists() or extracted.exists():
                raise FileExistsError('Unreceipted artifact requires inspection: ' + identifier)
            url = 'https://arxiv.org/pdf/' + identifier
            with urllib.request.urlopen(url, timeout=60) as response:
                payload, resolved = response.read(MAX_BYTES + 1), response.url
            if not payload.startswith(b'%PDF') or len(payload) > MAX_BYTES:
                raise ValueError('Expected PDF of at most 8 MiB')
            RAW.mkdir(parents=True, exist_ok=True)
            DERIVED.mkdir(parents=True, exist_ok=True)
            with pdf.open('xb') as stream:
                stream.write(payload)
            command = ['pdftotext', '-layout', str(pdf), str(extracted)]
            result = subprocess.run(command, check=True, capture_output=True, text=True)
            row = dict(id=identifier, url=url, resolved_url=resolved,
                       retrieved_utc=datetime.now(timezone.utc).isoformat(),
                       bytes=len(payload), sha256=sha(pdf), text_sha256=sha(extracted),
                       extraction_command=['pdftotext', '-layout', str(pdf.relative_to(ROOT)),
                                           str(extracted.relative_to(ROOT))],
                       extraction_stderr=result.stderr)
            with receipt.open('x') as stream:
                stream.write(json.dumps(row, indent=2) + '\n')
        row = json.loads(receipt.read_text())
        if (row['id'] != identifier or sha(pdf) != row['sha256']
                or pdf.stat().st_size != row['bytes'] or sha(extracted) != row['text_sha256']):
            raise ValueError('Source receipt mismatch: ' + identifier)
        rows.append(row)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
