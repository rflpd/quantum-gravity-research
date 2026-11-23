#!/usr/bin/env python3
"""Archive primary references for the AdS3 vacuum boundary-graviton sector."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    original = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT/'data/raw/holographic-bulk-graviton-sector-v1'
        archive.DERIVED = archive.ROOT/'data/derived/holographic-bulk-graviton-sector-v1'
        archive.SOURCES = {
            '0804.1773v1': 'https://arxiv.org/pdf/0804.1773v1',
            '1403.3367v2': 'https://arxiv.org/pdf/1403.3367v2',
        }
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = original


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
