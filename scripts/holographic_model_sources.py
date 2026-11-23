#!/usr/bin/env python3
"""Archive pinned primary sources for the model-comparison literature audit."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT / 'data/raw/holographic-model-audit-v1'
        archive.DERIVED = archive.ROOT / 'data/derived/holographic-model-audit-v1'
        archive.SOURCES = {
            '2512.11754v2': 'https://arxiv.org/pdf/2512.11754v2',
            '2606.30723v1': 'https://arxiv.org/pdf/2606.30723v1',
            '2609.20924v1': 'https://arxiv.org/pdf/2609.20924v1',
        }
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
