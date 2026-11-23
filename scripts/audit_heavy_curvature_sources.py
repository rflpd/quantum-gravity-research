#!/usr/bin/env python3
"""Acquire or offline-verify the three frozen heavy-curvature sources."""

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records

CONFIG = ROOT / 'config/discovery_heavy_curvature_v1.json'
CONTRACT = ROOT / 'docs/heavy_curvature_contract_20260918.md'
CONFIG_HASH = 'c56a6e91fcf76103a3c8bccb7f44572853a0aee27233cb5753ae3439a881629f'
CONTRACT_HASH = '41c54195b24114c7bf9828c1e3f1d734891090d1a8f15302e80e88c7dd9d81b8'
RAW = ROOT / 'data/raw/physics-bridge-references/heavy-curvature-v1'
OUTPUT = ROOT / 'data/derived/heavy-curvature-v1'


def load_config():
    if digest(CONFIG.read_bytes()) != CONFIG_HASH or digest(CONTRACT.read_bytes()) != CONTRACT_HASH:
        raise ValueError('Frozen heavy-curvature inputs changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free - config['resources']['additional_metadata_reserve_bytes'])
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {path}')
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
        created = datetime.now(timezone.utc)
        report = {'created_utc': created.isoformat(), 'fetch_requested': args.fetch_sources,
                  'config_sha256': CONFIG_HASH, 'contract_sha256': CONTRACT_HASH,
                  'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies']}
        failure = None
        started = time.monotonic()
        try:
            report['sources'] = source_records(config, fetch=args.fetch_sources, raw=RAW)
            report['status'] = 'SOURCES_VERIFIED_NOT_SCIENCE'
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            pdf_bytes, receipt_bytes = retained_bytes(config, RAW)
            report.update(pdf_bytes=pdf_bytes, receipt_bytes=receipt_bytes,
                          retained_bytes=pdf_bytes+receipt_bytes,
                          cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf_bytes+receipt_bytes,
                          elapsed_seconds=time.monotonic()-started,
                          limitation='First-retrieval local hashes, not publisher attestation or physics verification')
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
