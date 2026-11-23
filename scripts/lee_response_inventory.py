"""Inventory published centering coverage without imputing science-run positions."""

import csv
import json
import re
from pathlib import Path

from scripts.lee_torque_table import SOURCE, digest, extract

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/lee-response-inventory-v1'
NUM = r'-?\d+(?:\.\d+)?'
CENTER = re.compile(rf'(\d)\s+((?:run|kun)\d+[a-z]?)\s+({NUM})\s+({NUM})\s+({NUM})\s+\u00b1\s+({NUM})')
COEFF = re.compile(rf'c([0-6])\s+({NUM})\s+({NUM})\s+({NUM})')


def inventory(text):
    science = extract(text)
    centers = []
    coefficients = []
    active = False
    for page, body in enumerate(text.split('\f'), 1):
        for line in body.splitlines():
            if re.fullmatch(r'A\.2\s+Gravitational Centering Data', line.strip()):
                active = True
            if re.fullmatch(r'A\.3\s+Calibration Data', line.strip()):
                active = False
            if active and re.match(r'\s*\d\s+(?:run|kun)\d', line):
                match = CENTER.fullmatch(line.strip())
                if match is None:
                    raise ValueError(f'Malformed centering row: {line}')
                group, run, x, y, torque, error = match.groups()
                if float(error) <= 0:
                    raise ValueError('Nonpositive centering error')
                centers.append(dict(set=int(group), run=run, x_mic=float(x),
                                    y_mic=float(y), n120_fNm=float(torque),
                                    error_fNm=float(error), pdf_page=page,
                                    source_line=line.strip()))
            match = COEFF.fullmatch(line.strip())
            if match:
                label, *values = match.groups()
                coefficients.append(dict(coefficient='c' + label,
                                         **dict(zip(['n18', 'n54', 'n120'], map(float, values))),
                                         pdf_page=page, source_line=line.strip()))
    if len(coefficients) != 7 or {c['coefficient'] for c in coefficients} != {'c'+str(i) for i in range(7)}:
        raise ValueError('Expected seven unique correction coefficient rows')
    if not centers or len({r['run'] for r in centers}) != len(centers):
        raise ValueError('Missing or repeated centering runs')
    overlap = sorted({r['run'] for r in science} & {r['run'] for r in centers})
    missing = sorted({r['run'] for r in science} - set(overlap))
    return centers, coefficients, dict(science_runs=len(science), centering_rows=len(centers),
        overlapping_runs=overlap, missing_science_positions=missing,
        qualification='No imputed positions; overlapping centering torques are not independent science observations.')


def main():
    receipt = json.loads((SOURCE / 'receipts.json').read_text())['sources'][1]
    if digest(SOURCE / 'lee-thesis.txt') != receipt['text_sha256']:
        raise ValueError('Source text checksum mismatch')
    centers, coefficients, report = inventory((SOURCE / 'lee-thesis.txt').read_text())
    OUT.mkdir(exist_ok=False)
    for filename, rows in [('centering.csv', centers), ('radial_coefficients.csv', coefficients)]:
        with (OUT / filename).open('x', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    report.update(source_text_sha256=receipt['text_sha256'], runner_sha256=digest(Path(__file__)),
                  output_sha256={p.name: digest(p) for p in OUT.glob('*.csv')})
    with (OUT / 'report.json').open('x') as stream:
        json.dump(report, stream, indent=2)
        stream.write('\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
