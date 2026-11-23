#!/usr/bin/env python3
"""Archive pinned primary sources for the finite-spin Polyakov audit."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT / 'data/raw/holographic-polyakov-audit-v1'
        archive.DERIVED = archive.ROOT / 'data/derived/holographic-polyakov-audit-v1'
        archive.SOURCES = {
            '1912.07998v2': 'https://arxiv.org/pdf/1912.07998v2',
            '1807.05941v5': 'https://arxiv.org/pdf/1807.05941v5',
        }
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
