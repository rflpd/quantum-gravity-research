#!/usr/bin/env python3
"""Archive the complete exchange-amplitude lead for the next comparison."""

import argparse
import json

import holographic_citation_sources as archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-exchange-audit-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-exchange-audit-v1'
    archive.SOURCES = {'1404.5625v1': 'https://arxiv.org/pdf/1404.5625v1'}
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
