#!/usr/bin/env python3
"""Archive the pinned primary Mack-polynomial source for the limit review."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT / 'data/raw/holographic-mack-audit-v1'
        archive.DERIVED = archive.ROOT / 'data/derived/holographic-mack-audit-v1'
        archive.SOURCES = {
            '1804.09334v2': 'https://arxiv.org/pdf/1804.09334v2',
        }
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
