#!/usr/bin/env python3
"""Acquire or offline-verify two bounded eikonal-hierarchy references."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT/'config/discovery_eikonal_hierarchy_v1.json'
CONTRACT = ROOT/'docs/eikonal_hierarchy_contract_20260918.md'
CONFIG_HASH = '51f393fc2831d6676464159c7616f478c8e375fcafd4ceace494c4695cc6b8e4'
CONTRACT_HASH = 'fdae82c94ec0af15ab51d99ce9e724d8e1f0a93d773ca5cb667b7a0975926583'
RAW = ROOT/'data/raw/physics-bridge-references/eikonal-hierarchy-v1'
OUTPUT = ROOT/'data/derived/eikonal-hierarchy-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen eikonal-hierarchy inputs changed')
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
        report, failure = {}, None
        try:
            report.update(sources=source_records(config, fetch=args.fetch_sources, raw=RAW),
                          status='SOURCES_VERIFIED_NOT_SCIENCE')
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        pdf, receipts = retained_bytes(config, RAW)
        report.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
            contract_sha256=CONTRACT_HASH, script_sha256=digest(Path(__file__).read_bytes()),
            dependencies=config['dependencies'], elapsed_seconds=time.monotonic()-started,
            retained_pdf_bytes=pdf, retained_receipt_bytes=receipts,
            cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf+receipts)
        path = OUTPUT/f'sources_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            json.dump(report, stream, indent=2)
            stream.write('\n')
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
            'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
            'retained_bytes': pdf+receipts,
            'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes']}, indent=2))
        if failure:
            raise failure


if __name__ == '__main__':
    main()
