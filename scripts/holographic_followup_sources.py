#!/usr/bin/env python3
"""Archive the versioned source selected from the targeted citation follow-up."""

import argparse
import json

import holographic_citation_sources as archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-citation-followup-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-citation-followup-v1'
    archive.SOURCES = {'2512.11754v2': 'https://arxiv.org/pdf/2512.11754v2'}
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
