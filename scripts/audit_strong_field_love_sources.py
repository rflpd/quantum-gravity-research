#!/usr/bin/env python3
"""Acquire or offline-verify two pinned sources for the strong-field gate."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT/'config/discovery_strong_field_love_sources_v1.json'
CONTRACT = ROOT/'docs/strong_field_love_next_gate_20260918.md'
CONFIG_HASH = '9eae44d69f10508bbadb9cf10fe690fed77d20b02e43d3d1c3257183f529580b'
CONTRACT_HASH = 'd8a00749b68ef68d302f902b03c86e5c84bca54feb4d113b02f856bc7ac0e919'
RAW = ROOT/'data/raw/physics-bridge-references/strong-field-love-v1'
OUTPUT = ROOT/'data/derived/strong-field-love-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen strong-field source input changed')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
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
