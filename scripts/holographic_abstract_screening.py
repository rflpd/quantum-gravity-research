#!/usr/bin/env python3
"""Validate human-readable abstract triage without promoting it to novelty."""

import argparse
from collections import Counter
import json

from entropy_remainder_bounds import ROOT, sha

BASE = ROOT / 'data/derived'
OUT = BASE / 'holographic-citation-followup-v1/screening-register.json'
ARCHIVES = (
    ('holographic-citation-audit-v1',
     ('abstract-screening-earlier.json', 'abstract-screening-later.json')),
    ('holographic-citation-followup-v1', ('abstract-screening.json',)),
)
DISPOSITIONS = {'escalate', 'adjacent', 'out_of_scope'}


def validate_parts(index, digest, parts):
    records = {row['id']: row for seed in index['seeds']
               for row in seed.get('records', [])}
    ordered = sorted(records, key=int)
    decisions = []
    for part in parts:
        if part['input_sha256'] != digest:
            raise AssertionError('Screening refers to a different snapshot')
        if part['record_order'] != 'numeric INSPIRE id' or not part['screen_scope'].strip():
            raise AssertionError('Missing order or scope')
        start, end = part['indices']
        if (type(start) is not int or type(end) is not int
                or not 0 <= start < end <= len(ordered)):
            raise AssertionError('Invalid screening slice')
        rows = part['decisions']
        if [row['id'] for row in rows] != ordered[start:end]:
            raise AssertionError('Screened slice has missing, duplicate or reordered records')
        for row in rows:
            meta = records[row['id']]['metadata']
            if (row['arxiv'] != [a['value'] for a in meta.get('arxiv_eprints', [])]
                    or row['title'] != meta['titles'][0]['title']):
                raise AssertionError('Screened record metadata differs')
            k = row['abstract_index']
            if (type(k) is not int or k != 0
                    or not meta.get('abstracts', [{}])[k].get('value', '').strip()):
                raise AssertionError('Selected abstract unavailable')
            if row['disposition'] not in DISPOSITIONS or not row['reason'].strip():
                raise AssertionError('Missing or invalid screening decision')
        decisions.extend(rows)
    if sorted((row['id'] for row in decisions), key=int) != ordered:
        raise AssertionError('Screening does not cover each record exactly once')
    return sorted(decisions, key=lambda row: int(row['id']))


def build():
    archives, dependencies, union = [], {}, set()
    for folder, names in ARCHIVES:
        path = BASE / folder / 'citation-index.json'
        index = json.loads(path.read_text())
        parts = [json.loads((BASE / folder / name).read_text()) for name in names]
        rows = validate_parts(index, sha(path), parts)
        for source in (path, *(BASE / folder / name for name in names)):
            dependencies[str(source.relative_to(ROOT))] = sha(source)
        union.update(row['id'] for row in rows)
        archives.append(dict(archive=folder, records=len(rows),
                             counts=dict(sorted(Counter(r['disposition'] for r in rows).items())),
                             every_abstract_screened=True, decisions=rows))
    return dict(archives=archives, unique_database_records_across_archives=len(union),
                hashes=dependencies, every_archived_abstract_screened=True,
                full_text_review_of_every_record=False, novelty_established=False,
                original_open_question_qualified=False, later_work_excluded=False,
                full_finite_G_entropy_certified=False, external_review_performed=False,
                scope='Abstract triage of bounded snapshots; records need not be distinct works. '
                      'Escalation identifies review priorities, not established novelty.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Screening register replay differs')
        print('Screening register replay EXACT')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps({a['archive']: a['counts'] for a in result['archives']}, indent=2))
    print('Unique indexed records across snapshots:',
          result['unique_database_records_across_archives'])


if __name__ == '__main__':
    main()
