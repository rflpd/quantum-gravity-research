#!/usr/bin/env python3
"""Archive the remaining selected entropy-expansion comparators."""

import argparse
import json

import holographic_citation_sources as archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-expansion-audit-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-expansion-audit-v1'
    archive.SOURCES = {
        '1812.01135v1': 'https://arxiv.org/pdf/1812.01135v1',
        '1904.01584v2': 'https://arxiv.org/pdf/1904.01584v2',
    }
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
