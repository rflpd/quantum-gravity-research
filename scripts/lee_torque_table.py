"""Strict extraction of Lee dissertation Appendix A.1; not a likelihood."""

import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/raw/short-range-author-sources-v1'
OUT = ROOT / 'data/derived/lee-torque-table-v1'
NUMBER = r'-?\d+\.\d+'
PAIR = rf'({NUMBER})\s+\u00b1\s+({NUMBER})'
ROW = re.compile(rf'((?:run|kun)\d+[a-z]?)\s+{PAIR}\s+{PAIR}\s+{PAIR}\s+{PAIR}')
FIELDS = ['s_um', 's_error_um', 'n120_fNm', 'n120_error_fNm',
          'n18_fNm', 'n18_error_fNm', 'n54_fNm', 'n54_error_fNm']


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def parse_row(line):
    match = ROW.fullmatch(line.strip())
    if match is None:
        raise ValueError(f'Malformed torque row: {line!r}')
    values = list(map(float, match.groups()[1:]))
    if values[0] <= 0 or any(v <= 0 for v in values[1::2]):
        raise ValueError('Separation and uncertainties must be positive')
    return dict(run=match[1], **dict(zip(FIELDS, values)))


def extract(text):
    active = False
    finished = False
    rows = []
    for page, body in enumerate(text.split('\f'), 1):
        for line_number, line in enumerate(body.splitlines(), 1):
            if re.fullmatch(r'A\.1\s+Data', line.strip()):
                if active or rows:
                    raise ValueError('Repeated Appendix A.1')
                active = True
            if active and re.fullmatch(r'A\.2\s+Gravitational Centering Data', line.strip()):
                active = False
                finished = True
            if active and re.match(r'\s*(?:run|kun)\d', line):
                row = parse_row(line)
                row.update(pdf_page=page, page_text_line=line_number,
                           interpolated_record=row['run'].startswith('kun'),
                           source_line=line.strip())
                rows.append(row)
    if not finished or len(rows) != 95 or len({r['run'] for r in rows}) != 95:
        raise ValueError('Expected complete A.1 with 95 unique runs')
    return rows


def main():
    receipt = json.loads((SOURCE / 'receipts.json').read_text())['sources'][1]
    for filename, key in [('lee-thesis.pdf', 'sha256'), ('lee-thesis.txt', 'text_sha256')]:
        if digest(SOURCE / filename) != receipt[key]:
            raise ValueError(f'Source checksum mismatch: {filename}')
    rows = extract((SOURCE / 'lee-thesis.txt').read_text())
    OUT.mkdir(exist_ok=False)
    table = OUT / 'torques.csv'
    with table.open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    report = {
        'source_receipt': receipt, 'runner_sha256': digest(Path(__file__)),
        'csv_sha256': digest(table), 'runs': len(rows), 'torques': 3 * len(rows),
        'pdf_pages': sorted({r['pdf_page'] for r in rows}),
        'separation_um': [min(r['s_um'] for r in rows), max(r['s_um'] for r in rows)],
        'interpolated_runs': sum(r['interpolated_record'] for r in rows),
        'negative_torques': sum(r[k] < 0 for r in rows for k in ['n120_fNm', 'n18_fNm', 'n54_fNm']),
        'units': {'um_to_m': 1e-6, 'fNm_to_Nm': 1e-15},
        'selection': 'All and only Appendix A.1 rows; no exclusions or corrections.',
        'qualification': 'Corrected in-phase torques; not raw time series. Full response and nuisance model not reproduced.',
    }
    with (OUT / 'report.json').open('x') as stream:
        json.dump(report, stream, indent=2)
        stream.write('\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
