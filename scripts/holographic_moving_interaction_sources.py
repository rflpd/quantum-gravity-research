#!/usr/bin/env python3
"""Archive versioned moving-quench comparison sources without replacing older leads."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT/'data/raw/holographic-moving-interaction-audit-v1'
        archive.DERIVED = archive.ROOT/'data/derived/holographic-moving-interaction-audit-v1'
        archive.SOURCES = {identifier:'https://arxiv.org/pdf/'+identifier
                           for identifier in ('2608.19305v1','2507.23729v2')}
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch),indent=2))
