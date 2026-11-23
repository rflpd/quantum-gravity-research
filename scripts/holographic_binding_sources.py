#!/usr/bin/env python3
"""Archive the binding-energy method and closest remaining entropy comparator."""

import argparse
import json

import holographic_citation_sources as archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-binding-audit-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-binding-audit-v1'
    archive.SOURCES = {
        '1104.5013v2': 'https://arxiv.org/pdf/1104.5013v2',
        '2404.03252v2': 'https://arxiv.org/pdf/2404.03252v2',
    }
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
