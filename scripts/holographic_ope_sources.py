#!/usr/bin/env python3
"""Archive the primary Virasoro OPE source for the scalar audit."""

import argparse
import json

import holographic_citation_sources as archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-ope-audit-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-ope-audit-v1'
    archive.SOURCES = {
        '1811.05710v4': 'https://arxiv.org/pdf/1811.05710v4',
    }
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
