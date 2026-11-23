#!/usr/bin/env python3
"""Archive foundational Lp product sources in a separate immutable batch."""

import argparse
from datetime import datetime, timezone
import json
import subprocess
import urllib.request

from entropy_remainder_bounds import ROOT, sha

RAW = ROOT / 'data/raw/holographic-modular-product-v1'
DERIVED = ROOT / 'data/derived/holographic-modular-product-v1'
SOURCES = {
    'terp1981': 'https://users.fuw.edu.pl/~kostecki/scans/terp1981.pdf',
    'araki-masuda1982': 'https://www.jstage.jst.go.jp/article/kyotoms1969/18/2/18_2_759/_pdf',
}


def sources(fetch=False, selected=None):
    records = []
    for identifier in SOURCES if selected is None else selected:
        url = SOURCES[identifier]
        pdf, receipt = RAW / (identifier + '.pdf'), RAW / (identifier + '.json')
        extracted = DERIVED / (identifier + '.txt')
        if fetch and not receipt.exists():
            if pdf.exists() or extracted.exists():
                raise FileExistsError('Inspect unreceipted source before retrying')
            with urllib.request.urlopen(url, timeout=90) as response:
                payload, resolved = response.read(32 * 1024**2 + 1), response.url
            if not payload.startswith(b'%PDF') or len(payload) > 32 * 1024**2:
                raise ValueError('Expected PDF no larger than 32 MiB')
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
                or record['sha256'] != sha(pdf) or record['text_sha256'] != sha(extracted)
                or record['bytes'] != pdf.stat().st_size):
            raise AssertionError('Source receipt mismatch')
        records.append(record)
    return records


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--only', choices=SOURCES, action='append')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch, args.only), indent=2))
