#!/usr/bin/env python3
"""Separate, bounded incoming-citation snapshot for the next-order question."""

import argparse
import json

import holographic_citation_audit as audit


def configure():
    audit.RAW = audit.ROOT / 'data/raw/holographic-citation-followup-v1'
    audit.DERIVED = audit.ROOT / 'data/derived/holographic-citation-followup-v1'
    audit.SEEDS = ('2107.07516', '2606.17625')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--fetch', action='store_true')
    mode.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    configure()
    out = audit.DERIVED / 'citation-index.json'
    if not args.verify and out.exists():
        raise FileExistsError('Frozen follow-up index exists')
    result = audit.collect(args.fetch)
    result['scope'] = ('Targeted incoming citations for the area-operator and '
                       'dynamical-phase papers; not an exhaustive novelty audit')
    if args.verify:
        if result != json.loads(out.read_text()):
            raise AssertionError('Follow-up citation replay differs')
        print('Follow-up citation replay EXACT')
    else:
        audit.DERIVED.mkdir(parents=True, exist_ok=True)
        with out.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    for row in result['seeds']:
        print(row['seed'], row['status'], row.get('unique_count'),
              row.get('reported_total'))


if __name__ == '__main__':
    main()
