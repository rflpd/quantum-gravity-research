#!/usr/bin/env python3
"""Archive the three primary sources selected by the abstract-screening audit."""

import argparse
import json

import holographic_citation_sources as archive

SOURCES = {
    '2503.08698v2': 'https://arxiv.org/pdf/2503.08698v2',
    '2509.18464v2': 'https://arxiv.org/pdf/2509.18464v2',
    'Wang2022-author-v2': 'https://bloch.ece.gatech.edu/ISIT2022-covert-bosonic.pdf',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    archive.RAW = archive.ROOT / 'data/raw/holographic-overlap-audit-v1'
    archive.DERIVED = archive.ROOT / 'data/derived/holographic-overlap-audit-v1'
    archive.SOURCES = SOURCES
    print(json.dumps(archive.sources(args.fetch), indent=2))


if __name__ == '__main__':
    main()
