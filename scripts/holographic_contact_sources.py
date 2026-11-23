#!/usr/bin/env python3
"""Archive the primary constant-contact Mellin normalization source."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT/'data/raw/holographic-contact-audit-v1'
        archive.DERIVED = archive.ROOT/'data/derived/holographic-contact-audit-v1'
        archive.SOURCES = {'1011.1485v1':'https://arxiv.org/pdf/1011.1485v1'}
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch),indent=2))
