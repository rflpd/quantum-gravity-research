"""Timestamp-only ground-clock inventory; retain two historical station logs."""

from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import gzip
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
GRID = set(range(0, 86401, 30))


def inventory(lines):
    header, counts = [], defaultdict(Counter)
    in_header = True
    for line in lines:
        if in_header:
            header.append(line.rstrip())
            if 'END OF HEADER' in line:
                in_header = False
            continue
        fields = line.split()
        if not fields:
            continue
        if len(fields) != 11 or fields[0] not in ('AS', 'AR') or fields[8] != '2':
            raise ValueError('Unsupported record layout')
        if fields[0] != 'AR':
            continue
        second = Decimal(fields[7])
        if not second.is_finite() or second != int(second) or not 0 <= second < 60:
            raise ValueError('Unsupported seconds')
        stamp = datetime(*map(int, fields[2:7])) + timedelta(seconds=int(second))
        tick = int((stamp - datetime(2024, 2, 4)).total_seconds())
        # Deliberately do not convert the bias or uncertainty fields.
        counts[fields[1]][tick] += 1
    if in_header or not any('3.00' in h and 'RINEX VERSION / TYPE' in h for h in header):
        raise ValueError('Missing/unsupported header')
    if not any(h.strip().startswith('GPS') and 'TIME SYSTEM ID' in h for h in header):
        raise ValueError('Unexpected time system')
    stations = {}
    for name, ticks in sorted(counts.items()):
        duplicates = {str(t): n for t, n in ticks.items() if n > 1}
        stations[name] = {
            'records': sum(ticks.values()), 'unique_epochs': len(ticks),
            'missing_seconds': sorted(GRID - ticks.keys()),
            'off_grid_seconds': sorted(ticks.keys() - GRID),
            'duplicate_epochs': duplicates,
            'complete_exact_grid': set(ticks) == GRID and not duplicates,
        }
    return header, stations


def main():
    raw = ROOT / 'data/raw/gps-product-pilot-v1'
    original = next(r for r in json.loads((raw / 'receipt.json').read_text())
                    if 'CLK.CLK' in r['name'])
    path = raw / original['name']
    with path.open('rb') as stream:
        sha = hashlib.file_digest(stream, 'sha256').hexdigest()
    if sha != original['sha256']:
        raise ValueError('Clock input checksum mismatch')
    with gzip.open(path, 'rt', encoding='ascii') as stream:
        header, stations = inventory(stream)
    out = ROOT / 'data/derived/gps-ground-inventory-v1'
    sources = ROOT / 'data/raw/gps-ground-stations-v1'
    out.mkdir(exist_ok=False)
    sources.mkdir(exist_ok=False)
    receipts = []
    for station, domes in [('HOB200AUS', '50116M004'), ('USN700USA', '40451S009')]:
        url = f'https://network.igs.org/api/public/download/{station}.log?lower_case=1'
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(256 * 1024 + 1)
            if len(data) > 256 * 1024 or response.status != 200:
                raise ValueError('Station log size/status gate')
            final_url, status = response.url, response.status
        body = data.decode('utf-8')
        if station not in body or domes not in body or 'Frequency Standard' not in body:
            raise ValueError('Station log identity gate')
        if not any(station[:4] in h and domes in h for h in header):
            raise ValueError('DOMES mismatch against CLK header')
        target = sources / (station + '.log')
        target.write_bytes(data)
        receipts.append({'url': url, 'final_url': final_url, 'status': status,
                         'utc': datetime.now(timezone.utc).isoformat(),
                         'path': str(target.relative_to(ROOT)), 'bytes': len(data),
                         'sha256': hashlib.sha256(data).hexdigest()})
        (sources / 'receipts.json').write_text(json.dumps(receipts, indent=2) + '\n')
    result = {'input_sha256': sha, 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'scope': 'Timestamp coverage only; no ground amplitudes parsed or physical control certified',
              'stations': stations, 'station_count': len(stations),
              'complete_count': sum(s['complete_exact_grid'] for s in stations.values()),
              'USN7_present': 'USN7' in stations,
              'HOB2_complete': stations.get('HOB2', {}).get('complete_exact_grid', False),
              'header': header, 'source_receipts': receipts}
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('stations', 'header', 'source_receipts')}, indent=2))


if __name__ == '__main__':
    main()
