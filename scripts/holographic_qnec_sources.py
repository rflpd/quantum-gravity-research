#!/usr/bin/env python3
"""Capped, version-pinned primary sources for the holographic QNEC gate."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/holographic-qnec-v1'
DERIVED = ROOT/'data/derived/holographic-qnec-v1'
IDS = ('1901.04499v2', '2412.13256v2')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources(fetch=False):
    rows = []
    for identifier in IDS:
        pdf, receipt = RAW/(identifier+'.pdf'), RAW/(identifier+'.json')
        text = DERIVED/(identifier+'.txt')
        if fetch and not pdf.exists():
            url = 'https://arxiv.org/pdf/'+identifier
            with urllib.request.urlopen(url, timeout=60) as response:
                payload, resolved = response.read(8*1024**2+1), response.url
            if not payload.startswith(b'%PDF') or len(payload) > 8*1024**2:
                raise ValueError('Expected PDF at most 8 MiB')
            RAW.mkdir(parents=True, exist_ok=True)
            DERIVED.mkdir(parents=True, exist_ok=True)
            with pdf.open('xb') as stream:
                stream.write(payload)
            if text.exists():
                raise FileExistsError(text)
            subprocess.run(['pdftotext', '-layout', str(pdf), str(text)], check=True)
            row = dict(id=identifier, url=url, resolved_url=resolved,
                       retrieved_utc=datetime.now(timezone.utc).isoformat(), bytes=len(payload),
                       sha256=sha(pdf), text_sha256=sha(text),
                       extraction_command=['pdftotext', '-layout', str(pdf.relative_to(ROOT)), str(text.relative_to(ROOT))])
            with receipt.open('x') as stream:
                stream.write(json.dumps(row, indent=2)+'\n')
        row = json.loads(receipt.read_text())
        if sha(pdf) != row['sha256'] or pdf.stat().st_size != row['bytes'] or sha(text) != row['text_sha256']:
            raise ValueError('Source receipt mismatch')
        rows.append(row)
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
