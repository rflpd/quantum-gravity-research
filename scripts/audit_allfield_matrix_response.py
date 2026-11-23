"""Retain independent field-direction matrix checks without overwriting."""
import hashlib
import json
from multiprocessing import get_context
from pathlib import Path
import time

import mpmath as mp
from scripts.allfield_matrix_response import audit


def main():
    root = Path(__file__).resolve().parents[1]
    output = root/'data/derived/allfield-matrix-response-v1/checks.json'
    if output.exists():
        raise FileExistsError(output)
    sources = ['scripts/allfield_matrix_response.py', 'scripts/audit_allfield_matrix_response.py',
               'scripts/nled_jet_response.py', 'scripts/nled_curvature_action.py',
               'scripts/allfield_second_derivative.py', 'scripts/allfield_first_gradient.py',
               'scripts/allfield_curvature.py', 'tests/test_allfield_matrix_response.py']
    hashes = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in sources}
    start = time.monotonic()
    with get_context('spawn').Pool(2) as pool:
        rows = pool.map(audit, (False, True))
    checks = all(mp.mpf(row[key]) < mp.mpf(limit) for row in rows for key, limit in
                 (('base_error', '1e-10'), ('matrix_projected_error', '1e-10'),
                  ('step_error', '1e-7'), ('order_error', '1e-7')))
    result = {'scope': 'Raw fixed-proper-time field-direction coefficient; not integrated physical response',
              'hashes': hashes, 'rows': rows, 'all_pass': checks, 'seconds': time.monotonic()-start}
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({key: result[key] for key in ('rows', 'all_pass', 'seconds')}, indent=2))


if __name__ == '__main__':
    main()
