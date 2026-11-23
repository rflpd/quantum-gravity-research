#!/usr/bin/env python3
"""Acquire or offline-verify the bounded curved-response source audit."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT/'config/discovery_curved_response_v1.json'
CONTRACT = ROOT/'docs/curved_response_contract_20260918.md'
CONFIG_HASH = '856a20a0187845fb54be1d8b4d53c3b066fb481bd9cbda7c9fdf5a5b9f1fc9bd'
CONTRACT_HASH = '0873961ee6e19d632733a51680c3a44b7317766024f14614799143134fe072d5'
RAW = ROOT/'data/raw/physics-bridge-references/curved-response-v1'
OUTPUT = ROOT/'data/derived/curved-response-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen curved-response inputs changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free - config['resources']['additional_metadata_reserve_bytes'])
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
    retained_bytes(config, RAW)
    return config


def verify_retained(config):
    available, missing = [], []
    for item in config['sources']:
        if (RAW/item['name']).exists():
            available.append(item)
        elif item['name'] == 'stanley_JHEP10_2011_096.pdf':
            missing.append({'url': item['url'], 'status': 'PUBLISHER_PDF_NOT_OBTAINED'})
        else:
            raise FileNotFoundError(f'Missing required arXiv source: {item["name"]}')
    subset = dict(config, sources=available)
    return source_records(subset, raw=RAW), missing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch-sources', action='store_true')
    args = parser.parse_args()
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.acquisition.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created = datetime.now(timezone.utc)
        report = {'created_utc': created.isoformat(), 'fetch_requested': args.fetch_sources,
                  'config_sha256': CONFIG_HASH, 'contract_sha256': CONTRACT_HASH,
                  'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies']}
        failure = None
        started = time.monotonic()
        try:
            if args.fetch_sources:
                report['sources'] = source_records(config, fetch=True, raw=RAW)
                report['missing_sources'] = []
            else:
                report['sources'], report['missing_sources'] = verify_retained(config)
            report['status'] = ('RETAINED_SOURCES_VERIFIED_PUBLISHER_MISSING'
                                if report['missing_sources'] else 'SOURCES_VERIFIED_NOT_SCIENCE')
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            pdf_bytes, receipt_bytes = retained_bytes(config, RAW)
            report.update(pdf_bytes=pdf_bytes, receipt_bytes=receipt_bytes,
                          retained_bytes=pdf_bytes+receipt_bytes,
                          cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf_bytes+receipt_bytes,
                          elapsed_seconds=time.monotonic()-started,
                          limitation='Local first-retrieval hashes, not publisher attestation or physics verification')
            path = OUTPUT/f'sources_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
            with path.open('x') as stream:
                json.dump(report, stream, indent=2)
                stream.write('\n')
            print(json.dumps({'report': str(path.relative_to(ROOT)), 'status': report['status'],
                              'retained_bytes': report['retained_bytes'],
                              'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes'],
                              'elapsed_seconds': report['elapsed_seconds']}, indent=2))
        if failure:
            raise failure


if __name__ == '__main__':
    main()
