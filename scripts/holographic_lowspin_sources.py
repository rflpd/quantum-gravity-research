#!/usr/bin/env python3
"""Archive the independent low-spin Hamiltonian benchmark source."""

import argparse
import json

import holographic_citation_sources as archive


def sources(fetch=False):
    old = archive.RAW, archive.DERIVED, archive.SOURCES
    try:
        archive.RAW = archive.ROOT / 'data/raw/holographic-lowspin-audit-v1'
        archive.DERIVED = archive.ROOT / 'data/derived/holographic-lowspin-audit-v1'
        archive.SOURCES = {
            'JHEP08-2024-202':
                'https://scoap3-prod-backend.s3.cern.ch/media/files/88025/'
                '10.1007/JHEP08%282024%29202_a.pdf',
        }
        return archive.sources(fetch)
    finally:
        archive.RAW, archive.DERIVED, archive.SOURCES = old


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    print(json.dumps(sources(args.fetch), indent=2))
