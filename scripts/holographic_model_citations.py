#!/usr/bin/env python3
"""Archive bounded forward citations for the completed model comparison."""

import argparse
import json

import holographic_citation_audit as archive

RAW = archive.ROOT/'data/raw/holographic-model-citations-v1'
DERIVED = archive.ROOT/'data/derived/holographic-model-citations-v1'
OUT = DERIVED/'citation-index.json'
SEEDS = ('2107.07516', '1811.05710', '1912.07998')


def collect(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SEEDS
    try:
        archive.RAW, archive.DERIVED, archive.SEEDS = RAW, DERIVED, SEEDS
        return archive.collect(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SEEDS = old


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.fetch and args.verify:
        parser.error('Fetch and verify are separate operations')
    if not args.verify and OUT.exists():
        raise FileExistsError('Frozen model citation index exists')
    result = collect(args.fetch)
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Model citation archive replay differs')
        print('Model citation index replay EXACT')
    else:
        DERIVED.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['seeds']:
        print(row['seed'], row['status'], row.get('unique_count'), row.get('reported_total'))
    print('Indexed metadata only; absence is not a novelty or completeness proof')


if __name__ == '__main__':
    main()
