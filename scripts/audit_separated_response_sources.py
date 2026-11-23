#!/usr/bin/env python3
"""Acquire or verify the frozen separated-stress source set, serially."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT/'config/discovery_separated_response_v1.json'
CONTRACT = ROOT/'docs/separated_response_contract_20260918.md'
CONFIG_HASH = 'adc06e1dd804af75a20f6636a2ca09cf5e69ed490d128e5d0f9e8acfea9f3e44'
CONTRACT_HASH = '9a9dc044e92a7ddb683ca5aa0eeb1cd6c7766edfe4129bb261c98a3caa8f488e'
RAW = ROOT/'data/raw/physics-bridge-references/separated-response-v1'
OUTPUT = ROOT/'data/derived/separated-response-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen separated response input changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    retained_bytes(config, RAW)
    return config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch-sources', action='store_true')
    args = parser.parse_args()
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.acquisition.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        records, failures = [], []
        for item in config['sources']:
            try:
                records.extend(source_records({**config, 'sources': [item]}, fetch=args.fetch_sources, raw=RAW))
            except Exception as error:
                failures.append({'url': item['url'], 'error': f'{type(error).__name__}: {error}'})
        pdf, receipts = retained_bytes(config, RAW)
        report = {'status': 'SOURCE_FAILURES_PRESERVED' if failures else 'SOURCES_VERIFIED_NOT_SCIENCE',
            'sources': records, 'failures': failures, 'created_utc': created.isoformat(),
            'config_sha256': CONFIG_HASH, 'contract_sha256': CONTRACT_HASH,
            'script_sha256': digest(Path(__file__).read_bytes()), 'dependencies': config['dependencies'],
            'elapsed_seconds': time.monotonic()-started, 'retained_pdf_bytes': pdf,
            'retained_receipt_bytes': receipts,
            'cumulative_counted_acquisition_bytes': config['resources']['previous_counted_acquisition_bytes']+pdf+receipts}
        path = OUTPUT/f'sources_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            json.dump(report, stream, indent=2)
            stream.write('\n')
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
            'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
            'retained_bytes': pdf+receipts, 'failures': failures,
            'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes']}, indent=2))
        if failures:
            raise SystemExit(1)


if __name__ == '__main__':
    main()
