#!/usr/bin/env python3
"""Freeze bounded INSPIRE citation responses; never infer novelty from absence."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request

from entropy_remainder_bounds import ROOT, sha

RAW = ROOT/'data/raw/holographic-citation-audit-v1'
DERIVED = ROOT/'data/derived/holographic-citation-audit-v1'
SEEDS = ('1705.01486', '2004.15010', '2106.05533')
FIELDS = 'titles,abstracts,arxiv_eprints,dois,preprint_date,publication_info,document_type,citation_count'
PAGE_SIZE, MAX_PAGES = 100, 3


def query_url(query, page=1, size=PAGE_SIZE):
    return 'https://inspirehep.net/api/literature?'+urllib.parse.urlencode(
        dict(q=query, fields=FIELDS, size=size, page=page, sort='mostrecent'))


def response(key, url, fetch=False):
    payload_path, receipt_path = RAW/(key+'.json'), RAW/(key+'.receipt.json')
    if fetch and not receipt_path.exists():
        if payload_path.exists():
            raise FileExistsError('Unreceipted response requires inspection: '+key)
        record = dict(url=url, retrieved_utc=datetime.now(timezone.utc).isoformat())
        try:
            request = urllib.request.Request(url, headers={'Accept':'application/json',
                'User-Agent':'Local reproducibility research citation audit'})
            with urllib.request.urlopen(request, timeout=60) as stream:
                payload, resolved = stream.read(8*1024**2+1), stream.url
            if len(payload) > 8*1024**2:
                raise ValueError('Response exceeds 8 MiB cap')
            decoded = json.loads(payload)
            if not isinstance(decoded, dict) or 'hits' not in decoded:
                raise ValueError('Unexpected INSPIRE response schema')
            record.update(status='ok', resolved_url=resolved, bytes=len(payload))
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            payload = json.dumps(dict(error_type=type(exc).__name__, error=str(exc)), indent=2).encode()
            record.update(status='failed', bytes=len(payload))
        RAW.mkdir(parents=True, exist_ok=True)
        with payload_path.open('xb') as stream:
            stream.write(payload)
        record['sha256'] = sha(payload_path)
        with receipt_path.open('x') as stream:
            stream.write(json.dumps(record, indent=2)+'\n')
    record = json.loads(receipt_path.read_text())
    if record['url'] != url or record['sha256'] != sha(payload_path) or record['bytes'] != payload_path.stat().st_size:
        raise AssertionError('Citation receipt mismatch: '+key)
    return record, json.loads(payload_path.read_text())


def total_hits(reply):
    total = reply['hits']['total']
    if isinstance(total, dict):
        if total.get('relation', 'eq') != 'eq':
            raise ValueError('Non-exact hit count')
        total = total['value']
    if type(total) is not int or total < 0:
        raise ValueError('Invalid hit count')
    return total


def summarize(pages):
    records, totals, duplicate_ids = {}, [], []
    for reply in pages:
        totals.append(total_hits(reply))
        for hit in reply['hits']['hits']:
            identifier = str(hit['id'])
            if identifier in records:
                duplicate_ids.append(identifier)
            else:
                records[identifier] = dict(id=identifier, metadata=hit['metadata'])
    total = totals[0] if totals else None
    complete = bool(totals) and len(set(totals)) == 1 and len(records) == total and not duplicate_ids
    return dict(reported_total=total, observed_page_totals=totals, unique_count=len(records),
                duplicate_ids=duplicate_ids, complete_snapshot=complete,
                records=sorted(records.values(), key=lambda row: int(row['id'])))


def collect(fetch=False):
    rows = []
    for seed in SEEDS:
        receipt, reply = response(seed+'-seed', query_url('arxiv:'+seed, size=1), fetch)
        row = dict(seed=seed, seed_receipt=receipt)
        if receipt['status'] != 'ok':
            row.update(status='seed_request_failed', complete_snapshot=False)
            rows.append(row)
            continue
        hits = reply['hits']['hits']
        if total_hits(reply) != 1 or len(hits) != 1:
            row.update(status='seed_not_uniquely_indexed', seed_matches=total_hits(reply), complete_snapshot=False)
            rows.append(row)
            continue
        identifier = str(hits[0]['id'])
        row.update(seed_record=hits[0], seed_record_id=identifier, citation_receipts=[])
        pages = []
        for page in range(1, MAX_PAGES+1):
            r, data = response(seed+'-citations-'+str(page), query_url('refersto:recid:'+identifier, page), fetch)
            row['citation_receipts'].append(r)
            if r['status'] != 'ok':
                break
            pages.append(data)
            if page*PAGE_SIZE >= total_hits(data):
                break
        row.update(summarize(pages))
        if any(r['status'] != 'ok' for r in row['citation_receipts']):
            row['complete_snapshot'] = False
        row['status'] = 'complete_indexed_snapshot' if row['complete_snapshot'] else 'incomplete_indexed_snapshot'
        rows.append(row)
    return dict(seeds=rows, database='INSPIRE public API', page_size=PAGE_SIZE, max_pages_per_seed=MAX_PAGES,
                novelty_established=False, current_open_question_qualified=False,
                scope='Metadata screening only; database completeness is not literature completeness')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.fetch and args.verify:
        parser.error('Fetch and verify are separate operations')
    out = DERIVED/'citation-index.json'
    if not args.verify and out.exists():
        raise FileExistsError('Frozen citation index exists')
    result = collect(args.fetch)
    if args.verify:
        if result != json.loads(out.read_text()):
            raise AssertionError('Archived citation replay differs')
        print('Archived citation index replay EXACT')
    else:
        DERIVED.mkdir(parents=True, exist_ok=True)
        with out.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['seeds']:
        print(row['seed'], row['status'], row.get('unique_count'), row.get('reported_total'))
